"""Wave 53 (agent G5): fn_80023B28, seg reloaded for the cross product."""
SCORE = ["fn_80023B28"]
CRI = "inline void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {\n"
REPL = {"cur": []}
REPL["wa"] = [(CRI, CRI + "    a = a;\n")]
REPL["wa2"] = [(CRI, CRI + "    a = (const RwV3d *)a;\n")]
REPL["wb"] = [(CRI, CRI + "    b = b;\n")]
REPL["wab"] = [(CRI, CRI + "    a = a;\n    b = b;\n")]
REPL["wo"] = [(CRI, CRI + "    out = out;\n")]
REPL["wao"] = [(CRI, CRI + "    a = a;\n    out = out;\n")]
REPL["wall"] = [(CRI, CRI + "    a = a;\n    b = b;\n    out = out;\n")]
