# Wave 49 (agent c4): MPV_Init's pool bases; the .bss base must be numbered before the .rodata one.
S = "    lbl_805C92C0 = lbl_805183C0;\n    err = MpvCheckEnv();\n"
F = "s32 fn_803DA4D8(u32 n, u8 *buf) {\n"
I1 = "static inline void MpvSetText(const char **p, const char *s) {\n    *p = s;\n}\n\n"
I2 = "static inline void MpvSetText(const char *s, const char **p) {\n    *p = s;\n}\n\n"
I3 = "static inline const char **MpvTextPtr(void) {\n    return &lbl_805C92C0;\n}\n\n"
REPL = {
    "inl_ps": [(F, I1 + F), (S, "    MpvSetText(&lbl_805C92C0, lbl_805183C0);\n    err = MpvCheckEnv();\n")],
    "inl_sp": [(F, I2 + F), (S, "    MpvSetText(lbl_805183C0, &lbl_805C92C0);\n    err = MpvCheckEnv();\n")],
    "ptr": [(S, "    {\n        const char **p = &lbl_805C92C0;\n        *p = lbl_805183C0;\n    }\n    err = MpvCheckEnv();\n")],
    "inlptr": [(F, I3 + F), (S, "    *MpvTextPtr() = lbl_805183C0;\n    err = MpvCheckEnv();\n")],
    "cast": [(S, "    *(const char **)&lbl_805C92C0 = lbl_805183C0;\n    err = MpvCheckEnv();\n")],
    "chain": [(S, "    lbl_805C92C0 = (const char *)&lbl_805183C0[0];\n    err = MpvCheckEnv();\n")],
}
SCORE = ["fn_803DA4D8"]
B = "void MpvLibBssOrder(void) {\n"
RO1 = "u32 MpvLibRodataFirst(void) {\n    return lbl_80518464 + lbl_80518458[0];\n}\n\n"
RO2 = "const char *MpvLibRodataFirst(void) {\n    return lbl_805183C0;\n}\n\n"
REPL["ro_before"] = [(B, RO1 + B)]
REPL["ro_before2"] = [(B, RO2 + B)]
REPL["ro_inside"] = [(B, B + "    lbl_805C92C4 = lbl_80518464 + lbl_80518458[0];\n")]
REPL["ro_after"] = [("/* Checks a handle (and remembers it)", RO1 + "/* Checks a handle (and remembers it)")]
_S = open("src/CRI/mpv_lib.c", encoding="utf-8").read()
_a = _S.index("/* The banner (and its append line)")
_b = _S.index("/* Stand-in, not in the game")
_c = _S.index("/* Checks a handle (and remembers it)")
_RO = _S[_a:_b]
_ST = _S[_b:_c]
REPL["ro_moved"] = [(_RO + _ST, _ST + _RO)]
_FIRST_USER = _S.index("s32 fn_803DA4D8(u32 n, u8 *buf) {")
