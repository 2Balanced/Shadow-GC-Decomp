"""Wave 45 (w2): fn_804A6CDC / fn_804A6E34 (strip triangle vertices): retail gives v1 r11 and
v2 r12 everywhere; declaration orders and spellings of the copies."""
SCORE = ["fn_804A6CDC"]
D8 = "    u32 v0 = INDEX(i);\n    u8 v2;\n    u8 v1;\n"
REPL = {"base": [],
        "v1v2": [(D8, "    u32 v0 = INDEX(i);\n    u8 v1;\n    u8 v2;\n")],
        "v1v2_0": [(D8, "    u8 v1;\n    u8 v2;\n    u32 v0 = INDEX(i);\n")],
        "v2v1_0": [(D8, "    u8 v2;\n    u8 v1;\n    u32 v0 = INDEX(i);\n")],
        "v1v2_u32": [(D8, "    u32 v0 = INDEX(i);\n    u32 v1;\n    u32 v2;\n")],
        "v2v1_u32": [(D8, "    u32 v0 = INDEX(i);\n    u32 v2;\n    u32 v1;\n")],
        }
SW = "            u8 swap = v1;\n            v1 = v2;\n            v2 = swap;\n"
SW2 = "            u8 swap = v2;\n            v2 = v1;\n            v1 = swap;\n"
NX = "                v1 = v2;\n                v2 = next;\n"
NX2 = "                v2 = next;\n                v1 = v2;\n"
for k, v in list(REPL.items()):
    if k.endswith("u32"):
        continue
    REPL[k + "_sw2"] = v + [(SW, SW2)]
REPL["sw2_nx"] = [(SW, SW2), ("                v1 = v2;\n                v2 = next;\n", "                u8 t = v2;\n                v2 = next;\n                v1 = t;\n")]
NEXTB = """            u8 next = INDEX(i + 1);
            if (v0 == next) {"""
REPL["nonext"] = [(NEXTB, "            if (v0 == INDEX(i + 1)) {"), (NX, "                v1 = v2;\n                v2 = INDEX(i + 1);\n")]
REPL["nonext_v1v2"] = REPL["nonext"] + [(D8, "    u32 v0 = INDEX(i);\n    u8 v1;\n    u8 v2;\n")]
REPL["u8v0"] = [(D8, "    u8 v0 = INDEX(i);\n    u8 v2;\n    u8 v1;\n")]
REPL["u8v0_nonext"] = REPL["nonext"] + [(D8, "    u8 v0 = INDEX(i);\n    u8 v2;\n    u8 v1;\n")]
REPL["u32next"] = [(NEXTB, "            u32 next = INDEX(i + 1);\n            if (v0 == next) {")]
CND = "        if (v2 == v1) {\n"
for k in ("base", "v1v2", "v1v2_0", "v2v1_0", "nonext"):
    REPL[k + "_c12"] = REPL[k] + [(CND, "        if (v1 == v2) {\n")]
    REPL[k + "_c12sw2"] = REPL[k] + [(CND, "        if (v1 == v2) {\n"), (SW, SW2)]
INNER = """                v1 = INDEX(i + 2);
                i++;
                if (v0 == v1) {
                    v1 = INDEX(i + 2);
                    i++;
                }
                v2 = INDEX(i + 2);
"""
INN = {"A": """                i++;
                v1 = INDEX(i + 1);
                if (v0 == v1) {
                    i++;
                    v1 = INDEX(i + 1);
                }
                v2 = INDEX(i + 2);
""", "B": """                v1 = INDEX(++i + 1);
                if (v0 == v1) {
                    v1 = INDEX(++i + 1);
                }
                v2 = INDEX(i + 2);
""", "C": """                v1 = INDEX(i + 2);
                i++;
                if (v1 == v0) {
                    v1 = INDEX(i + 2);
                    i++;
                }
                v2 = INDEX(i + 2);
""", "D": """                i++;
                v1 = INDEX(i + 1);
                if (v0 == v1) {
                    v1 = INDEX(i + 2);
                    i++;
                }
                v2 = INDEX(i + 2);
""", "E": """                v1 = INDEX(i + 2);
                if (v0 == v1) {
                    v1 = INDEX(i + 3);
                    i++;
                }
                i++;
                v2 = INDEX(i + 2);
"""}
for k, v in INN.items():
    REPL["inn" + k] = [(INNER, v)]
    REPL["inn" + k + "_c12"] = [(INNER, v), (CND, "        if (v1 == v2) {\n")]
