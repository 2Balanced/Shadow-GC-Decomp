"""fn_803FE170 store order (wave 46 c7)."""
OLD = """        stm[i].p08 = NULL;
        stm[i].f_04 = 0;
        stm[i].f_00 = 0;
        stm[i].hdl = tbl[i];
"""
ALTS = {"s": (OLD, [
"""        stm[i].p08 = NULL;
        stm[i].hdl = tbl[i];
        stm[i].f_04 = 0;
        stm[i].f_00 = 0;
""",
"""        SfdHdlFn *h;
        stm[i].p08 = NULL;
        h = tbl[i];
        stm[i].f_04 = 0;
        stm[i].f_00 = 0;
        stm[i].hdl = h;
""",
"""        SfdHdlFn *h = tbl[i];
        stm[i].p08 = NULL;
        stm[i].f_04 = 0;
        stm[i].f_00 = 0;
        stm[i].hdl = h;
""",
"""        stm[i].p08 = NULL;
        stm[i].hdl = tbl[i];
        fn_803FDD14(hn, i, 0);
        fn_803FDD34(hn, i, 0);
""",
"""        stm[i].p08 = NULL;
        stm[i].hdl = tbl[i];
        stm[i].f_04 = stm[i].f_00 = 0;
""",
"""        stm[i].p08 = NULL;
        stm[i].f_04 = stm[i].f_00 = 0;
        stm[i].hdl = tbl[i];
""",
])}
