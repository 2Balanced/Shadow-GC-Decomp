"""Wave 45 (w2): RwImageGammaCorrect (fn_804894B8): retail tests the count, unrolls the colour loop
by four (16 bytes) and walks two pointers; the colour loop's spellings."""
SCORE = ["fn_804894B8"]
OLD = """    while (count--) {
        dst->red = gamma[src->red];
        dst->green = gamma[src->green];
        dst->blue = gamma[src->blue];
        dst->alpha = src->alpha;
        dst++;
        src++;
    }
"""
DECL = "    const u8 *gamma = IMAGEGLOBAL(gammaTable);\n"
V = {
 "for_i": "    s32 i;\n\n    for (i = 0; i < count; i++) {\n        dst->red = gamma[src->red];\n        dst->green = gamma[src->green];\n        dst->blue = gamma[src->blue];\n        dst->alpha = src->alpha;\n        dst++;\n        src++;\n    }\n",
 "for_idx": "    s32 i;\n\n    for (i = 0; i < count; i++) {\n        dst[i].red = gamma[src[i].red];\n        dst[i].green = gamma[src[i].green];\n        dst[i].blue = gamma[src[i].blue];\n        dst[i].alpha = src[i].alpha;\n    }\n",
 "while_pre": "    while (count > 0) {\n        dst->red = gamma[src->red];\n        dst->green = gamma[src->green];\n        dst->blue = gamma[src->blue];\n        dst->alpha = src->alpha;\n        dst++;\n        src++;\n        count--;\n    }\n",
 "while_ne": "    while (count != 0) {\n        dst->red = gamma[src->red];\n        dst->green = gamma[src->green];\n        dst->blue = gamma[src->blue];\n        dst->alpha = src->alpha;\n        dst++;\n        src++;\n        count--;\n    }\n",
 "for_dec": "    for (; count > 0; count--) {\n        dst->red = gamma[src->red];\n        dst->green = gamma[src->green];\n        dst->blue = gamma[src->blue];\n        dst->alpha = src->alpha;\n        dst++;\n        src++;\n    }\n",
 "bytes": "    s32 i;\n    u8 *d = (u8 *)dst;\n    const u8 *s = (const u8 *)src;\n\n    for (i = 0; i < count; i++) {\n        d[0] = gamma[s[0]];\n        d[1] = gamma[s[1]];\n        d[2] = gamma[s[2]];\n        d[3] = s[3];\n        d += 4;\n        s += 4;\n    }\n",
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
    REPL[k + "_u"] = [(OLD, v.replace("s32 i;", "u32 i;"))]
B4 = "        dst->red = gamma[src->red];\n        dst->green = gamma[src->green];\n        dst->blue = gamma[src->blue];\n        dst->alpha = src->alpha;\n        dst++;\n        src++;\n"
W = {"fz": "    for (; count; count--) {\n" + B4 + "    }\n",
     "wgt": "    while (count-- > 0) {\n" + B4 + "    }\n",
     "wge": "    while (--count >= 0) {\n" + B4 + "    }\n",
     "dw": "    if (count) {\n        do {\n" + B4.replace("        ", "            ") + "        } while (--count);\n    }\n",
     "wc_inc": "    while (count--) {\n        dst->red = gamma[src->red];\n        dst->green = gamma[src->green];\n        dst->blue = gamma[src->blue];\n        (dst++)->alpha = (src++)->alpha;\n    }\n",
     "wc_ptr": "    while (count--) {\n        RwRGBA *d = dst++;\n        const RwRGBA *s = src++;\n\n        d->red = gamma[s->red];\n        d->green = gamma[s->green];\n        d->blue = gamma[s->blue];\n        d->alpha = s->alpha;\n    }\n",
     "wc_post": "    while (count--) {\n        dst->red = gamma[src->red];\n        dst->green = gamma[src->green];\n        dst->blue = gamma[src->blue];\n        dst++->alpha = src++->alpha;\n    }\n",
     "wc_idx": "    s32 i = 0;\n\n    while (count--) {\n        dst[i].red = gamma[src[i].red];\n        dst[i].green = gamma[src[i].green];\n        dst[i].blue = gamma[src[i].blue];\n        dst[i].alpha = src[i].alpha;\n        i++;\n    }\n",
     }
for k, v in W.items():
    REPL[k] = [(OLD, v)]
    REPL[k + "_U"] = [(OLD, v), ("RwRGBA *dst, const RwRGBA *src, s32 count) {", "RwRGBA *dst, const RwRGBA *src, u32 count) {")]
FSIG = "RwImage *fn_804894B8(RwImage *image) {\n"
for n in (2, 4, 8, 16):
    REPL["uc%d" % n] = [(FSIG, "#pragma opt_unroll_count %d\n" % n + FSIG)]
for n in (8, 16, 24, 32, 40, 64, 100):
    REPL["ui%d" % n] = [(FSIG, "#pragma opt_unroll_instr_count %d\n" % n + FSIG)]
C1 = "        ImageGammaCorrectColors(palette, palette, count);\n"
C2 = "            ImageGammaCorrectColors((RwRGBA *)row, (RwRGBA *)row, width);\n"
P1 = """        {
            const u8 *gamma = IMAGEGLOBAL(gammaTable);
            RwRGBA *dst = palette;
            const RwRGBA *src = palette;

            while (count--) {
                dst->red = gamma[src->red];
                dst->green = gamma[src->green];
                dst->blue = gamma[src->blue];
                dst->alpha = src->alpha;
                dst++;
                src++;
            }
        }
"""
P2 = """            {
                const u8 *gamma = IMAGEGLOBAL(gammaTable);
                RwRGBA *dst = (RwRGBA *)row;
                const RwRGBA *src = (RwRGBA *)row;
                s32 count = width;

                while (count--) {
                    dst->red = gamma[src->red];
                    dst->green = gamma[src->green];
                    dst->blue = gamma[src->blue];
                    dst->alpha = src->alpha;
                    dst++;
                    src++;
                }
            }
"""
REPL["inplace"] = [(C1, P1), (C2, P2)]
REPL["inplace1"] = [(C1, P1)]
