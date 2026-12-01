DECL = """            u32 cur;
            u32 nxt;
            s32 bits;
            u32 *ptr;
            u32 top;
            u32 w0;
            u32 w1;

"""
FDECL = DECL.replace("            ", "    ").replace("\n\n", "\n")
OLD10 = "        case 0x10: {\n" + DECL
OLD20 = "        case 0x20: {\n" + DECL
def at(anchor, before=False):
    return [(OLD10, "        case 0x10: {\n"), (OLD20, "        case 0x20: {\n"), (anchor, (FDECL + anchor) if before else (anchor + FDECL))]
REPL = {
    "top": at("    SjChunk ck;\n", True),
    "afterrest2": at("    SjChunk rest2;\n"),
    "afterdata": at("    char *data;\n"),
    "afterlen": at("    s32 len;\n"),
    "aftertype": at("    s32 type;\n"),
    "aftererr": at("    s32 err;\n"),
    "afterret": at("    s32 ret;\n"),
    "aftercb": at("    s32 cb;\n"),
    "aftermask": at("    u32 mask = 0xFFFFFFFF;\n"),
}
SCORE = ["fn_803D9580"]
ANCH = ["    SjChunk rest2;\n", "    char *data;\n", "    s32 err;\n", "    s32 cb;\n", "    u32 mask = 0xFFFFFFFF;\n"]
REPL = {}
for ai, a in enumerate(ANCH):
    for nm, vs in [("b", ["s32 bits;"]), ("p", ["u32 *ptr;"]), ("bp", ["s32 bits;", "u32 *ptr;"]), ("pb", ["u32 *ptr;", "s32 bits;"])]:
        for which in ["10", "20", "both"]:
            reps = []
            for case, old in (("10", OLD10), ("20", OLD20)):
                if which in (case, "both"):
                    new = old
                    for v in vs:
                        new = new.replace("            %s\n" % v, "")
                    reps.append((old, new))
            decl = "".join("    %s\n" % v for v in vs)
            reps.append((a, a + decl))
            REPL["%s_%s_%d" % (nm, which, ai)] = reps
