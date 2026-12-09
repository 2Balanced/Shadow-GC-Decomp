#!/usr/bin/env python3
"""Compiler-version and flag sweep of one unit: (variant, version, flag set) -> per-function table.

    python tools/versweep.py -u CRI/cftcnv                       # every GC version, one flag at a time
    python tools/versweep.py -u CRI/cftcnv --grid O,inline,fp,lmw,sched -V 1.3.2,2.7
    python tools/versweep.py -u CRI/cftcnv -s "O=-O4,s;inline=auto" -s "fp=off"
    python tools/versweep.py -u CRI/cftcnv -p CRI_cftcnv_W62C5a:sh_mid_s -p CRI_cftcnv_W62C8a:g14e
    python tools/versweep.py -u CRI/cftcnv --list-axes

Everything runs in this one process: the compiles (and one objdump per object) run on a thread
pool, nothing else starts an interpreter.  The unit's own build statement (build.ninja: rule,
compiler, cflags) is the base; a flag set is a list of AXIS=VALUE edits on those cflags (see
AXES: -O level, -inline, -fp_contract, -proc, -use_lmw_stmw, -schedule, -opt sub-options,
-str, -pool and single extra options), and a version is a folder of
<scaffold>/build/compilers/GC.  Modes:

    (default)        one factor at a time: the base set and every single-axis change, for every
                     version given with -V (default: all)
    --grid A,B,..    the full product of the named axes (each axis's values, base included)
    -s SET           explicit sets ("AXIS=VALUE;AXIS=VALUE"); "base" is the unit's own flags

Variants: the unit's current source ("src") plus REPL variants of probe tables (-p TABLE:NAME[,NAME]
or -p TABLE for all of them), applied to the source exactly as tools/pprobe.py does.

Each function of the unit is scored against the retail split object (build/GUPE8P/obj): rows (the
pprobe/uprobe metric: differing instruction rows after a difflib alignment, branch targets and
annotations stripped), instruction count, the first saved GPR (stmw rN, the lowest callee-saved
GPR stored before it is written, or the N of a call to the runtime's _savegpr_N) and the stack
slots below the register save area that the code reads or writes (spills, locals kept in memory,
conversion temporaries, outgoing arguments).  Section sizes are compared too (.text, .rodata,
.data, .bss, small-data sections).

Output, per variant: one row per distinct object (identical code is grouped, listing every
set: versions that built it), sorted by total rows, with rows/instructions r<first saved GPR>
<slots> for each function open under the configured build and the matched functions it loses;
then per open function the best rows seen and every frame (first saved GPR, slot count) seen with
how many compiles gave it; then the unit's own flags under every version, all functions.
A row is a HIT when every function matched under the unit's configured version and flags stays
matched and some open function loses rows; SPILL marks an object in which an open function gets
retail's first saved GPR and slot count where the configured build does not.  The full
per-compile table is written as TSV with -o (default build/t/versweep_<unit>.tsv).
--show FN[,FN] prints each job's side-by-side diff of those functions (use with a few jobs).
Compiles go to build/t/vs/<unit>/ and are deleted after scoring; run one sweep per unit at a time.
"""
import argparse
import difflib
import hashlib
import itertools
import os
import re
import shlex
import shutil
import struct
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(root, "tools"))
import pprobe  # noqa: E402  (build.ninja reader)

CFG = "GUPE8P"
OBJDUMP = os.path.join(root, "build", "binutils", "powerpc-eabi-objdump.exe")

# Axis values.  None = the unit's own setting (base).  Values are applied as edits on the cflags.
AXES = {
    "O": ["-O4,p", "-O4,s", "-O4", "-O3", "-O3,p", "-O3,s", "-O2", "-O2,p", "-O2,s", "-O1"],
    "inline": ["auto", "noauto", "off", "on", "all", "deferred", "auto,deferred",
               "noauto,deferred", "auto,level=5"],
    "fp": ["on", "off"],
    "proc": ["gekko", "750", "603e", "generic"],
    "lmw": ["on", "off"],
    "sched": ["on", "off"],
    "opt": ["nopeephole", "nocse", "nodeadcode", "nodeadstore", "nolifetimes", "noloop",
            "noprop", "nostrength", "nodead", "space", "speed"],
    "str": ["reuse,readonly", "reuse", "noreuse,readonly", "reuse,pool,readonly",
            "pool,readonly", "readonly", "noreuse"],
    "pool": ["off"],
    "sdata": ["8"],
    "extra": ["-sym on", "-common on", "-char unsigned", "-enum min", "-volatileasm",
              "-ipa file", "-ipa function", "-Cpp_exceptions on", "-lang c99",
              "-align array", "-model other"],
}
GRID_DEFAULT = ["O", "inline", "fp", "lmw", "sched"]


def parse_set(text):
    """'AXIS=VALUE;AXIS=VALUE' -> tuple of (axis, value); 'base' -> ()."""
    text = text.strip()
    if text in ("", "base"):
        return ()
    out = []
    for part in text.split(";"):
        if not part.strip():
            continue
        a, _, v = part.partition("=")
        a = a.strip()
        if a not in AXES:
            sys.exit(f"unknown axis {a!r} (axes: {', '.join(AXES)})")
        out.append((a, v.strip()))
    return tuple(out)


def set_name(fs):
    return ";".join(f"{a}={v}" for a, v in fs) or "base"


def _replace_pair(tok, opt, val):
    """Replace the value after every `opt` token; append `opt val` if there is none."""
    out, found = [], False
    i = 0
    while i < len(tok):
        if tok[i] == opt and i + 1 < len(tok):
            if not found:
                out += [opt, val]
                found = True
            i += 2
            continue
        out.append(tok[i])
        i += 1
    if not found:
        out += [opt, val]
    return out


def apply_set(tokens, fs):
    """The cflags token list with a flag set's edits."""
    tok = list(tokens)
    tail = []
    for axis, val in fs:
        if axis == "O":
            idx = [i for i, t in enumerate(tok) if re.fullmatch(r"-O\d?(,\w+)*", t)]
            for i in reversed(idx[1:]):
                del tok[i]
            if idx:
                tok[idx[0]] = val
            else:
                tok.append(val)
        elif axis == "inline":
            tok = _replace_pair(tok, "-inline", val)
        elif axis == "fp":
            tok = _replace_pair(tok, "-fp_contract", val)
        elif axis == "proc":
            tok = _replace_pair(tok, "-proc", val)
        elif axis == "lmw":
            tok = _replace_pair(tok, "-use_lmw_stmw", val)
        elif axis == "sched":
            tail += ["-schedule", val]
        elif axis == "opt":
            tail += ["-opt", val]
        elif axis == "str":
            tok = _replace_pair(tok, "-str", val)
        elif axis == "pool":
            tail += ["-pool", val]
        elif axis == "sdata":
            tok = _replace_pair(tok, "-sdata", val)
            tok = _replace_pair(tok, "-sdata2", val)
        elif axis == "extra":
            tail += shlex.split(val)
    return tok + tail


# --- objects --------------------------------------------------------------------------------

class Ins(list):
    savegpr = None


def disasm(obj):
    """{symbol: [(offset, normalized text)]} of every function in the object (one objdump run).
    The normalisation is tools/fnside.py's, so rows agree with pprobe/uprobe."""
    out = subprocess.run([OBJDUMP, "-dr", obj], capture_output=True, text=True).stdout
    funcs, cur = {}, None
    for line in out.splitlines():
        m = re.match(r"^[0-9a-f]+ <(.+)>:$", line)
        if m:
            cur = funcs.setdefault(m.group(1), Ins())
            continue
        if cur is None:
            continue
        r = re.match(r"^\s+[0-9a-f]+: R_PPC_REL24\s+_savegpr_(\d+)", line)
        if r:  # a prologue that saves through the runtime's _savegpr_N (no stmw)
            cur.savegpr = int(r.group(1))
            continue
        fields = line.split("\t")
        if len(fields) < 3:
            continue
        off = fields[0].strip().rstrip(":")
        if not re.fullmatch(r"[0-9a-f]+", off or ""):
            continue
        if not re.fullmatch(r"(?:[0-9a-f]{2} ?){4}", fields[1].strip().replace(" ", "")):
            continue
        text = "\t".join(fields[2:])
        text = re.sub(r"\s*<.*>\s*$", "", text).strip()
        text = re.sub(r"^(bl|b|ba|b\w*)\s+[0-9a-fx+-]+\s*$", r"\1", text)
        cur.append((int(off, 16), text))
    return funcs


def sections(obj):
    """{section name: size} from the ELF section headers."""
    data = open(obj, "rb").read()
    if data[:4] != b"\x7fELF":
        return {}
    shoff, = struct.unpack_from(">I", data, 0x20)
    shentsize, shnum, shstrndx = struct.unpack_from(">HHH", data, 0x2E)
    hdrs = [struct.unpack_from(">IIIIIIIIII", data, shoff + i * shentsize) for i in range(shnum)]
    stroff = hdrs[shstrndx][4]
    out = {}
    for h in hdrs:
        name = data[stroff + h[0]:data.index(b"\0", stroff + h[0])].decode()
        if name in (".text", ".rodata", ".data", ".bss", ".sdata", ".sbss", ".sdata2", ".ctors",
                    ".dtors"):
            out[name] = out.get(name, 0) + h[5]
    return out


_MEM = re.compile(r"^(lwz|stw|lhz|lha|sth|lbz|stb|lfs|stfs|lfd|stfd|lwzu|stwu|lmw|stmw)\s+"
                  r"([rf])(\d+),(-?\d+)\(r1\)$")
_DEST = re.compile(r"^([a-z][a-z0-9.]*)\s+([rf])(\d+)\b")
_NODEST = re.compile(r"^(st|cmp|b|mt|tw|dcb|icb|sync|isync|crxor|psq_st|fcmp)")


def frame_stats(ins):
    """(first saved GPR or None, [stack slot offsets below the save area])."""
    written = set()
    saves_g, saves_f, save_offs = [], [], []
    accesses = []
    frame = 1 << 30
    for _, t in ins:
        m = _MEM.match(t)
        if m:
            op, kind, reg, off = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
            if op == "stwu":
                frame = min(frame, -off)
                continue
            if op == "stmw":
                saves_g.append(reg)
                save_offs.append(off)
                continue
            if op == "lmw":
                continue
            if op in ("stw", "stfd") and reg >= 14 and (kind, reg) not in written:
                (saves_g if kind == "r" else saves_f).append(reg)
                save_offs.append(off)
                continue
            accesses.append((op, kind, reg, off))
        d = _DEST.match(t)
        if d and not _NODEST.match(t):
            written.add((d.group(2), int(d.group(3))))
    floor = min(save_offs + [frame])
    if getattr(ins, "savegpr", None) is not None:
        saves_g.append(ins.savegpr)  # the helper's saves are not r1-relative: no floor from them
    slots = sorted({off for op, kind, reg, off in accesses if off < floor})
    return (min(saves_g) if saves_g else None), slots


def diffrows(fa, fb):
    sm = difflib.SequenceMatcher(None, fa, fb, autojunk=False)
    return sum(max(j - i, l - k) for t, i, j, k, l in sm.get_opcodes() if t != "equal")


class Retail:
    def __init__(self, unit):
        self.obj = os.path.join(root, "build", CFG, "obj", unit + ".o")
        self.funcs = disasm(self.obj)
        self.secs = sections(self.obj)
        self.order = sorted(self.funcs, key=lambda s: self.funcs[s][0][0] if self.funcs[s] else 0)
        self.stats = {s: (len(v),) + frame_stats(v) for s, v in self.funcs.items()}


def score(retail, obj):
    """{symbol: (rows, ninsn, first saved GPR, nslots)}, section deltas, code hash."""
    funcs = disasm(obj)
    res = {}
    h = hashlib.sha1()
    for s in retail.order:
        b = funcs.get(s)
        if not b:
            res[s] = None
            continue
        fa = [t for _, t in retail.funcs[s]]
        fb = [t for _, t in b]
        sav, slots = frame_stats(b)
        res[s] = (diffrows(fa, fb), len(fb), sav, len(slots))
        h.update(("\n".join([s] + fb)).encode())
    secs = sections(obj)
    sd = {k: secs.get(k, 0) - v for k, v in retail.secs.items() if secs.get(k, 0) != v}
    for k, v in secs.items():
        if k not in retail.secs and v:
            sd[k] = v
    return res, sd, h.hexdigest()[:10]


# --- driver ---------------------------------------------------------------------------------

def versions_dir(cmd_head):
    """The compilers/GC folder of the unit's compiler path."""
    comp = cmd_head[-1]
    m = re.search(r"^(.*[\\/]compilers)[\\/]", comp)
    if not m:
        sys.exit("cannot find the compilers folder in " + comp)
    return os.path.join(m.group(1), "GC")


def load_variants(unit, specs, original):
    out = [("src", original)]
    for spec in specs:
        table, _, names = spec.partition(":")
        path = os.path.join(root, "probes", table + ".py")
        ns = {"__file__": path}
        exec(compile(open(path, encoding="utf-8").read(), path, "exec"), ns)
        repl = ns.get("REPL", {})
        want = [n for n in names.split(",") if n] or list(repl)
        for n in want:
            if n not in repl:
                sys.exit(f"{table}: no REPL variant {n!r}")
            text = original
            for old, new in repl[n]:
                if old not in text:
                    sys.exit(f"{table}:{n}: anchor missing {old[:60]!r}")
                text = text.replace(old, new, 1)
            out.append((f"{table.split('_')[-1]}:{n}", text))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-u", "--unit", required=True)
    ap.add_argument("-V", "--versions", default="all", help="comma list of GC versions, or all")
    ap.add_argument("-s", "--set", action="append", default=[], help="explicit flag set (repeatable)")
    ap.add_argument("--grid", default="", help="comma list of axes for a full product")
    ap.add_argument("--axes", default="", help="one-factor mode: only these axes")
    ap.add_argument("--values", action="append", default=[],
                    help="AXIS=V1|V2|... replaces an axis's value list")
    ap.add_argument("-p", "--probe", action="append", default=[],
                    help="TABLE[:NAME,NAME] probe table REPL variants to sweep too")
    ap.add_argument("--novariant-src", action="store_true", help="leave the unit's own source out")
    ap.add_argument("-j", type=int, default=16)
    ap.add_argument("-o", "--out", default="")
    ap.add_argument("--top", type=int, default=40, help="rows printed per variant")
    ap.add_argument("--list-axes", action="store_true")
    ap.add_argument("--show", default="", help="comma list of functions: print each job's diff of them")
    ap.add_argument("--limit", type=int, default=60, help="diff rows printed per function with --show")
    args = ap.parse_args()

    for spec in args.values:
        a, _, vs = spec.partition("=")
        AXES[a] = [v for v in vs.split("|") if v]
    if args.list_axes:
        for a, vs in AXES.items():
            print(f"{a:7} {' | '.join(vs)}")
        return

    unit = args.unit
    builds = pprobe.unit_builds()
    if unit not in builds:
        sys.exit("no build statement for " + unit)
    cmd, srcpath, base_ver, cflags = builds[unit]
    k = 2 if "sjiswrap" in cmd[0].lower() else 1
    head, tokens = cmd[:k], cmd[k:]
    gcdir = versions_dir(head)
    allv = sorted((v for v in os.listdir(gcdir) if os.path.exists(os.path.join(gcdir, v, "mwcceppc.exe"))),
                  key=lambda v: [(0, int(x)) if x.isdigit() else (1, x) for x in re.findall(r"\d+|\D+", v)])
    base_ver = base_ver.split("/")[-1]
    versions = allv if args.versions == "all" else args.versions.split(",")
    for v in versions:
        if v not in allv:
            sys.exit(f"no compiler GC/{v} (have {', '.join(allv)})")

    if args.set:
        sets = [parse_set(s) for s in args.set]
    elif args.grid:
        axes = args.grid.split(",")
        sets = [tuple((a, v) for a, v in zip(axes, combo) if v is not None)
                for combo in itertools.product(*[[None] + AXES[a] for a in axes])]
    else:
        axes = args.axes.split(",") if args.axes else list(AXES)
        sets = [()] + [((a, v),) for a in axes for v in AXES[a]]
    if () not in sets:
        sets.insert(0, ())

    original = open(os.path.join(root, srcpath.replace("\\", "/")), encoding="utf-8").read()
    variants = load_variants(unit, args.probe, original)
    if args.novariant_src and len(variants) > 1:
        variants = variants[1:]
    retail = Retail(unit)
    ext = os.path.splitext(srcpath)[1]
    base = os.path.basename(unit)
    work = os.path.join(root, "build", "t", "vs", unit.replace("/", "_"))
    os.makedirs(work, exist_ok=True)
    vsrc = {}
    for i, (vname, text) in enumerate(variants):
        d = os.path.join(work, f"v{i}")
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, base + ext)
        open(p, "w", encoding="utf-8").write(text)
        vsrc[vname] = p

    jobs = []
    for vname, _ in variants:
        for fs in sets:
            for v in versions:
                jobs.append((vname, fs, v))
    for vname, _ in variants:  # every variant's reference: the configured version and flags
        if (vname, (), base_ver) not in jobs:
            jobs.insert(0, (vname, (), base_ver))
    seen_cmd = {}
    lock = threading.Lock()
    counter = itertools.count()
    shown = {}

    def run(job):
        vname, fs, v = job
        tok = apply_set(tokens, fs)
        comp = os.path.join(gcdir, v, "mwcceppc.exe")
        key = (vname, v, tuple(tok))
        with lock:
            if key in seen_cmd:
                return job, ("same", seen_cmd[key])
            seen_cmd[key] = job
        d = os.path.join(work, f"j{next(counter)}")
        os.makedirs(d, exist_ok=True)
        obj = os.path.join(d, base + ".o")
        p = subprocess.run(head[:-1] + [comp] + tok + ["-i", os.path.dirname(srcpath.replace("\\", "/")),
                                                       "-c", vsrc[vname], "-o", obj],
                           capture_output=True, text=True, cwd=root)
        if p.returncode != 0 or not os.path.exists(obj):
            msg = [l.strip() for l in (p.stdout + p.stderr).splitlines()
                   if l.strip() and not l.startswith("#   while") and "deprecated" not in l]
            shutil.rmtree(d, ignore_errors=True)
            return job, ("fail", " | ".join(msg[-4:])[:200])
        r = score(retail, obj)
        if args.show:
            funcs = disasm(obj)
            shown[job] = {f: funcs.get(f, []) for f in args.show.split(",")}
        shutil.rmtree(d, ignore_errors=True)
        return job, ("ok", r)

    with ThreadPoolExecutor(args.j) as ex:
        results = dict(ex.map(run, jobs))
    # resolve duplicates (same command line)
    for job, r in list(results.items()):
        while r[0] == "same":
            r = results[r[1]]
        results[job] = r

    for job, fx in shown.items():
        for f, b in fx.items():
            a = retail.funcs.get(f, [])
            fa, fb = [t for _, t in a], [t for _, t in b]
            sm = difflib.SequenceMatcher(None, fa, fb, autojunk=False)
            print(f"--- {job[0]} GC/{job[2]} {set_name(job[1])} {f}: {diffrows(fa, fb)} rows "
                  f"(retail {len(fa)}, ours {len(fb)})")
            n = 0
            for t, i, j, k, l in sm.get_opcodes():
                if t == "equal":
                    continue
                for x in range(max(j - i, l - k)):
                    ra = f"+{a[i + x][0]:04x} {fa[i + x]}" if i + x < j else ""
                    rb = fb[k + x] if k + x < l else ""
                    print(f"      {ra:<44}| {rb}")
                    n += 1
                if n >= args.limit:
                    print("      ...")
                    break
                print("      --")

    fnames = retail.order
    out = args.out or os.path.join(root, "build", "t", f"versweep_{unit.replace('/', '_')}.tsv")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write("variant\tversion\tset\tstatus\ttotal\tmatched\tsections\thash\t" +
                "\t".join(f"{s}:rows/ins/sav/slots" for s in fnames) + "\n")
        for (vname, fs, v), r in results.items():
            if r[0] != "ok":
                f.write(f"{vname}\t{v}\t{set_name(fs)}\tFAIL {r[1]}\n")
                continue
            res, sd, h = r[1]
            tot = sum(x[0] if x else 999 for x in res.values())
            nm = sum(1 for x in res.values() if x and x[0] == 0)
            cols = ["NA" if res[s] is None else "%d/%d/%s/%d" % (res[s][0], res[s][1], res[s][2], res[s][3])
                    for s in fnames]
            f.write(f"{vname}\t{v}\t{set_name(fs)}\tok\t{tot}\t{nm}\t{sd or ''}\t{h}\t" + "\t".join(cols) + "\n")

    print(f"{unit}: configured GC/{base_ver} [{cflags}]")
    rs = retail.stats
    print("retail: " + "  ".join(f"{s} {rs[s][0]} ins sav r{rs[s][1]} slots {len(rs[s][2])}" for s in fnames))
    print(f"{len(jobs)} jobs, {sum(1 for r in results.values() if r[0] == 'fail')} failed; table: {out}")
    for vname, _ in variants:
        ref = results.get((vname, (), base_ver))
        if not ref or ref[0] != "ok":
            print(f"\n== {vname}: no configured-flags build ({ref and ref[1]})")
            continue
        refres = ref[1][0]
        open_fns = [s for s in fnames if not refres[s] or refres[s][0]]
        matched = [s for s in fnames if refres[s] and refres[s][0] == 0]
        groups = {}
        fails = {}
        for (vn, fs, v), r in results.items():
            if vn != vname:
                continue
            if r[0] != "ok":
                fails.setdefault(r[1][:90], []).append(f"{v} {set_name(fs)}")
                continue
            res, sd, h = r[1]
            g = groups.setdefault(h, [res, sd, {}])
            g[2].setdefault(set_name(fs), []).append(v)
        rows = []
        for h, (res, sd, where) in groups.items():
            lost = [s for s in matched if not res[s] or res[s][0]]
            gain = [s for s in open_fns if res[s] and refres[s] and res[s][0] < refres[s][0]]
            tot = sum(x[0] if x else 999 for x in res.values())
            spill = [s for s in open_fns if res[s] and res[s][2] == rs[s][1] and res[s][3] == len(rs[s][2])
                     and refres[s] and (refres[s][2], refres[s][3]) != (rs[s][1], len(rs[s][2]))]
            tag = ("HIT " if not lost and gain else "") + ("SPILL " if spill else "")
            rows.append((tot, where, res, sd, lost, tag, h))
        rows.sort(key=lambda r: (r[0], len(r[4])))
        print(f"\n== variant {vname}: configured {sum(x[0] if x else 999 for x in refres.values())} rows; "
              f"open: " + ", ".join(f"{s} {refres[s][0] if refres[s] else 'NA'}" for s in open_fns))
        print("   one row per distinct object; cells = rows/instructions r<first saved GPR> <stack slots>")
        hdr = "  ".join(f"{s[-8:]:>16}" for s in open_fns)
        print(f"{'rows':>5} {'lost':>4}  {hdr}  where (set: versions)")
        for tot, where, res, sd, lost, tag, h in rows[:args.top]:
            cells = "  ".join(f"{'NA':>16}" if not res[s] else
                              f"{'%d/%d r%s %d' % (res[s][0], res[s][1], res[s][2], res[s][3]):>16}"
                              for s in open_fns)
            parts = []
            for sn, vs in where.items():
                vtxt = ",".join(vs) if len(vs) < 6 else f"{len(vs)}v {vs[0]}..{vs[-1]}"
                parts.append(f"{sn}: {vtxt}")
            wtxt = "; ".join(parts[:4]) + (f"; +{len(parts) - 4} sets" if len(parts) > 4 else "")
            print(f"{tot:>5} {len(lost):>4}  {cells}  {tag}{sd if sd else ''} {wtxt}")
            if lost:
                print(f"{'':12}lost: " + ", ".join(f"{s} {res[s][0] if res[s] else 'NA'}" for s in lost))
        for s in open_fns:
            frames, best = {}, None
            for tot, where, res, sd, lost, tag, h in rows:
                if not res[s]:
                    continue
                sn, vs = next(iter(where.items()))
                ex = f"{sn} @ {vs[0]}"
                key = (res[s][2], res[s][3])
                e = frames.setdefault(key, [0, 10 ** 6, "", set()])
                e[0] += sum(len(x) for x in where.values())
                e[3].add(res[s][1])
                if res[s][0] < e[1]:
                    e[1], e[2] = res[s][0], ex
                if best is None or (res[s][0], len(lost)) < best[:2]:
                    best = (res[s][0], len(lost), ex, res[s][1])
            print(f"   {s}: retail r{rs[s][1]} {len(rs[s][2])} slots {rs[s][0]} ins; best {best[0]} rows "
                  f"({best[3]} ins, {best[1]} matched lost) by {best[2]}; frames seen:")
            for (sav, sl), (n, br, ex, ninsn) in sorted(frames.items(), key=lambda x: -x[1][0]):
                print(f"      r{sav} {sl} slots: {n} compiles, ins {min(ninsn)}..{max(ninsn)}, best {br} rows by {ex}")
        print(f"   the unit's own flags per version (every function: rows/instructions r<sav> <slots>):")
        print(f"   {'version':9} {'total':>5}  " + "  ".join(f"{s[-8:]:>15}" for s in fnames))
        for v in versions:
            r = results.get((vname, (), v))
            if not r or r[0] != "ok":
                print(f"   {v:9} FAIL {r and r[1][:100]}")
                continue
            res = r[1][0]
            print(f"   {v:9} {sum(x[0] if x else 999 for x in res.values()):>5}  " + "  ".join(
                f"{'NA':>15}" if not res[s] else f"{'%d/%d r%s %d' % (res[s][0], res[s][1], res[s][2], res[s][3]):>15}"
                for s in fnames))
        hits = [r for r in rows if r[5].startswith("HIT")]
        print(f"   {len(rows)} distinct objects, {len(hits)} HIT" +
              "".join(f"\n   HIT rows {r[0]}: " + "; ".join(f"{sn}: {','.join(vs)}" for sn, vs in r[1].items())
                      for r in hits[:20]))
        for msg, where in sorted(fails.items(), key=lambda x: -len(x[1]))[:12]:
            print(f"   FAIL x{len(where)}: {msg}   e.g. {where[0]}")


if __name__ == "__main__":
    main()
