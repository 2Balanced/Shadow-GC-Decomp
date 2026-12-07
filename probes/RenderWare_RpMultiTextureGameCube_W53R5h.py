"""Wave 53 (R5): fn_804A6F8C - list-triangle inlines in fn_804A6CDC's form under opt_dead_assignments off, x the locals' declaration order."""
import itertools
SCORE = ["fn_804A6F8C"]
exec(open("probes/RenderWare_RpMultiTextureGameCube_W53R5f.py").read().split("REPL = {}")[0])
D = """    u8 *pos = (u8 *)instance->streams[0].data;
    u8 *nbt = (u8 *)instance->streams[1].data;
    u8 *uv;
    u8 *data;
    u32 offset;
    u32 stride;
"""
L = {"pos": "    u8 *pos = (u8 *)instance->streams[0].data;\n", "nbt": "    u8 *nbt = (u8 *)instance->streams[1].data;\n",
     "uv": "    u8 *uv;\n", "data": "    u8 *data;\n", "offset": "    u32 offset;\n", "stride": "    u32 stride;\n"}
ORD = {
 "r1": ["offset", "stride", "pos", "uv", "nbt", "data"],
 "r2": ["offset", "stride", "pos", "nbt", "uv", "data"],
 "r3": ["stride", "offset", "pos", "uv", "nbt", "data"],
 "r4": ["data", "nbt", "uv", "pos", "stride", "offset"],
 "cur": ["pos", "nbt", "uv", "data", "offset", "stride"],
}
REPL = {}
for ok, pr in itertools.product(ORD, ("opt_dead_assignments", None)):
    s = inl(src, "n").replace(D, "".join(L[n] for n in ORD[ok]))
    if pr:
        a = s.index("void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,\n                 RwGameCubeVertexFormat *format) {")
        b = s.index("\n}\n", a) + 3
        s = s[:a] + "#pragma %s off\n" % pr + s[a:b] + "#pragma %s reset\n" % pr + s[b:]
    REPL["h_%s_%s" % (ok, pr)] = [(src, s)]
