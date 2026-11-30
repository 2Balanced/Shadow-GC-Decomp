"""SfhStateOk shapes (sfh_info.c, wave 46 c7)."""
OLD = """    if (sh->state < 2 && sh->state >= -1) {
        ok = 0;
    } else {
        ok = 1;
    }
    return ok;"""
ALTS = {"st": (OLD, [
"""    switch (sh->state) {
    case -1:
    case 0:
    case 1:
        ok = 0;
        break;
    default:
        ok = 1;
        break;
    }
    return ok;""",
"""    switch (sh->state) {
    case -1:
    case 0:
    case 1:
        return 0;
    }
    return 1;""",
"""    switch (sh->state) {
    case -1:
    case 0:
    case 1:
        return 0;
    default:
        return 1;
    }""",
])}
