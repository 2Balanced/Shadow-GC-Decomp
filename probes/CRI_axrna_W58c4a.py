# Wave 58 (C4): fn_803CEA60's expanded pan setters. Retail: COND(t > -15, K, -15) with t a temp
# holding K. Hypothesis: the clamp is one nested macro expression, MAX(MIN(pan, 15), -15), whose
# MIN is duplicated by the macro; the optimizer leaves the conditional expressions alone and code
# generation folds each MIN copy (constant condition) separately: in the test into a register,
# in the arm into a literal.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
OLD = "    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n"
assert SRC.count(OLD) == 1
REPL = {
    "nest": [(OLD, "    pan = MAX(MIN(pan, 15), -15);\n")],
    "nest_rev": [(OLD, "    pan = MIN(MAX(pan, -15), 15);\n")],
}
SCORE = ["fn_803CDBA0", "fn_803CEA60"]
