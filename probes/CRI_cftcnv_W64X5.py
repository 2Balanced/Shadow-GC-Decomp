"""cftcnv wave 64 (X5, tools/spillsim.py what-ifs): starting forms built on W63C8a's v_cl.
v_cl_yf: v_cl with y declared first (`Sint32 y, bw, bh, x, skip;`), so y is numbered above bh and bw
and its spill home follows theirs as in retail (bh 8, bw 12, y 16; X4, wave 63)."""
import os
_W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W63C8a.py")
_g = {"__file__": _W}
exec(open(_W).read(), _g)
F, genv, OZ, BODY_CL, PRAG = _g["F"], _g["genv"], _g["OZ"], _g["BODY_CL"], _g["PRAG"]
LOCV_YF = "    Sint32 y, bw, bh, x, skip;\n    Uint32 ypw, cpw;\n    Uint32 *p;\n"
REPL = {"base": []}
REPL["v_cl_yf"] = [(PRAG + F, genv(OZ, body=BODY_CL, locals_=LOCV_YF))]
# The dead chain (W63C5a's x_ys_end in fn_8040977C) in fn_804091B4: kk = ys * 3 at the head of
# the block-loop body (C before the asm), kd = kk * 3 dead after the row loop (end) or at the end
# of the row body (tail).  spillsim's `dead` what-if: X at the head of block 6 and D at any later
# block gives retail's 7 round-0 spills, 7 homes and stmw r15 (as one register fewer in round 0).
def _chain(where, locs=LOCV_YF + "    Sint32 kk, kd;\n", xdef="            kk = (Uint32)ys * 3;\n"):
    s = genv(OZ, body=BODY_CL, locals_=locs)
    a, b = "            t16 = *ys;\n", "    g2 = lbl_805DEFA0;\n"
    t = "        out1 += skip;\n"
    assert s.count(a) == 1 and s.count(b) == 1 and s.count(t) == 1
    s = s.replace(a, xdef + a)
    return s.replace(b, "    kd = kk * 3;\n" + b) if where == "end" else s.replace(t, t + "        kd = kk * 3;\n")
REPL["yf_x_end"] = [(PRAG + F, _chain("end"))]
REPL["yf_x_tail"] = [(PRAG + F, _chain("tail"))]
REPL["yf_x_end_first"] = [(PRAG + F, _chain("end", locs="    Sint32 kk, kd;\n" + LOCV_YF))]
