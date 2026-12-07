"""Wave 56 (R6): fn_8044DE74 on W56R6g's caller locals - the two mesh loops in the other source order
(the else branch's loop then holds the variables' own numbers)."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6g.py").read())
f0 = REPL["s_cbfksndjp"][0][1]
a = f0.index("    if (node->flags & 0x84) {\n")
m = f0.index("    } else {\n        fn_80497778(1);\n", a)
e = f0.index("    return atomic;\n", m)
T = f0[a + len("    if (node->flags & 0x84) {\n"):m]
E = f0[m + len("    } else {\n"):e - len("    }\n")]
assert f0[e - len("    }\n"):e] == "    }\n"
SW = "    if (!(node->flags & 0x84)) {\n" + E + "    } else {\n" + T + "    }\n"
SW2 = "    if ((node->flags & 0x84) == 0) {\n" + E + "    } else {\n" + T + "    }\n"
f1 = f0[:a] + SW + f0[e:]
f2 = f0[:a] + SW2 + f0[e:]
REPL = {"sw": [(FN, f1)], "sw2": [(FN, f2)]}
