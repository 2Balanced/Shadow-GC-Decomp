"""cftcnv wave 61 (C5): fn_804091B4's three pairs retail keeps unforwarded (extrwi r9 + slwi r18;
clrlwi r15 + slwi r17, r15; clrlwi r23 + slwi r17, r23) with a block boundary between each pair
(an empty constant loop between two asm statements, W61C5c)."""
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_804091B4"]
I = "                "
def cut(before, after, loop="            for (k = 0; k < 1; k++) {}\n"):
    return (I + before + "\n" + I + after + "\n", I + before + "\n            }\n" + loop + "            asm {\n" + I + after + "\n")
K = ("    Sint32 bw, bh, y, x, skip;\n    Uint32 ypw, cpw;\n    ut = tbl", "    Sint32 bw, bh, y, x, skip, k;\n    Uint32 ypw, cpw;\n    ut = tbl")
A = cut("extrwi r9, r16, 8, 8", "slwi r18, r9, 4")
B132 = cut("clrlwi r23, r22, 24", "lfs f10, 0xc(r21)")
B139 = cut("lfsx f4, tbl, r18", "slwi r17, r23, 4")
REPL = {"base": [], "a": [K, A], "a_b132": [K, A, B132], "a_b139": [K, A, B139]}
# retail adds the cpw * 2 step as the first operand (add r29, r9, r11: pv1 = step + v)
FLIP = ("        pv1 = v + cpw;\n        pu1 = u + cpw;\n", "        pv1 = cpw + v;\n        pu1 = cpw + u;\n")
FLIPI = ("        pv1 = v + cpw;\n        pu1 = u + cpw;\n", "        pv1 = &v[cpw];\n        pu1 = &u[cpw];\n")
REPL["flip"] = [FLIP]
REPL["a_b139_flip"] = [K, A, B139, FLIP]
REPL["flipi"] = [FLIPI]
# Results (rows of fn_804091B4, pprobe; base 133): a 139, a_b132 137, a_b139 137, flip 133,
# a_b139_flip 137, flipi 133.  The peephole is off here, so the pairs are not merged anyway.
