# Wave 59 C1: the long compare resolved at pcode level (sfd_mpv fn_803F82D4 keeps its dead
# error block that way: `li r0,0x80; cmpwi r0,0x80; b next; bl ...; b epilogue`): the constant
# defined in the test's own block.
# Measured: with a value-less `return;` the compare and its branch stay (e* 27, r* 36).
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
def ve(decl, cond):
    return [(OLD, "    {\n        %s\n        if (%s) {\n            mps_InitHn(lbl_805C8CA0->hn, n);\n        } else {\n            return;\n        }\n    }\n    fn_803D4870();" % (decl, cond))]
def vr(decl, cond):
    return [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n    {\n        %s\n        if (%s) {\n            return;\n        }\n    }\n    fn_803D4870();" % (decl, cond))]
REPL = {
    "base": [],
    "e1": ve("long ok = 1;", "ok != 0"),
    "e2": ve("long ok = 1;", "ok == 1"),
    "e3": ve("long ok = 0;", "ok == 0"),
    "r1": vr("long ok = 0;", "ok != 0"),
    "r2": vr("long ok = 1;", "ok != 1"),
    "r3": vr("long ok = 0x80;", "ok != 0x80"),
}
SCORE = ["fn_803D4F90"]
