"""Wave 52 (agent S1): ScreenReport, inline wrappers whose results are coalesced copies (reverb_std's
lever): the font call, the width step, the restart test."""
SCORE = ['ScreenReport']
ANC = '/* Draws `string` with the IPL font'
FW = (ANC, 'static inline char *GetGlyph(char *string, u32 *image, s32 *width) {\n    return fn_8037490C(string, image, 0, 6, width);\n}\n\n' + ANC)
FU = ('        string = fn_8037490C(string, image, 0, 6, &width);\n', '        string = GetGlyph(string, image, &width);\n')
WW = (ANC, 'static inline s32 Bytes(s32 n) {\n    return n * 2;\n}\n\n' + ANC)
WU = ('        ptr += width * 2;\n', '        ptr += Bytes(width);\n')
OW = (ANC, 'static inline s32 Offset(u16 w, s32 x, s32 y) {\n    return (y * w + x) * 2;\n}\n\n' + ANC)
OU = ('    ptr = (u8 *)xfb + (y * xfbW + x) * 2;\n', '    ptr = (u8 *)xfb + Offset(xfbW, x, y);\n')
REPL = {
    'glyph': [FW, FU], 'bytes': [WW, WU], 'offset': [OW, OU],
    'glyph_bytes': [FW, FU, WW, WU], 'glyph_offset': [FW, FU, OW, OU], 'all3': [FW, FU, WW, WU, OW, OU],
}
