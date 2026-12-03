"""Wave 50 (R1): fn_8049B350 (W50g e_i: index copied before the test, walk counted by `i`): the
output read without the `out` local (colsim: it must be numbered above the walk's counter)."""
SCORE = ["fn_8049B350"]
exec(open("probes/RenderWare_RwPowerPipe_W50g.py").read().split("ids = {")[0])
BASE = [P, (IDX, "        diff = node - pipeline->nodes;\n        index = diff;\n        if ((RwUInt32)diff < pipeline->numNodes - 1) {\n"), (OUT, walk("i"))]
W = walk("i")
INNER = ("                    out = pipeline->nodes[i].outputs[j];\n                    if (out >= index) {\n                        if (index == out) {\n                            pipeline->nodes[i].outputs[j] = (RwUInt32)-1;\n                        } else {\n                            pipeline->nodes[i].outputs[j] = out - 1;\n                        }\n")
O = "pipeline->nodes[i].outputs[j]"
REPL = {
 "base": BASE,
 "f1": BASE + [(INNER, "                    if (%s >= index) {\n                        if (index == %s) {\n                            %s = (RwUInt32)-1;\n                        } else {\n                            %s = %s - 1;\n                        }\n" % (O, O, O, O, O))],
 "f2": BASE + [(INNER, "                    if (%s >= index) {\n                        if (index == %s) {\n                            %s = (RwUInt32)-1;\n                        } else {\n                            %s--;\n                        }\n" % (O, O, O, O))],
 "f3": BASE + [(INNER, "                    if (%s >= index) {\n                        if (%s == index) {\n                            %s = (RwUInt32)-1;\n                        } else {\n                            %s -= 1;\n                        }\n" % (O, O, O, O))],
 "blk": BASE + [(INNER, "                    RwUInt32 out2 = %s;\n                    if (out2 >= index) {\n                        if (index == out2) {\n                            %s = (RwUInt32)-1;\n                        } else {\n                            %s = out2 - 1;\n                        }\n" % (O, O, O))],
}
