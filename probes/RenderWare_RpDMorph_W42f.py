"""Wave 42, RenderWare/RpDMorph.c: fn_80443A74, the vector helper's parameter and local order."""
import os, itertools
SCORE = ["fn_80443A74"]
NL = chr(10)
HELP = 'static inline void R1DMorphAddVectors(R1V3d *points, R1V3d *deltas, R1DMorphTarget *target,\n                                      float delta) {\n    u32 run;\n    u32 point;\n    u32 k = 0;\n    for (run = 0, point = 0; run < target->m_runsSize; run++) {\n        u8 code = target->m_runs[run];\n        if (code & 0x80) {\n            u8 j;\n            for (j = 0; j < (target->m_runs[run] & 0x7F); j++) {\n                points[point].x += delta * deltas[k].x;\n                points[point].y += delta * deltas[k].y;\n                points[point].z += delta * deltas[k].z;\n                point++;\n                k++;\n            }\n        } else {\n            point += code & 0x7F;\n        }\n    }\n}\n'  # the source snapshot this table was written against
SIG = ("static inline void R1DMorphAddVectors(R1V3d *points, R1V3d *deltas, R1DMorphTarget *target," + NL +
       "                                      float delta) {" + NL)
CALL = "R1DMorphAddVectors(normals, deltaNormals, target, delta);"
P = {"p": ("R1V3d *points", "normals"), "d": ("R1V3d *deltas", "deltaNormals"), "t": ("R1DMorphTarget *target", "target"), "f": ("float delta", "delta")}
DECL = "    u32 run;" + NL + "    u32 point;" + NL + "    u32 k = 0;" + NL
L = {"r": "    u32 run;" + NL, "p": "    u32 point;" + NL, "k": "    u32 k = 0;" + NL}
REPL = {"base": []}
for po in ["tpdf", "pdtf", "tdpf", "dptf", "ptdf", "fpdt", "tfpd"]:
    for lo in ["rpk", "kpr", "prk", "rkp"]:
        sig = "static inline void R1DMorphAddVectors(" + ", ".join(P[c][0] for c in po) + ") {" + NL
        call = "R1DMorphAddVectors(" + ", ".join(P[c][1] for c in po) + ");"
        h = HELP.replace(SIG, sig).replace(DECL, "".join(L[c] for c in lo))
        REPL[po + "_" + lo] = [(HELP, h), (CALL, call)]
