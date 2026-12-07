# Wave 57 (C4): fn_803CFF44: an argument read into a local in the call's own block (a node coalesced
# into the argument register, live with hn, frm and dst: one more neighbour each per expansion).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
UDH = "static inline int sfxcnv_IsUpDown(SfxHn *hn, SfxFrm *frm) {\n    int ret;\n"
UD1 = "            if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {\n                ret = 1;\n            }\n"
assert SRC.count(UD1) == 1 and SRC.count(UDH) == 1
REPL = {
    "size_blk": [(UD1, """            if (frm->sud != 0) {
                int size = frm->sud_size;
                if (fn_803CF8DC(frm->sud, size) == 1 && fn_803CFA2C(hn) == 0) {
                    ret = 1;
                }
            }
""")],
    "size_fn": [(UDH, UDH + "    int size;\n"), (UD1, """            if (frm->sud != 0) {
                size = frm->sud_size;
                if (fn_803CF8DC(frm->sud, size) == 1 && fn_803CFA2C(hn) == 0) {
                    ret = 1;
                }
            }
""")],
    "sud_size": [(UDH, UDH + "    void *sud;\n    int size;\n"), (UD1, """            if (frm->sud != 0) {
                sud = frm->sud;
                size = frm->sud_size;
                if (fn_803CF8DC(sud, size) == 1 && fn_803CFA2C(hn) == 0) {
                    ret = 1;
                }
            }
""")],
}
SCORE = ["fn_803CFF44"]
