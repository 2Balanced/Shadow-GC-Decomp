"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_804436B0 (geometry stream size): the size's start."""
SCORE = ["fn_804436B0"]
NL = chr(10)
CUR = ("        size = 4;" + NL + "        for (i = 0; i < tree[0]; i++) {" + NL)
REPL = {
    "base": [],
    "plus": [(CUR, "        size += 4;" + NL + "        for (i = 0; i < tree[0]; i++) {" + NL)],
    "comma": [(CUR, "        for (i = 0, size = 4; i < tree[0]; i++) {" + NL)],
    "comma2": [(CUR, "        for (size = 4, i = 0; i < tree[0]; i++) {" + NL)],
    "while": [(CUR, "        i = 0;" + NL + "        size = 4;" + NL + "        for (; i < tree[0]; i++) {" + NL)],
}
