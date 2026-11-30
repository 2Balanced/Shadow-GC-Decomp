"""Wave 43: optimizer pragmas scoped to UpdateModel__Q27Vehicle15TVehicleCarMoveFv, alone and in pairs."""
import itertools
SCORE = ['UpdateModel__Q27Vehicle15TVehicleCarMoveFv']
FD = 'void TVehicleCarMove::UpdateModel() {'
ND = 'void TVehicleCarMove::OnCommand(CharCommand *command) {'
PR = ["opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants",
      "opt_strength_reduction", "opt_dead_code", "scheduling", "peephole"]
REPL = {}
for n in (1, 2):
    for combo in itertools.combinations(PR, n):
        pre = "".join("#pragma %s off\n" % p for p in combo)
        post = "".join("#pragma %s reset\n" % p for p in combo)
        REPL["_".join(p.replace("opt_", "")[:6] for p in combo)] = [(FD, pre + FD), (ND, post + ND)]
