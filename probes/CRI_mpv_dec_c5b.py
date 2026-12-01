OLD = """    sel = h->params[6] != 3;
    h->unk2C8 = fn_803D548C;
    h->unk2CC = fn_803D53D8;
    h->sliceFunc = lbl_80518398[type];
    h->unk2C4 = lbl_805C8E28[sel][type];
    h->unk2D0 = lbl_805C8DD8[h->params[4]][sel][type];
"""
D = ("    s32 sel;\n", "    s32 sel;\n    s32 set;\n")
def v(pre, mid=""):
    return OLD.replace("    sel = h->params[6] != 3;\n", pre).replace("lbl_805C8DD8[h->params[4]]", "lbl_805C8DD8[set]")
REPL = {
    "a": [D, (OLD, v("    sel = h->params[6] != 3;\n    set = h->params[4];\n"))],
    "b": [D, (OLD, v("    set = h->params[4];\n    sel = h->params[6] != 3;\n"))],
    "c": [("    s32 sel;\n", "    s32 set;\n    s32 sel;\n"), (OLD, v("    sel = h->params[6] != 3;\n    set = h->params[4];\n"))],
    "d": [("    s32 type;\n", "    s32 set;\n    s32 type;\n"), (OLD, v("    sel = h->params[6] != 3;\n    set = h->params[4];\n"))],
    "e": [("    u32 nxt;\n", "    s32 set;\n    u32 nxt;\n"), (OLD, v("    sel = h->params[6] != 3;\n    set = h->params[4];\n"))],
    "f": [("    SjChunk rest;\n", "    SjChunk rest;\n    s32 set;\n"), (OLD, v("    sel = h->params[6] != 3;\n    set = h->params[4];\n"))],
}
SCORE = ["fn_803D88B4"]
