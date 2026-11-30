"""Wave 44, RenderWare/RpUVAnim: fn_80453E24 (stream write). Retail's mask loop is unrolled by four
under a count of two, each copy stepping the counter and the slot pointer; GC/2.7 folds the
pointer steps at level 2 and above, so the loop is written out at optimization level 1."""
import os
SCORE = ["fn_80453E24"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpUVAnim.c"), encoding="utf-8").read()
SIG = "void *fn_80453E24(void *stream, u32 length, u8 *object)\n{"
_a = _src.index(SIG); _e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
LOOP = """    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            mask |= 1 << i;
            size += 0x20;
        }
    }
"""
assert LOOP in FN
def lvl(f, n=1):
    return "#pragma push\n#pragma optimization_level %d\n" % n + f + "#pragma pop\n"
COPY = "        if (entry[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n        i++;\n        entry++;\n"
COPY2 = "        if (entry[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n        entry++;\n        i++;\n"
def hand(loop, copy=COPY, decl="    u32 *entry = slots;\n    s32 n;\n"):
    return FN.replace("    u32 i;\n", "    u32 i;\n" + decl).replace(LOOP, loop % {"c": copy * 4})
REPL = {"cur": [], "O1": [(FN, lvl(FN))]}
L = {
    "dowhile": "    i = 0;\n    n = 2;\n    do {\n%(c)s    } while (--n != 0);\n",
    "for_dn": "    i = 0;\n    for (n = 2; n != 0; n--) {\n%(c)s    }\n",
    "for_gt": "    i = 0;\n    for (n = 2; n > 0; n--) {\n%(c)s    }\n",
    "for_up": "    i = 0;\n    for (n = 0; n < 2; n++) {\n%(c)s    }\n",
    "while": "    i = 0;\n    n = 2;\n    while (n-- != 0) {\n%(c)s    }\n",
}
for k, l in L.items():
    for lv in (1, 4):
        REPL["%s_O%d" % (k, lv)] = [(FN, lvl(hand(l), lv))]
        REPL["%s_b_O%d" % (k, lv)] = [(FN, lvl(hand(l, COPY2), lv))]
# the slot pointer as a second induction variable of the counted loop (GC/2.7 unrolls it itself)
BODY = "        if (entry[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n"
def own(loop, decl="    u32 *entry = slots;\n"):
    return FN.replace("    u32 i;\n", "    u32 i;\n" + decl).replace(LOOP, loop)
U = {
    "comma": "    for (i = 0; i < 8; i++, entry++) {\n" + BODY + "    }\n",
    "comma_rev": "    for (i = 0; i < 8; entry++, i++) {\n" + BODY + "    }\n",
    "inbody": "    for (i = 0; i < 8; i++) {\n" + BODY + "        entry++;\n    }\n",
    "while": "    i = 0;\n    while (i < 8) {\n" + BODY + "        entry++;\n        i++;\n    }\n",
    "while_rev": "    i = 0;\n    while (i < 8) {\n" + BODY + "        i++;\n        entry++;\n    }\n",
    "do": "    i = 0;\n    do {\n" + BODY + "        entry++;\n        i++;\n    } while (i < 8);\n",
    "ptrcmp": "    for (i = 0; entry < slots + 8; i++, entry++) {\n" + BODY + "    }\n",
    "star": "    for (i = 0; i < 8; i++) {\n" + BODY.replace("entry[2] != 0", "*anim++ != 0") + "    }\n",
}
for k, l in U.items():
    d = "    u32 *anim = slots + 2;\n" if k == "star" else "    u32 *entry = slots;\n"
    REPL["u_" + k] = [(FN, own(l, d))]
    REPL["u_%s_sr" % k] = [(FN, "#pragma opt_strength_reduction off\n" + own(l, d) + "#pragma opt_strength_reduction reset\n")]
    REPL["u_%s_prop" % k] = [(FN, "#pragma opt_propagation off\n" + own(l, d) + "#pragma opt_propagation reset\n")]
# the slot address as an integer induction variable
IB = "        if (*(u32 *)(addr + 8) != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n"
IU = {
    "int_comma": ("    u32 addr = (u32)slots;\n", "    for (i = 0; i < 8; i++, addr += 4) {\n" + IB + "    }\n"),
    "int_inbody": ("    u32 addr = (u32)slots;\n", "    for (i = 0; i < 8; i++) {\n" + IB + "        addr += 4;\n    }\n"),
    "int_s32": ("    s32 addr = (s32)slots;\n", "    for (i = 0; i < 8; i++) {\n" + IB + "        addr += 4;\n    }\n"),
    "int_off": ("    u32 addr = 0;\n", "    for (i = 0; i < 8; i++) {\n" + IB.replace("(addr + 8)", "((u8 *)slots + addr + 8)") + "        addr += 4;\n    }\n"),
    "u8p": ("    u8 *addr = (u8 *)slots;\n", "    for (i = 0; i < 8; i++) {\n" + IB + "        addr += 4;\n    }\n"),
    "vol": ("    u32 *volatile entry = slots;\n", "    for (i = 0; i < 8; i++) {\n" + BODY + "        entry++;\n    }\n"),
}
for k, (d, l) in IU.items():
    REPL["u_" + k] = [(FN, own(l, d))]
