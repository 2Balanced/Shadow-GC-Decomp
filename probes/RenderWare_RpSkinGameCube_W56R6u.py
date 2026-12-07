"""Wave 56 (R6): fn_8044DE74 - both twins of fn_8044DD1C take the flags word (W56R6q's else-branch
form), the 0x84 branch's with count, bone and the normals flag declared ahead of the run locals."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6q.py").read())
def V5(o0, w0=0, o1="isndjNcbp"):
    h0, c0 = T3("SkinLoadMeshBones0", "u32 flags", "node->flags", o0, w0)
    h1, c1 = T3("SkinLoadMeshBones1", "u32 flags", "node->flags", o1, 0)
    return [(ANCH, h0 + h1 + ANCH), (OLD, c0), (OLD, c1)]
REPL = {}
for o in ["cbNisndjp", "bcNisndjp", "cNbisndjp", "Ncbisndjp"]:
    for w in (0, 1):
        REPL["%s_%d" % (o, w)] = V5(o, w)
