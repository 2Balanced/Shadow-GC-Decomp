"""Wave 51 (M1): fn_8041DBD4 with number-neutral forms (retail's @N count in this function equals
the start-of-wave source's): the identity call through a declared block local, no StackTop()."""
CUR = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = CUR.index('extern "C" void fn_8041DBD4('); b = CUR.index(chr(10) + "}" + chr(10), a) + 3
D = CUR[a:b]
Dp = D.replace("StackTop()", "fn_80411700(lbl_805F13A8)")
FORMS = {
    "blk0": "{ Mtx34f *um = 0; if (!um) { um = TopMatrix(); } fn_8040B6F8(um); }",
    "blk1": "{ Mtx34f *um = TopMatrix(); fn_8040B6F8(um); }",
    "blk2": "{ Mtx34f *um; um = 0; if (!um) { um = TopMatrix(); } fn_8040B6F8(um); }",
    "blk3": "{ Mtx34f *um = 0; fn_8040B6F8(um ? um : TopMatrix()); }",
}
REPL = {}
for k, f in FORMS.items():
    REPL[k] = [(D, Dp.replace("UnitM(0);", f))]
    REPL[k + "_st"] = [(D, D.replace("UnitM(0);", f))]
SCORE = ["fn_8041DBD4"]
