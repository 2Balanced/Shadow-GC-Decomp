"""Wave 50 (S1): fn_803C3694, ofs1's re-read takes r0 (lowest free); retail r4. Try giving it a
copy relation with the length argument (r4 at the first parse call)."""
SCORE = ["fn_803C3694"]
NL = chr(10)
OLD1 = "    r1 = fn_803BC868(ck1.data + ofs, ck1.len - ofs, &ofs1);" + NL
OLD2 = "    ofs += ofs1;" + NL
REPL = {
 "n_a": [("    s32 n2;" + NL, "    s32 n2;" + NL + "    s32 n;" + NL), (OLD1, "    n = ck1.len - ofs;" + NL + "    r1 = fn_803BC868(ck1.data + ofs, n, &ofs1);" + NL), (OLD2, "    n = ofs1;" + NL + "    ofs += n;" + NL)],
 "n_b": [("    s32 n2;" + NL, "    s32 n2;" + NL + "    s32 n;" + NL), (OLD1, "    n = ck1.len - ofs;" + NL + "    r1 = fn_803BC868(ck1.data + ofs, n, &ofs1);" + NL), (OLD2, "    n = ofs1;" + NL + "    ofs = ofs + n;" + NL)],
 "n2a": [(OLD1, "    n2 = ck1.len - ofs;" + NL + "    r1 = fn_803BC868(ck1.data + ofs, n2, &ofs1);" + NL)],
 "o_a": [(OLD2, "    ofs = ofs1 + ofs;" + NL)],
 "o_b": [(OLD2, "    n2 = ofs1;" + NL + "    ofs += n2;" + NL + "    n2 = ofs2;" + NL), ("    ofs += ofs1;" + NL + "    n2 = ofs2;" + NL, "    n2 = ofs1;" + NL + "    ofs += n2;" + NL + "    n2 = ofs2;" + NL)],
}
