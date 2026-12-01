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
            fn_803D86FC(h, h->ck.data, h->ck.len);
            fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data, &h->ck, &rest2);
"""
OLD = "        case 0x20: {\n" + DECL + BODY
types = {"bits": "s32", "ptr": "u32 *", "d": "u8 *"}
REPL = {}
def mk(order, body):
    decl = "".join("            %s%s%s;\n" % (types.get(n, "u32"), "" if types.get(n, "u32").endswith("*") else " ", n) for n in order) + "\n"
    return [(OLD, "        case 0x20: {\n" + decl + body)]
B1 = BODY.replace("            BS_OPEN(h->ck.data);\n", "            d = h->ck.data;\n            BS_OPEN(d);\n")
B2 = B1.replace("- h->ck.data", "- d")
B3 = B2.replace("fn_803D86FC(h, h->ck.data,", "fn_803D86FC(h, d,")
for base_n, base in (("o", ["cur", "nxt", "bits", "ptr", "top", "w0", "w1"]), ("r", ["cur", "nxt", "ptr", "bits", "top", "w0", "w1"])):
    for pos in range(0, 8):
        order = base[:pos] + ["d"] + base[pos:]
        for k, b in (("1", B1), ("2", B2), ("3", B3)):
            REPL["%s%s_%d" % (base_n, k, pos)] = mk(order, b)
    REPL[base_n] = mk(base, BODY)
SCORE = ["fn_803D9580"]
