"""Wave 59 (C3): fn_803C4ADC: a use of histL/histR that add propagation cannot fold (wave 57 C5:
all or nothing; a compare, an add, a shift or a move keeps the pointer as a variable), made dead
so it emits nothing: kept until the allocator by opt_dead_assignments off (and opt_lifetimes off
for a dead carry writer, wave 58 C5), which deletes it."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
END = "    histR[1] = s2R;\n"
REPL = {"base": [(OFN, OFN)]}
def V(f, pr=("opt_dead_assignments",)):
    pre = "".join("#pragma %s off\n" % p for p in pr)
    post = "".join("#pragma %s reset\n" % p for p in pr)
    return [(OFN, pre + f + post)]
DA = ("opt_dead_assignments",)
DL = ("opt_dead_assignments", "opt_lifetimes")
for tag, st in (("sh", "    histL = (s16 *)((s32)histL >> 1);\n    histR = (s16 *)((s32)histR >> 1);\n"),
                ("shL", "    histL = (s16 *)((s32)histL >> 1);\n"),
                ("add", "    histL = histL + nblk;\n    histR = histR + nblk;\n"),
                ("mul", "    histL = (s16 *)((s32)histL * 3);\n    histR = (s16 *)((s32)histR * 3);\n")):
    REPL[tag + "_da"] = V(OFN.replace(END, END + st), DA)
    REPL[tag + "_dl"] = V(OFN.replace(END, END + st), DL)
# a dead local fed from the pointers
DECL = "    s32 dL;\n"
REPL["xsh_da"] = V(OFN.replace(DECL, DECL + "    s32 x;\n").replace(END, END + "    x = (s32)histL >> 1;\n    x = (s32)histR >> 2;\n"), DA)
REPL["xsh_dl"] = V(OFN.replace(DECL, DECL + "    s32 x;\n").replace(END, END + "    x = (s32)histL >> 1;\n    x = (s32)histR >> 2;\n"), DL)
DNP = ("opt_dead_assignments", "opt_propagation")
for tag, st in (("sh", "    histL = (s16 *)((s32)histL >> 1);\n    histR = (s16 *)((s32)histR >> 1);\n"),
                ("mul", "    histL = (s16 *)((s32)histL * 3);\n    histR = (s16 *)((s32)histR * 3);\n")):
    REPL[tag + "_dnp"] = V(OFN.replace(END, END + st), DNP)
