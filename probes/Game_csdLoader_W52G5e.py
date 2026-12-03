"""Wave 52 (agent G5): DrawSprite with a pointer-to-const cast (mangled name changes)."""
exec(open("probes/Game_csdLoader_W52G5d.py").read())
DSC = DS.replace("PQ34Chao3CSD5SCast", "PCQ34Chao3CSD5SCast")
SCORE = [(DS, DSC)]
CP = [("void DrawSprite(void *scene, const SCastInfo *info, const RCPtr<CTexList> &texList, SCast *cast) {", "void DrawSprite(void *scene, const SCastInfo *info, const RCPtr<CTexList> &texList, const SCast *cast) {")]
R2 = {}
for k in list(REPL):
    R2[k + "_c"] = REPL[k] + CP
REPL = R2
for k in list(REPL):
    REPL[k] = [(o, n.replace("    s32 *params", "    const s32 *params")) for o, n in REPL[k]]
