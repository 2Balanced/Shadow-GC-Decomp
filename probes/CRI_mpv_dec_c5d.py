import itertools
DECL = """            u32 cur;
            u32 nxt;
            s32 bits;
            u32 *ptr;
            u32 top;
            u32 w0;
            u32 w1;

"""
BODY = """            sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
            BS_OPEN(h->ck.data);
            fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data, &h->ck, &rest);
"""
OLD = "        case 0x10: {\n" + DECL + BODY
REPL = {}
names = ["cur", "nxt", "bits", "ptr", "top", "w0", "w1"]
types = {"bits": "s32", "ptr": "u32 *", "d": "u8 *"}
for pos in range(0, 8):
    order = names[:pos] + ["d"] + names[pos:]
    decl = "".join("            %s%s%s;\n" % (types.get(n, "u32"), "" if types.get(n, "u32").endswith("*") else " ", n) for n in order) + "\n"
    for k, body in (("a", BODY.replace("            BS_OPEN(h->ck.data);\n", "            d = h->ck.data;\n            BS_OPEN(d);\n").replace("- h->ck.data", "- d")),
                    ("b", BODY.replace("            BS_OPEN(h->ck.data);\n", "            d = h->ck.data;\n            BS_OPEN(d);\n"))):
        REPL["%s%d" % (k, pos)] = [(OLD, "        case 0x10: {\n" + decl + body)]
SCORE = ["fn_803D9580"]
names2 = ["cur", "nxt", "ptr", "bits", "top", "w0", "w1"]
for pos in range(4, 8):
    order = names2[:pos] + ["d"] + names2[pos:]
    decl = "".join("            %s%s%s;\n" % (types.get(n, "u32"), "" if types.get(n, "u32").endswith("*") else " ", n) for n in order) + "\n"
    body = BODY.replace("            BS_OPEN(h->ck.data);\n", "            d = h->ck.data;\n            BS_OPEN(d);\n").replace("- h->ck.data", "- d")
    REPL["s%d" % pos] = [(OLD, "        case 0x10: {\n" + decl + body)]
