"""cftcnv wave 59 (C5): fn_804091B4 with the GQR save in C (W59C5z c_c) and retail's skip * 16 value."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_cftcnv_W59C5z as Z
SCORE = ["fn_804091B4"]
SK = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;\n    u = dst->f04;\n"
SK16 = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n    u = dst->f04;\n"
STEP = "        out0 += skip * 16;\n        out1 += skip * 16;\n    }\n    g2 = lbl_805DEFA0;\n"
STEP1 = "        out0 += skip;\n        out1 += skip;\n    }\n    g2 = lbl_805DEFA0;\n"
REPL = {"base": [], "c_c": Z.REPL["c_c"]}
REPL["c_c_sk"] = Z.REPL["c_c"] + [(SK, SK16), (STEP, STEP1)]
REPL["c_c_gtop"] = [(Z.A1, Z.A1_C), (Z.A2, Z.A2_C), (Z.D, "    register Sint32 zero;\n    Sint32 bw, bh, y, x, skip;\n"), ("    register Uint32 *out0;\n", "    register Uint32 g, q, g2;\n    register Uint32 *out0;\n")]
REPL["c_c_gtop_sk"] = REPL["c_c_gtop"] + [(SK, SK16), (STEP, STEP1)]
