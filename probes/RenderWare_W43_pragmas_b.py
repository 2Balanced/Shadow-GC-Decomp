# Wave 43: optimizer pragmas scoped to one function (the lever of wave 43's other agents), for any
# unit: `python tools/pprobe.py -u RenderWare/X -p RenderWare_W43_pragmas_b` with PRAG_FUNCS set to
# the functions to wrap (comma-separated); every function is scored, each wrapped alone in every
# pragma and in pairs of them.
import os, re, sys, itertools
NL = chr(10)
unit = sys.argv[sys.argv.index("-u") + 1]
FUNCS = [f for f in os.environ.get("PRAG_FUNCS", "").split(",") if f]
_path = os.path.join(os.path.dirname(__file__), "..", "src", unit + ".c")
_src = open(_path, encoding="utf-8").read()
PRAGMAS = {
    "cse": ("opt_common_subs", "off"),
    "licm": ("opt_loop_invariants", "off"),
    "life": ("opt_lifetimes", "off"),
    "ptr": ("opt_pointer_analysis", "on"),
    "prop": ("opt_propagation", "off"),
    "sr": ("opt_strength_reduction", "off"),
    "dead": ("opt_dead_assignments", "off"),
    "unroll": ("opt_unroll_loops", "off"),
    "sched": ("scheduling", "off"),
    "peep": ("peephole", "off"),
    "deadc": ("opt_dead_code", "off"),
}
def span(name):
    m = re.search(r"^[A-Za-z_][^;{}()]*\b" + re.escape(name) + r"\(", _src, re.M)
    if not m:
        raise SystemExit("no definition of " + name)
    # the definition, not a declaration: the line must lead to '{' before ';'
    start = m.start()
    while True:
        brace = _src.index("{", m.end())
        semi = _src.find(";", m.end())
        if semi != -1 and semi < brace:
            m = re.compile(r"^[A-Za-z_][^;{}()]*\b" + re.escape(name) + r"\(", re.M).search(_src, semi)
            if not m:
                raise SystemExit("no definition of " + name)
            start = m.start()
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
    return start, i + 1
SCORE = FUNCS[:]
REPL = {"asis": []}
for f in FUNCS:
    a, b = span(f)
    text = _src[a:b]
    keys = list(PRAGMAS)
    combos = [(k,) for k in keys] + list(itertools.combinations(["cse", "licm", "life", "ptr", "prop", "sr"], 2))
    for combo in combos:
        pre = "".join("#pragma %s %s%s" % (PRAGMAS[k][0], PRAGMAS[k][1], NL) for k in combo)
        post = "".join("%s#pragma %s reset" % (NL, PRAGMAS[k][0]) for k in combo)
        REPL["%s_%s" % (f[-6:], "+".join(combo))] = [(text, pre + text + post)]
