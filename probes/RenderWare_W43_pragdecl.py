# Wave 43: optimizer pragmas scoped to one function x the declaration orders of one block of its
# locals, for any unit: `python tools/pprobe.py -u RenderWare/X -p RenderWare_W43_pragdecl` with
#   PRAG_FUNC   the function to wrap
#   PRAG_BLOCK  which run of consecutive declarations inside it to permute (0 = the first; default 0)
#   PRAG_MAX    the largest number of permutations to try (default 720; more are sampled evenly)
#   PRAG_SET    the pragma keys to try, comma-separated (default: none,cse,licm,life,prop,ptr,sr)
import os, re, sys, itertools, random
NL = chr(10)
unit = sys.argv[sys.argv.index("-u") + 1]
FUNC = os.environ["PRAG_FUNC"]
BLOCK = int(os.environ.get("PRAG_BLOCK", "0"))
MAXP = int(os.environ.get("PRAG_MAX", "720"))
PSET = os.environ.get("PRAG_SET", "none,cse,licm,life,prop,ptr,sr").split(",")
_path = os.path.join(os.path.dirname(__file__), "..", "src", unit + ".c")
_src = open(_path, encoding="utf-8").read()
PRAGMAS = {
    "none": None,
    "cse": ("opt_common_subs", "off"),
    "licm": ("opt_loop_invariants", "off"),
    "life": ("opt_lifetimes", "off"),
    "ptr": ("opt_pointer_analysis", "on"),
    "prop": ("opt_propagation", "off"),
    "sr": ("opt_strength_reduction", "off"),
    "dead": ("opt_dead_assignments", "off"),
    "peep": ("peephole", "off"),
    "sched": ("scheduling", "off"),
}
def span(name):
    rx = re.compile(r"^[A-Za-z_][^;{}()]*\b" + re.escape(name) + r"\(", re.M)
    pos = 0
    while True:
        m = rx.search(_src, pos)
        if not m:
            raise SystemExit("no definition of " + name)
        brace = _src.index("{", m.end())
        semi = _src.find(";", m.end())
        if semi != -1 and semi < brace:
            pos = semi
            continue
        break
    depth = 0
    i = brace
    while True:
        c = _src[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                break
        i += 1
    return m.start(), i + 1
a, b = span(FUNC)
TEXT = _src[a:b]
DECL_RX = re.compile(r"^( +)((?:const |volatile |static |unsigned |struct )*[A-Za-z_][A-Za-z0-9_]*(?: \*+| )+\**[A-Za-z_][A-Za-z0-9_]*(?:\[[^\]]*\])?(?: = [^;]+)?;)$")
lines = TEXT.split(NL)
blocks = []
cur = []
for idx, line in enumerate(lines):
    if DECL_RX.match(line) and "return" not in line and "(" not in line.split("=")[0]:
        cur.append(idx)
    else:
        if len(cur) >= 2:
            blocks.append(cur)
        cur = []
if len(cur) >= 2:
    blocks.append(cur)
if BLOCK >= len(blocks):
    raise SystemExit("only %d declaration blocks in %s" % (len(blocks), FUNC))
blk = blocks[BLOCK]
decls = [lines[i] for i in blk]
perms = list(itertools.permutations(range(len(decls)))) if len(decls) <= 7 else None
if perms is None or len(perms) > MAXP:
    rnd = random.Random(43)
    perms = [tuple(range(len(decls)))] + [tuple(rnd.sample(range(len(decls)), len(decls))) for _ in range(MAXP - 1)]
SCORE = [FUNC]
REPL = {}
for pk in PSET:
    pv = PRAGMAS[pk]
    for perm in perms:
        new_lines = lines[:]
        for slot, src_i in zip(blk, perm):
            new_lines[slot] = decls[src_i]
        body = NL.join(new_lines)
        if pv:
            body = "#pragma %s %s%s%s%s#pragma %s reset" % (pv[0], pv[1], NL, body, NL, pv[0])
        REPL["%s_%s" % (pk, "".join("%d" % p for p in perm))] = [(TEXT, body)]
