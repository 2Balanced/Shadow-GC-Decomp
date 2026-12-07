# Wave 57 (C4): fn_803CFF44: call results kept in locals (a node coalesced into r3 interferes with
# every value live at the call: hn, frm and dst each get one more neighbour per kept result).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
FLIP0 = "    if (fn_803CFA24(hn) == 1) {\n        dst->plane[0].ptr +="
assert SRC.count(FLIP0) == 1
UD0 = "    if (fn_803D102C() == 1) {\n        ret = 0;\n    } else {\n        switch (fn_803CFA34(hn)) {\n"
assert SRC.count(UD0) == 1
UD1 = "            if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {\n"
assert SRC.count(UD1) == 1
EX = "static inline void sfxcnv_ExecCnvByCbFunc(SfxHn *hn, SfxFrm *frm, CftBuf *dst, int use_tbl) {\n    CftBuf src;\n    CftPrm prm;\n"
UDH = "static inline int sfxcnv_IsUpDown(SfxHn *hn, SfxFrm *frm) {\n    int ret;\n"
REPL = {
    "flip": [(EX, EX + "    int flip;\n"), (FLIP0, "    flip = fn_803CFA24(hn);\n    if (flip == 1) {\n        dst->plane[0].ptr +=")],
    "ud": [(UDH, UDH + "    int ud;\n"), (UD0, "    if (fn_803D102C() == 1) {\n        ret = 0;\n    } else {\n        ud = fn_803CFA34(hn);\n        switch (ud) {\n")],
    "xpt": [(UDH, UDH + "    int x;\n"), (UD0, "    x = fn_803D102C();\n    if (x == 1) {\n        ret = 0;\n    } else {\n        switch (fn_803CFA34(hn)) {\n")],
    "all3": [(EX, EX + "    int flip;\n"), (FLIP0, "    flip = fn_803CFA24(hn);\n    if (flip == 1) {\n        dst->plane[0].ptr +="),
             (UDH, UDH + "    int ud;\n    int x;\n"), (UD0, "    x = fn_803D102C();\n    if (x == 1) {\n        ret = 0;\n    } else {\n        ud = fn_803CFA34(hn);\n        switch (ud) {\n")],
}
SCORE = ["fn_803CFF44"]
