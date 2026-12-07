SCORE = ["fn_803EF068"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
s = OLD.index("void fn_803EF068(SfdSj *sj, s32 *a, s32 *b) {")
e = OLD.index("\n}\n", s) + 3
FOLD = OLD[s:e]
REPL = {"base": []}
P = """static inline s32 SfdSjIsRbf(SfdSj *sj) {
    return sj->vt->getuuid(sj) == lbl_805CA98C;
}

static inline s32 SfdSjIsMem(SfdSj *sj) {
    return sj->vt->getuuid(sj) == lbl_805CA988;
}

"""
REPL["a"] = [(FOLD, P + FOLD.replace("if (sj->vt->getuuid(sj) == lbl_805CA98C)", "if (SfdSjIsRbf(sj))").replace("if (sj->vt->getuuid(sj) == lbl_805CA988)", "if (SfdSjIsMem(sj))"))]
REPL["b"] = [(FOLD, P + FOLD.replace("if (sj->vt->getuuid(sj) == lbl_805CA98C)", "if (SfdSjIsRbf(sj) != 0)").replace("if (sj->vt->getuuid(sj) == lbl_805CA988)", "if (SfdSjIsMem(sj) != 0)"))]
REPL["c"] = [(FOLD, FOLD.replace("if (sj->vt->getuuid(sj) == lbl_805CA98C)", "if ((sj->vt->getuuid(sj) == lbl_805CA98C) != 0)").replace("if (sj->vt->getuuid(sj) == lbl_805CA988)", "if ((sj->vt->getuuid(sj) == lbl_805CA988) != 0)"))]
