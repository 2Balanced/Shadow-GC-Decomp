# Wave 57 (C6): fn_8040A0E0 @N bookkeeping: what does its loop body cost?
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
B0 = F.index("            step = pitch - 4;\n")
B1 = F.index("            src = src - pitch * 4 + 4;\n")
BODY = F[B0:B1]
ROW = BODY[BODY.index("            a = "):BODY.index("            src += step;\n") + len("            src += step;\n")]
REPL = {"base": [],
        "nobody": [(BODY, "")],
        "onerow": [(BODY, "            step = pitch - 4;\n" + ROW)],
        "onerow_ab1": [(BODY, "            step = pitch - 4;\n" + ROW.replace("            b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);\n", "").replace("(b | 0xFF00FF)", "(a | 0xFF00FF)"))],
        "tworow": [(BODY, "            step = pitch - 4;\n" + ROW + ROW)],
        }
SCORE = ["fn_8040A0E0"]
