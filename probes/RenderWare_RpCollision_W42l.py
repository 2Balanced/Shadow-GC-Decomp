"""Wave 42, RenderWare/RpCollision.c: fn_80441BF8 (box query), the leaf loop's locals: declaration
order, the bound as a local or an expression, and the triangle index's type."""
import itertools
SCORE = ["fn_80441BF8"]
NL = chr(10)
I = "                "
DECL = (I + "u16 start;" + NL + I + "u16 count;" + NL + I + "u32 clip;" + NL +
        I + "s32 end;" + NL + I + "u16 i;" + NL)
LOOP = (I + "end = start + count;" + NL + I + "for (i = start; i < end; i++) {" + NL +
        I + "    u16 index = tree->map != NULL ? tree->map[i] : i;" + NL)
M = {"start": "u16 start;", "count": "u16 count;", "clip": "u32 clip;", "end": "s32 end;", "i": "u16 i;"}
IDX = {"u16": "u16 index = tree->map != NULL ? tree->map[i] : i;",
       "s32c": "s32 index = (u16)(tree->map != NULL ? tree->map[i] : i);",
       "u32": "u32 index = tree->map != NULL ? tree->map[i] : i;"}
REPL = {"base": []}
for perm in itertools.permutations(["end", "i", "clip"]):
    for idx, itext in IDX.items():
        for endv in ("var", "expr"):
            names = list(perm) + ["start", "count"]
            if endv == "expr":
                names = [n for n in names if n != "end"]
                loop = (I + "for (i = start; i < start + count; i++) {" + NL + I + "    " + itext + NL)
            else:
                loop = (I + "end = start + count;" + NL + I + "for (i = start; i < end; i++) {" + NL + I + "    " + itext + NL)
            decl = "".join(I + M[n] + NL for n in names)
            REPL["_".join(perm) + "_" + idx + "_" + endv] = [(DECL, decl), (LOOP, loop)]
