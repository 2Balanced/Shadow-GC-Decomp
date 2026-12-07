"""Wave 53 (R5): fn_804A6F8C - the format block (GQR values built in place, the zero chain)."""
import itertools
SCORE = ["fn_804A6F8C"]
B = """        gqrPos = types[format->positionType] | (format->positionShift << 8);
        gqrPos |= gqrPos << 16;
        gqrNbt = types[format->normalType] | (normalFrac[format->normalType] << 8);
        gqrNbt |= gqrNbt << 16;
        gqrUv = types[format->texCoordType] | (format->texCoordShift << 8);
        gqrUv |= gqrUv << 16;
    } else {
        tri.posSize = 4;
        tri.nbtSize = 4;
        gqrPos = gqrNbt = gqrUv = 0;
    }
"""
P = {
 "a": "        gqrPos = types[format->positionType] | (format->positionShift << 8);\n        gqrPos |= gqrPos << 16;\n",
 "b": "        gqrPos = types[format->positionType];\n        gqrPos |= format->positionShift << 8;\n        gqrPos |= gqrPos << 16;\n",
 "c": "        gqrPos = types[format->positionType] | (format->positionShift << 8);\n        gqrPos = gqrPos | (gqrPos << 16);\n",
 "d": "        gqrPos = (types[format->positionType] | (format->positionShift << 8)) * 0x10001;\n",
}
def pat(k, var, t, sh):
    return P[k].replace("gqrPos", var).replace("types[format->positionType]", t).replace("(format->positionShift << 8)", "(%s << 8)" % sh).replace("format->positionShift << 8", "%s << 8" % sh)
Z = {
 "z3": "        gqrPos = gqrNbt = gqrUv = 0;\n",
 "zc": "        gqrPos = 0;\n        gqrNbt = gqrPos;\n        gqrUv = gqrPos;\n",
 "zr": "        gqrUv = gqrNbt = gqrPos = 0;\n",
 "zs": "        gqrPos = 0;\n        gqrNbt = 0;\n        gqrUv = 0;\n",
}
REPL = {}
for k, order, z, reg in itertools.product(P, ("pnu", "pun"), Z, ("reg", "noreg")):
    parts = {
     "p": pat(k, "gqrPos", "types[format->positionType]", "format->positionShift"),
     "n": pat(k, "gqrNbt", "types[format->normalType]", "normalFrac[format->normalType]"),
     "u": pat(k, "gqrUv", "types[format->texCoordType]", "format->texCoordShift"),
    }
    nb = "".join(parts[c] for c in order) + "    } else {\n        tri.posSize = 4;\n        tri.nbtSize = 4;\n" + Z[z] + "    }\n"
    r = [(B, nb)]
    if reg == "noreg":
        r.append(("    register u32 gqrPos;\n    register u32 gqrNbt;\n    register u32 gqrUv;\n", "    u32 gqrPos;\n    u32 gqrNbt;\n    u32 gqrUv;\n"))
    REPL["%s_%s_%s_%s" % (k, order, z, reg)] = r
_src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
R2 = {}
for k, r in REPL.items():
    if not k.endswith("_reg") or not (k.startswith("a_") or k.startswith("c_")):
        continue
    for pr in ("opt_propagation", "opt_dead_assignments", "opt_common_subs"):
        s = _src
        for o, n in r:
            s = s.replace(o, n)
        a = s.index("void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,\n                 RwGameCubeVertexFormat *format) {")
        b = s.index("\n}\n", a) + 3
        s = s[:a] + "#pragma %s off\n" % pr + s[a:b] + "#pragma %s reset\n" % pr + s[b:]
        R2[k + "_" + pr] = [(_src, s)]
REPL = R2
