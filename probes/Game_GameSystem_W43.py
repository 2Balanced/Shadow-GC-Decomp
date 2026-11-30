"""Wave 43: fn_801E2878 (the file index's constructor, inlined into the static's getter): the
count's store before the second loop's start; pragma sweep."""
import itertools
SCORE = ["fn_801E2878"]
FD = 'extern "C" UnkFileIndex_801E2878 *fn_801E2878(void) {'
ND = 'extern "C" UnkFileIndex_801E2878 *fn_801E2844(void) {'
PR = ["opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants",
      "opt_strength_reduction", "opt_dead_code", "scheduling", "peephole"]
REPL = {}
for n in (1, 2):
    for combo in itertools.combinations(PR, n):
        pre = "".join("#pragma %s off\n" % p for p in combo)
        post = "".join("#pragma %s reset\n" % p for p in combo)
        REPL["_".join(p.replace("opt_", "")[:6] for p in combo)] = [(FD, pre + FD), (ND, post + ND)]
