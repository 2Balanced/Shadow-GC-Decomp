"""byte swap shapes (sfh_info.c, wave 46 c7)."""
OLD = """    return (v >> 24) | ((v >> 8) & 0xFF00) | ((v << 8) & 0xFF0000) | (v << 24);"""
V=["    return __rlwimi(__rlwimi(__rlwimi(__rlwinm(v, 8, 8, 15), v, 24, 0, 7), v, 24, 16, 23), v, 8, 24, 31);",
   """    u32 r = __rlwinm(v, 8, 8, 15);

    r = __rlwimi(r, v, 24, 0, 7);
    r = __rlwimi(r, v, 24, 16, 23);
    r = __rlwimi(r, v, 8, 24, 31);
    return r;"""]
ALTS = {"w": (OLD, V)}
