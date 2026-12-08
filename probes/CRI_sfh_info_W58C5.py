"""sfh_info wave 58 (C5): the stwbrx rule is a pre-allocation peephole on a store whose value's
definition is the rlwinm/rlwimi chain; a stored variable whose definition is a surviving copy
keeps the chain and a plain stw.  Variants of fn_8040102C on the current file."""
SCORE = ["fn_8040102C"]
OLD = """    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    *out = SfhSwap32(data->f_C0);
    return 1;
}"""
SW2 = """static inline u32 SfhSwap32b(u32 v) {
    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | (v >> 24);
}

s32 fn_8040102C("""
def fn(body, pre="", post=""):
    r = [(OLD, body), ("s32 fn_8040102C(", SW2)]
    if pre:
        r.append(("static inline u32 SfhSwap32b", pre + "static inline u32 SfhSwap32b"))
    return r
REPL = {}
REPL["v1"] = fn("""    s32 v = 0;
    *out = v;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    v = SfhSwap32b(data->f_C0);
    *out = v;
    return 1;
}""")
OFF = "#pragma opt_propagation off\n"
def wrap(name, body):
    r = fn(body)
    r.append(("s32 fn_8040102C(", OFF + "s32 fn_8040102C("))
    REPL[name] = r
wrap("p1", """    s32 v = 0;
    *out = v;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    v = SfhSwap32b(data->f_C0);
    *out = v;
    return 1;
}
#pragma opt_propagation reset""")
wrap("p2", """    s32 v;
    s32 t;
    v = 0;
    *out = v;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    t = SfhSwap32b(data->f_C0);
    v = t;
    *out = v;
    return 1;
}
#pragma opt_propagation reset""")
wrap("p3", """    s32 t;
    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    t = SfhSwap32b(data->f_C0);
    *out = t;
    return 1;
}
#pragma opt_propagation reset""")
