"""Wave 54 (R5): fn_80466194 registers, round 2 - the link walk's compare as the statement macro
too (colsim: its result is wanted among the named locals, between v42 and v43)."""
import itertools
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
W = """                            u8 *a = data + v * linkSize;
                            u8 *b = data + j * linkSize;
                            if (!rwElementEqual(*(u32 *)(other + 4), a, b)) {
                                equal = 0;
                                break;
                            }
"""
assert W in src
F1 = """                        u8 *a = *(u8 **)d + v * size;
                        u8 *b = *(u8 **)d + j * size;
                        s32 same;
"""
assert F1 in src
OUT = "                        s32 equal = 1;\n"
REPL = {}
AB = "                            u8 *a = data + v * linkSize;\n                            u8 *b = data + j * linkSize;\n"
BA = "                            u8 *b = data + j * linkSize;\n                            u8 *a = data + v * linkSize;\n"
TEST = """                            RW_ELEMENT_EQUAL(same2, *(u32 *)(other + 4), a, b)
                            if (!same2) {
                                equal = 0;
                                break;
                            }
"""
S2 = "                            s32 same2;\n"
for ab in ("ab", "ba"):
    pre = AB if ab == "ab" else BA
    REPL["L_after_" + ab] = [(W, pre + S2 + TEST)]
    REPL["L_before_" + ab] = [(W, S2 + pre + TEST)]
    REPL["L_outer_" + ab] = [(W, pre + TEST), (OUT, OUT + "                        s32 same2;\n")]
    REPL["L_outer0_" + ab] = [(W, pre + TEST), (OUT, "                        s32 same2;\n" + OUT)]
    REPL["L_same_" + ab] = [(W, pre + TEST.replace("same2", "same")), (F1, F1.replace("                        s32 same;\n", "")),
                            ("        u32 size;\n", "        u32 size;\n        s32 same;\n")]
for k in list(REPL):
    REPL[k + "_F1ba"] = REPL[k] + [(F1, "                        u8 *b = *(u8 **)d + j * size;\n                        u8 *a = *(u8 **)d + v * size;\n                        s32 same;\n")] if not k.startswith("L_same") else REPL[k]
