# Wave 59 C1: sfd_mpv fn_803F82D4 with `if (a != 0x80) return 0;` (a an s32 = long local) keeps
# `li; cmpwi; b next; b epilogue` - the dead return block without its li r3.  The same here.
# Measured: r0, r80, r80m 0 rows (a value return); r80t 14, r80tv 42, e80 8, e80t 7, e80tv 29.
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
DECL = "    MpsHn *hn;\n    int i;\n"
def vr(decl, cond, ret="return 0;", top=False):
    if top:
        return [(DECL, DECL + "    " + decl + "\n"),
                (OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n    if (%s) {\n        %s\n    }\n    fn_803D4870();" % (cond, ret))]
    return [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n    {\n        %s\n        if (%s) {\n            %s\n        }\n    }\n    fn_803D4870();" % (decl, cond, ret))]
def ve(decl, cond, ret="return 0;", top=False):
    if top:
        return [(DECL, DECL + "    " + decl + "\n"),
                (OLD, "    if (%s) {\n        mps_InitHn(lbl_805C8CA0->hn, n);\n    } else {\n        %s\n    }\n    fn_803D4870();" % (cond, ret))]
    return [(OLD, "    {\n        %s\n        if (%s) {\n            mps_InitHn(lbl_805C8CA0->hn, n);\n        } else {\n            %s\n        }\n    }\n    fn_803D4870();" % (decl, cond, ret))]
REPL = {
    "r0": vr("long ok = 0;", "ok != 0"),
    "r80": vr("long a = 0x80;", "a != 0x80"),
    "r80m": vr("long a = 0x80;", "a != 0x80", "return -1;"),
    "r80t": vr("long a = 0x80;", "a != 0x80", top=True),
    "r80tv": vr("long a = 0x80;", "a != 0x80", "return;", top=True),
    "e80": ve("long a = 0x80;", "a == 0x80"),
    "e80t": ve("long a = 0x80;", "a == 0x80", top=True),
    "e80tv": ve("long a = 0x80;", "a == 0x80", "return;", top=True),
}
SCORE = ["fn_803D4F90"]
