exec(open("probes/CRI_sfd_hn_C4f.py").read())
FH = "void fn_803FB090(SfdHn *hn) {\n    s32 st"
orders = {"c0end": (C1, C2, C3, C4, C0, C5, C6, D), "c0last": (C1, C2, C3, C4, C5, C6, D, C0), "c0d_end": (C1, C2, C3, C4, C5, C6, "    default:\n    case 0:\n        n = hn->f_0048;\n        break;\n")}
REPL = {}
for on, parts in orders.items():
    for p in ["", "opt_propagation off", "opt_common_subs off", "opt_lifetimes off", "opt_dead_assignments off", "opt_pointer_analysis on", "opt_loop_invariants off"]:
        r = S(*parts)
        if p:
            r = r + [(FH, "#pragma " + p + "\n" + FH)]
        REPL[on + "_" + (p.split()[0] if p else "none")] = r
