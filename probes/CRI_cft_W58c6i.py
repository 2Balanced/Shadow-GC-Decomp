# Wave 58 (C6): fn_8040A0E0, last pass. W58c6h's o1 (opt_propagation off, s1..s4 declared first,
# 128 rows) combined with pA's row 1 read through *src++ (keeps row 1's addi 4).
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cft_W58c6h.py")).read())
REPL = {"base": []}
D_O1 = DS["o1"]
def wrapo(repl, hdr, pre=P0, post=P1):
    f = F
    for o, n in repl:
        f = f.replace(o, n)
    f = f.replace(HDRD.replace("    Sint32 x, skip, step;\n", "    Sint32 x, skip;\n    Sint32 s1, s2, s3, s4;\n"), hdr)
    return [(F, pre + f + post)]
REPL["q1"] = wrapo(body2(R1A), D_O1)
REPL["q2"] = wrapo(body2(R1A), D_O1, pre="", post="")
REPL["q3"] = wrapo(body2(R1A, adv=ADD_REV), D_O1)
REPL["q4"] = wrapo(body2(R1B), D_O1)
