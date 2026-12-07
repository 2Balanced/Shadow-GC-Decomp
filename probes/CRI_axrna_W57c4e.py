# Wave 57 (C4): fn_803CEA60 (create): the expanded pan setters. Retail folds MIN(pan, 15) but keeps
# MAX(pan, -15) as a select whose operands are literals (case 0: the branch-free `c ? 0 : b` select;
# case 15: the arm's li turned into mr by the pcode CSE), so the constant reached MAX after the last
# folding. Context probes: which parts of the function before the setters change the folding.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
A = "    fn_803CDB70(hn, lbl_805C1CC0);\n"
B = "    axrna_set_src_type(hn, lbl_80568F78);\n    hn->src_set = 0;\n"
C = "    fn_803CDD00(hn, 48000);\n"
D = "    fn_803CDB90(hn, 16);\n"
for s in (A, B, C, D):
    assert SRC.count(s) == 1, s
PAN = "        fn_803CDBA0(hn, 0, -15);\n        fn_803CDBA0(hn, 1, 15);\n    } else {\n        fn_803CDBA0(hn, 0, 0);\n"
assert SRC.count(PAN) == 1
REPL = {
    "base": [],
    "noA": [(A, "")],
    "noB": [(B, "")],
    "noC": [(C, "")],
    "noD": [(D, "")],
    "noABCD": [(A, ""), (B, ""), (C, ""), (D, "")],
}
SCORE = ["fn_803CEA60"]
