"""Wave 58 (X1): fn_8041ED8C, the layer matrix kept in a local as fn_8041F7D0 does (saved = &...).
Result (rows, @N shift against the unchanged source): declared before again 60, before n 61,
elsewhere 64-110; every placement is one temporary short of retail's count (@N -1). Not kept."""
FNS = ["fn_8041ED8C"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
_a = SRC.index('extern "C" void fn_8041ED8C(void *data) {')
_e = SRC.index("\n}\n", _a) + 3
FN = SRC[_a:_e]
P1 = "fn_8040C148(fn_80411700(lbl_805F13A8), &lbl_805E12E0[n]);"
P2 = "fn_8040C148(&lbl_805E12E0[n], fn_80411700(lbl_805F13A8));"
S = FN.replace(P1, "fn_8040C148(fn_80411700(lbl_805F13A8), saved = &lbl_805E12E0[n]);").replace(
    P2, "fn_8040C148(saved, fn_80411700(lbl_805F13A8));")
DECLS = ["    int n;\n", "    int again;\n", "    MotionNodeWorld *target;\n", "    int m;\n", "    Vec3f *angles;\n",
         "    int i;\n", "    MotionLayerList *list = args->m_list;\n", "    Mtx34f matrix;\n", "    int j;\n",
         "    int index;\n", "    int k;\n", "    int y;\n", "    int z;\n", "    int x;\n", "    Mtx34f *dst;\n",
         "    Mtx34f *src;\n"]
V = {}
for d in DECLS:
    V["saved_before_" + d.split()[-1].strip(";*").replace("=", "")] = [(FN, S.replace(d, "    Mtx34f *saved;\n" + d, 1))]
V["saved_last"] = [(FN, S.replace("    Mtx34f *src;\n", "    Mtx34f *src;\n    Mtx34f *saved;\n", 1))]
