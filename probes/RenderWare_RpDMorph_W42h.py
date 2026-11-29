"""Wave 42, RenderWare/RpDMorph.c: fn_80443A74, the vector helper's inner loop shapes."""
import os
SCORE = ["fn_80443A74"]
NL = chr(10)
HELP = 'static inline void R1DMorphAddVectors(R1V3d *points, R1V3d *deltas, R1DMorphTarget *target,\n                                      float delta) {\n    u32 run;\n    u32 point;\n    u32 k = 0;\n    for (run = 0, point = 0; run < target->m_runsSize; run++) {\n        u8 code = target->m_runs[run];\n        if (code & 0x80) {\n            u8 j;\n            for (j = 0; j < (target->m_runs[run] & 0x7F); j++) {\n                points[point].x += delta * deltas[k].x;\n                points[point].y += delta * deltas[k].y;\n                points[point].z += delta * deltas[k].z;\n                point++;\n                k++;\n            }\n        } else {\n            point += code & 0x7F;\n        }\n    }\n}\n'  # the source snapshot this table was written against
H = HELP
def rep(*pairs):
    h = H
    for a, b in pairs:
        assert a in h, a
        h = h.replace(a, b)
    return [(H, h)]
J = "            u8 j;" + NL
REPL = {
    "base": [],
    "jtop": rep((J, ""), ("    u32 k = 0;" + NL, "    u32 k = 0;" + NL + "    u8 j;" + NL)),
    "jtop2": rep((J, ""), ("    u32 run;" + NL, "    u8 j;" + NL + "    u32 run;" + NL)),
    "codetop": rep(("        u8 code = target->m_runs[run];" + NL, "        code = target->m_runs[run];" + NL), ("    u32 run;" + NL, "    u8 code;" + NL + "    u32 run;" + NL)),
    "ptr": rep(("                points[point].x += delta * deltas[k].x;" + NL + "                points[point].y += delta * deltas[k].y;" + NL + "                points[point].z += delta * deltas[k].z;" + NL,
                "                R1V3d *p = &points[point];" + NL + "                R1V3d *d = &deltas[k];" + NL + "                p->x += delta * d->x;" + NL + "                p->y += delta * d->y;" + NL + "                p->z += delta * d->z;" + NL)),
    "ptr2": rep(("                points[point].x += delta * deltas[k].x;" + NL + "                points[point].y += delta * deltas[k].y;" + NL + "                points[point].z += delta * deltas[k].z;" + NL,
                "                R1V3d *d = &deltas[k];" + NL + "                R1V3d *p = &points[point];" + NL + "                p->x += delta * d->x;" + NL + "                p->y += delta * d->y;" + NL + "                p->z += delta * d->z;" + NL)),
}
