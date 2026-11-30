"""Wave 43: BossCtrlUnit_StageObject::Tick under optimizer pragmas scoped to the function, alone and
in pairs (wave 41 tried propagation, lifetimes, loop invariants, strength reduction and dead
assignments one at a time)."""
import itertools
SCORE = ["Tick__24BossCtrlUnit_StageObjectFf"]
FD = "int BossCtrlUnit_StageObject::Tick(float dt) {"
ND = "/* BossCtrlUnit_Shadow */"
PR = ["opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants",
      "opt_strength_reduction", "opt_dead_code", "scheduling", "peephole"]
REPL = {}
for n in (1, 2):
    for combo in itertools.combinations(PR, n):
        pre = "".join("#pragma %s off\n" % p for p in combo)
        post = "".join("#pragma %s reset\n" % p for p in combo)
        REPL["_".join(p.replace("opt_", "")[:6] for p in combo)] = [(FD, pre + FD), (ND, post + ND)]
