"""Wave 43: optimizer pragmas scoped to one function (the coordinator's wave 43 lever), for any
RenderWare file: PUNIT=RenderWare/<File> PFN=<function> [PFN2=<another>] python tools/pprobe.py
-u $PUNIT -p RenderWare_W43_pragmas. Each variant wraps the function's definition in one pragma
(or two) and its reset."""
import os
import re

_unit = os.environ.get("PUNIT", "RenderWare/RpWorldObject")
_fns = [f for f in os.environ.get("PFN", "fn_80461658").split(",") if f]
SCORE = _fns
_path = os.path.join(os.path.dirname(__file__), "..", "src", _unit + ".c")
_src = open(_path, encoding="utf-8").read()


def span(fn):
    m = re.search(r"^[A-Za-z_][^\n;]*\b" + fn + r"\([^;{]*\)\s*\{", _src, re.M)
    assert m, fn
    a = m.start()
    # back up over a #pragma line directly in front (kept outside the wrap)
    e = _src.index("\n}\n", a) + 3
    return a, e


PRAGMAS = [
    ("cse_off", ["opt_common_subs off"], ["opt_common_subs reset"]),
    ("licm_off", ["opt_loop_invariants off"], ["opt_loop_invariants reset"]),
    ("life_off", ["opt_lifetimes off"], ["opt_lifetimes reset"]),
    ("ptr_on", ["opt_pointer_analysis on"], ["opt_pointer_analysis reset"]),
    ("prop_off", ["opt_propagation off"], ["opt_propagation reset"]),
    ("dead_off", ["opt_dead_assignments off"], ["opt_dead_assignments reset"]),
    ("sr_off", ["opt_strength_reduction off"], ["opt_strength_reduction reset"]),
    ("sched_off", ["scheduling off"], ["scheduling reset"]),
    ("unroll_off", ["opt_unroll_loops off"], ["opt_unroll_loops reset"]),
    ("peep_off", ["peephole off"], ["peephole reset"]),
    ("cse_life", ["opt_common_subs off", "opt_lifetimes off"], ["opt_lifetimes reset", "opt_common_subs reset"]),
    ("licm_life", ["opt_loop_invariants off", "opt_lifetimes off"], ["opt_lifetimes reset", "opt_loop_invariants reset"]),
    ("cse_licm", ["opt_common_subs off", "opt_loop_invariants off"], ["opt_loop_invariants reset", "opt_common_subs reset"]),
]
REPL = {"cur": []}
for name, on, off in PRAGMAS:
    pairs = []
    for fn in _fns:
        a, e = span(fn)
        body = _src[a:e]
        pairs.append((body, "".join("#pragma %s\n" % p for p in on) + body + "".join("#pragma %s\n" % p for p in off)))
    REPL[name] = pairs
