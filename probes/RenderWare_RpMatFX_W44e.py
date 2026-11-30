"""Wave 44 (w5): fn_804A09D0: the switch value in a variable of the function (retail colours the
effect offset, r0, ahead of the switch value, r3), the destination effect's address taken early."""
SCORE = ["fn_804A09D0"]
D0 = "    MatFXMaterialData *dstData;\n    u8 i;\n\n    if (srcData == NULL) return NULL;\n"
L0 = """        const MatFXEffectData *srcEffect = &srcData->data[i];
        switch (srcEffect->flag) {
        case rpMATFXEFFECTBUMPMAP: {
            MatFXEffectData *dstEffect = &dstData->data[i];
"""
def v(decl, loop):
    return [(D0, decl + "\n    if (srcData == NULL) return NULL;\n"), (L0, loop)]
DD = "    MatFXMaterialData *dstData;\n    u8 i;\n"
REPL = {
    "flag_top": v(DD + "    s32 flag;\n", L0.replace("        switch (srcEffect->flag) {", "        flag = srcEffect->flag;\n        switch (flag) {")),
    "flag_top0": v("    s32 flag;\n" + DD, L0.replace("        switch (srcEffect->flag) {", "        flag = srcEffect->flag;\n        switch (flag) {")),
    "flag_blk": v(DD, L0.replace("        switch (srcEffect->flag) {", "        s32 flag = srcEffect->flag;\n        switch (flag) {")),
    "flag_u32": v(DD + "    u32 flag;\n", L0.replace("        switch (srcEffect->flag) {", "        flag = srcEffect->flag;\n        switch (flag) {")),
    "dst_top": v(DD, """        const MatFXEffectData *srcEffect = &srcData->data[i];
        MatFXEffectData *dstEffect = &dstData->data[i];
        switch (srcEffect->flag) {
        case rpMATFXEFFECTBUMPMAP: {
"""),
    "off_var": v(DD + "    u32 offset2;\n", """        const MatFXEffectData *srcEffect;
        offset2 = i * sizeof(MatFXEffectData);
        srcEffect = (const MatFXEffectData *)((u8 *)srcData + offset2);
        switch (srcEffect->flag) {
        case rpMATFXEFFECTBUMPMAP: {
            MatFXEffectData *dstEffect = (MatFXEffectData *)((u8 *)dstData + offset2);
"""),
    "off_blk": v(DD, """        u32 offset2 = i * sizeof(MatFXEffectData);
        const MatFXEffectData *srcEffect = (const MatFXEffectData *)((u8 *)srcData + offset2);
        switch (srcEffect->flag) {
        case rpMATFXEFFECTBUMPMAP: {
            MatFXEffectData *dstEffect = (MatFXEffectData *)((u8 *)dstData + offset2);
"""),
    "idx": v(DD, """        switch (srcData->data[i].flag) {
        case rpMATFXEFFECTBUMPMAP: {
            const MatFXEffectData *srcEffect = &srcData->data[i];
            MatFXEffectData *dstEffect = &dstData->data[i];
"""),
    "int_i": v("    MatFXMaterialData *dstData;\n    u8 i;\n    s32 index;\n", """        const MatFXEffectData *srcEffect;
        index = i;
        srcEffect = &srcData->data[index];
        switch (srcEffect->flag) {
        case rpMATFXEFFECTBUMPMAP: {
            MatFXEffectData *dstEffect = &dstData->data[index];
"""),
}
