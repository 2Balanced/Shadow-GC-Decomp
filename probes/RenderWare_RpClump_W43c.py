r'''RenderWare/RpClump.c (wave 43): RpClumpDestroy's member walks, each walk's variables in a block
or at the top of the function, in every order; scored on the function and on RpClumpStreamRead.'''
import os, itertools
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_RpClump_W43b.py")).read().split("REPL = {}")[0])
def walkv(first, term, obj, cb, sfx, place):
    c, e, o = "cur" + sfx, "end" + sfx, "object" + sfx
    s = "    {\n" if place == "b" else ""
    s += "        %s = %s;\n        %s = %s;\n        while (%s != %s) {\n" % (c, first, e, term, c, e)
    s += "            %s = %s;\n            %s = (u32 *)%s[0];\n" % (o, obj.replace("cur", c), c, c)
    s += "            if (%s(%s) == NULL) {\n                break;\n            }\n        }\n" % (cb, o)
    s += "    }\n" if place == "b" else ""
    return s
def decls(sfx, order, indent):
    d = {"c": "u32 *cur%s;\n" % sfx, "e": "u32 *end%s;\n" % sfx, "o": "u32 *object%s;\n" % sfx}
    return "".join(indent + d[k] for k in order)
def bodyv(pa, da, pl, dl):
    top = ""
    if pa == "t": top += decls("1", da, "    ")
    if pl == "t": top += decls("2", dl, "    ") + decls("3", dl, "    ")
    s = CB + "\ninline u32 fn_80457468(u32 *node) {\n" + top + "    fn_80482144(lbl_8056D7F8, node);\n"
    def blk(sfx, order, place, w):
        if place == "b":
            return w.replace("    {\n", "    {\n" + decls(sfx, order, "        "), 1)
        return w
    s += blk("1", da, pa, walkv("(u32 *)node[2]", "node + 2", "cur - 0x10", "ClumpDestroyAtomicCB", "1", pa))
    s += blk("2", dl, pl, walkv("(u32 *)node[4]", "node + 4", "(u32 *)((u8 *)(cur - 1) - clumpLightExtOffset)", "ClumpDestroyLightCB", "2", pl))
    s += blk("3", dl, pl, walkv("(u32 *)node[6]", "node + 6", "(u32 *)((u8 *)(cur - 1) - clumpCameraExtOffset)", "ClumpDestroyCameraCB", "3", pl))
    s += "    {\n" + TAIL + "}\n\n"
    return s
REPL = {}
for pa in "bt":
    for da in itertools.permutations("ceo"):
        for pl in "bt":
            for dl in itertools.permutations("ceo"):
                REPL["v_%s%s_%s%s" % (pa, "".join(da), pl, "".join(dl))] = [(OLD, bodyv(pa, "".join(da), pl, "".join(dl)))]
SCORE = ["fn_80457468", "fn_80457698"]
