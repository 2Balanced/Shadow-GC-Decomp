"""Wave 44, RenderWare/RpWorldStream: fn_804556F4 (RpWorldStreamRead). Retail reads the format
word into a scratch register, derives the texture-coordinate count from it (an arithmetic shift:
the word is signed there) and keeps a copy in r28 for everything after: two variables of different
signedness, which copy propagation does not merge."""
SCORE = ["fn_804556F4"]
OLD = """    { u32 stride;
    u32 flags = header[9];
    u32 masked = flags & 0x00FF0000;
    if (masked != 0) {
        stride = ((s32)masked) >> 16;
    } else if ((flags & 0x80) != 0) {
        stride = 2;
    } else {
        stride = (flags >> 2) & 1;
    }
"""
def v(decl, body):
    return [(OLD, "    { u32 stride;\n" + decl + body)]
B1 = """    if ((format & 0x00FF0000) != 0) {
        stride = (format & 0x00FF0000) >> 16;
    } else if ((format & 0x80) != 0) {
        stride = 2;
    } else {
        stride = (format >> 2) & 1;
    }
"""
B2 = """    if ((format & 0x00FF0000) != 0) {
        stride = (format & 0x00FF0000) >> 16;
    } else if ((format & 0x80) != 0) {
        stride = 2;
    } else {
        stride = (format & 4) ? 1 : 0;
    }
"""
B3 = """    stride = (format & 0x00FF0000) ? ((format & 0x00FF0000) >> 16) : ((format & 0x80) ? 2 : ((format & 4) ? 1 : 0));
"""
REPL = {"cur": []}
for bn, b in (("if", B1), ("if2", B2), ("tern", B3)):
    REPL["s_then_u_" + bn] = v("    s32 format = (s32)header[9];\n    u32 flags = format;\n", b)
    REPL["s_then_u_late_" + bn] = v("    s32 format = (s32)header[9];\n    u32 flags;\n", b + "    flags = format;\n")
    REPL["u_then_s_" + bn] = v("    u32 flags = header[9];\n    s32 format = flags;\n", b)
    REPL["s_only_" + bn] = v("    s32 flags = (s32)header[9];\n#define format flags\n", b + "#undef format\n")
# the masked word as a signed variable; stride, object, size, flags declared in the order of
# retail's saved registers (r31, r30, r29, r28)
B4 = """    masked = format & 0x00FF0000;
    if (masked != 0) {
        stride = masked >> 16;
    } else if ((format & 0x80) != 0) {
        stride = 2;
    } else {
        stride = (format >> 2) & 1;
    }
"""
HEAD = "    { u32 *object;\n    u32 size = lbl_8056D898[0];\n    size += header[6] * 24;\n    size += header[7] * lbl_8056D880[0];\n"
def w(decls, pre, body=B4, sizeinit="    size = lbl_8056D898[0];\n    size += header[6] * 24;\n    size += header[7] * lbl_8056D880[0];\n"):
    return [(HEAD + OLD, "    {\n" + decls + sizeinit + "    {\n" + pre + body)]
D = {
    "soz": "    u32 stride;\n    u32 *object;\n    u32 size;\n    u32 flags;\n    s32 format;\n    s32 masked;\n",
    "soz2": "    u32 stride;\n    u32 *object;\n    u32 size;\n    s32 format;\n    s32 masked;\n    u32 flags;\n",
    "osz": "    u32 *object;\n    u32 stride;\n    u32 size;\n    u32 flags;\n    s32 format;\n    s32 masked;\n",
    "fm_first": "    s32 format;\n    s32 masked;\n    u32 stride;\n    u32 *object;\n    u32 size;\n    u32 flags;\n",
}
for dn, d in D.items():
    REPL["m_%s_early" % dn] = w(d, "    format = (s32)header[9];\n    flags = format;\n")
    REPL["m_%s_late" % dn] = w(d, "    format = (s32)header[9];\n", B4 + "    flags = format;\n")
    REPL["m_%s_mid" % dn] = w(d, "    format = (s32)header[9];\n", B4.replace("    if (masked != 0) {", "    flags = format;\n    if (masked != 0) {"))
