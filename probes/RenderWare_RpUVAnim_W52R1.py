"""Wave 52 (R1), RpUVAnim fn_80453E24: walked-pointer and inline-loop forms of the mask loop."""
import os
SCORE = ["fn_80453E24"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpUVAnim.c"), encoding="utf-8").read()
LOOP = """    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            mask |= 1 << i;
            size += 0x20;
        }
    }
"""
D = "    u32 i;\n"
V = {
 "tc1": ("    u32 i;\n    u32 *p = slots + 2;\n    u32 *tc;\n",
         "    for (i = 0; i < 8; i++) {\n        tc = p++;\n        if (*tc != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n    }\n"),
 "tc2": ("    u32 i;\n    u32 *p = slots;\n    u32 *tc;\n",
         "    for (i = 0; i < 8; i++) {\n        tc = p++;\n        if (tc[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n    }\n"),
 "tc3": ("    u32 i;\n    u32 *p = slots;\n",
         "    for (i = 0; i < 8; i++) {\n        u32 *tc = p++;\n        if (tc[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n    }\n"),
 "tc4": ("    u32 i;\n    u32 *p = slots;\n",
         "    for (i = 0; i < 8; i++) {\n        u32 tc = p[2];\n        p++;\n        if (tc != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n    }\n"),
 "tc5": ("    u32 i;\n    u32 *p = slots;\n",
         "    for (i = 0; i < 8; i++, p++) {\n        u32 *tc = p;\n        if (tc[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n    }\n"),
 "tc6": ("    u32 i;\n    const u32 *p = slots;\n",
         "    for (i = 0; i < 8; i++) {\n        const u32 *tc = p++;\n        if (tc[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n    }\n"),
 "tc7": ("    u32 i;\n    u32 *p = slots;\n",
         "    for (i = 0; i < 8; i++) {\n        if ((p++)[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n    }\n"),
 "tc8": ("    u32 i;\n    u32 *p = slots;\n",
         "    for (i = 0; i < 8; i++) {\n        if (p[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n        p++;\n    }\n"),
}
REPL = {}
for k, (d, l) in V.items():
    REPL[k] = [(D + "\n    for (i = 0; i < 8; i++) {\n        if (slots[2 + i]", d + "\n    for (i = 0; i < 8; i++) {\n        if (slots[2 + i]"), (LOOP, l)]
# inline loop with its own counter
INL = """static inline void UVAnimMask(u32 *slots, u32 *mask, u32 *size) {
    u32 i;
    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            *mask |= 1 << i;
            *size += 0x20;
        }
    }
}

void *fn_80453E24(void *stream, u32 length, u8 *object)
{"""
SIG = "void *fn_80453E24(void *stream, u32 length, u8 *object)\n{"
REPL["inl1"] = [(SIG, INL), (LOOP, "    UVAnimMask(slots, &mask, &size);\n")]
INL2 = INL.replace("    u32 i;\n    for (i = 0; i < 8; i++) {\n        if (slots[2 + i] != 0) {", "    u32 i;\n    for (i = 0; i < 8; i++) {\n        u32 *tc = slots++;\n        if (tc[2] != 0) {")
REPL["inl2"] = [(SIG, INL2), (LOOP, "    UVAnimMask(slots, &mask, &size);\n")]
