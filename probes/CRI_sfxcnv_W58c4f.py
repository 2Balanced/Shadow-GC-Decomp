# Wave 58 (C4): fn_803CFF44's handle/destination swap: the up-down mode (fn_803CFA34's result)
# kept in a local that the front end does not substitute, so the switch tests a copy of r3 that
# is coalesced into r3 (a never-pushed neighbour of hn, frm and dst in every expansion).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
SW = "        switch (fn_803CFA34(hn)) {\n"
D2C = "    if (fn_803D102C() == 1) {\n        ret = 0;\n"
DECL = "    CftPrm prm;\n    int ret;\n"
for s in (SW, D2C, DECL):
    assert SRC.count(s) == 1, s
R = (DECL, DECL + "    int r;\n")
REPL = {}
REPL["void"] = [R, (SW, "        r = fn_803CFA34(hn);\n        (void)r;\n        switch (r) {\n")]
REPL["asg"] = [R, (SW, "        switch (r = fn_803CFA34(hn)) {\n")]
REPL["self"] = [R, (SW, "        r = fn_803CFA34(hn);\n        r = r;\n        switch (r) {\n")]
REPL["two"] = [(DECL, DECL + "    int r;\n    int s;\n"), (SW, "        r = fn_803CFA34(hn);\n        s = r;\n        switch (s) {\n")]
REPL["reg"] = [(DECL, DECL + "    register int r;\n"), (SW, "        r = fn_803CFA34(hn);\n        switch (r) {\n")]
REPL["d2c_void"] = [R, (D2C, "    r = fn_803D102C();\n    (void)r;\n    if (r == 1) {\n        ret = 0;\n")]
REPL["d2c_asg"] = [R, (D2C, "    if ((r = fn_803D102C()) == 1) {\n        ret = 0;\n")]
REPL["both_asg"] = [R, (SW, "        switch (r = fn_803CFA34(hn)) {\n"), (D2C, "    if ((r = fn_803D102C()) == 1) {\n        ret = 0;\n")]
SCORE = ["fn_803CFF44"]
