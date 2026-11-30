"""Wave 43: MotionHandImpl::Load (retail: the loader r29 and the first loop's address r23) under
optimizer pragmas scoped to the function, alone and in pairs."""
import itertools
SCORE = ["Load__Q36Player6Shadow14MotionHandImplFv"]
FD = "void MotionHandImpl::Load() {"
ND = "void MotionHandImpl::Unload() {"
PR = ["opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants",
      "opt_strength_reduction", "opt_dead_code", "scheduling", "peephole"]
REPL = {}
for n in (1, 2):
    for combo in itertools.combinations(PR, n):
        pre = "".join("#pragma %s off\n" % p for p in combo)
        post = "".join("#pragma %s reset\n" % p for p in combo)
        REPL["_".join(p.replace("opt_", "")[:6] for p in combo)] = [(FD, pre + FD), (ND, post + ND)]
