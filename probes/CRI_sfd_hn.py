"""SfdHnSetPause shapes (sfd_hn.c, wave 46 c7)."""
OLD = """static inline s32 SfdHnSetPause(SfdHn *hn, s32 mode) {
    s32 r = 0;

    switch (mode) {
    case 2:
        if (hn->f_0048 == 4) {
            r = SfdHnPause(hn, 2);
        }
        break;
    case 1:
        if (hn->f_0054++ == 0) {
            r = SfdHnPause(hn, 1);
        }
        break;
    case 0:
        if (--hn->f_0054 == 0) {
            r = SfdHnPause(hn, 0);
        }
        break;
    }
    return r;
}"""
H = "static inline s32 SfdHnSetPause(SfdHn *hn, s32 mode) {\n"
ALTS = {"p": (OLD, [
H + """    s32 r = 0;

    switch (mode) {
    case 2:
        if (hn->f_0048 == 4) {
            return SfdHnPause(hn, 2);
        }
        break;
    case 1:
        if (hn->f_0054++ == 0) {
            return SfdHnPause(hn, 1);
        }
        break;
    case 0:
        if (--hn->f_0054 == 0) {
            return SfdHnPause(hn, 0);
        }
        break;
    }
    return r;
}""",
H + """    s32 r = 0;

    switch (mode) {
    case 2:
        if (hn->f_0048 == 4) {
            r = SfdHnPause(hn, 2);
        }
        return r;
    case 1:
        if (hn->f_0054++ == 0) {
            r = SfdHnPause(hn, 1);
        }
        return r;
    case 0:
        if (--hn->f_0054 == 0) {
            r = SfdHnPause(hn, 0);
        }
        return r;
    }
    return r;
}""",
H + """    s32 r = 0;

    if (mode == 2) {
        if (hn->f_0048 == 4) {
            r = SfdHnPause(hn, 2);
        }
    } else if (mode == 1) {
        if (hn->f_0054++ == 0) {
            r = SfdHnPause(hn, 1);
        }
    } else if (mode == 0) {
        if (--hn->f_0054 == 0) {
            r = SfdHnPause(hn, 0);
        }
    }
    return r;
}""",
])}
ALTS["q"] = ("""    if (r != 0) {
        return r;
    }
    return 0;
}

/* The first frame""", ["""    if (r != 0) {
        return r;
    } else {
        return 0;
    }
}

/* The first frame""", """    return (r != 0) ? r : 0;
}

/* The first frame""", """    if (r == 0) {
        r = 0;
    }
    return r;
}

/* The first frame"""])
