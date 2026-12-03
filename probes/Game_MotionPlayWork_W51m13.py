"""Wave 51 (M1): fn_8041DBD4, number-neutral: identity through a declared local holding TopMatrix()
(blk1) and the stack-top copies through declared locals instead of StackTop()."""
CUR = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = CUR.index('extern "C" void fn_8041DBD4('); b = CUR.index(chr(10) + "}" + chr(10), a) + 3
D = CUR[a:b].replace("UnitM(0);", "{ Mtx34f *um = TopMatrix(); fn_8040B6F8(um); }")
P1 = "fn_8040C148(&s_matrices[index], StackTop());"
P2 = "fn_8040C148(&matrix, StackTop());"
F1 = {"t0": "{ Mtx34f *t = fn_80411700(lbl_805F13A8); fn_8040C148(&s_matrices[index], t); }",
      "t1": "{ Mtx34f *d = &s_matrices[index]; fn_8040C148(d, fn_80411700(lbl_805F13A8)); }",
      "t2": "{ Mtx34f *d = &s_matrices[index]; Mtx34f *t = fn_80411700(lbl_805F13A8); fn_8040C148(d, t); }",
      "t3": "{ Mtx34f *t = fn_80411700(lbl_805F13A8); Mtx34f *d = &s_matrices[index]; fn_8040C148(d, t); }"}
F2 = {"t0": "{ Mtx34f *t = fn_80411700(lbl_805F13A8); fn_8040C148(&matrix, t); }",
      "t1": "fn_8040C148(&matrix, fn_80411700(lbl_805F13A8));",
      "t2": "{ Mtx34f *t = fn_80411700(lbl_805F13A8); fn_8040C148(&matrix, t); }",
      "t3": "{ Mtx34f *t = fn_80411700(lbl_805F13A8); fn_8040C148(&matrix, t); }"}
REPL = {}
for k1 in F1:
    for k2 in F2:
        REPL["%s_%s" % (k1, k2)] = [(CUR[a:b], D.replace(P1, F1[k1]).replace(P2, F2[k2]))]
    REPL["%s_st" % k1] = [(CUR[a:b], D.replace(P1, F1[k1]))]
    REPL["st_%s" % k1] = [(CUR[a:b], D.replace(P2, F2[k1]))]
SCORE = ["fn_8041DBD4"]
