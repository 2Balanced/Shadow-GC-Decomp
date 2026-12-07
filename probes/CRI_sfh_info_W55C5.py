"""fn_8040102C's byte swap as asm statements inside the C function (wave 55, C5)."""
SCORE = ["fn_8040102C"]
OLD = open("src/CRI/sfh_info.c", encoding="utf-8").read().replace("\r\n", "\n")
REPL = {"base": []}
T = "    *out = SfhSwap32(data->f_C0);\n    return 1;\n"
assert T in OLD
HD = "s32 fn_8040102C(SfhInfo *sh, s32 *out) {"
SW = """            rlwinm r, v, 8, 8, 15
            rlwimi r, v, 24, 0, 7
            rlwimi r, v, 24, 16, 23
            rlwimi r, v, 8, 24, 31
"""


def A(body, hd=None):
    out = [(T, body)]
    if hd:
        out.append((HD, hd))
    return out


REPL["a_vr"] = A("""    {
        register u32 v = data->f_C0;
        register u32 r;
        asm {
""" + SW + """        }
        *out = r;
    }
    return 1;
""")
for kw in ("asm", "asm volatile"):
    tag = "vol" if "volatile" in kw else "pl"
    REPL["st_" + tag] = A("""    {
        register u32 v = data->f_C0;
        register u32 r;
        register s32 *o = out;
        %s {
""" % kw + SW + """            stw r, 0(o)
        }
    }
    return 1;
""")
    REPL["stp_" + tag] = A("""    {
        register u32 v = data->f_C0;
        register u32 r;
        %s {
""" % kw + SW + """            stw r, 0(out)
        }
    }
    return 1;
""", "s32 fn_8040102C(SfhInfo *sh, register s32 *out) {")
    REPL["ld_" + tag] = A("""    {
        register u32 v;
        register u32 r;
        register SfhData *d = data;
        %s {
            lwz v, 0xC0(d)
""" % kw + SW + """            stw r, 0(out)
        }
    }
    return 1;
""", "s32 fn_8040102C(SfhInfo *sh, register s32 *out) {")
OWA = [("#define CRI_SFH_INLINES", "#pragma optimizewithasm off\n#define CRI_SFH_INLINES")]
for k in list(REPL):
    if k != "base":
        REPL["owa_" + k] = OWA + REPL[k]
