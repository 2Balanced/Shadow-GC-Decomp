"""Wave 53 (C3): fn_803C3694, the shared length variable with '#pragma opt_lifetimes off'
(one value per name, so the re-read ofs1 joins the r4 argument's web)."""
SCORE = ["fn_803C3694"]
NL = chr(10)
A = "void fn_803C3694(s32 obj) {" + NL
B = "void fn_803C3980(ADXT adxt) {" + NL
OLD1 = "    r1 = fn_803BC868(ck1.data + ofs, ck1.len - ofs, &ofs1);" + NL
OLD2 = "    ofs += ofs1;" + NL
LO = [(A, "#pragma opt_lifetimes off" + NL + A), (B, "#pragma opt_lifetimes reset" + NL + B)]
N = [("    s32 n2;" + NL, "    s32 n2;" + NL + "    s32 n;" + NL), (OLD1, "    n = ck1.len - ofs;" + NL + "    r1 = fn_803BC868(ck1.data + ofs, n, &ofs1);" + NL), (OLD2, "    n = ofs1;" + NL + "    ofs += n;" + NL)]
N2 = [(OLD1, "    n2 = ck1.len - ofs;" + NL + "    r1 = fn_803BC868(ck1.data + ofs, n2, &ofs1);" + NL)]
REPL = {
 "lo": LO,
 "n_lo": N + LO,
 "n2_lo": N2 + LO,
}
PO = [(A, "#pragma opt_propagation off" + NL + A), (B, "#pragma opt_propagation reset" + NL + B)]
REPL["n_lo_po"] = N + LO + PO
REPL["n_po"] = N + PO
REPL["po"] = PO
DECL = ("    s32 n2;" + NL, "    s32 n2;" + NL + "    s32 n;" + NL)
NJ = (OLD2, "    n = ofs1;" + NL + "    ofs += n;" + NL)
REPL["arg_lo_po"] = [DECL, (OLD1, "    r1 = fn_803BC868(ck1.data + ofs, n = ck1.len - ofs, &ofs1);" + NL), NJ] + LO + PO
REPL["p_lo_po"] = [("    s32 n2;" + NL, "    s32 n2;" + NL + "    s32 n;" + NL + "    u8 *p;" + NL), (OLD1, "    p = ck1.data + ofs;" + NL + "    n = ck1.len - ofs;" + NL + "    r1 = fn_803BC868(p, n, &ofs1);" + NL), NJ] + LO + PO
REPL["arg_lo"] = [DECL, (OLD1, "    r1 = fn_803BC868(ck1.data + ofs, n = ck1.len - ofs, &ofs1);" + NL), NJ] + LO
REPL["j_lo_po"] = [DECL, NJ] + LO + PO
REPL["j_po"] = [DECL, NJ] + PO
