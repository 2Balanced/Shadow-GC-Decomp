"""Wave 44 (w3): fn_80465ED4 written with record types instead of word arithmetic."""
import os
SCORE = ["fn_80465ED4"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpGameCubeVertex.c"), encoding="utf-8").read()
_a = _src.index("u32 *fn_80465ED4(")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
TYPES = """typedef struct RpGCStream {
    u8 *data;
    u32 type;
    s8 links[16];
} RpGCStream;

typedef struct RpGCArray {
    u8 *data;
    u32 count;
} RpGCArray;

"""
def fn(decl, hb="(streams & 0x1FFFFFFF) * 8", l1="bytes += remaps[i].unk4 * rwElementSize(inputs[i].type);",
       l2a="result[i].data = (u8 *)result + offset;", pre3="", test="remaps[i].remap[j] == -1", tailcopy="result[i].count = remaps[i].unk4;",
       head="    u32 headerBytes = %s;\n    RpGCArray *result;\n    u32 bytes = headerBytes;\n"):
    return [(FN, TYPES + """RpGCArray *fn_80465ED4(RpGCIndexRemap *remaps, RpGCStream *inputs, u32 streams, u32 vertices) {
""" + head % hb + """    { u32 i; for (i = 0; i < streams; i++) {
        """ + l1 + """
    }}
    result = (RpGCArray *)RwMalloc(bytes, 0x3050D);
    if (result == NULL) return NULL;
    memset(result, 0, headerBytes);
    { u32 i, offset; for (i = 0, offset = headerBytes; i < streams; i++) {
        """ + l2a + """
        offset += remaps[i].unk4 * rwElementSize(inputs[i].type);
    }}
    { u32 i; for (i = 0; i < streams; i++) {
""" + "".join("        %s\n" % d for d in decl) + pre3 + """        { for (j = 0; j < vertices; j++) {
            if (""" + test + """) {
                memcpy(dest, source, size);
                dest += size;
            }
            source += size;
        }}
        """ + tailcopy + """
    }}
    return result;
}
""")]
J = "u32 j;"
S = "u32 size = rwElementSize(inputs[i].type);"
C = "u8 *source = inputs[i].data;"
D = "u8 *dest = result[i].data;"
REPL = {"cur": [], "t_j_s_c_d": fn([J, S, C, D]), "t_s_c_d_j": fn([S, C, D, J]), "t_j_s_d_c": fn([J, S, D, C]),
        "t_s_j_c_d": fn([S, J, C, D]), "t_j_c_d_s": fn([J, C, D, S]), "t_c_d_j_s": fn([C, D, J, S]),
        "t_hb": fn([J, S, C, D], hb="streams * sizeof(RpGCArray)"),
        "t_remap": fn([J, S, C, D, "s32 *remap;"], test="(remap = remaps[i].remap, remap[j] == -1)")}

import itertools
def inl(order, jfirst=True, remapval=False, tail="result[i].count = remaps[i].unk4;"):
    P = {"r": "const RpGCIndexRemap *remap" if not remapval else "const s32 *remap", "d": "u8 *dest", "c": "const u8 *source", "s": "u32 size", "v": "u32 vertices"}
    A = {"r": "&remaps[i]" if not remapval else "remaps[i].remap", "d": "result[i].data", "c": "inputs[i].data", "s": "rwElementSize(inputs[i].type)", "v": "vertices"}
    helper = ("static inline void CopyKept(" + ", ".join(P[c] for c in order) + ") {\n    u32 j;\n    for (j = 0; j < vertices; j++) {\n        if ("
              + ("remap->remap[j]" if not remapval else "remap[j]") + " == -1) {\n            memcpy(dest, source, size);\n            dest += size;\n        }\n        source += size;\n    }\n}\n\n")
    body = fn([], pre3="")[0][1]
    a = body.index("        { for (j = 0; j < vertices; j++) {")
    b = body.index("        }}\n", a) + len("        }}\n")
    body = body[:a] + "        CopyKept(" + ", ".join(A[c] for c in order) + ");\n" + body[b:]
    i = body.index("RpGCArray *fn_80465ED4(")
    return [(FN, body[:i] + helper + body[i:])]
for o in ("rdcsv", "rcdsv", "scdrv", "sdcrv", "rscdv", "dcsrv", "cdsrv", "srcdv"):
    REPL["i_" + o] = inl(o)
REPL["iv_rcdsv"] = inl("rcdsv", remapval=True)
REPL["iv_scdrv"] = inl("scdrv", remapval=True)

def top(decls, shared_i=True, offs_in=False):
    d = {"h": "u32 headerBytes;", "r": "RpGCArray *result;", "b": "u32 bytes;", "i": "u32 i;", "o": "u32 offset;", "j": "u32 j;",
         "s": "u32 size;", "c": "u8 *source;", "d": "u8 *dest;"}
    body = "RpGCArray *fn_80465ED4(RpGCIndexRemap *remaps, RpGCStream *inputs, u32 streams, u32 vertices) {\n"
    body += "".join("    %s\n" % d[c] for c in decls)
    body += """
    headerBytes = (streams & 0x1FFFFFFF) * 8;
    bytes = headerBytes;
    for (i = 0; i < streams; i++) {
        bytes += remaps[i].unk4 * rwElementSize(inputs[i].type);
    }
    result = (RpGCArray *)RwMalloc(bytes, 0x3050D);
    if (result == NULL) {
        return NULL;
    }
    memset(result, 0, headerBytes);
    offset = headerBytes;
    for (i = 0; i < streams; i++) {
        result[i].data = (u8 *)result + offset;
        offset += remaps[i].unk4 * rwElementSize(inputs[i].type);
    }
    for (i = 0; i < streams; i++) {
        size = rwElementSize(inputs[i].type);
        source = inputs[i].data;
        dest = result[i].data;
        for (j = 0; j < vertices; j++) {
            if (remaps[i].remap[j] == -1) {
                memcpy(dest, source, size);
                dest += size;
            }
            source += size;
        }
        result[i].count = remaps[i].unk4;
    }
    return result;
}
"""
    return [(FN, TYPES + body)]
for o in ("hrbiojscd", "hrbiosjcd", "hrbioscdj", "hrbijscdo", "scdjhrbio", "hrbscdijo", "hrbiojcds", "ijhrboscd", "hrbosijcd", "hbrisojcd", "jscdhrbio", "sjcdhrbio"):
    REPL["top_" + o] = top(o)
