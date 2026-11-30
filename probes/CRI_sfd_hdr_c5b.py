ALTS = {}
ALTS["f"] = ("""    info->x44 = SfdHdrFindId(sfh, 0xC0, 0xDF, &v74);
    info->x48 = SfdHdrFindId(sfh, 0xE0, 0xEF, &v70);""", [
"""    for (i = 0xC0; i <= 0xDF; i++) {
        if (fn_80401C64(sfh, i, &v74) != 0 && v74 != 0) {
            break;
        }
    }
    if (i > 0xDF) {
        i = 0;
    }
    info->x44 = i;
    for (j = 0xE0; j <= 0xEF; j++) {
        if (fn_80401C64(sfh, j, &v70) != 0 && v70 != 0) {
            break;
        }
    }
    if (j > 0xEF) {
        j = 0;
    }
    info->x48 = j;""",
"""    for (i = 0xC0; i <= 0xDF; i++) {
        if (fn_80401C64(sfh, i, &v74) != 0 && v74 != 0) {
            goto found1;
        }
    }
    i = 0;
found1:
    info->x44 = i;
    for (j = 0xE0; j <= 0xEF; j++) {
        if (fn_80401C64(sfh, j, &v70) != 0 && v70 != 0) {
            goto found2;
        }
    }
    j = 0;
found2:
    info->x48 = j;""",
"""    for (i = 0xC0; i <= 0xDF; i++) {
        if (fn_80401C64(sfh, i, &v74) != 0 && v74 != 0) {
            goto found1;
        }
    }
    i = 0;
found1:
    info->x44 = i;
    for (i = 0xE0; i <= 0xEF; i++) {
        if (fn_80401C64(sfh, i, &v70) != 0 && v70 != 0) {
            goto found2;
        }
    }
    i = 0;
found2:
    info->x48 = i;""",
])
ALTS["d"] = ("""    s32 id;
    s32 id2;
    if (fn_80401D54""", ["""    s32 id;
    s32 id2;
    s32 i;
    s32 j;
    if (fn_80401D54""", """    s32 i;
    s32 j;
    s32 id;
    s32 id2;
    if (fn_80401D54""", """    s32 id;
    s32 i;
    s32 id2;
    s32 j;
    if (fn_80401D54"""])
