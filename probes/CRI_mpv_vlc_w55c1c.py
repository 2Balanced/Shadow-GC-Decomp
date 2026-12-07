import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from CRI_mpv_vlc_w55c1a import blk, OLD
A280 = "        lbl_805CA8F0 = work + 0x280;\n"
C280 = "        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);\n"
FN = "void fn_803DE34C(u8 *work) {\n"
D = [(FN, FN + "    u8 *p;\n")]
rel = blk(lambda k, o: "p - 0x%X" % k)
REPL = {
 "l1": D + [(A280, A280 + "        p = work + 0x300;\n"), (OLD, "tail:\n" + rel)],
 "l2": D + [(A280, "        p = work + 0x300;\n" + A280), (OLD, "tail:\n" + rel)],
 "l3": D + [(A280, "        p = work + 0x300;\nhead:\n" + A280), (OLD, rel)],
 "l4": D + [(A280, A280 + "        p = work + 0x300;\nhead:\n"), (OLD, rel)],
 "l5": D + [(A280 + C280, A280 + C280 + "        p = work + 0x300;\ntail:\n"), (OLD, rel)],
 "l6": D + [(A280, "        p = work + 0x300;\n" + A280), (C280, C280 + "tail:\n"), (OLD, rel)],
}
SCORE = ["fn_803DE34C"]
