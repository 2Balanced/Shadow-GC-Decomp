"""cftcnv wave 65 (C5): fn_8040977C from W64C5a's l3 (11 rows) to a MATCH (ab, then r_loop1 =
src).  Built on the pre-wave-65 src (W63C5a's F): it does not load against the matched src."""
import os
_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W64C5a.py")
_ns = {"__file__": _h}
exec(open(_h, encoding="utf-8").read(), _ns)
F, tx, L3 = _ns["F"], _ns["tx"], _ns["L3"]
SCORE = ["fn_8040977C"]
REPL = {"l3": [(F, L3)]}
# Round a: (A) the entry block's store -> load alias edge: dst/arg as pointers to const ("a load
# from a const object gets no edge", research-notes wave 49); (B) the preheader: the row loop
# names the tables in retail's preheader order (ytab, crr, cbb, crg, cbg) and an uncalled
# stand-in before the function (the linker drops it, as CRI/adxt's adxt_order) names them first
# in the pool order (crr, crg, cbb, cbg, ytab).
PROTO = "void fn_8040977C(CftDst *dst, CftArg *arg);"
DEF = "void fn_8040977C(CftDst *dst, CftArg *arg) {"
def cst(s, d=True, a=True):
    t = "void fn_8040977C(%sCftDst *dst, %sCftArg *arg)" % ("const " if d else "", "const " if a else "")
    return [(F, s), (PROTO, t + ";"), (DEF, t + " {")]
TROW = _ns["TROW"]; TRET = _ns["TRET"]; PRP = _ns["PRP"]
ORDER = ("/* stand-in */\nstatic void cftcnv_order(Float32 **t) {\n    t[0] = lbl_805DEFA4;\n    t[1] = lbl_805DF3A4;\n"
         "    t[2] = lbl_805DF7A4;\n    t[3] = lbl_805DFBA4;\n    t[4] = lbl_805DFFC0;\n}\n\n")
L3R = tx(L3, [(TROW, TRET)])
REPL["a1"] = cst(L3)
REPL["a2"] = cst(L3, a=False)
REPL["b1"] = [(F, L3R), (PRP, ORDER + PRP)]
REPL["ab"] = cst(L3R) + [(PRP, ORDER + PRP)]
# Results a: a1 4, a2 4 (const dst alone removes the GQR store -> dst->f0C load edge: the entry
# block is retail's; left: the preheader), b1 7 (the stand-in fixes the pool, the row loop's
# retail order fixes the preheader), ab 0 (MATCH: const dst/arg + stand-in + retail order).
# Round r: which of l3's contrivances ab still needs (each removed alone from ab).
AB = cst(L3R)
def rm(name, pairs):
    REPL[name] = cst(tx(L3R, pairs)) + [(PRP, ORDER + PRP)]
rm("r_u", [("    kd = (Sint32)u * 4;\n", "")])
rm("r_twin", [("        crr0 = lbl_805DEFA4;\n        crr = crr0;\n", "        crr = lbl_805DEFA4;\n"),
              ("            crr = crr0;\n", ""), ("    Float32 *crr0;\n", "")])
rm("r_chain", [("            kk = (Uint32)ys * 3;\n", ""), ("    kd = kk * 3;\n", "")])
rm("r_loop1", [("            for (k = 0; k < 1; k++) {}\n            kk = (Uint32)ys * 3;\n", "            kk = (Uint32)ys * 3;\n")])
rm("r_loop2", [("            for (k = 0; k < 1; k++) {}\n            asm {\n                slwi t12, t10, 2\n", "            asm {\n                slwi t12, t10, 2\n")])
rm("r_pv", [("        pv1 = (Uint16 *)((cpw << 1) + (Uint32)v);\n        pu1 = (Uint16 *)((cpw << 1) + (Uint32)u);\n",
             "        pv1 = v + cpw;\n        pu1 = u + cpw;\n")])
# Results r: r_u 9, r_twin 188, r_chain 12, r_loop1 0 (the inner-head empty loop is no longer
# needed), r_loop2 2, r_pv 2.
# Round s: r_loop1 with each other contrivance removed too.
LP1 = ("            for (k = 0; k < 1; k++) {}\n            kk = (Uint32)ys * 3;\n", "            kk = (Uint32)ys * 3;\n")
def rm1(name, pairs):
    rm(name, [LP1] + pairs)
rm1("s_u", [("    kd = (Sint32)u * 4;\n", "")])
rm1("s_chain", [("            kk = (Uint32)ys * 3;\n", ""), ("    kd = kk * 3;\n", "")])
rm1("s_loop2", [("            for (k = 0; k < 1; k++) {}\n            asm {\n                slwi t12, t10, 2\n", "            asm {\n                slwi t12, t10, 2\n")])
rm1("s_pv", [("        pv1 = (Uint16 *)((cpw << 1) + (Uint32)v);\n        pu1 = (Uint16 *)((cpw << 1) + (Uint32)u);\n",
              "        pv1 = v + cpw;\n        pu1 = u + cpw;\n")])
# Results s: s_u 9, s_chain 191, s_loop2 2, s_pv 2: with r_loop1, every other contrived form is
# still needed.  APPLIED: r_loop1 (src, with each contrived line commented).
