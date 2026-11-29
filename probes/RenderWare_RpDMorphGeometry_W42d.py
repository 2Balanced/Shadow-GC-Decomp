"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_804436B0 (geometry stream size): the stride sum."""
import itertools
SCORE = ["fn_804436B0"]
NL = chr(10)
CUR = ("            size += entry[6] * (((flags & 0x10) ? 0xC : 0) + ((flags & 0x8) ? 0x4 : 0) +" + NL +
       "                                ((flags & 0x4) ? 0x8 : 0) + ((flags & 0x2) ? 0xC : 0));" + NL)
T = {"10": "((flags & 0x10) ? 0xC : 0)", "8": "((flags & 0x8) ? 0x4 : 0)", "4": "((flags & 0x4) ? 0x8 : 0)", "2": "((flags & 0x2) ? 0xC : 0)"}
REPL = {"base": []}
for p in itertools.permutations(["2", "10", "8", "4"]):
    e = " + ".join(T[x] for x in p)
    REPL["L_" + "_".join(p)] = [(CUR, "            size += entry[6] * (" + e + ");" + NL)]
    e2 = T[p[0]] + " + (" + T[p[1]] + " + " + T[p[2]] + " + " + T[p[3]] + ")"
    REPL["R_" + "_".join(p)] = [(CUR, "            size += entry[6] * (" + e2 + ");" + NL)]
SZ = ("    size = 0;" + NL + "    tree = *(u32 **)(owner + lbl_805F1428);" + NL + "    if (tree != NULL) {" + NL + "        size = 4;" + NL +
      "        for (i = 0; i < tree[0]; i++) {" + NL)
