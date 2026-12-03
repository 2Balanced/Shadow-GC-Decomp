"""Wave 52 (R4): fn_80443A74, the normal loop as an inline that walks the delta pointer it is
passed (retail `mr r3,deltas` then `addi r3,r3,12`: a parameter written to), counters' orders."""
import itertools, os
SCORE = ["fn_80443A74"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpDMorph.c"), encoding="utf-8").read().replace("\r\n", "\n")
A = _o.index("R1Atomic *fn_80443A74(R1Atomic *atomic) {")
FN = _o[A:_o.index("\n}\n", A) + 3]
s = FN.index("                if (target->m_flags & 0x10) {\n")
e = FN.index("\n                }\n", s) + len("\n                }\n")
BLK = FN[s:e]
CALL = "                if (target->m_flags & 0x10) {\n                    DMorphRunsN(%s);\n                }\n"
BODY = """    for (; run < target->m_runsSize; run++) {
        u8 code = target->m_runs[run];
        if (code & 0x80) {
            u8 j;
            for (j = 0; j < (target->m_runs[run] & 0x7F); j++) {
                normals[point].x += delta * deltas->x;
                normals[point].y += delta * deltas->y;
                normals[point].z += delta * deltas->z;
                point++;
                deltas++;
            }
        } else {
            point += code & 0x7F;
        }
    }
"""
PS = {"n": "R1V3d *normals", "d": "R1V3d *deltas", "t": "R1DMorphTarget *target", "f": "float delta"}
AS = {"n": "normals", "d": "deltaNormals", "t": "target", "f": "delta"}
REPL = {"cur": []}
for pp in ("ndtf", "dntf", "tndf", "ndft", "tdnf", "dtnf"):
    for init in ("    u32 run = 0;\n    u32 point = run;\n", "    u32 point;\n    u32 run = 0;\n    point = run;\n",
                 "    u32 run;\n    u32 point;\n    run = 0;\n    point = 0;\n", "    u32 point = 0;\n    u32 run = 0;\n"):
        fn = "static inline void DMorphRunsN(%s) {\n%s%s}\n\n" % (", ".join(PS[c] for c in pp), init, BODY)
        REPL["%s_%d" % (pp, len(REPL))] = [(FN, fn + FN.replace(BLK, CALL % ", ".join(AS[c] for c in pp)))]
