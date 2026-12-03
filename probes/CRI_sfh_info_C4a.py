"""SfhSwap32 as an asm statement (wave 50, C4)."""
SCORE = ["fn_804016A8", "fn_80401618", "fn_8040157C"]
OLD = """    *out = SfhSwap32(data->f_80);
    return 1;
}"""
REPL = {
 "asm1": [(OLD, """    {
        register u32 v = data->f_80;
        register u32 r;
        asm {
            rlwinm r, v, 8, 8, 15
            rlwimi r, v, 24, 0, 7
            rlwimi r, v, 24, 16, 23
            rlwimi r, v, 8, 24, 31
        }
        *out = r;
    }
    return 1;
}""")],
 "asm2": [("static inline s16 SfhSwap16", """static inline u32 SfhSwapA(register u32 v) {
    register u32 r;
    asm {
        rlwinm r, v, 8, 8, 15
        rlwimi r, v, 24, 0, 7
        rlwimi r, v, 24, 16, 23
        rlwimi r, v, 8, 24, 31
    }
    return r;
}

static inline s16 SfhSwap16"""), (OLD, """    *out = SfhSwapA(data->f_80);
    return 1;
}""")],
 "asm3": [("static inline s16 SfhSwap16", """static asm u32 SfhSwapB(register u32 v) {
    rlwinm r0, v, 8, 8, 15
    rlwimi r0, v, 24, 0, 7
    rlwimi r0, v, 24, 16, 23
    rlwimi r0, v, 8, 24, 31
    mr r3, r0
    blr
}

static inline s16 SfhSwap16"""), (OLD, """    *out = SfhSwapB(data->f_80);
    return 1;
}""")],
 "intr": [(OLD, """    {
        u32 v = data->f_80;
        u32 r = __rlwinm(v, 8, 8, 15);
        r = __rlwimi(r, v, 24, 0, 7);
        r = __rlwimi(r, v, 24, 16, 23);
        r = __rlwimi(r, v, 8, 24, 31);
        *out = r;
    }
    return 1;
}""")],
}
REPL["owa_top"] = [("#define CRI_SFH_INLINES", "#pragma optimizewithasm off\n#define CRI_SFH_INLINES")] + REPL["asm1"]
REPL["owa_end"] = REPL["asm1"] + [("static inline u32 SfhSwap32", "#pragma optimizewithasm off\nstatic inline u32 SfhSwap32")]
REPL["owa_fn"] = [(OLD, """    {
        register u32 v = data->f_80;
        register u32 r;
        asm {
            rlwinm r, v, 8, 8, 15
            rlwimi r, v, 24, 0, 7
            rlwimi r, v, 24, 16, 23
            rlwimi r, v, 8, 24, 31
        }
        *out = r;
    }
    return 1;
}
#pragma optimizewithasm reset""")] + [("s32 fn_804016A8(", "#pragma optimizewithasm off\ns32 fn_804016A8(")]
REPL["volatile"] = [(OLD, """    {
        register u32 v = data->f_80;
        register u32 r;
        asm volatile {
            rlwinm r, v, 8, 8, 15
            rlwimi r, v, 24, 0, 7
            rlwimi r, v, 24, 16, 23
            rlwimi r, v, 8, 24, 31
        }
        *out = r;
    }
    return 1;
}""")]
