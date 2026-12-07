"""fn_803EF790 at optimization_level 1: the first call's constant (wave 56, C5)."""
exec(open("probes/CRI_sfd_sj_W56C5f.py", encoding="utf-8").read())
PERM = ["io", "h", "rest", "err", "len", "sj"]
def mk(body, extra=""):
    inl = "static inline s32 SfdSjPutN9(SfdSjHn *hn, s32 i, s32 n) {\n" + "".join(DECL[k] for k in PERM) + extra + body
    return [(FN, inl + "#pragma optimization_level 1\n" + F + "#pragma optimization_level 4\n")]
REPL = {"base": [], "p0": mk(BODY)}
C1 = "    sj->vt->getchunk(sj, 0, n, &ck2);\n"
assert C1 in BODY
REPL["id1"] = mk(BODY.replace(C1, "    id = 0;\n    sj->vt->getchunk(sj, id, n, &ck2);\n"), "    s32 id;\n")
REPL["id2"] = mk(BODY.replace(C1, "    {\n        s32 id = 0;\n        sj->vt->getchunk(sj, id, n, &ck2);\n    }\n"))
REPL["id3"] = mk(BODY.replace(C1, "    id = 0;\n    sj->vt->getchunk(sj, id, n, &ck2);\n").replace("putchunk(sj, 1, &ck2)", "putchunk(sj, id + 1, &ck2)"), "    s32 id;\n")
REPL = {"base": [], "p0": mk(BODY)}
V = {
 "b": ("    p2 = &ck2;\n    sj->vt->getchunk(sj, 0, n, p2);\n", "    SfdChunk *p2;\n"),
 "c": ("    p2 = &ck2;\n    id = 0;\n    sj->vt->getchunk(sj, id, n, p2);\n", "    SfdChunk *p2;\n    s32 id;\n"),
 "d": ("    vt = sj->vt;\n    vt->getchunk(sj, 0, n, &ck2);\n", "    SfdSjVt *vt;\n"),
 "e": ("    SfdSjMove(sj, 0, n, &ck2);\n", ""),
 "f": ("    sj->vt->getchunk(sj, (s32)NULL, n, &ck2);\n", ""),
 "g": ("    sj->vt->getchunk(sj, 0, (s32)n, &ck2);\n", ""),
 "h": ("    sj->vt->getchunk(sj, 0, n + 0, &ck2);\n", ""),
}
MV = """static inline void SfdSjMove(SfdSj *sj, s32 id, s32 n, SfdChunk *ck) {
    sj->vt->getchunk(sj, id, n, ck);
}

"""
for k, (c, ex) in V.items():
    r = mk(BODY.replace(C1, c), ex)
    if k == "e":
        r = [(r[0][0], MV + r[0][1])]
    REPL[k] = r
