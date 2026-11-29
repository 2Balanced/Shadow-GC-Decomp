"""Wave 42, RenderWare/RpPTank.c: fn_804480C8 (create), pivot, size and rotate stores."""
SCORE = ["fn_804480C8"]
NL = chr(10)
I = "        "
P = I + "tank->m_constPivot = pivot;" + NL
S = I + "tank->m_constSize = size;" + NL
R = I + "tank->m_constRotate = 0.0f;" + NL
CUR = P + S + R
REPL = {"base": [], "srp": [(CUR, S + R + P)], "spr": [(CUR, S + P + R)], "rsp": [(CUR, R + S + P)], "prs": [(CUR, P + R + S)], "rps": [(CUR, R + P + S)]}
