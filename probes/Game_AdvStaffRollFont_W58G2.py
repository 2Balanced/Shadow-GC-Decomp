"""Wave 58 (agent G2): ParseEscape. Retail forms p before the switch load (stwu, addi r5,r4,1,
lbz r0,0(r4)) and keeps text[1] in ParseHex's loop: both look like loads through text treated as
possibly aliasing the stack. Variants: the switch read through p, self-stores through text."""
SCORE = ['fn_803424B0__Q37AdvReal9StaffRoll16UnkFont_803424B0FPCc']
T1 = "        if (text[1] >= '0' && text[1] <= '9') {\n"
SW = "    switch (*text) {\n"
REPL = {
    'base': [],
    'self_top': [(T1, "        ((char *)text)[1] = text[1];\n" + T1)],
    'pm1': [(SW, "    switch (p[-1]) {\n")],
    'pm1_self': [(SW, "    switch (p[-1]) {\n"), (T1, "        ((char *)text)[1] = text[1];\n" + T1)],
}
END = "        break;\n    }\n    return p;\n}"
REPL.update({
    'dw': [(SW, "    do {\n" + SW), (END, "        break;\n    }\n    } while (0);\n    return p;\n}")],
    'lbl': [(SW, "top:\n" + SW)],
    'glbl': [(SW, "    goto top;\ntop:\n" + SW)],
    'forb': [(SW, "    for (;;) {\n" + SW), (END, "        break;\n    }\n    break;\n    }\n    return p;\n}")],
})
FN = "// fn_803424B0: parse escape\nconst char *UnkFont_803424B0::fn_803424B0(const char *text) {\n"
REPL.update({
    'soff': [(FN, "#pragma scheduling off\n" + FN), (END, END + "\n#pragma scheduling reset")],
    'soff_self': [(FN, "#pragma scheduling off\n" + FN), (END, END + "\n#pragma scheduling reset"), (T1, "        ((char *)text)[1] = text[1];\n" + T1)],
})
def sch(m):
    return [(FN, "#pragma scheduling %s\n" % m + FN), (END, END + "\n#pragma scheduling reset")]
for _m in ('601', '603', '603e', '604', '604e', '750', '7400', '821', '8240', '8260', '7450', 'altivec', 'once', 'twice', 'on'):
    REPL['s_' + _m] = sch(_m)
P0 = "    const char *p = text + 1;\n"
REPL.update({
    'vsw': [(SW, "    switch (*(const volatile char *)text) {\n")],
    'int_p': [(P0, "    const char *p = (const char *)((u32)text + 1);\n")],
    'int_p2': [(P0, "    const char *p = (const char *)((int)text + 1);\n")],
    'int_t': [(SW, "    switch (*(const char *)(u32)text) {\n")],
    'int_both': [(P0, "    const char *p = (const char *)((u32)text + 1);\n"), (SW, "    switch (*(const char *)(u32)text) {\n")],
})
H = "static inline u8 ParseHex(const char *text) {\n"
CALLS = "        u8 red = ParseHex(p);\n        u8 green = ParseHex(p + 2);\n        u8 blue = ParseHex(p + 4);\n        p += 7;\n"
RET = "    return digits[0] << 8 | digits[1];\n}\n"
REPL.update({
    # a cursor advanced by the helper: the pointer's address is taken before inlining
    'cur': [(H, "static inline u8 ParseHex(const char *&text) {\n"),
            (RET, "    text += 2;\n" + RET),
            (CALLS, "        u8 red = ParseHex(p);\n        u8 green = ParseHex(p);\n        u8 blue = ParseHex(p);\n        p += 1;\n")],
    'curp': [(H, "static inline u8 ParseHex(const char **cursor) {\n    const char *text = *cursor;\n"),
             (RET, "    *cursor = text + 2;\n" + RET),
             (CALLS, "        u8 red = ParseHex(&p);\n        u8 green = ParseHex(&p);\n        u8 blue = ParseHex(&p);\n        p += 1;\n")],
    'curp2': [(H, "static inline u8 ParseHex(const char **cursor) {\n"),
              *[("text[1]", "(*cursor)[1]")] * 9,
              (RET, "    *cursor += 2;\n" + RET),
              (CALLS, "        u8 red = ParseHex(&p);\n        u8 green = ParseHex(&p);\n        u8 blue = ParseHex(&p);\n        p += 1;\n")],
})
