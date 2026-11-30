"""fn_803FD830 / fn_803FD3B0 shapes (sfd_time.c, wave 46 c7)."""
ALTS = {"r": ("    return (v < hi) ? hi : 0x7FFFFFFF;", [
"    if (v >= hi) {\n        return 0x7FFFFFFF;\n    }\n    return hi;",
"    if (v < hi) {\n        return hi;\n    } else {\n        return 0x7FFFFFFF;\n    }",
"    if (v >= hi) {\n        hi = 0x7FFFFFFF;\n    }\n    return hi;",
"    return (v >= hi) ? 0x7FFFFFFF : hi;",
])}
