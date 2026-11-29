"""Wave 42, RenderWare/RpDMorph.c: fn_80443A74, the vector loops as an inline helper."""
import os
SCORE = ["fn_80443A74"]
NL = chr(10)
VBLK = '                if (target->m_flags & 2) {\n                    u32 run;\n                    u32 point = 0;\n                    u32 k = 0;\n                    for (run = 0; run < target->m_runsSize; run++) {\n                        u8 code = target->m_runs[run];\n                        if (code & 0x80) {\n                            u8 j;\n                            for (j = 0; j < (target->m_runs[run] & 0x7F); j++) {\n                                vertices[point].x += delta * deltaVertices[k].x;\n                                vertices[point].y += delta * deltaVertices[k].y;\n                                vertices[point].z += delta * deltaVertices[k].z;\n                                point++;\n                                k++;\n                            }\n                        } else {\n                            point += code & 0x7F;\n                        }\n                    }\n                }\n                if (target->m_flags & 0x10) {\n'  # the source snapshot this table was written against
VBLK = VBLK[:VBLK.rindex("                if (target->m_flags & 0x10) {")]
HELP = 'static inline void R1DMorphAddVectors(R1V3d *points, R1V3d *deltas, R1DMorphTarget *target,\n                                      float delta) {\n    u32 run;\n    u32 point;\n    u32 k = 0;\n    for (run = 0, point = 0; run < target->m_runsSize; run++) {\n        u8 code = target->m_runs[run];\n        if (code & 0x80) {\n            u8 j;\n            for (j = 0; j < (target->m_runs[run] & 0x7F); j++) {\n                points[point].x += delta * deltas[k].x;\n                points[point].y += delta * deltas[k].y;\n                points[point].z += delta * deltas[k].z;\n                point++;\n                k++;\n            }\n        } else {\n            point += code & 0x7F;\n        }\n    }\n}\n'  # the source snapshot this table was written against
VCALL = "                if (target->m_flags & 2) {" + NL + "                    R1DMorphAddVectors(vertices, deltaVertices, target, delta);" + NL + "                }" + NL
D0 = "    u32 run;" + NL + "    u32 point = 0;" + NL + "    u32 k = 0;" + NL + "    for (run = 0; run < target->m_runsSize; run++) {" + NL
def hv(d):
    return [(HELP, HELP.replace(D0, d))]
DA = "    u32 run;" + NL + "    u32 point;" + NL + "    u32 k = 0;" + NL + "    for (run = 0, point = 0; run < target->m_runsSize; run++) {" + NL
DB = "    u32 point;" + NL + "    u32 run;" + NL + "    u32 k = 0;" + NL + "    for (run = 0, point = 0; run < target->m_runsSize; run++) {" + NL
DC = "    u32 run = 0;" + NL + "    u32 point = 0;" + NL + "    u32 k = 0;" + NL + "    for (; run < target->m_runsSize; run++) {" + NL
DD = "    u32 k = 0;" + NL + "    u32 run;" + NL + "    u32 point;" + NL + "    for (run = 0, point = 0; run < target->m_runsSize; run++) {" + NL
REPL = {
    "base": [],
    "vinl": [(VBLK, VCALL)],
}
for n, d in (("A", DA), ("B", DB), ("C", DC), ("D", DD)):
    REPL[n] = hv(d)
    REPL["vinl" + n] = [(VBLK, VCALL)] + hv(d)
