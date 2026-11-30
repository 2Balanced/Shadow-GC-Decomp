"""Wave 43, round 2: BELOW_HALF's constructor (retail: moveCamera r31, this r30) under the optimizer
pragmas that closed other units this wave (common subexpressions, loop invariants, lifetimes,
pointer analysis, propagation, ...), alone and in pairs, around the class (a pragma there reaches
the deferred inline constructor, wave 41). GC/2.7 colours `this` first in every constructor of a
class with a virtual base (wave 43 test files); DEATH's matching constructor has it in r31."""
import itertools

SCORE = ["__ct__32DevilDoomModeCtrlUnit_BELOW_HALFFP17DevilDoomVarParam"]
SIG = [("this", r"^mr\s+(r\d+),r3$"), ("move", r"^li\s+(r\d+),1$")]
SRC = open("src/Game/DevilDoomModeCtrlUnit.cpp", encoding="utf-8").read()
PRAGMAS = [
    ("cse", "opt_common_subs off", "opt_common_subs reset"),
    ("li", "opt_loop_invariants off", "opt_loop_invariants reset"),
    ("lt", "opt_lifetimes off", "opt_lifetimes reset"),
    ("pa", "opt_pointer_analysis on", "opt_pointer_analysis reset"),
    ("prop", "opt_propagation off", "opt_propagation reset"),
    ("da", "opt_dead_assignments off", "opt_dead_assignments reset"),
    ("sr", "opt_strength_reduction off", "opt_strength_reduction reset"),
    ("sched", "scheduling off", "scheduling reset"),
]


def span(src, header):
    i = src.index(header)
    k = src.index("{", i)
    depth = 0
    while True:
        depth += {"{": 1, "}": -1}.get(src[k], 0)
        if depth == 0:
            break
        k += 1
    end = k + 1 + (src[k + 1:k + 2] == ";")
    return src[i:end]


def wrap(text, keys):
    return ("".join("#pragma %s\n" % p[1] for p in PRAGMAS if p[0] in keys) + text + "\n" +
            "".join("#pragma %s\n" % p[2] for p in PRAGMAS if p[0] in keys))


TEXT = span(SRC, "class DevilDoomModeCtrlUnit_BELOW_HALF : public DevilDoomCtrlUnit {")
REPL = {}
for key, _, _ in PRAGMAS:
    REPL["p_" + key] = [(TEXT, wrap(TEXT, (key,)))]
for a, b in itertools.combinations(["cse", "li", "lt", "pa", "prop"], 2):
    REPL["p_%s_%s" % (a, b)] = [(TEXT, wrap(TEXT, (a, b)))]
