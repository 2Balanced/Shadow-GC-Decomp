"""Wave 56 (R6): fn_8044DE74 on W56R6p's Abc_Bx_cb (23 rows): the else branch's twin takes the flags
word (or the node) and derives the normals flag in a local declared after the run locals (colsim:
that expansion wants i, start, numRuns, id, j, flag, count, bone)."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6p.py").read())
DL["N"] = "    s32 normals;\n"
def T3(name, ptype, arg, order, where, direct=False):
    params = "R2Skin *skin, u32 meshIndex, " + ptype
    decls = "".join(DL[c] for c in order)
    src = "flags" if ptype.startswith("u32") else "node->flags"
    body = BODY0
    if direct:
        body = body.replace("id, normals);", "id, (%s >> 4) & 1);" % src)
    else:
        st = "    normals = (%s >> 4) & 1;\n" % src
        if where == 0:
            body = st + body
        else:
            body = body.replace("    id = 0;\n", "    id = 0;\n" + st)
    h = helper2(name, params, decls, body)
    call = "                %s(skin, node->meshHeader->numMeshes - (remaining + 1),\n" % name
    rest = "                            %s);\n" % arg
    return h, call + rest
def V3(*a, **k):
    h0, c0 = T("SkinLoadMeshBones0", "bc", "isndjp")
    h1, c1 = T3("SkinLoadMeshBones1", *a, **k)
    return [(ANCH, h0 + h1 + ANCH), (OLD, c0), (OLD, c1)]
REPL = {}
for o in ["isndjNcbp", "isndjNbcp", "Nisndjcbp"]:
    for w in (0, 1):
        REPL["f_%s_%d" % (o, w)] = V3("u32 flags", "node->flags", o, w)
        REPL["n_%s_%d" % (o, w)] = V3("R2GxNodeData *node", "node", o, w)
for o in ["isndjcbp", "isndjbcp"]:
    REPL["fd_%s" % o] = V3("u32 flags", "node->flags", o, 0, direct=True)
    REPL["nd_%s" % o] = V3("R2GxNodeData *node", "node", o, 0, direct=True)
