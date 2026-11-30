#!/usr/bin/env python3
"""Shape search: automatic pragma, declaration-order, type, alternative and flag search for ONE
function of a unit, scored against the retail object.

    python tools/shapesearch.py -u Game/LightColli -s fn_801EEB2C
    python tools/shapesearch.py -u Game/ClumpUpdater -s fn_80015B60 -m pragma,hoist --depth 2
    python tools/shapesearch.py -u Game/Foo -s Tick__3FooFf -p Game_Foo_w1 -m alt,pragma --climb 4
    python tools/shapesearch.py -u RenderWare/RwImage -s fn_804893B8 -m flags,pragma,hoist --depth 2
    python tools/shapesearch.py -u Game/BulletGun -s __sinit_BulletGun_cpp -m type --type "lbl_8051D*"

One long-lived process.  Every variant is a patched copy of the unit under
build/shapesearch/<unit>__<symbol>/<id>/ compiled with the unit's own command (rule, compiler
version and cflags read from build.ninja, so C units and RenderWare's flag sets work), several at
a time (-j).  The real source and object are never written unless --apply is given.  Sources with
CRLF line ends stay CRLF; function names with templates are fine (-f 'Foo<int>::Bar' or --anchor).

SCORE.  Each variant is compared with the retail split object build/GUPE8P/obj/<unit>.o:
    rows   instruction rows that differ; a local branch counts as the distance it jumps
    nobr   the same with branch targets ignored (rows that differ ONLY in a branch target are
           rows - nobr); -B ranks by this count instead of rows
    regb   register-blind: rows that still differ when every register is replaced by its class
           (0 with rows > 0 means the code has retail's shape and only the allocation differs)
Relocation targets are not compared unless --calls is given (then a `bl` to another function
counts).  A zero is a candidate, not a proof: confirm with ninja and the DOL hash.  '=' in the
table marks a variant whose code is identical to the starting point (the mutation did nothing).

THE FUNCTION.  -s is the symbol in the objects (mangled).  The definition in the source is found
from it: fn_XXXXXXXX as it stands, Name__5ClassFv as Class::Name; give -f 'Class::Name' (source
spelling) or --anchor 'text that starts the definition' when that guess is wrong.  For a symbol
with no definition (__sinit_X_cpp) only the type, alt and flags mutators apply.

MUTATORS (-m, comma separated; default pragma,decl,split,hoist plus type/alt when --type/-p given):
  pragma  '#pragma X off' before the definition and '#pragma X reset' after it, for each optimizer
          pragma the unit's compiler accepts (checked with -w all at start); --depth 2 pairs them
  decl    one local declaration moved up or down by 1..--reach statements.  An uninitialised
          declaration may pass anything that does not name it; an initialised one only passes
          other declarations, and only when that cannot change the program (see --unsafe)
  split   'T x = e;' rewritten as 'T x;' + 'x = e;' in place, and with 'T x;' at the function top
  hoist   an uninitialised declaration moved to the function top; and all of them at the top in
          every order (random sample above --perms orders)
  type    toggles on the declarations named by --type NAME (a local or parameter of the function,
          else a global or field in the unit; 'Game/X.h:NAME' for a header; NAME may be a glob,
          then all matches change together): int/s32/u32, signedness of 8/16-bit types, const on
          or off, pointer/reference to const on or off, reference <-> pointer (locals)
  alt     the alternatives of a side table (-p), one slot at a time
  flags   the other flag sets used in the unit's library (RenderWare's cflags_rw_*) and the other
          compiler versions (--versions)

COMBINING.  --depth N compiles every combination of up to N mutations (sampled above
--max-variants, best single scores first); --cross keeps only combinations across different
mutators.  --climb R is hill climbing: from the best --beam variants, add one more mutation
(regenerated on the changed source, so a declaration can keep moving) and repeat while the score
falls, at most R rounds.  --with KEY ... applies mutations first (keys as printed in the table),
e.g. --with pragma:opt_lifetimes=off to search declaration orders under a pragma.
A pragma that does nothing alone but unlocks a declaration order needs --depth 2, not --climb.

SIDE TABLE (-p NAME reads probes/NAME.py, or a path).  Put your agent tag in the name.

    ALTS = {
        # slot: (text as it stands in the function, [alternative spellings])
        "neg":  ("    sum = -angle;\\n", ["    float neg = -angle;\\n", "    sum = 0.0f - angle;\\n"]),
        "loop": ("for (i = 0; i < n; i++)", ["for (i = 0; i != n; i++)", "for (i = 0; i < n; ++i)"]),
        # a third element names a header under include/ that holds the text instead
        "fld":  ("    s32 m_count;", ["    int m_count;"], "Game/Foo.h"),
    }
    ALTS_MODE = "cross"     # optional: "cross" = every combination of the slots, "greedy" = one
                            # slot at a time, keeping the best (same as --alts)
pprobe tables work too: each REPL = {name: [(old, new), ...]} entry (with its HDR entry) is one
mutation 'repl:name'.

OUTPUT.  A ranked table (--top rows).  -d N prints the differing rows of the best N variants,
--show N the source diff of ranked variant N, --apply [N] writes ranked variant N (default the
best) into the source that was read (header and flag changes are printed, not applied).
--list prints the mutations without compiling.  --src FILE starts from a scratch copy of the
source instead of src/<unit>.
"""
import argparse
import difflib
import fnmatch
import functools
import hashlib
import itertools
import math
import os
import random
import re
import runpy
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(root, "tools"))
import fnside  # noqa: E402
import pprobe  # noqa: E402

CFG = pprobe.CFG

# docs/research-notes.md, "Source levers measured in wave 43": the pragmas that changed code, and
# the value that is not the default.  Each is checked against the unit's compiler before use.
PRAGMAS = [("opt_common_subs", "off"), ("opt_loop_invariants", "off"), ("opt_lifetimes", "off"),
           ("opt_dead_assignments", "off"), ("opt_propagation", "off"),
           ("opt_pointer_analysis", "on"), ("opt_strength_reduction", "off"),
           ("opt_dead_code", "off"), ("opt_unroll_loops", "off"),
           ("opt_strength_reduction_strict", "on"), ("peephole", "off")]
VERSIONS = ["GC/1.3.2", "GC/2.0", "GC/2.5", "GC/2.6", "GC/2.7"]
FAMILY_ORDER = {"alt": 0, "repl": 0, "type": 1, "split": 2, "decl": 3, "hoist": 3, "pragma": 4,
                "flags": 5}

# ---------------------------------------------------------------------------------------------
# reading C and C++ text


_NONCODE = re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'', re.S)


@functools.lru_cache(maxsize=512)
def mask(text):
    """The text, same length, with comments and the insides of string and character literals
    blanked, so that braces, parentheses and semicolons can be counted."""
    def blank(m):
        t = m.group(0)
        if t[0] in "\"'":
            return t[0] + " " * (len(t) - 2) + t[-1]
        return re.sub(r"[^\n]", " ", t)
    return _NONCODE.sub(blank, text)


_BR = {"(": re.compile(r"[()]"), "{": re.compile(r"[{}]"), "[": re.compile(r"[\[\]]")}


def close_of(m, i):
    """Index of the bracket that closes the one at m[i] (m is masked text), or -1."""
    o = m[i]
    d = 0
    for x in _BR[o].finditer(m, i):
        if x.group(0) == o:
            d += 1
        else:
            d -= 1
            if d == 0:
                return x.start()
    return -1


class Func:
    """Where a definition lies in the unit text: start (first line of the definition), open and
    close (its body's braces), end (after the line of the closing brace)."""

    def __init__(self, start, ob, cb, end, count):
        self.start, self.open, self.close, self.end, self.count = start, ob, cb, end, count


_TAIL = re.compile(r"\s*(?:const\b\s*)?(?:throw\s*\([^)]*\)\s*)?(?::(?!:)[^;{]*)?\{")


def find_function(text, name="", anchor=""):
    m = mask(text)
    cands = []
    if anchor:
        i = text.find(anchor)
        if i < 0:
            return None
        p = i
        scan = re.compile(r"[({;]")
        while True:
            x = scan.search(m, p)
            if not x or x.group(0) == ";":
                return None
            if x.group(0) == "(":
                p = close_of(m, x.start()) + 1
                if p == 0:
                    return None
                continue
            cands.append((text.rfind("\n", 0, i) + 1, x.start()))
            break
    else:
        pat = re.compile(r"(?<![\w~])" + re.escape(name) + r"\s*\(")
        for x in pat.finditer(m):
            c = close_of(m, x.end() - 1)
            if c < 0:
                continue
            t = _TAIL.match(m, c + 1)
            if not t:
                continue
            ls = text.rfind("\n", 0, x.start()) + 1
            while ls > 0:      # the return type or 'template <...>' may stand on earlier lines
                pe = ls - 1
                ps = text.rfind("\n", 0, pe) + 1
                prev = m[ps:pe].strip()
                if not prev or prev[-1] in ";}{:" or prev.startswith("#"):
                    break
                ls = ps
            cands.append((ls, t.end() - 1))
    if not cands:
        return None
    start, ob = cands[0]
    cb = close_of(m, ob)
    if cb < 0:
        return None
    end = text.find("\n", cb)
    end = len(text) if end < 0 else end + 1
    return Func(start, ob, cb, end, len(cands))


def source_name(symbol):
    """The source spelling a mangled CodeWarrior symbol most likely has (Class::Name)."""
    if re.fullmatch(r"(?:fn|lbl)_[0-9A-Fa-f]{8}", symbol):
        return symbol
    m = re.match(r"^(__\w+?|.+?)__(?=Q\d|\d|F)", symbol)
    if not m:
        return symbol
    name, rest = m.group(1), symbol[m.end():]
    classes = []
    n = 1
    if rest.startswith("Q"):
        n, rest = int(rest[1]), rest[2:]
    for _ in range(n):
        k = re.match(r"\d+", rest)
        if not k:
            break
        ln = int(k.group(0))
        classes.append(rest[k.end():k.end() + ln])
        rest = rest[k.end() + ln:]
    if not classes:
        return name
    if name == "__ct":
        name = classes[-1]
    elif name == "__dt":
        name = "~" + classes[-1]
    return classes[-1] + "::" + name


# ---------------------------------------------------------------------------------------------
# statements and declarations of a function body

KEYWORDS = set("return delete goto break continue throw case default else if for while do switch "
               "typedef using new sizeof namespace friend public private protected template "
               "operator try catch extern inline".split())
DECL = re.compile(r"""
    (?P<quals>(?:(?:static|const|volatile|register|mutable)\s+)*)
    (?P<type>(?:(?:unsigned|signed|struct|class|union|enum|typename)\s+)*
        (?:::\s*)?[A-Za-z_]\w*(?:\s*<[^;=(){}]*>)?(?:\s*::\s*[A-Za-z_]\w*(?:\s*<[^;=(){}]*>)?)*
        (?:\s+(?:int|long|short|char|double))*)
    (?P<tc>\s+const\b)?
    (?P<ptr>(?:\s*[*&](?:\s*const\b)?)*)
    (?:\s+|(?<=[*&>]))
    (?P<name>[A-Za-z_]\w*)
    (?P<arr>(?:\s*\[[^\]]*\])*)
    (?P<more>(?:\s*,\s*\**\s*[A-Za-z_]\w*(?:\s*\[[^\]]*\])*)*)
    \s*(?P<init>=(?!=).*|\(.*\))?\s*$""", re.X | re.S)


class Stmt:
    __slots__ = ("s", "e", "ls", "le", "kind", "names", "init", "static", "whole", "block", "idx",
                 "code", "level", "split_ok", "head_end", "init_at", "id", "ptr")


def split_statements(fm, lo, hi):
    """[(start, end, [(open, close, is_code)], kind)] for the statements directly in fm[lo:hi]."""
    out = []
    p = lo
    ws = " \t\r\n"
    while True:
        while p < hi and fm[p] in ws:
            p += 1
        if p >= hi:
            break
        s = p
        if fm[p] == "#":
            e = fm.find("\n", p)
            e = hi if (e < 0 or e > hi) else e
            out.append((s, e, [], "pp"))
            p = e
            continue
        groups = []
        while p < hi:
            ch = fm[p]
            if ch in "([":
                c = close_of(fm, p)
                if c < 0 or c >= hi:
                    p = hi
                    break
                p = c + 1
                continue
            if ch == "{":
                c = close_of(fm, p)
                if c < 0 or c >= hi:
                    p = hi
                    break
                head = fm[s:p].rstrip()
                data = head.endswith("=") or re.match(
                    r"(?:(?:typedef|static|const)\s+)*(?:struct|class|union|enum)\b", head)
                groups.append((p, c, not data))
                p = c + 1
                if data or re.match(r"do\b", fm[s:s + 3]):
                    continue
                q = p
                while q < hi and fm[q] in ws:
                    q += 1
                if re.match(r"else\b", fm[q:q + 5]):
                    p = q + 4
                    continue
                break
            if ch == ";":
                p += 1
                q = p
                while q < hi and fm[q] in ws:
                    q += 1
                if re.match(r"if\b", fm[s:s + 3]) and re.match(r"else\b", fm[q:q + 5]):
                    p = q + 4
                    continue
                if re.match(r"do\b", fm[s:s + 3]) and re.match(r"while\b", fm[q:q + 6]) \
                        and not groups and fm[s:p].count(";") == 1:
                    continue
                break
            p += 1
        out.append((s, p, groups, "stmt"))
    return out


def init_level(init):
    """0: no initializer or literals only; 1: reads only; 2: calls or side effects."""
    if not init:
        return 0
    if init[0] == "(":
        return 2
    body = init[1:]
    if re.search(r"[A-Za-z_]\w*\s*\(|\+\+|--|(?<![=!<>])=(?!=)", body):
        return 2
    rest = re.sub(r"\b(?:0[xX][0-9a-fA-F]+|\d[\w.]*|true|false|NULL)\b|\.\d+[fF]?", "", body)
    return 1 if re.search(r"[A-Za-z_]", rest) else 0


def mentions(names, code):
    if not names:
        return False
    return re.search(r"(?<![\w.])(?<!->)(?:%s)\b" % "|".join(map(re.escape, names)), code) \
        is not None


def classify(ft, fm, s, e, groups, kind):
    st = Stmt()
    st.s, st.e, st.kind, st.names, st.init = s, e, "other", [], ""
    st.static = st.split_ok = False
    st.level = 2
    st.ptr = ""
    st.id = None
    st.ls = ft.rfind("\n", 0, s) + 1
    le = ft.find("\n", e)
    st.le = len(ft) if le < 0 else le + 1
    st.whole = fm[st.ls:s].strip() == "" and fm[e:st.le].strip() == "" and le >= 0
    st.code = fm[s:e]
    if kind == "pp":
        st.kind = "pp"
        return st
    if any(code for _, _, code in groups) or not st.code.endswith(";"):
        return st
    body = st.code[:-1]
    d = DECL.match(body)
    if not d:
        return st
    if set(re.findall(r"[A-Za-z_]\w*", d.group("quals") + d.group("type"))) & KEYWORDS \
            or d.group("name") in KEYWORDS:
        return st
    st.kind = "decl"
    st.names = [d.group("name")] + re.findall(r"[A-Za-z_]\w*(?=\s*(?:\[[^\]]*\]\s*)*(?:,|$))",
                                              d.group("more") or "")
    st.init = d.group("init") or ""
    st.ptr = d.group("ptr") or ""
    quals = d.group("quals").split()
    st.static = "static" in quals
    isconst = "const" in quals or bool(d.group("tc"))
    multi = False
    if st.init:
        depth = 0
        for ch in st.init:
            if ch in "([{":
                depth += 1
            elif ch in ")]}":
                depth -= 1
            elif ch == "," and depth == 0:
                multi = True
        if multi:
            st.names += re.findall(r",\s*\**\s*([A-Za-z_]\w*)\s*(?:=|,|\[|$)", st.init)
    st.level = init_level(st.init)
    st.head_end = s + d.end("arr")
    st.init_at = s + d.start("init") if st.init else -1
    st.split_ok = (st.init.startswith("=") and not multi and not d.group("arr")
                   and not d.group("more") and not st.static and "&" not in st.ptr
                   and not re.search(r"const\s*$", st.ptr) and not (isconst and not st.ptr)
                   and not st.init[1:].lstrip().startswith("{") and st.whole)
    return st


class Body:
    """The parsed body of a function text ft (the definition's own lines)."""

    def __init__(self, ft, ob, cb):
        self.ft, self.ob, self.cb = ft, ob, cb
        self.fm = fm = mask(ft)
        self.blocks = {}
        self._walk(ob + 1, cb)
        self.decls = sorted((s for b in self.blocks.values() for s in b if s.kind == "decl"),
                            key=lambda s: s.s)
        seen = {}
        total = {}
        for d in self.decls:
            total[d.names[0]] = total.get(d.names[0], 0) + 1
        for d in self.decls:
            n = d.names[0]
            seen[n] = seen.get(n, 0) + 1
            d.id = n if total[n] == 1 else "%s#%d" % (n, seen[n])
        self.by_id = {d.id: d for d in self.decls}
        tp = ft.find("\n", ob) + 1
        self.top = tp if tp > 0 and fm[ob + 1:tp].strip() == "" else -1
        first = self.blocks[0][0] if self.blocks[0] else None
        self.indent = ft[first.ls:first.s] if first is not None and first.whole else "    "

    def _walk(self, lo, hi):
        bid = len(self.blocks)
        lst = self.blocks[bid] = []
        for s, e, groups, kind in split_statements(self.fm, lo, hi):
            st = classify(self.ft, self.fm, s, e, groups, kind)
            st.block, st.idx = bid, len(lst)
            lst.append(st)
            if st.kind == "other":
                for a, b, code in groups:
                    if code:
                        self._walk(a + 1, b)


def can_cross(d, x, unsafe):
    """May declaration d trade places with statement x?  (allowed, risky)"""
    if x.kind == "pp" or not x.whole:
        return False, False
    if mentions(d.names, x.code) or (x.kind == "decl" and mentions(x.names, d.code)):
        return False, False
    if not d.init:
        return True, False
    if x.kind != "decl":
        return unsafe, True
    if min(d.level, x.level) == 0 or max(d.level, x.level) <= 1:
        return True, False
    return unsafe, True


def move_lines(ft, ls, le, pos):
    seg = ft[ls:le]
    if pos <= ls:
        return ft[:pos] + seg + ft[pos:ls] + ft[le:]
    return ft[:ls] + ft[le:pos] + seg + ft[pos:]


def do_move(body, did, delta, unsafe):
    """(new function text, risky) with declaration did moved delta statements, or (None, _)."""
    d = body.by_id.get(did)
    if d is None or not d.whole or d.static:
        return None, False
    lst = body.blocks[d.block]
    j = d.idx + delta
    if delta == 0 or j < 0 or j >= len(lst):
        return None, False
    risky = False
    step = 1 if delta > 0 else -1
    for k in range(d.idx + step, j + step, step):
        ok, r = can_cross(d, lst[k], unsafe)
        if not ok:
            return None, False
        risky = risky or r
    pos = lst[j].le if delta > 0 else lst[j].ls
    return move_lines(body.ft, d.ls, d.le, pos), risky


def do_split(body, did):
    d = body.by_id.get(did)
    if d is None or not d.split_ok:
        return None
    ft = body.ft
    indent = ft[d.ls:d.s]
    head = ft[d.s:d.head_end].rstrip()
    new = indent + head + ";\n" + indent + d.names[0] + " =" + ft[d.init_at + 1:d.le]
    return ft[:d.ls] + new + ft[d.le:]


def do_hoist(body, did):
    """Uninitialised declaration did moved to the top of the function, or None."""
    d = body.by_id.get(did)
    if d is None or d.init or not d.whole or d.static or body.top < 0 or "#" in did:
        return None
    if mentions(d.names, body.fm[:body.ob]) or mentions(d.names, body.fm[body.ob:d.ls]):
        return None
    if d.ls < body.top:
        return None
    ft = body.ft
    line = body.indent + ft[d.s:d.le]
    if d.ls == body.top and line == ft[d.ls:d.le]:
        return None
    return ft[:body.top] + line + ft[body.top:d.ls] + ft[d.le:]


# ---------------------------------------------------------------------------------------------
# mutations


class State:
    def __init__(self, text, hdrs=None, cmd=None, ver=None, label=""):
        self.text, self.hdrs, self.cmd, self.ver, self.label = text, hdrs or {}, cmd, ver, label

    def with_text(self, text):
        return State(text, self.hdrs, self.cmd, self.ver, self.label)

    def digest(self):
        h = hashlib.sha1(self.text.encode("utf-8", "surrogateescape"))
        for k in sorted(self.hdrs):
            h.update(k.encode() + b"\0" + self.hdrs[k].encode("utf-8", "surrogateescape"))
        h.update(repr((self.label, self.ver)).encode())
        return h.hexdigest()[:12]


class Mut:
    family = ""
    slot = None
    key = ""
    risky = False

    def apply(self, ctx, st):
        raise NotImplementedError


class FnMut(Mut):
    """A mutation of the function's own text."""

    def apply(self, ctx, st):
        fn = ctx.locate(st.text)
        if fn is None:
            return None
        ft = st.text[fn.start:fn.end]
        new = self.apply_fn(ctx, Body(ft, fn.open - fn.start, fn.close - fn.start))
        if new is None or new == ft:
            return None
        return st.with_text(st.text[:fn.start] + new + st.text[fn.end:])


class Pragma(Mut):
    family = "pragma"

    def __init__(self, name, value):
        self.name, self.value = name, value
        self.key = "pragma:%s=%s" % (name, value)
        self.slot = "pragma:" + name

    def apply(self, ctx, st):
        fn = ctx.locate(st.text)
        if fn is None:
            return None
        t = st.text
        tail = "" if t[fn.start:fn.end].endswith("\n") else "\n"
        return st.with_text(t[:fn.start] + "#pragma %s %s\n" % (self.name, self.value)
                            + t[fn.start:fn.end] + tail + "#pragma %s reset\n" % self.name
                            + t[fn.end:])


class DeclMove(FnMut):
    family = "decl"

    def __init__(self, did, delta, risky=False):
        self.did, self.delta, self.risky = did, delta, risky
        self.key = "mv:%s:%+d%s" % (did, delta, "!" if risky else "")

    def apply_fn(self, ctx, body):
        return do_move(body, self.did, self.delta, ctx.args.unsafe)[0]


class Split(FnMut):
    family = "split"

    def __init__(self, did, hoist=False):
        self.did, self.hoist = did, hoist
        self.key = ("split+hoist:" if hoist else "split:") + did
        self.slot = "split:" + did

    def apply_fn(self, ctx, body):
        new = do_split(body, self.did)
        if new is None or not self.hoist:
            return new
        return do_hoist(Body(new, body.ob, new.rfind("}")), self.did)


class Hoist(FnMut):
    family = "hoist"

    def __init__(self, ids):
        self.ids = tuple(ids)
        self.key = "hoist:" + ",".join(self.ids)
        self.slot = "hoist" if len(self.ids) > 1 else None

    def apply_fn(self, ctx, body):
        ft = body.ft
        for did in reversed(self.ids):
            new = do_hoist(body, did)
            if new is not None:
                ft = new
                body = Body(ft, body.ob, ft.rfind("}"))
            elif not (did in body.by_id and body.by_id[did].ls == body.top):
                return None
        return ft


INTFAM = {"int", "s32", "u32", "long", "unsigned long", "unsigned int", "unsigned", "signed int",
          "signed long", "uint", "signed"}
SIGNFAM = {"s16": "u16", "u16": "s16", "s8": "u8", "u8": "s8", "short": "unsigned short",
           "unsigned short": "short", "char": "unsigned char", "unsigned char": "char",
           "signed char": "unsigned char"}
THEAD = r"""
    (?P<quals>(?:\b(?:static|extern|register|volatile|mutable|const)\s+)*)
    (?P<type>(?:\b(?:unsigned|signed|struct|class|union|enum)\s+)*\b[A-Za-z_]\w*(?:\s*::\s*\w+)*
        (?:\s*<[^;=(){}]*>)?(?:\s+(?:int|long|short|char)\b)*)
    (?P<tc>\s+const\b)?
    (?P<ptr>(?:\s*[*&](?:\s*const\b)?)*)
    (?P<gap>\s*)
    (?P<name>\b(?:%s))\b(?!\s*\()"""


def glob_re(pat):
    return "".join(r"\w*" if c == "*" else r"\w" if c == "?" else re.escape(c) for c in pat)


def find_typed(scope, pat, lo=0, hi=None, params_before=-1):
    """Declarations of names matching the glob pat in scope[lo:hi]: regex matches whose spans are
    in scope.  params_before: a position before which '(' and ',' may introduce a declaration
    (the function's parameter list)."""
    m = mask(scope)
    hi = len(scope) if hi is None else hi
    out = []
    for x in re.compile(THEAD % glob_re(pat), re.X).finditer(m, lo, hi):
        if not x.group("ptr") and not x.group("gap"):
            continue
        if set(re.findall(r"[A-Za-z_]\w*", x.group("type"))) & KEYWORDS:
            continue
        before = m[:x.start()].rstrip()
        prev = before[-1:] if before else ""
        line_start = m[m.rfind("\n", 0, x.start()) + 1:x.start()].strip() == ""
        if prev in ";{}" or prev == "":
            pass
        elif prev in "(," and (x.start() < params_before or before.endswith("for (")
                               or before.endswith("for(")):
            pass
        elif line_start and prev not in "=+-*/%&|^?:<,(!~":
            pass
        else:
            continue
        out.append(x)
    return out


def type_edits(x):
    """{toggle: [(start, end, replacement)]} for one declaration match."""
    out = {}
    typ = " ".join(x.group("type").split())
    ptr = x.group("ptr")
    quals = x.group("quals")
    if typ in INTFAM:
        for t in ("int", "s32", "u32"):
            if t != typ:
                out["int>" + t] = [(x.start("type"), x.end("type"), t)]
    if typ in SIGNFAM:
        out["sign"] = [(x.start("type"), x.end("type"), SIGNFAM[typ])]
    qc = re.search(r"\bconst\s+", quals)
    base_const = qc is not None or x.group("tc") is not None

    def drop_base():
        if qc:
            return [(x.start("quals") + qc.start(), x.start("quals") + qc.end(), "")]
        return [(x.start("tc"), x.end("tc"), "")]

    add_base = [(x.start("type"), x.start("type"), "const ")]
    if not ptr.strip():
        out["const-" if base_const else "const+"] = drop_base() if base_const else add_base
    else:
        out["toconst-" if base_const else "toconst+"] = drop_base() if base_const else add_base
        if "&" not in ptr:
            pc = re.search(r"\s*const\s*$", ptr)
            if pc:
                out["const-"] = [(x.start("ptr") + pc.start(), x.end("ptr"), "")]
            else:
                out["const+"] = [(x.end("ptr"), x.end("gap"), " const ")]
    return out


def apply_edits(text, edits):
    for a, b, new in sorted(edits, reverse=True):
        text = text[:a] + new + text[b:]
    return text


class TypeToggle(Mut):
    family = "type"

    def __init__(self, spec, toggle):
        self.spec, self.toggle = spec, toggle
        self.header, self.pat = spec.split(":", 1) if ":" in spec else ("", spec)
        self.key = "type:%s:%s" % (spec, toggle)
        self.slot = "type:%s:%s" % (spec, toggle.split(">")[0].rstrip("+-"))

    @staticmethod
    def matches(ctx, st, header, pat):
        """(where, text, [matches], fn): where = 'hdr', 'fn' or 'unit'."""
        if header:
            text = st.hdrs.get(header)
            if text is None:
                text = ctx.header(header)
            return "hdr", text, find_typed(text, pat), None
        fn = ctx.locate(st.text)
        if fn is not None:
            found = find_typed(st.text, pat, fn.start, fn.close, fn.open)
            if found:
                return "fn", st.text, found, fn
        return "unit", st.text, find_typed(st.text, pat), fn

    def apply(self, ctx, st):
        where, text, found, fn = self.matches(ctx, st, self.header, self.pat)
        edits = []
        protos = []
        for x in found:
            e = type_edits(x).get(self.toggle)
            if not e:
                continue
            edits += e
            if where == "fn" and x.start() < fn.open:        # a parameter: prototypes follow
                m = mask(text)
                a = max(m.rfind("(", 0, x.start()), m.rfind(",", 0, x.start())) + 1
                b = x.end()
                old = text[a:b].strip()
                new = apply_edits(text[a:b], [(s - a, t - a, r) for s, t, r in e]).strip()
                protos.append((old, new, x.group("name")))
        if not edits:
            return None
        new_text = apply_edits(text, edits)
        if where == "hdr":
            hdrs = dict(st.hdrs)
            hdrs[self.header] = new_text
            return State(st.text, hdrs, st.cmd, st.ver, st.label)
        if protos and ctx.fname:
            simple = re.split(r"::", ctx.fname)[-1]
            fn2 = ctx.locate(new_text)
            m = mask(new_text)
            more = []
            for x in re.finditer(r"(?<![\w~])" + re.escape(simple) + r"\s*\(", m):
                c = close_of(m, x.end() - 1)
                if c < 0 or (fn2 and fn2.start <= x.start() < fn2.end):
                    continue
                for old, new, name in protos:
                    for o, n in ((old, new), (re.sub(r"\s*\b%s$" % re.escape(name), "", old),
                                              re.sub(r"\s*\b%s$" % re.escape(name), "", new))):
                        i = new_text.find(o, x.end(), c)
                        if i >= 0 and re.match(r"\s*[,)]", new_text[i + len(o):]):
                            more.append((i, i + len(o), n))
                            break
            new_text = apply_edits(new_text, more)
        return st.with_text(new_text)


class RefPtr(FnMut):
    """A local 'T &r = e;' as 'T *r = &(e);' with its uses rewritten, or the other way round."""
    family = "type"

    def __init__(self, did, to_ptr):
        self.did, self.to_ptr = did, to_ptr
        self.key = "type:%s:%s" % (did, "ref>ptr" if to_ptr else "ptr>ref")
        self.slot = "type:%s:refptr" % did

    def apply_fn(self, ctx, body):
        d = body.by_id.get(self.did)
        if d is None or not d.init.startswith("=") or d.ptr.strip() != ("&" if self.to_ptr else "*"):
            return None
        ft, fm = body.ft, body.fm
        name = d.names[0]
        star = ft.rfind("&" if self.to_ptr else "*", d.s, d.head_end)
        expr = ft[d.init_at + 1:d.e - 1].strip()
        head = ft[d.s:star] + ("*" if self.to_ptr else "&") + ft[star + 1:d.init_at]
        decl = head + "= " + ("&(%s)" if self.to_ptr else "*(%s)") % expr + ";"
        out = [ft[:d.s], decl]
        p = d.e
        for x in re.finditer(r"(?<![\w.])(?<!->)%s\b" % re.escape(name), fm[d.e:]):
            a, b = d.e + x.start(), d.e + x.end()
            out.append(ft[p:a])
            p = b
            if self.to_ptr:
                if fm[b:b + 1] == "." and fm[b:b + 2] != "..":
                    out.append(name + "->")
                    p = b + 1
                else:
                    out.append("(*%s)" % name)
            else:
                pre = "".join(out)
                if fm[b:b + 2] == "->":
                    out.append(name + ".")
                    p = b + 2
                elif pre.rstrip().endswith("*") and not re.search(r"[\w)\]]\s*\*\s*$", pre):
                    out[:] = [pre.rstrip()[:-1], name]
                else:
                    out.append("(&%s)" % name)
        out.append(ft[p:])
        return "".join(out)


class Alt(Mut):
    family = "alt"

    def __init__(self, slot, k, old, new, header=""):
        self.old, self.new, self.header = old.replace("\r\n", "\n"), new.replace("\r\n", "\n"), header
        self.slot = "alt:" + slot
        self.key = "alt:%s=%d" % (slot, k)

    def apply(self, ctx, st):
        if self.header:
            text = st.hdrs.get(self.header)
            if text is None:
                text = ctx.header(self.header)
            if self.old not in text:
                return None
            hdrs = dict(st.hdrs)
            hdrs[self.header] = text.replace(self.old, self.new, 1)
            return State(st.text, hdrs, st.cmd, st.ver, st.label)
        fn = ctx.locate(st.text)
        t = st.text
        i = t.find(self.old, fn.start, fn.end) if fn else -1
        if i < 0:
            i = t.find(self.old)
        if i < 0:
            return None
        return st.with_text(t[:i] + self.new + t[i + len(self.old):])


class AltSet(Mut):
    """Several slots of a side table at once (ALTS_MODE = 'cross')."""
    family = "alt"
    slot = "alt"

    def __init__(self, alts):
        self.alts = alts
        self.key = "alt:" + ",".join(a.key[4:] for a in alts)

    def apply(self, ctx, st):
        for a in self.alts:
            st = a.apply(ctx, st)
            if st is None:
                return None
        return st


class Repl(Mut):
    family = "repl"

    def __init__(self, name, pairs, hdr):
        self.pairs, self.hdr = pairs, hdr or {}
        self.key = "repl:" + name
        self.slot = "repl"

    def apply(self, ctx, st):
        t = st.text
        for old, new in self.pairs:
            old, new = old.replace("\r\n", "\n"), new.replace("\r\n", "\n")
            if old not in t:
                return None
            t = t.replace(old, new, 1)
        hdrs = dict(st.hdrs)
        for h, pairs in self.hdr.items():
            ht = hdrs.get(h)
            if ht is None:
                ht = ctx.header(h)
            for old, new in pairs:
                if old not in ht:
                    return None
                ht = ht.replace(old, new, 1)
            hdrs[h] = ht
        return State(t, hdrs, st.cmd, st.ver, st.label)


class Flags(Mut):
    family = "flags"
    slot = "flags"

    def __init__(self, label, cmd):
        self.label, self.cmd = label, cmd
        self.key = "flags:" + label

    def apply(self, ctx, st):
        return State(st.text, st.hdrs, self.cmd, st.ver, self.label)


class Version(Mut):
    family = "flags"
    slot = "ver"

    def __init__(self, ver):
        self.ver = ver
        self.key = "ver:" + ver

    def apply(self, ctx, st):
        return State(st.text, st.hdrs, st.cmd, self.ver, st.label)


# ---------------------------------------------------------------------------------------------
# the unit, compiling and scoring


def compiler_index(cmd):
    for i, c in enumerate(cmd):
        if os.path.basename(c.replace("\\", "/")).lower().startswith("mwcc"):
            return i
    return 0


class Ctx:
    def __init__(self, args):
        self.args = args
        self.unit = args.unit
        builds = pprobe.unit_builds()
        if self.unit not in builds:
            sys.exit("no build statement for %s in build.ninja (unit as in configure.py, without "
                     "the extension)" % self.unit)
        self.cmd, source, self.ver, self.cflags = builds[self.unit]
        source = source.replace("\\", "/")
        self.srcdir = os.path.dirname(source)
        self.base, self.ext = os.path.splitext(os.path.basename(source))
        self.path = os.path.abspath(args.src) if args.src else os.path.join(root, source)
        raw = open(self.path, encoding="utf-8", errors="surrogateescape", newline="").read()
        self.newline = "\r\n" if "\r\n" in raw else "\n"
        self.text = raw.replace("\r\n", "\n")
        self.mixed = self.newline == "\r\n" and raw.count("\r\n") != raw.count("\n")
        self.symbols = args.symbol
        self.retail_obj = os.path.join(root, "build", CFG, "obj", self.unit + ".o")
        if not os.path.exists(self.retail_obj):
            sys.exit("no retail object " + self.retail_obj)
        self._retail = {}
        for s in self.symbols:
            self._retail[s] = fnside.detailed(self.retail_obj, s)
            if not self._retail[s]:
                sys.exit("the retail object has no function %s (check symbols.txt)" % s)
        self.anchor = args.anchor
        self.fname = "" if args.anchor else (args.function or source_name(self.symbols[0]))
        self.has_fn = self.locate(self.text) is not None
        tag = re.sub(r"\W", "_", self.unit + "__" + self.symbols[0])[:80]
        self.out = os.path.join(root, "build", "shapesearch", tag)
        self._hdr = {}
        self._hnl = {}
        self.base_syms = None

    @functools.lru_cache(maxsize=512)
    def locate(self, text):
        if not self.anchor and not self.fname:
            return None
        return find_function(text, self.fname, self.anchor)

    def header(self, h):
        if h not in self._hdr:
            raw = open(os.path.join(root, "include", h), encoding="utf-8",
                       errors="surrogateescape", newline="").read()
            self._hnl[h] = "\r\n" if "\r\n" in raw else "\n"
            self._hdr[h] = raw.replace("\r\n", "\n")
        return self._hdr[h]

    def command(self, st):
        cmd = list(st.cmd or self.cmd)
        k = compiler_index(cmd)
        if st.ver:
            comp = os.path.dirname(os.path.dirname(os.path.dirname(cmd[k].replace("\\", "/"))))
            cmd[k] = os.path.join(comp, st.ver, "mwcceppc.exe").replace("/", os.sep)
        return cmd, k + 1

    def compile(self, st, name):
        d = os.path.join(self.out, name)
        os.makedirs(d, exist_ok=True)
        pre = []
        if st.hdrs:
            inc = os.path.join(d, "inc")
            for h, t in st.hdrs.items():
                p = os.path.join(inc, h)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "w", encoding="utf-8", errors="surrogateescape", newline="") as f:
                    f.write(t.replace("\n", self._hnl.get(h, "\n")))
            pre = ["-i", inc]
        src = os.path.join(d, self.base + self.ext)
        with open(src, "w", encoding="utf-8", errors="surrogateescape", newline="") as f:
            f.write(st.text.replace("\n", self.newline))
        obj = os.path.join(d, self.base + ".o")
        if os.path.exists(obj):
            os.remove(obj)
        cmd, k = self.command(st)
        try:
            p = subprocess.run(cmd[:k] + pre + cmd[k:] + ["-i", self.srcdir, "-c", src, "-o", obj],
                               capture_output=True, text=True, errors="replace", cwd=root,
                               timeout=self.args.timeout)
        except subprocess.TimeoutExpired:
            return None, "compiler timeout"
        if p.returncode != 0 or not os.path.exists(obj):
            msg = [l.strip("# \t") for l in (p.stdout + p.stderr).splitlines()
                   if l.strip("# \t-") and "mwcceppc.exe" not in l and "File:" not in l]
            return None, " | ".join(msg[-3:])[:160]
        return obj, ""

    def function_symbols(self, obj):
        out = subprocess.run([fnside.OBJDUMP, "-t", obj], capture_output=True, text=True,
                             errors="replace").stdout
        return set(re.findall(r"^[0-9a-f]{8} .{6}F \S+\s+[0-9a-f]{8} (.+)$", out, re.M))

    def score(self, obj):
        """(rows, nobr, regb, insns, code hash, detail) or (None, message)."""
        tot = [0, 0, 0]
        insns = 0
        h = hashlib.sha1()
        detail = []
        for sym in self.symbols:
            a = self._retail[sym]
            b = fnside.detailed(obj, sym)
            if not b and self.base_syms is not None:
                new = self.function_symbols(obj) - self.base_syms
                if len(new) == 1:           # a parameter type changed the mangled name
                    b = fnside.detailed(obj, new.pop())
            if not b:
                return None, "no symbol %s in the object" % sym
            r = diff3(a, b, self.args.nobranch, self.args.calls)
            for i in range(3):
                tot[i] += r[i]
            insns += len(b)
            h.update("\n".join(x[1] + "|" + (x[3] if self.args.calls else "") for x in b).encode())
            detail.append((sym, a, b, r[3]))
        return tot[0], tot[1], tot[2], insns, h.hexdigest(), detail


def diff3(a, b, nobranch, calls):
    """(rows, rows ignoring branch targets, register-blind rows, opcodes) of retail a against b."""
    def key(x):
        k = x[2] if nobranch else x[1]
        return k + " " + x[3] if calls and x[3] and k.startswith("b") else k

    ka = [key(x) for x in a]
    kb = [key(x) for x in b]
    if ka == kb:
        return 0, 0, 0, []
    ops = difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes()
    rows = nobr = regb = 0
    for t, i, j, k, l in ops:
        if t == "equal":
            continue
        n = max(j - i, l - k)
        rows += n
        same_nb = same_rb = 0
        for x in range(min(j - i, l - k)):
            if a[i + x][2] == b[k + x][2] and (not calls or a[i + x][3] == b[k + x][3]
                                               or not a[i + x][2].startswith("b")):
                same_nb += 1
            if fnside.regblind(ka[i + x]) == fnside.regblind(kb[k + x]):
                same_rb += 1
        nobr += n - same_nb
        regb += n - same_rb
    return rows, nobr, regb, ops


def accepted_pragmas(ctx, pragmas):
    """The pragmas the unit's compiler knows: GC/2.7 only warns about an unknown one under
    -w all ('illegal #pragma'), so each is tried in a small file first."""
    d = os.path.join(ctx.out, "_pragmas")
    os.makedirs(d, exist_ok=True)
    src = os.path.join(d, "p.c")
    lines = []
    for n, v in pragmas:
        lines += ["#pragma %s %s" % (n, v), "#pragma %s reset" % n]
    with open(src, "w") as f:
        f.write("\n".join(lines) + "\nint shapesearch_probe(int a);\n")
    cmd, k = ctx.command(State(""))
    p = subprocess.run([cmd[k - 1], "-nodefaults", "-proc", "gekko", "-lang=c", "-w", "all", "-c",
                        src, "-o", os.path.join(d, "p.o")], capture_output=True, text=True,
                       errors="replace", cwd=root)
    out = p.stdout + p.stderr
    bad = set()
    for m in re.finditer(r"#\s+(\d+):[^\n]*\n[^\n]*\n#\s+([^\n]*)", out):
        if "pragma" in m.group(2).lower() or "rror" in m.group(0):
            bad.add((int(m.group(1)) - 1) // 2)
    ok = [pv for i, pv in enumerate(pragmas) if i not in bad]
    rejected = [pv[0] for i, pv in enumerate(pragmas) if i in bad]
    return ok, rejected


def library_flag_sets(ctx):
    """[(label, cmd)] of the other flag sets used by units of the same library and language."""
    lib = ctx.unit.split("/")[0] + "/"
    names = {}
    try:
        conf = open(os.path.join(root, "configure.py"), encoding="utf-8").read()
        for m in re.finditer(r'Object\([^"\n]*"([^"\n]+)\.\w+"([^\n]*)', conf):
            cf = re.search(r'cflags=\[?\*?(\w+)((?:,\s*"[^"]*")*)', m.group(2))
            names[m.group(1)] = "default" if not cf else cf.group(1).replace("cflags_", "") \
                + "".join("+" + e.replace(" ", "_") for e in re.findall(r'"([^"]*)"', cf.group(2)))
    except OSError:
        pass
    sets = {}
    for unit, (cmd, source, ver, cflags) in pprobe.unit_builds().items():
        if not unit.startswith(lib) or os.path.splitext(source)[1] != ctx.ext:
            continue
        key = (ver, cflags)
        if key == (ctx.ver, ctx.cflags):
            continue
        sets.setdefault(key, []).append((unit, cmd))
    out = []
    used = set()
    for (ver, cflags), units in sorted(sets.items(), key=lambda kv: -len(kv[1])):
        label = "%s@%s" % (names.get(units[0][0], os.path.basename(units[0][0])), ver)
        while label in used:
            label += "'"
        used.add(label)
        out.append((label, units[0][1]))
    return out


# ---------------------------------------------------------------------------------------------
# generating mutations


def gen_function_mutations(ctx, st, fams):
    args = ctx.args
    out = []
    fn = ctx.locate(st.text)
    if fn is None:
        return out
    ft = st.text[fn.start:fn.end]
    body = Body(ft, fn.open - fn.start, fn.close - fn.start)
    if "decl" in fams:
        for d in body.decls:
            for dist in range(1, args.reach + 1):
                for delta in (-dist, dist):
                    new, risky = do_move(body, d.id, delta, args.unsafe)
                    if new is not None:
                        out.append(DeclMove(d.id, delta, risky))
    if "split" in fams:
        for d in body.decls:
            if do_split(body, d.id) is not None:
                out.append(Split(d.id))
                m = Split(d.id, True)
                if m.apply_fn(ctx, body) is not None:
                    out.append(m)
    if "hoist" in fams:
        ids = [d.id for d in body.decls if not d.init
               and (do_hoist(body, d.id) is not None or d.ls == body.top)]
        for did in ids:
            if do_hoist(body, did) is not None:
                out.append(Hoist([did]))
        if len(ids) >= 2:
            if math.factorial(len(ids)) <= args.perms:
                perms = list(itertools.permutations(ids))
            else:
                rng = random.Random(args.seed)
                perms = {tuple(ids), tuple(reversed(ids))}
                for i in range(len(ids)):          # each one first, the rest as they stand
                    perms.add((ids[i],) + tuple(ids[:i] + ids[i + 1:]))
                while len(perms) < args.perms:
                    p = ids[:]
                    rng.shuffle(p)
                    perms.add(tuple(p))
                perms = sorted(perms)
            for p in perms:
                m = Hoist(p)
                if m.apply_fn(ctx, body) not in (None, ft):
                    out.append(m)
    return out


def gen_mutations(ctx, st, fams, table, first=True):
    """The single mutations of the chosen families, as they apply to state st."""
    args = ctx.args
    out = []
    if ctx.has_fn:
        out += gen_function_mutations(ctx, st, fams)
        if "pragma" in fams:
            out += [Pragma(n, v) for n, v in ctx.pragmas]
    if "type" in fams:
        for spec in args.type:
            header, pat = spec.split(":", 1) if ":" in spec else ("", spec)
            where, text, found, fn = TypeToggle.matches(ctx, st, header, pat)
            if not found and first:
                print("--type %s: no declaration found" % spec)
            toggles = []
            for x in found:
                for t in type_edits(x):
                    if t not in toggles:
                        toggles.append(t)
            out += [TypeToggle(spec, t) for t in toggles]
            if where == "fn":
                ft = st.text[fn.start:fn.end]
                body = Body(ft, fn.open - fn.start, fn.close - fn.start)
                for d in body.decls:
                    if fnmatch.fnmatchcase(d.names[0], pat) and d.init.startswith("="):
                        if d.ptr.strip() == "&":
                            out.append(RefPtr(d.id, True))
                        elif d.ptr.strip() == "*":
                            out.append(RefPtr(d.id, False))
    if "alt" in fams and table:
        alts = table.get("ALTS", {})
        mode = args.alts or table.get("ALTS_MODE", "")
        slots = []
        for slot, entry in alts.items():
            old, news = entry[0], entry[1]
            header = entry[2] if len(entry) > 2 else ""
            slots.append([Alt(slot, k + 1, old, new, header) for k, new in enumerate(news)])
        combos = 1
        for s in slots:
            combos *= len(s) + 1
        if not mode:
            mode = "cross" if combos - 1 <= args.max_variants else "greedy"
        if mode == "cross" and len(slots) > 1:
            for pick in itertools.product(*[[None] + s for s in slots]):
                chosen = [a for a in pick if a is not None]
                if len(chosen) == 1:
                    out.append(chosen[0])
                elif chosen:
                    out.append(AltSet(chosen))
        else:
            for s in slots:
                out += s
        hdr = table.get("HDR", {})
        for name, pairs in table.get("REPL", {}).items():
            out.append(Repl(name, pairs, hdr.get(name)))
    if "flags" in fams:
        out += [Flags(label, cmd) for label, cmd in ctx.flagsets]
        out += [Version(v) for v in ctx.versions]
    return [m for m in out if m.apply(ctx, st) is not None]


# ---------------------------------------------------------------------------------------------
# the search


class Result:
    __slots__ = ("muts", "state", "digest", "rows", "nobr", "regb", "insns", "code", "err", "detail",
                 "name")

    def key(self):
        return " + ".join(m.key for m in self.muts) or "(start)"

    def rank(self, nobranch):
        return ((self.nobr if nobranch else self.rows), self.regb, self.nobr, self.rows,
                len(self.muts), self.key())


class Search:
    def __init__(self, ctx):
        self.ctx = ctx
        self.results = {}        # digest -> Result
        self.failed = []
        self.count = 0
        self.pool = ThreadPoolExecutor(ctx.args.j)

    def build(self, start, muts):
        st = start
        for m in sorted(muts, key=lambda m: FAMILY_ORDER.get(m.family, 9)):
            st = m.apply(self.ctx, st)
            if st is None:
                return None
        return st

    def evaluate(self, start, combos, what):
        """Compile and score the mutation lists in combos (each applied to state start)."""
        t0 = time.time()
        jobs = []
        seen = set()
        for muts in combos:
            st = self.build(start.state, muts)
            if st is None:
                continue
            dg = st.digest()
            if dg in self.results or dg in seen:
                continue
            seen.add(dg)
            r = Result()
            r.muts, r.state, r.digest = list(start.muts) + list(muts), st, dg
            r.rows = r.err = None
            self.count += 1
            r.name = "%04d" % self.count
            jobs.append(r)

        def run(r):
            obj, err = self.ctx.compile(r.state, r.name)
            if obj is None:
                r.err = err
                return r
            sc = self.ctx.score(obj)
            if sc[0] is None:
                r.err = sc[1]
                return r
            r.rows, r.nobr, r.regb, r.insns, r.code, r.detail = sc
            return r

        done = list(self.pool.map(run, jobs))
        good = []
        for r in done:
            if r.err is not None:
                self.failed.append(r)
            else:
                self.results[r.digest] = r
                good.append(r)
        best = min(good, key=lambda r: r.rank(self.ctx.args.nobranch)) if good else None
        print("%-10s %4d variants, %3d failed, %5.1fs%s" % (
            what, len(jobs), len(done) - len(good), time.time() - t0,
            "   best %d rows: %s" % (best.rows, best.key()) if best else ""), flush=True)
        return good

    def ranked(self):
        return sorted(self.results.values(), key=lambda r: r.rank(self.ctx.args.nobranch))


def show_rows(r, limit):
    n = 0
    for sym, a, b, ops in r.detail:
        for t, i, j, k, l in ops:
            if t == "equal":
                continue
            for x in range(max(j - i, l - k)):
                ra = "+%04x %s" % (a[i + x][0], a[i + x][1]) if i + x < j else ""
                rb = b[k + x][1] if k + x < l else ""
                print("      %-44s| %s" % (ra, rb))
                n += 1
                if n >= limit:
                    print("      ...")
                    return
            print("      --")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-u", "--unit", required=True, help="unit as in configure.py: Game/X")
    ap.add_argument("-s", "--symbol", action="append", required=True,
                    help="symbol to score (repeat to score several; the first names the function)")
    ap.add_argument("-f", "--function", default="", help="the function's name as the source spells it")
    ap.add_argument("--anchor", default="", help="text that starts the definition (instead of -f)")
    ap.add_argument("--src", default="", help="start from this copy of the source")
    ap.add_argument("-m", "--mutators", default="",
                    help="pragma,decl,split,hoist,type,alt,flags (default: see above)")
    ap.add_argument("-p", "--table", default="", help="side table: probes/NAME.py or a path")
    ap.add_argument("--type", action="append", default=[], metavar="NAME",
                    help="declaration(s) for the type mutator; NAME, glob or Game/X.h:NAME")
    ap.add_argument("--alts", choices=["cross", "greedy"], default="",
                    help="side-table slots as a cross product, or one at a time (then use --climb)")
    ap.add_argument("--pragmas", default="", metavar="N=V,...",
                    help="pragma list instead of the built-in one, e.g. opt_lifetimes=off,peephole=off")
    ap.add_argument("--versions", default="", metavar="V,...",
                    help="compiler versions for the flags mutator (default %s)" % ",".join(VERSIONS))
    ap.add_argument("--with", dest="with_", nargs="+", default=[], metavar="KEY",
                    help="mutations applied before the search (keys as the table prints them)")
    ap.add_argument("--depth", type=int, default=1, help="combine up to N mutations (default 1)")
    ap.add_argument("--cross", action="store_true",
                    help="at --depth 2+, only combine mutations of different mutators")
    ap.add_argument("--climb", type=int, default=0, metavar="R", help="hill-climbing rounds")
    ap.add_argument("--beam", type=int, default=3, help="variants kept per climbing round")
    ap.add_argument("--reach", type=int, default=3, help="how far one declaration move goes")
    ap.add_argument("--perms", type=int, default=24, help="most hoist orders tried")
    ap.add_argument("--max-variants", type=int, default=400, help="most variants per phase")
    ap.add_argument("--unsafe", action="store_true",
                    help="also move initialised declarations where that may change behaviour "
                         "(keys end in '!': check the result by hand)")
    ap.add_argument("-B", "--nobranch", action="store_true",
                    help="ignore rows that differ only in a branch target")
    ap.add_argument("--calls", action="store_true", help="compare the targets of calls too")
    ap.add_argument("--top", type=int, default=20, help="rows of the final table")
    ap.add_argument("-d", "--diff", type=int, default=0, metavar="N",
                    help="print the differing rows of the best N variants")
    ap.add_argument("--limit", type=int, default=30, help="rows printed per variant with -d")
    ap.add_argument("--show", type=int, default=0, metavar="N", help="source diff of ranked variant N")
    ap.add_argument("--apply", type=int, nargs="?", const=1, default=0, metavar="N",
                    help="write ranked variant N (default 1) into the source")
    ap.add_argument("--list", action="store_true", help="print the mutations and stop")
    ap.add_argument("--errors", action="store_true", help="print every failed variant")
    ap.add_argument("--keep", type=int, default=5, help="variant directories kept (the best N)")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--timeout", type=int, default=300, help="seconds per compile")
    ap.add_argument("-j", type=int, default=8)
    args = ap.parse_args()

    ctx = Ctx(args)
    table = {}
    if args.table:
        path = args.table if os.path.exists(args.table) else os.path.join(
            root, "probes", args.table + ("" if args.table.endswith(".py") else ".py"))
        table = runpy.run_path(path)
    fams = [f for f in args.mutators.split(",") if f]
    if not fams:
        fams = (["pragma", "decl", "split", "hoist"] if ctx.has_fn else []) \
            + (["type"] if args.type else []) + (["alt"] if table else [])
    for f in fams:
        if f not in ("pragma", "decl", "split", "hoist", "type", "alt", "flags"):
            sys.exit("unknown mutator " + f)
    print("unit %s (%s, %s%s)  symbol %s  retail %d instructions" % (
        ctx.unit, ctx.ver, os.path.relpath(ctx.path, root), ", CRLF" if ctx.newline == "\r\n" else "",
        " ".join(ctx.symbols), sum(len(v) for v in ctx._retail.values())))
    fn = ctx.locate(ctx.text)
    if fn is not None:
        line = ctx.text.count("\n", 0, fn.start) + 1
        print("function %s: lines %d-%d%s" % (
            ctx.fname or "(anchor)", line, ctx.text.count("\n", 0, fn.end),
            "  (WARNING: %d definitions match, the first is used; give --anchor)" % fn.count
            if fn.count > 1 else ""))
    elif set(fams) & {"pragma", "decl", "split", "hoist"}:
        sys.exit("no definition of %r found in the source: give -f NAME or --anchor TEXT"
                 % (ctx.fname or ctx.anchor))
    if os.path.isdir(ctx.out):
        shutil.rmtree(ctx.out, ignore_errors=True)
    os.makedirs(ctx.out, exist_ok=True)

    ctx.pragmas = []
    if "pragma" in fams or any(k.startswith("pragma:") for k in args.with_):
        want = [tuple(x.split("=")) for x in args.pragmas.split(",")] if args.pragmas else PRAGMAS
        ctx.pragmas, rejected = accepted_pragmas(ctx, want)
        if rejected:
            print("pragmas this compiler does not accept (left out): " + ", ".join(rejected))
    ctx.flagsets, ctx.versions = [], []
    if "flags" in fams:
        ctx.flagsets = library_flag_sets(ctx)
        cmd, k = ctx.command(State(""))
        comp = os.path.dirname(os.path.dirname(os.path.dirname(cmd[k - 1].replace("\\", "/"))))
        for v in (args.versions.split(",") if args.versions else VERSIONS):
            if v != ctx.ver and os.path.exists(os.path.join(comp, v, "mwcceppc.exe")):
                ctx.versions.append(v)

    search = Search(ctx)
    start = Result()
    start.muts, start.state = [], State(ctx.text)
    if args.with_:
        every = gen_mutations(ctx, start.state, ["pragma", "decl", "split", "hoist", "type", "alt",
                                                 "flags"], table, False)
        every += [Pragma(*k[7:].split("=")) for k in args.with_ if k.startswith("pragma:")]
        by_key = {m.key: m for m in every}
        for k in args.with_:
            if k not in by_key:
                sys.exit("--with %s: no such mutation here (see --list)" % k)
            st = by_key[k].apply(ctx, start.state)
            if st is None:
                sys.exit("--with %s does not apply" % k)
            start.state = st
            start.muts.append(by_key[k])
    singles = gen_mutations(ctx, start.state, fams, table)
    if args.list:
        for m in singles:
            print("  " + m.key)
        print("%d mutations" % len(singles))
        return
    base = Result()
    base.muts, base.state = [], start.state
    got = search.evaluate(base, [[]], "start")
    if not got:
        sys.exit("the starting source does not compile: " + search.failed[0].err)
    base = got[0]
    base.muts = list(start.muts)
    obj = os.path.join(ctx.out, base.name, ctx.base + ".o")
    ctx.base_syms = ctx.function_symbols(obj)
    print("start: %d rows (%d ignoring branch targets, %d register-blind), %d instructions%s" % (
        base.rows, base.nobr, base.regb, base.insns,
        "  (the start already has no differing rows)" if base.rows == 0 else ""), flush=True)
    nb = args.nobranch

    combos = [[m] for m in singles]
    if len(combos) > args.max_variants:
        print("%d single mutations, %d sampled (--max-variants)" % (len(combos), args.max_variants))
        combos = random.Random(args.seed).sample(combos, args.max_variants)
    search.evaluate(base, combos, "singles")

    def single_score(m):
        st = m.apply(ctx, base.state)
        r = search.results.get(st.digest()) if st is not None else None
        return r.rank(nb)[:2] if r is not None else (10 ** 6, 0)

    for depth in range(2, args.depth + 1):
        scored = sorted(singles, key=single_score)
        cands = []
        for combo in itertools.combinations(scored, depth):
            slots = [m.slot for m in combo if m.slot]
            if len(slots) != len(set(slots)):
                continue
            if args.cross and len({m.family for m in combo}) < depth:
                continue
            cands.append(list(combo))
            if len(cands) >= 200000:
                break
        if len(cands) > args.max_variants:
            print("depth %d: %d combinations, the %d with the best single scores are tried "
                  "(--max-variants)" % (depth, len(cands), args.max_variants))
            order = {m.key: i for i, m in enumerate(scored)}
            cands.sort(key=lambda c: sum(order[m.key] for m in c))
            cands = cands[:args.max_variants]
        search.evaluate(base, cands, "depth %d" % depth)

    if args.climb:
        best_rank = search.ranked()[0].rank(nb)[:2]
        beam = [r for r in search.ranked() if r.code != base.code or r is base][:args.beam]
        expanded = set()
        for rnd in range(1, args.climb + 1):
            new = []
            for r in beam:
                if r.digest in expanded:
                    continue
                expanded.add(r.digest)
                used = {m.slot for m in r.muts if m.slot}
                muts = [m for m in gen_mutations(ctx, r.state, fams, table, False)
                        if not (m.slot and m.slot in used)]
                muts.sort(key=single_score)
                new += search.evaluate(r, [[m] for m in muts[:args.max_variants]],
                                       "climb %d" % rnd)
            ranked = search.ranked()
            now = ranked[0].rank(nb)[:2]
            if now >= best_rank or not new:
                print("climb: no further fall after round %d" % rnd)
                break
            best_rank = now
            beam = [r for r in ranked if r.digest not in expanded][:args.beam]
            if now[0] == 0:
                break

    ranked = search.ranked()
    print()
    print("rank  rows  nobr  regb  insns  variant" + ("   (ranked by nobr)" if nb else ""))
    shown = ranked[:args.top]
    if base not in shown:
        shown.append(base)
    for r in shown:
        mark = "*" if r is base else "=" if r.code == base.code else " "
        print("%4d %5d %5d %5d %6d %s %s%s" % (
            ranked.index(r) + 1, r.rows, r.nobr, r.regb, r.insns, mark, r.key(),
            "   <== ZERO" if (r.nobr if nb else r.rows) == 0 else ""))
    same = sum(1 for r in ranked if r.code == base.code and r is not base)
    print("%d variants scored (%d left the code as it was, marked '='; '*' is the start), "
          "%d did not build" % (len(ranked), same, len(search.failed)))
    if search.failed:
        msgs = {}
        for r in search.failed:
            msgs.setdefault(r.err, []).append(r.key())
        for err, keys in sorted(msgs.items(), key=lambda kv: -len(kv[1]))[:None if args.errors else 4]:
            print("  failed x%d: %s   e.g. %s" % (len(keys), err, keys[0]))
            if args.errors:
                for k in keys[1:]:
                    print("      " + k)
    for r in ranked[:args.diff]:
        print("\n%s: %d rows  (retail | variant)" % (r.key(), r.rows))
        show_rows(r, args.limit)
    if args.show and args.show <= len(ranked):
        r = ranked[args.show - 1]
        print("\nsource of ranked variant %d: %s" % (args.show, r.key()))
        for line in difflib.unified_diff(ctx.text.split("\n"), r.state.text.split("\n"),
                                         "source", "variant", n=2, lineterm=""):
            print(line)
    keep = {r.name for r in ranked[:args.keep]} | {base.name}
    for r in list(search.results.values()) + search.failed:
        if r.name not in keep:
            shutil.rmtree(os.path.join(ctx.out, r.name), ignore_errors=True)
    best = ranked[0]
    print("\nbest: %s  ->  %s" % (best.key(), os.path.relpath(
        os.path.join(ctx.out, best.name, ctx.base + ctx.ext), root)))
    if args.apply and args.apply <= len(ranked):
        r = ranked[args.apply - 1]
        if ctx.mixed:
            print("note: the source mixed LF and CRLF line ends; it is written with CRLF throughout")
        with open(ctx.path, "w", encoding="utf-8", errors="surrogateescape", newline="") as f:
            f.write(r.state.text.replace("\n", ctx.newline))
        print("applied ranked variant %d to %s" % (args.apply, os.path.relpath(ctx.path, root)))
        if r.state.hdrs:
            print("  NOT applied, header changes: " + ", ".join(
                os.path.relpath(os.path.join(ctx.out, r.name, "inc", h), root) for h in r.state.hdrs))
        if r.state.cmd or r.state.ver:
            print("  NOT applied, flags: %s %s (configure.py)" % (r.state.label, r.state.ver or ""))


if __name__ == "__main__":
    main()
