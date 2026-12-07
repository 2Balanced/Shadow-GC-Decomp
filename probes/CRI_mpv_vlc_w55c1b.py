import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from CRI_mpv_vlc_w55c1a import blk, OLD
A280 = "        lbl_805CA8F0 = work + 0x280;\n"
FN = "void fn_803DE34C(u8 *work) {\n"
D = [(FN, FN + "    u8 *p;\n")]
plain = blk(lambda k, o: "work + 0x%X" % o)
rel = blk(lambda k, o: "p - 0x%X" % k)
def ind(s): return "".join("    " + l + "\n" for l in s.splitlines())
REPL = {
 "dw0": [(OLD, "        do {\n" + ind(plain) + "        } while (0);\n")],
 "dw1": D + [(A280, A280 + "        p = work + 0x300;\n"), (OLD, "        do {\n" + ind(rel) + "        } while (0);\n")],
 "dw2": D + [(A280, "        p = work + 0x300;\n" + A280), (OLD, "        do {\n" + ind(rel) + "        } while (0);\n")],
 "dw3": D + [(OLD, "        p = work + 0x300;\n        do {\n" + ind(rel) + "        } while (0);\n")],
 "ff1": D + [(OLD, "        p = work + 0x300;\n        for (;;) {\n" + ind(rel) + "            break;\n        }\n")],
 "dw4": D + [(OLD, "        p = work + 0x300;\n        do {\n" + ind(rel) + "        } while (p == NULL);\n")],
}
SCORE = ["fn_803DE34C"]
