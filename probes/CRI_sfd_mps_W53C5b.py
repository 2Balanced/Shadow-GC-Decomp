SCORE = ["fn_803F21C4"]
OLD = open("src/CRI/sfd_mps.c", encoding="utf-8").read().replace("\r\n", "\n")
P0 = "#pragma opt_common_subs off\ns32 fn_803F21C4("
R0 = "s32 ok;\n    return ok;\n}\n#pragma opt_common_subs reset\n"
REPL = {"base": []}
for nm, pr in [("prop", "opt_propagation"), ("life", "opt_lifetimes"), ("dead", "opt_dead_assignments"), ("li", "opt_loop_invariants")]:
    REPL[nm] = [(P0, "#pragma %s off\n" % pr + P0), ("}\n#pragma opt_common_subs reset\n", "}\n#pragma opt_common_subs reset\n#pragma %s reset\n" % pr)]
    REPL[nm + "_nocs"] = [(P0, "#pragma %s off\ns32 fn_803F21C4(" % pr), ("}\n#pragma opt_common_subs reset\n", "}\n#pragma %s reset\n" % pr)]
REPL["nocs"] = [(P0, "s32 fn_803F21C4("), ("}\n#pragma opt_common_subs reset\n", "}\n")]
