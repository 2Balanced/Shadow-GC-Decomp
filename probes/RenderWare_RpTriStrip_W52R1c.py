"""Wave 52 (R1), RpTriStrip fn_8045D3A8: the strip as a copy of a renamed parameter (a later node),
with and without propagation off."""
SCORE = ["fn_8045D3A8"]
SIG = "u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge,"
D = "    u32 count = 0;\n    TriStripEdge *alternate = NULL;\n    while (edge != NULL) {\n"
REPL = {}
for k, (sig, d) in {
  "top": ("u32 fn_8045D3A8(TriStripList *list, TriStripEdge *edge,", "    TriStripList *strip;\n    u32 count = 0;\n    TriStripEdge *alternate = NULL;\n    strip = list;\n    while (edge != NULL) {\n"),
  "inloop": ("u32 fn_8045D3A8(TriStripList *list, TriStripEdge *edge,", "    u32 count = 0;\n    TriStripEdge *alternate = NULL;\n    while (edge != NULL) {\n        TriStripList *strip = list;\n"),
  "last": ("u32 fn_8045D3A8(TriStripList *list, TriStripEdge *edge,", "    u32 count = 0;\n    TriStripEdge *alternate = NULL;\n    TriStripList *strip = list;\n    while (edge != NULL) {\n"),
}.items():
    REPL[k] = [(SIG, sig), (D, d)]
    REPL[k + "_np"] = [(SIG, "#pragma opt_propagation off\n" + sig), (D, d), ("    return count;\n}\n\n/* Builds the strips", "    return count;\n}\n#pragma opt_propagation reset\n\n/* Builds the strips")]
