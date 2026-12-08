"""Wave 59 (R1): fn_80454294 (stream size) and fn_804549DC (any interpolator) as plain loops with
the dead use that keeps the unrolled pointer steps (see fn_80453E24), instead of eight copies at
optimization level 1. Result: the committed level-1 copies stay. fn_80454294 as a loop: 2 rows
(ifelse), 7 (ret), 31 (size0), and every loop form costs nine @N numbers fewer than the eight
copies (fn_8045462C's .rodata @332 -> @323, retail @334: away from retail). fn_804549DC as a loop:
2 rows with the dead use before the test (before), 46 with it in the return path (ret, s32i); its
@N count is unchanged. Run with python tools/pprobe.py -u RenderWare/RpUVAnim -p RenderWare_RpUVAnim_W59R1b"""
SCORE = ["fn_80454294", "fn_804549DC"]
_src = open("src/RenderWare/RpUVAnim.c", "rb").read().decode().replace("\r\n", "\n")
def _fn(sig):
    a = _src.rindex("/* Level 1 keeps", 0, _src.index(sig))
    e = _src.index("#pragma pop\n", a) + len("#pragma pop\n")
    return _src[a:e]
F294 = _fn("u32 fn_80454294(u32 *object) {")
F9DC = _fn("s32 fn_804549DC(u32 *object) {")
def wrap(f, prs=("opt_dead_assignments off",)):
    return "#pragma push\n" + "".join("#pragma %s\n" % p for p in prs) + f + "#pragma pop\n"
S294 = {
 "ret": """u32 fn_80454294(u32 *object) {
    u32 *slots;
    u32 size;
    u32 i;
    u32 unused;

    if (fn_804549DC(object) == 0) {
        return 0;
    }
    slots = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    size = 16;
    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            unused = (u32)(slots + i) & 1;
            size += 32;
        }
    }
    return size;
}
""",
 "ifelse": """u32 fn_80454294(u32 *object) {
    u32 *slots;
    u32 size;
    u32 i;
    u32 unused;

    if (fn_804549DC(object) != 0) {
        slots = (u32 *)((u8 *)object + uvAnimMaterialOffset);
        size = 16;
        for (i = 0; i < 8; i++) {
            if (slots[2 + i] != 0) {
                unused = (u32)(slots + i) & 1;
                size += 32;
            }
        }
        return size;
    }
    return 0;
}
""",
 "size0": """u32 fn_80454294(u32 *object) {
    u32 *slots;
    u32 size = 0;
    u32 i;
    u32 unused;

    if (fn_804549DC(object) != 0) {
        slots = (u32 *)((u8 *)object + uvAnimMaterialOffset);
        size = 16;
        for (i = 0; i < 8; i++) {
            if (slots[2 + i] != 0) {
                unused = (u32)(slots + i) & 1;
                size += 32;
            }
        }
    }
    return size;
}
""",
}
S9DC = {
 "ret": """s32 fn_804549DC(u32 *object) {
    u32 *slots = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    u32 i;
    u32 unused;

    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            unused = (u32)(slots + i) & 1;
            return 1;
        }
    }
    return 0;
}
""",
 "s32i": """s32 fn_804549DC(u32 *object) {
    u32 *slots = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    s32 i;
    u32 unused;

    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            unused = (u32)(slots + i) & 1;
            return 1;
        }
    }
    return 0;
}
""",
 "before": """s32 fn_804549DC(u32 *object) {
    u32 *slots = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    u32 i;
    u32 unused;

    for (i = 0; i < 8; i++) {
        unused = (u32)(slots + i) & 1;
        if (slots[2 + i] != 0) {
            return 1;
        }
    }
    return 0;
}
""",
}
REPL = {"committed": []}
for k, f in S294.items():
    REPL["294_" + k] = [(F294, wrap(f))]
for k, f in S9DC.items():
    REPL["9dc_" + k] = [(F9DC, wrap(f))]
