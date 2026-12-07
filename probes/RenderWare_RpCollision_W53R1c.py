"""Wave 53 (R1): fn_80441188 on R1SplitAxis (40 rows): retail copies the line into the tree
iterator reading the delta through the hoisted &sectors.line.delta (r25)."""
SCORE = ["fn_80441188"]
CP = "            leaves.line = sectors.line;\n"
F = ["start", "delta", "recip", "epsilon"]
REPL = {
 "fields": [(CP, "".join("            leaves.line.%s = sectors.line.%s;\n" % (f, f) for f in F))],
 "dptr": [(CP, "            leaves.line.start = sectors.line.start;\n            leaves.line.delta = *(R1V3d *)((u8 *)&sectors.line.delta + 0);\n            leaves.line.recip = sectors.line.recip;\n            leaves.line.epsilon = sectors.line.epsilon;\n")],
 "comp": [(CP, "".join("            leaves.line.%s.%s = sectors.line.%s.%s;\n" % (f, c, f, c) for f in F for c in "xyz"))],
}
