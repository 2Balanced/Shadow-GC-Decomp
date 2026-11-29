"""Wave 42, RenderWare/RpCollision.c: fn_80441BF8 (box query), the leaf loop's locals."""
SCORE = ["fn_80441BF8"]
NL = chr(10)
DECL = ("                u16 start;" + NL + "                u16 count;" + NL + "                u32 clip;" + NL +
        "                s32 end;" + NL + "                u16 i;" + NL)
LOOP = ("                end = start + count;" + NL + "                for (i = start; i < end; i++) {" + NL +
        "                    u16 index = tree->map != NULL ? tree->map[i] : i;" + NL)
FLAGS = ("(tree->bbox.inf.y < box->inf.y ? 4 : 0) |" + NL +
         "                                       (tree->bbox.inf.x < box->inf.x ? 1 : 0) |")
FLAGS2 = ("(tree->bbox.inf.x < box->inf.x ? 1 : 0) |" + NL +
          "                                       (tree->bbox.inf.y < box->inf.y ? 4 : 0) |")
def dl(*names):
    m = {"start": "u16 start;", "count": "u16 count;", "clip": "u32 clip;", "end": "s32 end;", "i": "u16 i;"}
    return "".join("                " + m[n] + NL for n in names)
LOOP_T = ("                for (i = start; i < start + count; i++) {" + NL +
          "                    u16 index = tree->map != NULL ? tree->map[i] : i;" + NL)
REPL = {
    "base": [],
    "flags": [(FLAGS, FLAGS2)],
    "icl": [(DECL, dl("i", "clip", "start", "count", "end"))],
    "icl_t": [(DECL, dl("i", "clip", "start", "count")), (LOOP, LOOP_T)],
    "endicl": [(DECL, dl("end", "i", "clip", "start", "count"))],
    "endicl_t2": [(DECL, dl("end", "i", "clip", "start", "count")),
                  (LOOP, LOOP.replace("u16 index = tree->map != NULL ? tree->map[i] : i;", "s32 index = (u16)(tree->map != NULL ? tree->map[i] : i);"))],
    "icl_t2": [(DECL, dl("i", "clip", "start", "count")), (LOOP, LOOP_T.replace("u16 index = tree->map != NULL ? tree->map[i] : i;", "s32 index = (u16)(tree->map != NULL ? tree->map[i] : i);"))],
    "idx32": [(LOOP, LOOP.replace("u16 index", "u32 index"))],
}
