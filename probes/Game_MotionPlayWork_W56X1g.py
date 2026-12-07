"""Wave 56 (X1): fn_8041ED8C: the clearing loop as an expanded inline, the n loop's offsets as
declared locals, &s_done through a local."""
SCORE = ["fn_8041ED8C"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = SRC.index('extern "C" void fn_8041ED8C(void *data) {')
e = SRC.index("\n}\n", a) + 3
FN = SRC[a:e]
ANCH = "/* Blended rotation channel of a root frame: rotates the layer matrices, then blends them. */"
def fnrep(pairs, f=None):
    f = FN if f is None else f
    for o, n in pairs:
        assert o in f, o[:70]
        f = f.replace(o, n, 1)
    return f
c0 = FN.index("    for (i = 0; i < list->m_count; i++) {\n        index = list->m_order[i];")
c1 = FN.index("    fn_8040C204(lbl_805F13A8);\n    for (n = 0;")
CLR = FN[c0:c1]
CLR_INL = "inline void ClearListFlags(MotionLayerList *list) {\n    int i;\n    int index;\n\n" + CLR + "}\n"
NHEAD = "    for (n = 0; n < list->m_count; n++) {\n        index = list->m_order[n];\n"
NOFF = "    for (n = 0, off = 0; n < list->m_count; n++, off += 4) {\n        index = *(int *)((u8 *)list->m_order + off);\n"
LAST = "    Mtx34f *src;\n"
REPL = {"base": []}
REPL["clr_inl"] = [(FN, fnrep([(CLR, "    ClearListFlags(list);\n")])), (ANCH, CLR_INL + ANCH)]
for slot, anc in (("last", LAST), ("first", "    int n;\n"), ("afteri", "    int i;\n")):
    REPL["noff_" + slot] = [(FN, fnrep([(NHEAD, NOFF), (anc, anc + "    int off;\n")]))]
    REPL["clr_noff_" + slot] = [(FN, fnrep([(CLR, "    ClearListFlags(list);\n"), (NHEAD, NOFF), (anc, anc + "    int off;\n")])), (ANCH, CLR_INL + ANCH)]
SLOT = "        fn_8040C148(fn_80411700(lbl_805F13A8), &lbl_805E12E0[n]);\n"
SLOT2 = "        fn_8040C148(&lbl_805E12E0[n], fn_80411700(lbl_805F13A8));\n"
REPL["slotptr"] = [(FN, fnrep([(SLOT, "        slot = &lbl_805E12E0[n];\n        fn_8040C148(fn_80411700(lbl_805F13A8), slot);\n"), (SLOT2, "        fn_8040C148(slot, fn_80411700(lbl_805F13A8));\n"), (LAST, LAST + "    Mtx34f *slot;\n")]))]
REPL["clr_slotptr"] = [(FN, fnrep([(CLR, "    ClearListFlags(list);\n"), (SLOT, "        slot = &lbl_805E12E0[n];\n        fn_8040C148(fn_80411700(lbl_805F13A8), slot);\n"), (SLOT2, "        fn_8040C148(slot, fn_80411700(lbl_805F13A8));\n"), (LAST, LAST + "    Mtx34f *slot;\n")])), (ANCH, CLR_INL + ANCH)]
