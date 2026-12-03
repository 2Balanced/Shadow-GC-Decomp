"""Wave 52 (agent S1): ScreenReport, inline results (the lever that moved reverb_std): the line start,
the texel, the pixel value and the width step as inline functions."""
SCORE = ['ScreenReport']
ANC = '/* Draws `string` with the IPL font'
LS = (ANC, 'static inline u8 *LineStart(void *xfb, u16 xfbW, s32 x, s32 y) {\n    return (u8 *)xfb + (y * xfbW + x) * 2;\n}\n\n' + ANC)
LSU = ('    ptr = (u8 *)xfb + (y * xfbW + x) * 2;\n', '    ptr = LineStart(xfb, xfbW, x, y);\n')
TX = (ANC, 'static inline u32 Texel(u32 *image, u32 j, u32 k) {\n    return (image[j + 8 * (k / 8)] >> (4 * (7 - (k % 8)))) & 0xF;\n}\n\n' + ANC)
TXU = ('                texel = (image[j + 8 * (k / 8)] >> (4 * (7 - (k % 8)))) & 0xF;\n', '                texel = Texel(image, j, k);\n')
PV = (ANC, 'static inline u8 Luma(u8 y, u32 texel) {\n    return (u8)(16 + (s32)(y * (texel * 239)) / 255 / 15);\n}\n\n' + ANC)
PVU = ('                    ptr[n] = (u8)(16 + (s32)(yuv.r * (texel * 239)) / 255 / 15);\n', '                    ptr[n] = Luma(yuv.r, texel);\n')
IX = (ANC, 'static inline u32 Row(u32 i) {\n    return 24 * (i / 8) + (i % 8);\n}\n\n' + ANC)
IXU = [('            j = 24 * (i / 8) + (i % 8);\n            image[j + 0]', '            j = Row(i);\n            image[j + 0]')]
IXU2 = [('            j = 24 * (i / 8) + (i % 8);\n            for (k', '            j = Row(i);\n            for (k')]
REPL = {
    'line': [LS, LSU],
    'texel': [TX, TXU],
    'luma': [PV, PVU],
    'row_clear': [IX] + IXU,
    'row_glyph': [IX] + IXU2,
    'row_both': [IX] + IXU + IXU2,
    'line_texel': [LS, LSU, TX, TXU],
    'line_luma': [LS, LSU, PV, PVU],
    'texel_luma': [TX, TXU, PV, PVU],
    'all': [LS, LSU, TX, TXU, PV, PVU],
}
