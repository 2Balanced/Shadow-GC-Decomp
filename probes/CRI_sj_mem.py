ALTS = {
    'loop': ('''    for (i = 0; i < 32; i++) {
        if (lbl_805BACCC[i].used == 0) {
            break;
        }
    }''', ['''    i = sjmem_FindFree();''', '''    for (i = 0; i < 32; i++) {
        if (!lbl_805BACCC[i].used) {
            break;
        }
    }''', '''    i = 0;
    while (i < 32 && lbl_805BACCC[i].used != 0) {
        i++;
    }''', '''    for (i = 0; i < 32 && lbl_805BACCC[i].used != 0; i++) {
    }''']),
    'decl': ('''    SjMem *sj;
    s32 i;

    fn_803C8DE0();
    for''', ['''    s32 i;
    SjMem *sj;

    fn_803C8DE0();
    for''']),
}
