"""Wave 54 (R4): fn_8048A790 prologue volatiles: the source height as a declared local (numbered
below the temporaries, so coloured after the width's temporaries)."""
SCORE = ["fn_8048A790"]
YS = "    yStep = 65536.0f * ((f32)sourceImage->height / (f32)destHeight);\n"
XS = "    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);\n"
B = "    u8 *base;\n"
REPL = {}
for t in ("s32", "RwInt32", "int"):
    for dn, dd in {"last": (B, B + "    %s height;\n" % t), "beforebase": (B, "    %s height;\n" % t + B),
                   "first": ("    u8 *pixel;\n", "    %s height;\n    u8 *pixel;\n" % t)}.items():
        for sn, ss in {"at": (YS, "    height = sourceImage->height;\n    yStep = 65536.0f * ((f32)height / (f32)destHeight);\n"),
                       "early": (XS + YS, "    height = sourceImage->height;\n" + XS + "    yStep = 65536.0f * ((f32)height / (f32)destHeight);\n")}.items():
            REPL["%s_%s_%s" % (t, dn, sn)] = [dd, ss]
