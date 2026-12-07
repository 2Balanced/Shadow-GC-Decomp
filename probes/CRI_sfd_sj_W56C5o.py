"""fn_803EF790 form A at optimization_level 1 plus single optimizations (wave 56, C5)."""
import itertools
exec(open("probes/CRI_sfd_sj_W56C5n.py", encoding="utf-8").read())
OPTS = ["opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_assignments",
        "opt_loop_invariants", "opt_strength_reduction", "opt_dead_code", "peephole", "opt_lifetimes_x"]
REPL = {}
for n in range(0, 3):
    for combo in itertools.combinations(range(8), n):
        pre = "#pragma optimization_level 1\n" + "".join("#pragma %s on\n" % OPTS[c] for c in combo)
        f = F.replace("#pragma optimization_level 1\n", pre)
        REPL["".join("PCLDISXH"[c] for c in combo) or "none"] = [(FN, HEAD + CALL1 + TAIL + f)]
