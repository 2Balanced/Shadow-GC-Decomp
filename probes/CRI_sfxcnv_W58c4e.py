# Wave 58 (C4): fn_803CFF44's handle/destination swap: call results of ExecCnvByCbFunc kept in a
# register copy (coalesced into r3, so never pushed): conversions and kept results.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
SW = "        switch (fn_803CFA34(hn)) {\n"
D2C = "    if (fn_803D102C() == 1) {\n        ret = 0;\n"
A24 = "    if (fn_803CFA24(hn) == 1) {\n"
SUD = "fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0"
DECL = "    CftPrm prm;\n    int ret;\n"
for s in (SW, D2C, A24, SUD, DECL):
    assert SRC.count(s) == 1, s
REPL = {"base": []}
REPL["sw_long"] = [(SW, "        switch ((long)fn_803CFA34(hn)) {\n")]
REPL["sw_var"] = [(DECL, DECL + "    int r;\n"), (SW, "        r = fn_803CFA34(hn);\n        switch (r) {\n")]
REPL["sw_lvar"] = [(DECL, DECL + "    long r;\n"), (SW, "        r = fn_803CFA34(hn);\n        switch (r) {\n")]
REPL["sw_svar"] = [(DECL, DECL + "    signed char r;\n"), (SW, "        r = fn_803CFA34(hn);\n        switch (r) {\n")]
REPL["d2c_long"] = [(D2C, "    if ((long)fn_803D102C() == 1) {\n        ret = 0;\n")]
REPL["a24_long"] = [(A24, "    if ((long)fn_803CFA24(hn) == 1) {\n")]
REPL["sud_long"] = [(SUD, "(long)fn_803CF8DC(frm->sud, frm->sud_size) == 1 && (long)fn_803CFA2C(hn) == 0")]
REPL["all_long"] = REPL["sw_long"] + REPL["d2c_long"] + REPL["a24_long"] + REPL["sud_long"]
REPL["sw_uns"] = [(SW, "        switch ((unsigned long)fn_803CFA34(hn)) {\n")]
SCORE = ["fn_803CFF44"]
