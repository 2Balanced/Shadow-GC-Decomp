"""fn_80400810 (sfh_info.c, wave 46 c7)."""
OLD = """    v = SfhSwap16(e->u.v.f_1A);
    *out = (v == 0xFFFF) ? 0 : v;"""
V=[]
T="\n    if (v == 0xFFFF) {\n        v = 0;\n    }\n    *out = v;"
f="e->u.v.f_1A"
for sw in ["v = (s16)(u16)((u8)(%s >> 8) | ((%s << 8) & 0xFF00));",
           "v = (s16)(u16)((u8)(%s >> 8) | (%s << 8));",
           "v = (s16)(((u8)(%s >> 8)) | ((u8)%s << 8));",
           "v = (s16)(u16)(((u8)(%s >> 8)) | ((u8)%s << 8));",
           "v = (s16)((%s >> 8) | (%s << 8));",
           "v = (s16)(u16)((%s >> 8) | (%s << 8));",
           ]:
    V.append("    " + (sw % (f, f)) + T)
for t in ["s16","u16","s32"]:
    V.append("    %s t = %s;\n    v = (s16)(u16)((u8)(t >> 8) | ((t << 8) & 0xFF00));" % (t,f) + T)
ALTS = {"x": (OLD, V)}
