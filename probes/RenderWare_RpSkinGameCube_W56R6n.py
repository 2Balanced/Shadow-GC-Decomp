"""Wave 56 (R6): fn_8044DE74 - W56R6l's twin of fn_8044DD1C returning one of its variables (in
fn_8044F9E4 the returned, written parameter became an optimizer web below the expansion locals)."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6l.py").read())
def VR(ret, written="", order="bcisndjp"):
    r = V(written, order)
    h = r[0][1].replace("static inline void SkinLoadMeshBones(", "static inline u32 SkinLoadMeshBones(")
    h = h.replace("    }\n}\n" + PE, "    }\n    return %s;\n}\n" % ret + PE)
    assert ("return %s;" % ret) in h
    return [(r[0][0], h)] + r[1:]
REPL = {}
for v in ["id", "i", "j", "start", "numRuns", "count", "bone"]:
    REPL["r_" + v] = VR(v)
for v, w in [("id", "d"), ("i", "i"), ("j", "j"), ("count", "c"), ("bone", "b")]:
    REPL["rw_" + v] = VR(v, w)
