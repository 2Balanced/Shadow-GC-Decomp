# Wave 42: RtCharsetSetColors (fn_80478C14): the font drawing loop in an inline helper (retail copies
# the zeroed row counter into the column, which GC/2.7 does for loops in inline functions), the font
# from the layout function's result, and the character loop's form.
src = open("src/RenderWare/RtCharset.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index("RtCharset *fn_80478C14(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {")
b = src.index("\n}\n", a) + 3
OLD = src[a:b]
LOOP_FOR = """    for (c = 1; c <= 91; c++) {"""
LOOP_DO = """    c = 1;
    do {"""
HELPER = r"""static void CharsetDrawFont(u8 *pixels, s32 stride, const RtCharsetDesc *desc, const u8 *font) {
    s32 row;
    s32 column;
    s32 c;

    row = 0;
    column = 0;
LOOPHEAD
        u8 *line = pixels + row * stride * desc->height_internal + column * desc->width_internal;
        s32 y;

        for (y = 0; y < desc->height_internal; y++) {
            u8 *p = line;
            u32 bits;

            line += stride;
            memset(p, 0, desc->width_internal);
            for (bits = *font; (u8)bits != 0; bits >>= 1) {
                *p++ = bits & 1;
            }
            font++;
        }
        column++;
        if (desc->tile_width == column) {
            column = 0;
            row++;
        }
LOOPTAIL
}

"""
BODY = r"""RtCharset *fn_80478C14(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {
    RtCharset *result = 0;

    if (charSet != 0 && foreGround != 0 && backGround != 0) {
        RtCharsetDesc desc;
        s32 size;
        void *image;

        fn_80478AE8(&desc, &size);
        image = fn_80487D08(size, size, 8);
        if (image != 0) {
            if (fn_80487E18(image) != 0) {
                R5Image *img = (R5Image *)image;
                const u8 *font;

                img->palette[0] = *backGround;
                img->palette[1] = *foreGround;
FONTSTMT
                CharsetDrawFont(img->cpPixels, img->stride, &desc, font);
                fn_80489A1C(charSet, image);
                result = charSet;
            }
            fn_80487DB0(image);
        }
    } else {
        R5ERROR(0x180, (0x80000016));
    }
    return result;
}
"""
FONTS = {"f1": "                font = fn_80478AE8(&desc, &size);",
         "f2": "                fn_80478AE8(&desc, &size);\n                font = lbl_8051BD68;"}
LOOPS = {"for": ("    for (c = 1; c <= 91; c++) {", "    }"),
         "do": ("    c = 1;\n    do {", "    } while (c++ < 91);"),
         "for0": ("    for (c = 0; c < 91; c++) {", "    }")}
REPL = {"base": []}
for fk, fv in FONTS.items():
    for lk, (lh, lt) in LOOPS.items():
        helper = HELPER.replace("LOOPHEAD", lh).replace("LOOPTAIL", lt)
        REPL["h_%s_%s" % (fk, lk)] = [(OLD, helper + BODY.replace("FONTSTMT", fv))]
SCORE = ["fn_80478C14"]
LINE_OLD = "        u8 *line = pixels + row * stride * desc->height_internal + column * desc->width_internal;"
LINES = {
    "l0": LINE_OLD,
    "l1": "        u8 *line = pixels + stride * row * desc->height_internal + column * desc->width_internal;",
    "l2": "        u8 *line = pixels + (row * desc->height_internal) * stride + column * desc->width_internal;",
    "l3": "        u8 *line = pixels + row * desc->height_internal * stride + column * desc->width_internal;",
    "l4": "        u8 *line = &pixels[row * stride * desc->height_internal + column * desc->width_internal];",
    "l5": "        u8 *line = pixels + column * desc->width_internal + row * stride * desc->height_internal;",
}
BITS_OLD = """            u32 bits;

            line += stride;
            memset(p, 0, desc->width_internal);
            for (bits = *font; (u8)bits != 0; bits >>= 1) {"""
BITS_U8 = """            u8 bits;

            line += stride;
            memset(p, 0, desc->width_internal);
            for (bits = *font; bits != 0; bits >>= 1) {"""
for lk, lv in LINES.items():
    for bk in ("u32", "u8"):
        for lpk in ("for0", "do"):
            lh, lt = LOOPS[lpk]
            helper = HELPER.replace("LOOPHEAD", lh).replace("LOOPTAIL", lt).replace(LINE_OLD, lv)
            if bk == "u8":
                helper = helper.replace(BITS_OLD, BITS_U8)
            REPL["x_%s_%s_%s" % (lk, bk, lpk)] = [(OLD, helper + BODY.replace("FONTSTMT", FONTS["f1"]))]
