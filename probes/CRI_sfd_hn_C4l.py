exec(open("probes/CRI_sfd_hn_C4k.py").read())
orders = {"e_def": (E0, C1, C2, C3, C4, E5, E6, ED), "e_nodef": (E0, C1, C2, C3, C4, E5, E6), "nn": (N0, C1, C2, C3, C4, C5, C6, D)}
REPL = {}
for on, parts in orders.items():
    for p in ["opt_propagation off", "opt_common_subs off", "opt_lifetimes off", "opt_dead_assignments off", "opt_loop_invariants off", "opt_strength_reduction off"]:
        REPL[on + "_" + p.split()[0]] = S(*parts) + [(FH, "#pragma " + p + "\n" + FH)]
