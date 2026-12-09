#!/usr/bin/env python3
"""lifenum: how GC/2.7 numbers a function's declared locals, predicted for any declaration order
and set of (dead) initialisers, and a search for the one that gives retail's registers.

    python tools/lifenum.py -u Game/Unit -s NAME [--sym SYMBOL] [--anchor TEXT] [--at TEXT] [--src FILE]
                            [--cls 4|3] [--order a,b,...] [--init x,y,...] [--verify]
                            [--search ITERS] [--seeds K] [--penalty P] [--fix a,b] [--top N]

-s is the function's name as the allocator trace sees it (alloctrace -s; `Tick` for a method),
--sym the object symbol when it differs (the mangled C++ name), --anchor text that starts the
function in the source when -s alone does not find it (`Class::Method(`), --at text in the first
line of the declarations to work on when they are not the ones at the top of the body (an inner
block's), --src a variant source instead of src/<unit>.<ext>.

THE RULE (docs/research-notes.md, "... (wave 60, Game/MotionPlayWork, agent X2)"). Above the
parameters GC/2.7 numbers a function's named locals in two bands:
  1. the first lifetime of every declared local that is used (an unused one gets no number), in
     reverse declaration order (the last declared lowest); a first lifetime that is dead or
     coalesced away still takes its number;
  2. the later lifetimes (webs) of reused locals, grouped by local. Groups of locals without an
     initialiser come first, ordered by their first assignment in source order (the local assigned
     last numbered lowest); above all of them the groups of locals declared with an initialiser,
     in reverse declaration order. A dead initialiser (overwritten before any read; dropped before
     allocation, the code is the same) counts: it puts the local's later lifetimes on top while
     its first lifetime stays the first live assignment. Inside a group, source order.
The common subexpressions, expanded inline locals and back-end temporaries above them do not move.

WHAT IT DOES. (1) Traces the function (tools/alloctrace.py, with its IR) and reads retail's
register for every node: the IR aligned with our object on mnemonic and registers, retail read at
the same rows (where the code is retail's register-blind; elsewhere only where rows align).
(2) Parses the declarations at the top of the body (or at --at) and finds each local's lifetimes
by compiling: declared first and, without an initialiser, given a dead `= 0` (its nodes rise);
declared last (its nodes fall). The lowest of its nodes is its first lifetime. An initialised
local whose group moves with neither (the only group on top) is declared last again with the
highest group without an initialiser given one just above it. If a dead `= 0` changes the
instructions (register-blind, in any order) it was not dead and that local is not offered one.
(3) Builds the model and checks it: it must give the base trace's own numbering and every
identification trace's ("model check: N of N"). (4) --order/--init predicts one declaration
(names in declaration order, the missing ones after them in their order; --init names locals to
give a dead initialiser) and --verify compiles it. --search ITERS anneals declaration orders and
dead initialisers (each new one costs --penalty) for the fewest values off retail (colsim.simulate
on the base graph, renumbered), from --seeds starts; --fix keeps locals out of the initialiser
search; --verify compiles the best. Output: the locals' lifetimes (our register/retail's), the
values off retail now and predicted, and the declaration block to paste.

Tested (wave 60): Game/MotionPlayWork fn_804165D8 with retail's code, declarations scrambled and
the six dead initialisers taken out (build/t/lifenum_test.cpp): 38/38 traces predicted, the base
47 values off; --search 15000 --seeds 4 finds the six initialisers again (flags, count, found,
blend, n2, j) with 0 off, and --verify gives 0 rows (about 2 minutes).

Limits: only the one declaration block is moved (other block-scope declarations stay where they
are, their nodes fixed); later-band nodes no local claims keep their place among the groups
without initialiser. A local whose initialiser is live cannot lose it here. A new numbering can
change code the model does not see: copied zeros (`li; mr` against two `li`: the repeated li
becomes a copy only when its own value is a compiler temporary, i.e. a later lifetime) and the
scheduler's ties. Always --verify, and check the unit's @N numbers (declaration order and dead
initialisers cost none). Compiles go to build/lifenum.
"""
import argparse
import collections
import difflib
import os
import random
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import alloctrace  # noqa: E402
import colsim  # noqa: E402
import fnside  # noqa: E402
import pprobe  # noqa: E402

KEYWORDS = {"return", "goto", "break", "continue", "delete", "throw", "case", "else", "do", "if",
            "while", "for", "switch", "new", "sizeof", "default", "using", "typedef"}
FLOATS = {"float", "double", "f32", "f64", "RwReal", "Float32", "Float64", "Float"}
DECL = re.compile(r"^(?P<ind>\s*)(?P<type>(?:(?:const|volatile|unsigned|signed|struct|class|register|static)\s+)*"
                  r"[A-Za-z_]\w*(?:::\w+)*(?:<[^;=()]*>)?)(?P<ptr>(?:\s*\*)+\s*|\s+)(?P<names>[A-Za-z_]\w*"
                  r"(?:\s*\[[^\]]*\])?(?:\s*,\s*\**\s*[A-Za-z_]\w*(?:\s*\[[^\]]*\])?)*)\s*"
                  r"(?:=\s*(?P<init>[^;]+?))?\s*;\s*(?://.*)?$")
REG = re.compile(r"\b([rf])(\d+)\b")


class Local:
    def __init__(self, ind, typ, ptr, name, arr, init):
        self.ind, self.type, self.ptr, self.name, self.arr, self.init = ind, typ, ptr, name, arr, init
        base = typ.split()[-1]
        self.static = "static" in typ.split()
        self.scalar = not arr and not self.static and (bool(ptr.strip()) or base not in ("struct", "class"))
        self.cls = 4 if ptr.strip() else (3 if base in FLOATS else 4)
        self.first = None      # node of the first lifetime
        self.later = []        # nodes of the later lifetimes
        self.dead_ok = False   # a dead initialiser leaves the code as it is

    def text(self, dead=False):
        init = self.init
        if dead and init is None:
            init = "0.0f" if self.cls == 3 and not self.ptr.strip() else "0"
        p = self.ptr.strip()
        t = "%s%s %s%s%s" % (self.ind, self.type, p, self.name, self.arr)
        return t + (" = %s;" % init if init is not None else ";")


def find_body(text, name, anchor):
    """(index just after the function's '{', index of its closing '}')."""
    if anchor:
        a = text.index(anchor)
    else:
        cands = [m.start() for m in re.finditer(r"(?<![\w:~])%s\s*\([^;{]*\)\s*(?:const\s*)?\{" % re.escape(name), text)]
        if len(cands) != 1:
            sys.exit("%d definitions of %s found; give --anchor" % (len(cands), name))
        a = cands[0]
    b = text.index("{", a) + 1
    depth, i = 1, b
    while depth:
        c = text[i]
        if text.startswith("//", i):
            i = text.index("\n", i)
            continue
        if text.startswith("/*", i):
            i = text.index("*/", i) + 2
            continue
        if c in "\"'":
            j = i + 1
            while text[j] != c:
                j += 2 if text[j] == "\\" else 1
            i = j + 1
            continue
        depth += {"{": 1, "}": -1}.get(c, 0)
        i += 1
    return b, i - 1


def parse_decls(text, b):
    """The declaration block at the top of the body: (start, end, [comment lines], [Local])."""
    lines = text[b:].split("\n")
    pos = b + len(lines[0]) + 1
    start = pos
    end = start
    comments, locs = [], []
    k = 1
    in_comment = False
    while k < len(lines):
        ln = lines[k]
        s = ln.strip()
        nxt = pos + len(ln) + 1
        if in_comment:
            comments.append(ln)
            in_comment = "*/" not in s
        elif not s or s.startswith("//"):
            if s:
                comments.append(ln)
        elif s.startswith("/*"):
            comments.append(ln)
            in_comment = "*/" not in s
        else:
            m = DECL.match(ln)
            if not m or m.group("type").split()[-1] in KEYWORDS or m.group("type").split()[0] in KEYWORDS:
                break
            names = [x.strip() for x in m.group("names").split(",")]
            if len(names) > 1 and m.group("init"):
                break
            for j, nm in enumerate(names):
                mm = re.match(r"(\**)\s*([A-Za-z_]\w*)\s*(\[[^\]]*\])?", nm)
                ptr = m.group("ptr") if j == 0 else mm.group(1)
                locs.append(Local(m.group("ind"), m.group("type"), ptr, mm.group(2), mm.group(3) or "", m.group("init")))
            end = nxt
        pos = nxt
        k += 1
    return start, end, comments, locs


class Ctx:
    def __init__(self, a):
        self.a = a
        self.cls = a.cls
        self.name, self.sym = a.s, a.sym or a.s
        cmd = pprobe.unit_cmd(a.u)
        k = 2 if "sjiswrap" in cmd[0].lower() else 1
        ver = alloctrace.compiler_version(cmd[k - 1])
        if ver not in alloctrace.ADDRS:
            sys.exit("%s is built with %s; lifenum needs GC/2.7 (or 1.3.2)" % (a.u, cmd[k - 1]))
        alloctrace.use_version(ver)
        self.cmd = cmd[k - 1:k] + cmd[k:] + ["-i", "src/" + os.path.dirname(a.u), "-w", "off"]
        src = a.src
        if not src:
            for ext in (".cpp", ".c", ".cp"):
                src = os.path.join(ROOT, "src", a.u + ext)
                if os.path.exists(src):
                    break
        self.ext = os.path.splitext(src)[1]
        raw = open(src, "rb").read().decode("utf-8", "replace")
        self.crlf = "\r\n" in raw
        self.text = raw.replace("\r\n", "\n")
        self.dir = os.path.join(ROOT, "build", "lifenum")
        os.makedirs(self.dir, exist_ok=True)
        self.retail = fnside.instructions(os.path.join(ROOT, "build", "GUPE8P", "obj", a.u + ".o"), self.sym)
        b, e = find_body(self.text, self.name, a.anchor)
        if a.at:
            k = self.text.find(a.at, b, e)
            if k < 0:
                sys.exit("--at %r is not in the function" % a.at)
            b = self.text.rindex(chr(10), 0, k)
        self.d0, self.d1, self.comments, self.locs = parse_decls(self.text, b)
        self.byname = {l.name: l for l in self.locs}
        self.n = 0

    def source(self, order, dead=()):
        blk = "".join(c + "\n" for c in self.comments)
        blk += "".join(self.byname[v].text(v in dead) + "\n" for v in order)
        return self.text[:self.d0] + blk + self.text[self.d1:]

    def compile(self, text, tag, must=False):
        """(graph, instructions) of one source, or (None, None) when it does not compile."""
        self.n += 1
        path = os.path.join(self.dir, "%s_%s%s" % (re.sub(r"\W", "_", self.name), tag, self.ext))
        with open(path, "w", encoding="utf-8", newline="\r\n" if self.crlf else "\n") as f:
            f.write(text)
        obj = path[:-len(self.ext)] + ".o"
        if os.path.exists(obj):
            os.remove(obj)
        code, out = alloctrace.trace(self.cmd + ["-c", path, "-o", obj], ROOT, want=lambda n: n == self.name, ir=True)
        if self.name not in out or self.cls not in out[self.name] or not os.path.exists(obj):
            if must:
                sys.exit("no trace of %s (compiler exit %s); names seen: %s"
                         % (self.name, code, ", ".join(alloctrace.trace.seen[:20])))
            return None, None
        ins = fnside.instructions(obj, self.sym)
        # the last colouring round of the function; when two functions have the name the trace
        # sees (two Tick methods), the one whose instruction count is closest to the symbol's
        g = min(reversed(out[self.name][self.cls]), key=lambda g: abs(len(g["ir"]) - len(ins)))
        g["cls"] = self.cls
        return g, ins


def blind(ins):
    return [fnside.regblind(t[2]) for t in ins]


def same(ins, ib):
    """True: the instructions of ib, register-blind; False: the same ones in another order;
    None: other instructions."""
    b = blind(ins)
    if b == ib:
        return True
    return False if sorted(b) == sorted(ib) else None


def ir_of(g):
    return g.get("pre_ir") or g["ir"]


def def_rows(g, cls):
    """Per IR row: a token (opcode, constants, physical registers) and the nodes it defines."""
    toks, defs = [], []
    nreal = g["nreal"]
    for bi, op, args in ir_of(g):
        k = tuple((kind,) if kind == 4 else (kind, c, fl, v) for kind, c, fl, v in args if kind != 0)
        ph = tuple((c, v) for kind, c, fl, v in args if kind == 0 and (c != g["cls"] or v < nreal))
        toks.append((op, k, ph, len(args)))
        defs.append([v for kind, c, fl, v in args if kind == 0 and c == cls and fl & 2 and v >= nreal])
    return toks, defs


def node_map(ga, gb, cls):
    """Node of graph ga -> node of graph gb for two compiles of the same code: the instructions
    that define them, aligned (then the rows left over, paired by token in order).  Nodes with no
    instruction (a web copy-propagated away keeps its number) are paired with the free numbers,
    in place where that number is free, else in order."""
    ta, da = def_rows(ga, cls)
    tb, db = def_rows(gb, cls)
    m = {}
    usedi, usedj = set(), set()
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for d in range(i2 - i1):
                usedi.add(i1 + d)
                usedj.add(j1 + d)
                for x, y in zip(da[i1 + d], db[j1 + d]):
                    m.setdefault(x, y)
    free = collections.defaultdict(list)
    for j, t in enumerate(tb):
        if j not in usedj:
            free[t].append(j)
    for i, t in enumerate(ta):
        if i not in usedi and free.get(t):
            j = free[t].pop(0)
            for x, y in zip(da[i], db[j]):
                m.setdefault(x, y)
    na = sorted(n for n in ga["nodes"] if n >= ga["nreal"])
    nb = set(n for n in gb["nodes"] if n >= gb["nreal"])
    holes = [n for n in na if n not in m]
    taken = set(m.values())
    slots = sorted(n for n in nb if n not in taken)
    rest = []
    for n in holes:
        if n in slots:
            m[n] = n
            slots.remove(n)
        else:
            rest.append(n)
    for n, t in zip(rest, slots):
        m[n] = t
    return m


def want_map(g, ours, ret, cls):
    """Retail's register for every node: IR rows aligned with our object on mnemonic + colours."""
    pre = "r" if cls == 4 else "f"
    N, nreal = g["nodes"], g["nreal"]

    def res(v):
        seen = 0
        while v >= nreal and v in N and N[v]["flags"] & 4 and N[v]["col"] != v and seen < 16:
            v = N[v]["col"]
            seen += 1
        return v

    def col(v):
        v = res(v)
        return v if v < nreal else N[v]["col"] if v in N else None

    def node(v):
        v = res(v)
        return v if v >= nreal and v in N else None

    can = {"slwi": "RLWINM", "clrlwi": "RLWINM", "clrrwi": "RLWINM", "srwi": "RLWINM", "rotlwi": "RLWINM",
           "extlwi": "RLWINM", "extrwi": "RLWINM", "clrlslwi": "RLWINM", "inslwi": "RLWIMI", "insrwi": "RLWIMI",
           "cmpwi": "CMPI", "cmplwi": "CMPLI", "cmpw": "CMP", "cmplw": "CMPL", "subi": "ADDI", "sub": "SUBF",
           "mtlr": "MTSPR", "mflr": "MFSPR", "mtctr": "MTCTR", "nop": "ORI", "not": "NOR"}

    def canon(mn):
        mn = mn.rstrip(".+-")
        if mn.startswith("b") and mn not in ("bl",):
            return "B"
        return can.get(mn, mn.upper())

    rows = []
    for bi, op, args in g["ir"]:
        rs = [(node(v), col(v)) for kind, c, fl, v in args if kind == 0 and c == cls]
        if op in ("MR", "FMR") and len(rs) == 2 and rs[0][1] == rs[1][1]:
            continue
        rows.append(("B" if op.startswith("B") and op != "BL" else op.rstrip("."), rs))

    def regs(t):
        p = t.split(None, 1)
        return [int(m.group(2)) for m in REG.finditer(p[1]) if m.group(1) == pre] if len(p) > 1 else []
    it = [(op, tuple(c for n, c in rs)) for op, rs in rows]
    ot = [(canon(t[2].split()[0]), tuple(regs(t[2]))) if t[2].split() else ("", ()) for t in ours]
    votes = collections.defaultdict(collections.Counter)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, it, ot, autojunk=False).get_opcodes():
        if tag != "equal":
            continue
        for d in range(i2 - i1):
            if j1 + d >= len(ret):
                continue
            rr = regs(ret[j1 + d][2])
            rs = rows[i1 + d][1]
            if len(rr) != len(rs):
                continue
            for (n, c), r in zip(rs, rr):
                if n is not None:
                    votes[n][r] += 1
    return {n: c.most_common(1)[0][0] for n, c in votes.items()}


class Model:
    """The two bands as identified in the base trace, and their numbering for other declarations."""

    def __init__(self, ctx, g):
        self.ctx, self.g = ctx, g
        self.order0 = [l.name for l in ctx.locs]
        self.init0 = set(l.name for l in ctx.locs if l.init is not None)
        L = [l for l in ctx.locs if l.first is not None or l.later]
        self.firsts = {l.name: l.first for l in L if l.first is not None}
        self.laters = {l.name: sorted(l.later) for l in L if l.later}
        self.slots_first = sorted(self.firsts.values())
        mine = set(n for v in self.laters.values() for n in v)
        lo = min(mine) if mine else 0
        hi = max(mine) if mine else -1
        N = g["nodes"]
        # nodes inside the later band that no local claimed keep their place among the groups of
        # locals without an initialiser (they cannot belong to an initialised local's group, which
        # the identification moves)
        self.stray = [n for n in sorted(N) if lo <= n <= hi and n not in mine]
        self.slots_later = sorted(mine | set(self.stray))
        # the groups without an initialiser in the base, in the base's order (they are ordered by
        # their first assignment, which no declaration changes), the stray nodes in between
        items = [(self.laters[v][0], v) for v in self.laters if v not in self.init0] + [(n, n) for n in self.stray]
        self.base_un = [x for _k, x in sorted(items)]

    def groups(self, order, inits):
        inits = set(inits) | self.init0
        un = [x for x in self.base_un if not isinstance(x, str) or x not in inits]
        ini = [v for v in reversed(order) if v in self.laters and v in inits]
        return un + ini

    def relabel(self, order, inits=()):
        """{node: new number} (only those that move) for locals declared in `order` with the
        initialisers of the source plus `inits`."""
        rl = {}
        used = [v for v in reversed(order) if v in self.firsts]
        for slot, v in zip(self.slots_first, used):
            rl[self.firsts[v]] = slot
        seq = []
        for x in self.groups(order, inits):
            seq += self.laters[x] if isinstance(x, str) else [x]
        for slot, n in zip(self.slots_later, seq):
            rl[n] = slot
        return {n: s for n, s in rl.items() if n != s}


def score(g, want, rl):
    c = colsim.simulate(g, rl)
    return sorted(n for n in want if c.get(n) != want[n]), c


def identify(ctx, gb, ib):
    """Each local's lifetimes: declared first (with a dead initialiser when that leaves the code
    as it is), its nodes rise; declared last, its nodes fall (an initialised local's group falls to
    the lowest initialised place).  The lowest of a local's nodes is its first lifetime."""
    cls = ctx.cls
    order0 = [l.name for l in ctx.locs]
    checks = []
    for k, l in enumerate(ctx.locs):
        if l.cls != cls or not l.scalar:
            continue
        mine = set()
        others = order0[:k] + order0[k + 1:]
        tries = [([l.name] + others, {l.name} if l.init is None else set(), 1)]
        if k != len(order0) - 1:
            tries.append((others + [l.name], set(), -1))
        for o, dset, sign in tries:
            if o == order0 and not dset:
                continue
            g, ins = ctx.compile(ctx.source(o, dset), "id_%s_%s" % (l.name, "top" if sign > 0 else "bottom"))
            # the same instructions, perhaps scheduled in another order (the numbering breaks
            # scheduling ties): a dead initialiser that was not dead would add one
            if dset and (g is None or same(ins, ib) is None):
                dset = set()
                if o == order0:
                    continue
                g, ins = ctx.compile(ctx.source(o), "id_%s_top" % l.name)
            elif dset:
                l.dead_ok = True
            if g is None or same(ins, ib) is None:
                continue
            m = node_map(gb, g, cls)
            mine |= set(n for n, t in m.items() if (t - n) * sign > 0)
            checks.append((o, dset, m))
        if mine:
            l.first = min(mine)
            l.later = sorted(mine - {l.first})
    # an initialised local whose group is the only one on top moves with neither declaration: put
    # it last with a (dead) initialiser, and just above it the local whose group was the highest
    # without one, also initialised; that group jumps over it, and nothing else falls but the two
    # first lifetimes
    for k, l in enumerate(ctx.locs):
        if l.cls != cls or not l.scalar or l.later or (l.init is None and not l.dead_ok):
            continue
        xs = [x for x in ctx.locs if x is not l and x.init is None and x.dead_ok and x.later]
        if not xs:
            continue
        x = max(xs, key=lambda x: max(x.later))
        o = [v for v in order0 if v not in (l.name, x.name)] + [x.name, l.name]
        dset = {x.name} | ({l.name} if l.init is None else set())
        g, ins = ctx.compile(ctx.source(o, dset), "id_%s_under_%s" % (l.name, x.name))
        if g is None or same(ins, ib) is None:
            continue
        m = node_map(gb, g, cls)
        fall = set(n for n, t in m.items() if t < n) - {l.first, x.first}
        l.later = sorted(fall) if l.first is not None else []
        checks.append((o, dset, m))
    # a node claimed twice is a mapping fault: keep it with the local whose own move was larger
    seen = collections.Counter(n for l in ctx.locs for n in ([l.first] if l.first is not None else []) + l.later)
    for l in ctx.locs:
        l.later = [n for n in l.later if seen[n] == 1]
    return checks


def show_model(ctx, M, g, want):
    N = g["nodes"]
    print("locals in declaration order: initialiser (yes / dead-ok = a dead one leaves the code as it is / no),"
          " first lifetime, later lifetimes [vNODE=ours/retail]")
    for l in ctx.locs:
        def f(n):
            return "v%d=%s/%s" % (n, N[n]["col"], want.get(n, "-")) if n in N else "v%d" % n
        note = "" if l.cls == ctx.cls and l.scalar else "  (not in this register class)"
        print("  %-10s %-7s %-16s %s%s" % (l.name, "yes" if l.init is not None else ("dead-ok" if l.dead_ok else "no"),
                                          f(l.first) if l.first is not None else "-", " ".join(f(n) for n in l.later), note))
    print("declared band v%s..v%s; later band v%s..v%s, lowest first: %s" % (
        M.slots_first[0] if M.slots_first else "-", M.slots_first[-1] if M.slots_first else "-",
        M.slots_later[0] if M.slots_later else "-", M.slots_later[-1] if M.slots_later else "-",
        " ".join(x if isinstance(x, str) else "v%d" % x for x in M.groups(M.order0, ()))))
    if M.stray:
        print("nodes in the later band no local claimed (kept among the groups without initialiser): %s"
              % " ".join("v%d" % n for n in M.stray))


def model_check(ctx, M, gb, checks):
    rl = M.relabel(M.order0, ())
    print("model check: base numbering %s" % ("reproduced" if not rl else "NOT reproduced: %s" % rl))
    good = 0
    bad = []
    nodes = M.slots_first + M.slots_later
    for o, dset, m in checks:
        pred = M.relabel(o, dset)
        off = [n for n in nodes if n in m and pred.get(n, n) != m[n]]
        if off:
            bad.append((o, sorted(dset), off))
        else:
            good += 1
    print("model check: %d of %d identification traces predicted exactly" % (good, len(checks)))
    for o, d, off in bad[:4]:
        print("  missed: order %s init %s: %s" % (",".join(o), ",".join(d) or "-", " ".join("v%d" % n for n in off[:12])))
    return not rl and not bad


def describe(g, want, rl):
    wr, c = score(g, want, rl)
    return "%d values off retail%s" % (len(wr), (": " + " ".join("v%d=%s/%s" % (n, c.get(n), want[n]) for n in wr[:24])) if wr else "")


def search(ctx, M, g, want, iters, seeds, penalty, fixed, top):
    cand = [l.name for l in ctx.locs if l.dead_ok and l.name not in fixed and l.name in M.laters]
    deps = {}
    for l in ctx.locs:
        if l.init:
            deps[l.name] = [o.name for o in ctx.locs if o.name != l.name and re.search(r"\b%s\b" % re.escape(o.name), l.init)]

    def valid(o):
        p = {v: k for k, v in enumerate(o)}
        return all(p[d] < p[v] for v, ds in deps.items() for d in ds)

    def cost(o, s):
        return len(score(g, want, M.relabel(o, s))[0]) + penalty * len(s)
    seen = {}
    for seed in range(seeds):
        random.seed(seed)
        cur = (list(M.order0), frozenset())
        cs = cost(*cur)
        T = 2.0
        for it in range(iters):
            o, s = list(cur[0]), set(cur[1])
            if cand and random.random() < 0.35:
                s ^= {random.choice(cand)}
            else:
                i, j = random.sample(range(len(o)), 2)
                o.insert(j, o.pop(i))
                if not valid(o):
                    continue
            nd = (o, frozenset(s))
            sc = cost(*nd)
            if sc <= cs or random.random() < pow(2.718281828, -(sc - cs) / T):
                cur, cs = nd, sc
                key = (tuple(o), frozenset(s))
                if key not in seen:
                    seen[key] = sc
            T = max(0.05, T * (1 - 4.0 / max(iters, 1)))
        print("  seed %d: best so far %.1f" % (seed, min(seen.values()) if seen else cs), flush=True)
    best = sorted(seen.items(), key=lambda kv: (kv[1], len(kv[0][1])))[:top]
    return [(sc, list(o), sorted(s)) for (o, s), sc in best]


def verify(ctx, gb, want, o, s, tag):
    g, ins = ctx.compile(ctx.source(o, set(s)), tag)
    if g is None:
        print("verify %s: does not compile" % tag)
        return None
    rows = sum(1 for a, b in zip(ins, ctx.retail) if a[2] != b[2]) + abs(len(ins) - len(ctx.retail))
    bl = blind(ins) == blind(ctx.retail)
    print("verify %s: %d rows against retail (register-blind %s)" % (tag, rows, "equal" if bl else "DIFFERENT"))
    if bl:
        w2 = want_map(g, ins, ctx.retail, ctx.cls)
        off = [n for n in w2 if g["nodes"][n]["col"] != w2[n]]
        print("  %d of %d values in other registers" % (len(off), len(w2)))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("-u", required=True)
    ap.add_argument("-s", required=True)
    ap.add_argument("--sym", default="")
    ap.add_argument("--anchor", default="")
    ap.add_argument("--at", default="")
    ap.add_argument("--src", default="")
    ap.add_argument("--cls", type=int, default=4)
    ap.add_argument("--order", default="")
    ap.add_argument("--init", default="")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--search", type=int, default=0)
    ap.add_argument("--seeds", type=int, default=6)
    ap.add_argument("--penalty", type=float, default=0.3)
    ap.add_argument("--fix", default="")
    ap.add_argument("--top", type=int, default=5)
    a = ap.parse_args()
    ctx = Ctx(a)
    if not ctx.locs:
        sys.exit("no declarations found at the top of %s" % a.s)
    print("%s: %d declared locals: %s" % (a.s, len(ctx.locs), " ".join(l.name for l in ctx.locs)))
    gb, ins = ctx.compile(ctx.text, "base", must=True)
    ib = blind(ins)
    if ib != blind(ctx.retail):
        print("WARNING: the code differs from retail register-blind (%d vs %d instructions); retail's registers"
              " are read only where the rows align" % (len(ins), len(ctx.retail)))
    want = want_map(gb, ins, ctx.retail, ctx.cls)
    print("nodes with a retail register: %d; base: %s" % (len(want), describe(gb, want, {})))
    checks = identify(ctx, gb, ib)
    M = Model(ctx, gb)
    show_model(ctx, M, gb, want)
    model_check(ctx, M, gb, checks)
    names = [l.name for l in ctx.locs]
    if a.order or a.init:
        o = [x.strip() for x in a.order.split(",") if x.strip()] if a.order else []
        o += [v for v in names if v not in o]
        s = set(x.strip() for x in a.init.split(",") if x.strip())
        print("predicted for order %s, dead initialisers %s: %s" % (",".join(o), ",".join(sorted(s)) or "-",
                                                                     describe(gb, want, M.relabel(o, s))))
        if a.verify:
            verify(ctx, gb, want, o, s, "given")
    if a.search:
        fixed = set(x.strip() for x in a.fix.split(",") if x.strip())
        res = search(ctx, M, gb, want, a.search, a.seeds, a.penalty, fixed, a.top)
        for sc, o, s in res:
            print("  %5.1f  init %-30s order %s" % (sc, ",".join(s) or "-", ",".join(o)))
        if res:
            sc, o, s = res[0]
            print("best: %s" % describe(gb, want, M.relabel(o, set(s))))
            print("declaration block:")
            for v in o:
                print(ctx.byname[v].text(v in s))
            if a.verify:
                verify(ctx, gb, want, o, s, "best")
    print("(%d compiles; sources and objects in build/lifenum)" % ctx.n)


if __name__ == "__main__":
    main()
