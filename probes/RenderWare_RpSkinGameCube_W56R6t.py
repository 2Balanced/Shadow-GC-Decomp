"""Wave 56 (R6): fn_8044DE74 on W56R6q's f_isndjNcbp_0 (6 rows): colsim wants the used-bone loop's
id numbered between the 0x84 branch twin's bone and flag. A coalesced copy takes the number of the
node it is merged into, so the twin takes the id counter as a (written) parameter, and the caller
passes its own id (declared at function scope) or 0."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6s.py").read())
SREPL = dict(REPL)
def T0(written, order, args):
    params = "R2Skin *skin, u32 meshIndex, s32 normals" + "".join(", " + PT[c] for c in written)
    decls = "".join(DL[c] for c in order if c not in written)
    h = helper2("SkinLoadMeshBones0", params, decls, BODY0)
    call = "                SkinLoadMeshBones0(skin, node->meshHeader->numMeshes - (remaining + 1),\n"
    rest = "                            (node->flags >> 4) & 1" + "".join(", " + a for a in args) + ");\n"
    return h, call + rest
def V4(written, args, ub=None, order="isndjp"):
    h0, c0 = T0(written, order, args)
    h1, c1 = T3("SkinLoadMeshBones1", "u32 flags", "node->flags", "isndjNcbp", 0)
    r = [(ANCH, h0 + h1 + ANCH), (OLD, c0), (OLD, c1)]
    if ub:
        r += ub
    return r
NOI = UB.replace("        u32 i;\n        u32 id;\n\n", "")
NOID = UB.replace("        u32 id;\n", "")
TOPS = {
 "bt": [(UB, NOI), (TOP, "    R2Skin *skin;\n    u32 i;\n    u32 id;\n\n    instance = &node")],
 "tl": [(UB, NOID), (TOP, "    R2Skin *skin;\n    u32 id;\n\n    instance = &node")],
}
REPL = {}
for w in ["dbc", "bdc", "bcd", "dcb"]:
    REPL["z_" + w] = V4(w, ["0"] * 3)
    for tk, tr in TOPS.items():
        REPL["c_%s_%s" % (w, tk)] = V4(w, ["id" if c == "d" else "0" for c in w], tr)
