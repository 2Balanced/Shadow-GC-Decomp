SYMBOLS = {"fn_803CF64C": "void fn_803CF64C(void) {"}
HEAD = """
    if (axrna_res_cnt == 0) {
        if (axrna_res_ext == 0) {
            axrna_res_num = AXRNA_MAX_RES;
            axrna_res_size = 0x40000;
            axrna_res_aram = fn_80381A78(0x40000);
        }
        memset(axrna_res, 0, sizeof(axrna_res));
"""
TAIL = """
    }
    axrna_res_cnt++;
"""
B = {}
B["int_i"] = "    int i;" + HEAD + """        for (i = 0; i < axrna_res_num; i++) {
            axrna_res[i].adr = (axrna_res_aram + i * 0x2000) >> 1;
            axrna_res[i].size = 0x1000;
        }""" + TAIL
B["u_div2"] = "    unsigned long i;" + HEAD + """        for (i = 0; i < axrna_res_num; i++) {
            axrna_res[i].adr = (axrna_res_aram + i * 0x2000) / 2;
            axrna_res[i].size = 0x1000;
        }""" + TAIL
B["ptr"] = "    unsigned long i;\n    AxrnaRes *res;" + HEAD + """        for (i = 0, res = axrna_res; i < axrna_res_num; i++, res++) {
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            res->size = 0x1000;
        }""" + TAIL
B["int_ptr"] = "    int i;\n    AxrnaRes *res;" + HEAD + """        for (i = 0, res = axrna_res; i < axrna_res_num; i++, res++) {
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            res->size = 0x1000;
        }""" + TAIL
B["int_sz"] = "    int i;" + HEAD + """        for (i = 0; i < axrna_res_num; i++) {
            axrna_res[i].adr = (axrna_res_aram + i * 0x1000 * 2) / 2;
            axrna_res[i].size = 0x1000;
        }""" + TAIL
B["ofs"] = "    unsigned long i;\n    unsigned long ofs;" + HEAD + """        for (i = 0, ofs = 0; i < axrna_res_num; i++, ofs += 0x2000) {
            axrna_res[i].adr = (axrna_res_aram + ofs) >> 1;
            axrna_res[i].size = 0x1000;
        }""" + TAIL
BODIES = {"fn_803CF64C": B}
B2 = {}
def mk(decl, loop):
    return decl + HEAD + loop + TAIL
B2["ptr_swap"] = mk("    unsigned long i;\n    AxrnaRes *res;", """        for (i = 0, res = axrna_res; i < axrna_res_num; i++, res++) {
            res->adr = (i * 0x2000 + axrna_res_aram) >> 1;
            res->size = 0x1000;
        }""")
B2["ptr_ofs"] = mk("    unsigned long i;\n    unsigned long ofs;\n    AxrnaRes *res;", """        for (i = 0, ofs = 0, res = axrna_res; i < axrna_res_num; i++, res++, ofs += 0x2000) {
            res->adr = (axrna_res_aram + ofs) >> 1;
            res->size = 0x1000;
        }""")
B2["ptr_first"] = mk("    AxrnaRes *res;\n    unsigned long i;", """        for (i = 0, res = axrna_res; i < axrna_res_num; i++, res++) {
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            res->size = 0x1000;
        }""")
B2["ptr_resinit"] = mk("    unsigned long i;\n    AxrnaRes *res = axrna_res;", """        for (i = 0; i < axrna_res_num; i++, res++) {
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            res->size = 0x1000;
        }""")
B2["ptr_sizefirst"] = mk("    unsigned long i;\n    AxrnaRes *res;", """        for (i = 0, res = axrna_res; i < axrna_res_num; i++, res++) {
            res->size = 0x1000;
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
        }""")
B2["ptr_mul"] = mk("    unsigned long i;\n    AxrnaRes *res;", """        for (i = 0, res = axrna_res; i < axrna_res_num; i++, res++) {
            res->adr = (axrna_res_aram + i * 0x1000 * 2) >> 1;
            res->size = 0x1000;
        }""")
B2["idx_res"] = mk("    unsigned long i;\n    AxrnaRes *res;", """        for (i = 0; i < axrna_res_num; i++) {
            res = &axrna_res[i];
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            res->size = 0x1000;
        }""")
BODIES = {"fn_803CF64C": B2}
B3 = {}
L = """            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            res->size = 0x1000;
"""
B3["int_ptr2"] = mk("    int i;\n    AxrnaRes *res;", "        for (i = 0, res = axrna_res; i < axrna_res_num; i++, res++) {\n" + L + "        }")
B3["ptr_inc_in"] = mk("    unsigned long i;\n    AxrnaRes *res;", "        res = axrna_res;\n        for (i = 0; i < axrna_res_num; i++) {\n" + L + "            res++;\n        }")
B3["ptr_while"] = mk("    unsigned long i;\n    AxrnaRes *res;", "        res = axrna_res;\n        i = 0;\n        while (i < axrna_res_num) {\n" + L + "            res++;\n            i++;\n        }")
B3["ptr_pp"] = mk("    unsigned long i;\n    AxrnaRes *res;", """        for (i = 0, res = axrna_res; i < axrna_res_num; i++) {
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            (res++)->size = 0x1000;
        }""")
B3["ptr_num"] = mk("    unsigned long i;\n    unsigned long num;\n    AxrnaRes *res;", """        num = axrna_res_num;
        for (i = 0, res = axrna_res; i < num; i++, res++) {
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            res->size = 0x1000;
        }""")
B3["ptr_aram"] = mk("    unsigned long i;\n    unsigned long aram;\n    AxrnaRes *res;", """        aram = axrna_res_aram;
        for (i = 0, res = axrna_res; i < axrna_res_num; i++, res++) {
            res->adr = (aram + i * 0x2000) >> 1;
            res->size = 0x1000;
        }""")
B3["idx2"] = mk("    unsigned long i;", """        for (i = 0; i < axrna_res_num; i++) {
            (axrna_res + i)->adr = (axrna_res_aram + i * 0x2000) >> 1;
            (axrna_res + i)->size = 0x1000;
        }""")
BODIES = {"fn_803CF64C": B3}
B4 = {}
for nm, decl in [("o_first", "    unsigned long ofs;\n    unsigned long i;\n    unsigned long num;\n    AxrnaRes *res;"),
                 ("o_last", "    unsigned long i;\n    unsigned long num;\n    AxrnaRes *res;\n    unsigned long ofs;"),
                 ("o_first2", "    unsigned long ofs;\n    AxrnaRes *res;\n    unsigned long num;\n    unsigned long i;")]:
    B4[nm] = mk(decl, """        num = axrna_res_num;
        for (i = 0, ofs = 0, res = axrna_res; i < num; i++, res++, ofs += 0x2000) {
            res->adr = (axrna_res_aram + ofs) >> 1;
            res->size = 0x1000;
        }""")
B4["num_first"] = mk("    unsigned long num;\n    unsigned long i;\n    AxrnaRes *res;", """        num = axrna_res_num;
        for (i = 0, res = axrna_res; i < num; i++, res++) {
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            res->size = 0x1000;
        }""")
B4["res_first"] = mk("    AxrnaRes *res;\n    unsigned long num;\n    unsigned long i;", """        num = axrna_res_num;
        for (i = 0, res = axrna_res; i < num; i++, res++) {
            res->adr = (axrna_res_aram + i * 0x2000) >> 1;
            res->size = 0x1000;
        }""")
BODIES = {"fn_803CF64C": B4}
