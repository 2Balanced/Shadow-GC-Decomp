SCORE = ["fn_803F6DB8"]
IE_OLD = """    if (flag != 0) {
        return 0;
    }
    if (code == 0x80) {
        return 1;
    }
    if (len <= 4 && fn_803EF280(hn, hn->x1FC8) == 1) {
        return 1;
    }
    return 0;"""
IE_NEW = """    if (flag == 0) {
        if (code == 0x80) {
            return 1;
        }
        if (len <= 4 && fn_803EF280(hn, hn->x1FC8) == 1) {
            return 1;
        }
    }
    return 0;"""
E_OLD = """        if ((err = fn_803F5F78(hn, &cd, sj, code, &res)) != 0) {
            goto end;
        }
"""
E = {
    "e0": E_OLD,
    "e1": """        if ((err = fn_803F5F78(hn, &cd, sj, code, &res)) != 0) {
            return err;
        }
""",
    "e2": """        err = fn_803F5F78(hn, &cd, sj, code, &res);
        if (err != 0) {
            goto end;
        }
""",
    "e3": """        if ((err = fn_803F5F78(hn, &cd, sj, code, &res)) != 0) {
            goto end;
        } else {
        }
""",
}
REPL = {}
for k, e in E.items():
    REPL[k] = [(IE_OLD, IE_NEW), (E_OLD, e)]
