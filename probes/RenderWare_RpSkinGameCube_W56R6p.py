"""Wave 56 (R6): fn_8044DE74 - W56R6l's twin of fn_8044DD1C at ONE call site only (the colsim
orders differ per expansion: the 0x84 branch's wants count, bone, flag ahead of the run locals, as
written parameters give it; the else branch's wants the run locals first)."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6l.py").read())
def helper2(name, params, decls, body):
    s = "static inline void %s(%s) {\n%s\n%s}\n" % (name, params, decls, body)
    return PR + s + PE + "\n"
def T(name, written, order):
    params = "R2Skin *skin, u32 meshIndex, s32 normals" + "".join(", " + PT[c] for c in written)
    decls = "".join(DL[c] for c in order if c not in written)
    h = helper2(name, params, decls, BODY0)
    call = "                %s(skin, node->meshHeader->numMeshes - (remaining + 1),\n" % name
    rest = "                            (node->flags >> 4) & 1" + "".join(", 0" for c in written) + ");\n"
    return h, call + rest
OLD = CALL0 + "                            (node->flags >> 4) & 1);\n"
MARK = "/*W56R6p_MARK*/\n"
def V2(first, second):
    hs = ""
    reps = []
    news = []
    for k, spec in enumerate((first, second)):
        if spec is None:
            news.append(None)
            continue
        h, c = T("SkinLoadMeshBones%d" % k, *spec)
        hs += h
        news.append(c)
    reps.append((ANCH, hs + ANCH))
    reps.append((OLD, news[0] if news[0] else MARK))
    if news[1]:
        reps.append((OLD, news[1]))
    if not news[0]:
        reps.append((MARK, OLD))
    return reps
REPL = {}
E2S = {"bc": ("bc", "isndjp"), "cb": ("cb", "isndjp"), "bc_o": ("bc", "bcisndjp")}
E3S = {"orig": None, "x_cb": ("", "isndjcbp"), "x_bc": ("", "isndjbcp"), "x_def": ("", "bcisndjp")}
for a, sa in E2S.items():
    for b, sb in E3S.items():
        REPL["A%s_B%s" % (a, b)] = V2(sa, sb)
        REPL["B%s_A%s" % (b, a)] = V2(sb, sa) if sb else V2(None, sa)
