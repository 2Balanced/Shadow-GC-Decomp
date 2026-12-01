SYMBOLS = {"fn_803CE600": "void fn_803CE600(AxrnaHn *hn, int sw) {"}
PRE = """    int i;
    AxrnaAddr addr;
    if (hn == 0) {
        return;
    }
    if (sw == axrna_get_play(hn)) {
        return;
    }
    fn_803CDB50();
    if (sw == 1) {
        int ofs;
        if (hn->lastpos == 0 || hn->lastpos > 0x800) {
            ofs = 0;
        } else {
            ofs = 0x800;
        }
        for (i = 0; i < hn->nch_tr; i++) {
%s
            fn_803865F8(hn->vc[i], &addr);
            fn_80386348(hn->vc[i], 1);
        }
        hn->stat |= 2;
    } else if (sw == 0) {
        for (i = 0; i < hn->nch_tr; i++) {
            if (hn->vc[i] != 0) {
                fn_80386348(hn->vc[i], 0);
            }
        }
        hn->stat &= 1;
    } else {
        fn_803CDAC4("E1070309:Illegal parameter(sw).\\n");
    }
    fn_803CDB30();
"""
V = {}
V["a"] = PRE % """            int top, end, cur;
            if (hn->vc[i] == 0) {
                continue;
            }
            end = hn->size - 1;
            top = hn->adr[i];
            end = top + end;
            cur = top + ofs;
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = top >> 16;
            addr.loop_lo = top;
            addr.end_hi = end >> 16;
            addr.end_lo = end;
            addr.cur_hi = cur >> 16;
            addr.cur_lo = cur;"""
V["b"] = PRE % """            if (hn->vc[i] == 0) {
                continue;
            }
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = hn->adr[i] >> 16;
            addr.loop_lo = hn->adr[i];
            addr.end_hi = (hn->adr[i] + hn->size - 1) >> 16;
            addr.end_lo = hn->adr[i] + hn->size - 1;
            addr.cur_hi = (hn->adr[i] + ofs) >> 16;
            addr.cur_lo = hn->adr[i] + ofs;"""
V["c"] = PRE % """            if (hn->vc[i] == 0) {
                continue;
            }
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = hn->adr[i] >> 16;
            addr.loop_lo = hn->adr[i];
            addr.end_hi = (hn->adr[i] + (hn->size - 1)) >> 16;
            addr.end_lo = hn->adr[i] + (hn->size - 1);
            addr.cur_hi = (hn->adr[i] + ofs) >> 16;
            addr.cur_lo = hn->adr[i] + ofs;"""
V["d"] = PRE % """            int top, end, cur;
            if (hn->vc[i] == 0) {
                continue;
            }
            top = hn->adr[i];
            end = (hn->size - 1) + top;
            cur = top + ofs;
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = top >> 16;
            addr.loop_lo = top;
            addr.end_hi = end >> 16;
            addr.end_lo = end;
            addr.cur_hi = cur >> 16;
            addr.cur_lo = cur;"""
V["e"] = PRE % """            int top, end, cur;
            if (hn->vc[i] == 0) {
                continue;
            }
            top = hn->adr[i];
            cur = top + ofs;
            end = top + (hn->size - 1);
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = top >> 16;
            addr.loop_lo = top;
            addr.end_hi = end >> 16;
            addr.end_lo = end;
            addr.cur_hi = cur >> 16;
            addr.cur_lo = cur;"""
V["f"] = PRE % """            int len, top;
            if (hn->vc[i] == 0) {
                continue;
            }
            len = hn->size;
            top = hn->adr[i];
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = top >> 16;
            addr.loop_lo = top;
            addr.end_hi = (top + len - 1) >> 16;
            addr.end_lo = top + len - 1;
            addr.cur_hi = (top + ofs) >> 16;
            addr.cur_lo = top + ofs;"""
BODIES = {"fn_803CE600": V}
import itertools
V2 = {}
STORES = """            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = top >> 16;
            addr.loop_lo = top;
            addr.end_hi = end >> 16;
            addr.end_lo = end;
            addr.cur_hi = cur >> 16;
            addr.cur_lo = cur;"""
forms = {
 "A": "            top = hn->adr[i];\n            end = top + (hn->size - 1);\n            cur = top + ofs;\n",
 "B": "            top = hn->adr[i];\n            cur = top + ofs;\n            end = top + hn->size - 1;\n",
 "C": "            top = hn->adr[i];\n            end = top + hn->size - 1;\n            cur = top + ofs;\n",
 "D": "            end = hn->size - 1;\n            top = hn->adr[i];\n            cur = top + ofs;\n            end += top;\n",
}
for perm in itertools.permutations(["top", "end", "cur"]):
    for fk, fv in forms.items():
        V2["%s_%s" % ("".join(p[0] for p in perm), fk)] = PRE % ("            int %s, %s, %s;\n            if (hn->vc[i] == 0) {\n                continue;\n            }\n" % perm + fv + STORES)
BODIES = {"fn_803CE600": V2}
V3 = {}
DECL = "            int top, end, cur;\n            if (hn->vc[i] == 0) {\n                continue;\n            }\n"
V3["G"] = PRE % (DECL + "            top = hn->adr[i];\n            cur = top + ofs;\n            end = top + (hn->size - 1);\n" + STORES)
V3["H"] = PRE % (DECL + """            top = hn->adr[i];
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = top >> 16;
            addr.loop_lo = top;
            end = top + hn->size - 1;
            addr.end_hi = end >> 16;
            addr.end_lo = end;
            cur = top + ofs;
            addr.cur_hi = cur >> 16;
            addr.cur_lo = cur;""")
V3["I"] = PRE % (DECL + "            top = hn->adr[i];\n            end = hn->size - 1 + top;\n            cur = top + ofs;\n" + STORES)
V3["J"] = PRE % (DECL + "            top = hn->adr[i];\n            cur = ofs + top;\n            end = hn->size + top - 1;\n" + STORES)
V3["K"] = PRE % (DECL + "            end = hn->size - 1;\n            top = hn->adr[i];\n            end += top;\n            cur = top + ofs;\n" + STORES)
V3["L"] = PRE % ("            int top, cur, end;\n            if (hn->vc[i] == 0) {\n                continue;\n            }\n" + "            top = hn->adr[i];\n            cur = top + ofs;\n            end = top + hn->size - 1;\n" + STORES)
V3["M"] = PRE % (DECL.replace("int top, end, cur;", "int top, end, cur, len;") + "            len = hn->size;\n            top = hn->adr[i];\n            cur = top + ofs;\n            end = top + len - 1;\n" + STORES)
BODIES = {"fn_803CE600": V3}
V4 = {}
V4["N"] = PRE % ("            int top;\n            if (hn->vc[i] == 0) {\n                continue;\n            }\n" + """            top = hn->adr[i];
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = top >> 16;
            addr.loop_lo = top;
            addr.end_hi = (top + hn->size - 1) >> 16;
            addr.end_lo = top + hn->size - 1;
            addr.cur_hi = (top + ofs) >> 16;
            addr.cur_lo = top + ofs;""")
V4["O"] = PRE % ("            int top, end;\n            if (hn->vc[i] == 0) {\n                continue;\n            }\n" + """            top = hn->adr[i];
            end = top + hn->size - 1;
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = top >> 16;
            addr.loop_lo = top;
            addr.end_hi = end >> 16;
            addr.end_lo = end;
            addr.cur_hi = (top + ofs) >> 16;
            addr.cur_lo = top + ofs;""")
V4["P"] = PRE % ("            int top, end, cur;\n            if (hn->vc[i] == 0) {\n                continue;\n            }\n" + """            end = hn->size - 1;
            top = hn->adr[i];
            cur = top + ofs;
            end = top + end;
""" + STORES)
V4["Q"] = PRE % ("            int top, end, cur;\n            if (hn->vc[i] == 0) {\n                continue;\n            }\n" + """            end = hn->size;
            top = hn->adr[i];
            cur = top + ofs;
            end = top + end - 1;
""" + STORES)
BODIES = {"fn_803CE600": V4}
