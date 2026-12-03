"""Wave 52 (R4): fn_80443A74, the normal loop as an inline with an indexed delta (W52R4c's
0x10_prun, right instructions): parameter orders and counter declaration orders."""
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
                normals[point].x += delta * deltaNormals[k].x;
                normals[point].y += delta * deltaNormals[k].y;
                normals[point].z += delta * deltaNormals[k].z;
                point++;
                k++;
            }
        } else {
            point += code & 0x7F;
        }
    }
"""
PS = {"n": "R1V3d *normals", "d": "R1V3d *deltaNormals", "t": "R1DMorphTarget *target", "f": "float delta"}
AS = {"n": "normals", "d": "deltaNormals", "t": "target", "f": "delta"}
DI = {"r": "    u32 run = 0;\n", "p": "    u32 point = run;\n", "k": "    u32 k = 0;\n"}
REPL = {"cur": []}
for pp in itertools.permutations("ndtf"):
    for dp in itertools.permutations("rpk"):
        if dp.index("r") > dp.index("p"):
            continue
        fn = "static inline void DMorphRunsN(%s) {\n%s%s}\n\n" % (", ".join(PS[c] for c in pp), "".join(DI[c] for c in dp), BODY)
        REPL["%s_%s" % ("".join(pp), "".join(dp))] = [(FN, fn + FN.replace(BLK, CALL % ", ".join(AS[c] for c in pp)))]
