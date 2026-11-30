"""fn_803FE4A4 loop body (wave 46 c7)."""
OLD = """    for (i = 0; i < 3; i++) {
        list->e[i].a = 0;
        list->e[i].b = 0;
        list->e[i].c = 0;
        list->e[i].d = 0;
        fn_803EFBA4(hn, sj, i, &list->e[i]);
    }"""
ALTS = {"z": (OLD, [
"""    for (i = 0; i < 3; i++) {
        SfdEnt *e = &list->e[i];

        e->a = 0;
        e->b = 0;
        e->c = 0;
        e->d = 0;
        fn_803EFBA4(hn, sj, i, e);
    }""",
"""    SfdEnt *e;

    for (i = 0; i < 3; i++) {
        e = &list->e[i];
        e->a = 0;
        e->b = 0;
        e->c = 0;
        e->d = 0;
        fn_803EFBA4(hn, sj, i, e);
    }""",
"""    for (i = 0; i < 3; i++) {
        list->e[i].a = 0;
        list->e[i].b = 0;
        list->e[i].c = 0;
        list->e[i].d = 0;
    }""",
])}
