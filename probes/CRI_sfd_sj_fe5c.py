ALTS = {}
ALTS["buf"] = ("""    buf[0] = cprm->buf;
    for (i = 0; i < 7; i++) {
        buf[i + 1] = buf[i] + cprm->size[i];
    }""", [
"""    u8 *p = cprm->buf;
    buf[0] = p;
    for (i = 0; i < 7; i++) {
        p += cprm->size[i];
        buf[i + 1] = p;
    }""",
"""    buf[0] = cprm->buf;
    for (i = 0; i < 7; i++) {
        buf[i + 1] = buf[i] + cprm->size[i];
    }""",
"""    buf[0] = cprm->buf;
    for (i = 1; i < 8; i++) {
        buf[i] = buf[i - 1] + cprm->size[i - 1];
    }""",
"""    u8 *p = cprm->buf;
    buf[0] = p;
    p += cprm->size[0];
    buf[1] = p;
    p += cprm->size[1];
    buf[2] = p;
    p += cprm->size[2];
    buf[3] = p;
    p += cprm->size[3];
    buf[4] = p;
    p += cprm->size[4];
    buf[5] = p;
    p += cprm->size[5];
    buf[6] = p;
    p += cprm->size[6];
    buf[7] = p;""",
"""    u8 *p = cprm->buf;
    for (i = 0; i < 8; i++) {
        buf[i] = p;
        if (i < 7) {
            p += cprm->size[i];
        }
    }""",
"""    u8 *p;
    buf[0] = p = cprm->buf;
    buf[1] = p += cprm->size[0];
    buf[2] = p += cprm->size[1];
    buf[3] = p += cprm->size[2];
    buf[4] = p += cprm->size[3];
    buf[5] = p += cprm->size[4];
    buf[6] = p += cprm->size[5];
    buf[7] = p += cprm->size[6];""",
"""    buf[0] = cprm->buf;
    buf[1] = buf[0] + cprm->size[0];
    buf[2] = buf[1] + cprm->size[1];
    buf[3] = buf[2] + cprm->size[2];
    buf[4] = buf[3] + cprm->size[3];
    buf[5] = buf[4] + cprm->size[4];
    buf[6] = buf[5] + cprm->size[5];
    buf[7] = buf[6] + cprm->size[6];""",
])
ALTS2 = None
