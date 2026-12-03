"""Wave 51 (C5): fn_803C3694, v56 (ofs1 re-read) needs one more neighbour coloured r0."""
SCORE = ["fn_803C3694"]
NL = chr(10)
A = "    ofs += ofs1;" + NL + "    n2 = ofs2;" + NL
REPL = {
 "base": [],
 "s16n2": [("    s32 n2;" + NL, "    s16 n2;" + NL)],
 "swap": [(A, "    n2 = ofs2;" + NL + "    ofs += ofs1;" + NL)],
 "cast": [(A, "    ofs += (s32)ofs1;" + NL + "    n2 = (s32)ofs2;" + NL)],
 "comma": [(A, "    ofs += ofs1, n2 = ofs2;" + NL)],
 "s16ofs": [(A, "    ofs = (s16)(ofs + ofs1);" + NL + "    n2 = ofs2;" + NL)],
 "u16": [(A, "    ofs += (s16)(u16)ofs1;" + NL + "    n2 = ofs2;" + NL)],
 "ofsplus": [(A, "    ofs = ofs + ofs1;" + NL + "    n2 = ofs2;" + NL)],
 "tmp": [(A, "    { s32 t = ofs1; ofs += t; }" + NL + "    n2 = ofs2;" + NL)],
 "and": [("    if (r1 != 0 && r2 != 0) {", "    if (r1 && r2) {")],
 "nn2": [(A, "    ofs += ofs1;" + NL), ("&ck2, n2, &ck2", "&ck2, ofs2, &ck2")],
}
INL = "static s32 adxt_parse_ck(SjChunk *ck, s16 *o) { return fn_803BC868(ck->data, ck->len, o); }" + NL + "void fn_803C3694(s32 obj) {"
INL2 = "inline s32 adxt_parse_ck(u8 *d, s32 n, s16 *o) { return fn_803BC868(d, n, o); }" + NL + "void fn_803C3694(s32 obj) {"
C2 = "        r2 = fn_803BC868(ck2.data, ck2.len, &ofs2);"
C1 = "    r1 = fn_803BC868(ck1.data + ofs, ck1.len - ofs, &ofs1);"
REPL.update({
 "inl_a": [("void fn_803C3694(s32 obj) {", INL.replace("static", "inline")), (C2, "        r2 = adxt_parse_ck(&ck2, &ofs2);")],
 "inl_b": [("void fn_803C3694(s32 obj) {", INL2), (C2, "        r2 = adxt_parse_ck(ck2.data, ck2.len, &ofs2);")],
 "inl_c": [("void fn_803C3694(s32 obj) {", INL2), (C2, "        r2 = adxt_parse_ck(ck2.data, ck2.len, &ofs2);"), (C1, "    r1 = adxt_parse_ck(ck1.data + ofs, ck1.len - ofs, &ofs1);")],
 "inl_d": [("void fn_803C3694(s32 obj) {", INL2), (C1, "    r1 = adxt_parse_ck(ck1.data + ofs, ck1.len - ofs, &ofs1);")],
 "r2init": [("    s32 n2;" + NL, "    s32 n2;" + NL), ("    if (r1 == 0) {" + NL + "        r2 = -1;" + NL + "    } else {" + NL, "    r2 = -1;" + NL + "    if (r1 != 0) {" + NL)],
})
SYMBOLS = {"fn_803C3694": "void fn_803C3694(s32 obj) {"}
_src = open("src/CRI/adxt_exec.c").read().replace(chr(13), "")
_body = _src.split("void fn_803C3694(s32 obj) {", 1)[1].split(NL + "}" + NL, 1)[0]
_arr = _body.replace("    s16 ofs1;" + NL + "    s16 ofs2;" + NL, "    s16 hl[2];" + NL).replace("ofs1", "hl[1]").replace("ofs2", "hl[0]")
_arr2 = _body.replace("    s16 ofs1;" + NL + "    s16 ofs2;" + NL, "    s16 hl[2];" + NL).replace("ofs1", "hl[1]").replace("&ofs2", "hl").replace("ofs2", "hl[0]")
_arr3 = _body.replace("    s16 ofs1;" + NL + "    s16 ofs2;" + NL, "    s16 hl[2];" + NL).replace("&ofs1", "&hl[1]").replace("ofs1", "*(hl + 1)").replace("&ofs2", "hl").replace("ofs2", "*hl")
BODIES = {"fn_803C3694": {"arr": _arr, "arr2": _arr2, "arr3": _arr3}}
