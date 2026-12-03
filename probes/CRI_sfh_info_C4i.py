SCORE = ["fn_804016A8"]
OLD = """    *out = SfhSwap32(data->f_80);
    return 1;
}"""
REPL = {
 "vol": [(OLD, """    *(volatile s32 *)out = SfhSwap32(data->f_80);
    return 1;
}""")],
 "volu": [(OLD, """    *(volatile u32 *)out = SfhSwap32(data->f_80);
    return 1;
}""")],
 "vsrc": [(OLD, """    *out = SfhSwap32(*(volatile u32 *)&data->f_80);
    return 1;
}""")],
}
