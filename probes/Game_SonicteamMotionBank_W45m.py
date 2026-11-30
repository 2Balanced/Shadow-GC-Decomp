"""Wave 45 (t1): fn_80413318 (4 rows): the declared parameter types of the ARAM read."""
D = "void fn_804211E4(void *mram, u32 aram, u32 length);"
ALTS = {"decl": (D, ["void fn_804211E4(void *mram, u32 aram, s32 length);", "void fn_804211E4(void *mram, u32 aram, int length);",
                     "void fn_804211E4(void *mram, s32 aram, s32 length);", "void fn_804211E4(void *mram, int aram, u32 length);",
                     "void fn_804211E4(u8 *mram, u32 aram, u32 length);"])}
