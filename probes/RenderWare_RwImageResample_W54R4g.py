"""Wave 54 (R4): fn_8048A96C's first inlined RwImageResample: retail loads the source's width and
height ahead of the flag store, i.e. the source is read as a const object there."""
SCORE = ["fn_8048A790", "fn_8048A96C"]
C = "        if (!fn_8048A790(dstImage, tmpImage)) {\n"
T = "        RwImage *tmpImage = fn_80487D08(srcImage->width, srcImage->height, 32);\n"
REPL = {
    "cast": [(C, "        if (!fn_8048A790(dstImage, (const RwImage *)tmpImage)) {\n")],
    "constlocal": [(T, "        RwImage *const tmpImage = fn_80487D08(srcImage->width, srcImage->height, 32);\n")],
}
REPL["none"] = [("RwImage *fn_8048A96C(", "RwImage *fn_8048A96C(")]
XS = "    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);\n"
HS = "    height = sourceImage->height;\n"
YS = "    yStep = 65536.0f * ((f32)height / (f32)destHeight);\n"
FL = "    destImage->flags |= sourceImage->flags & 2;\n"
REPL["fl_after"] = [(FL + XS + HS + YS, XS + HS + YS + FL)]
REPL["fl_mid"] = [(FL + XS + HS + YS, XS + FL + HS + YS)]
REPL["fl_mid2"] = [(FL + XS + HS + YS, XS + HS + FL + YS)]
REPL["fl_after_h"] = [(FL + XS + HS + YS, HS + XS + YS + FL)]
REPL["fl_h"] = [(FL + XS + HS + YS, HS + FL + XS + YS)]
_s = open("src/RenderWare/RwImageResample.c").read()
_i = _s.index("RwImage *fn_8048A96C(")
OLD96 = _s[_i:]
NEW96 = OLD96.replace("        RwImage *tmpImage = fn_80487D08(", "        const RwImage *tmpImage = fn_80487D08(")
for f in ("fn_80487E18", "fn_80487DB0", "fn_80487F50", "fn_804893B8"):
    NEW96 = NEW96.replace(f + "(tmpImage", f + "((RwImage *)tmpImage")
REPL["consttmp"] = [(OLD96, NEW96)]
REPL["e1_src"] = [(C, "        if (!fn_8048A790(dstImage, srcImage)) {\n")]
for v in ("on", "off"):
    REPL["pa_" + v] = [(OLD96, "#pragma opt_pointer_analysis %s\n" % v + OLD96 + "#pragma opt_pointer_analysis reset\n")]
    REPL["pa_all_" + v] = [("#include \"Game/rw/r6.h\"\n", "#include \"Game/rw/r6.h\"\n#pragma opt_pointer_analysis %s\n" % v)]
REPL["e9_othercallee"] = [(T, "        RwImage *tmpImage = fn_TEST(srcImage->width, srcImage->height, 32);\n"),
                          ("RwImage *fn_8048A96C(", "RwImage *fn_TEST(s32 width, s32 height, s32 depth);\nRwImage *fn_8048A96C(")]
REPL["e10_nonconstparam"] = [("RwImage *fn_8048A96C(const RwImage *srcImage", "RwImage *fn_8048A96C(RwImage *srcImage")]
REPL["e11_reassign"] = [(C, "        srcImage = tmpImage;\n        if (!fn_8048A790(dstImage, srcImage)) {\n")]
REPL["e11b_reassign"] = [("        fn_804893B8(tmpImage, srcImage);\n" + C, "        fn_804893B8(tmpImage, srcImage);\n        srcImage = tmpImage;\n        if (!fn_8048A790(dstImage, srcImage)) {\n")]
for p in ("opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants"):
    REPL["p96_" + p] = [(OLD96, "#pragma %s off\n" % p + OLD96 + "#pragma %s reset\n" % p)]
REPL["e12_intparam"] = [(C, "        if (!fn_8048A790(dstImage, (const RwImage *)width)) {\n")]
REPL["e13_global"] = [(C, "        if (!fn_8048A790(dstImage, lbl_TESTIMG)) {\n"), ("RwImage *fn_8048A96C(", "extern const RwImage *lbl_TESTIMG;\nRwImage *fn_8048A96C(")]
REPL["e14_dstparam"] = [(C, "        if (!fn_8048A790((RwImage *)width, tmpImage)) {\n")]
for k in ("e11_reassign", "e11b_reassign"):
    for p in ("opt_propagation", "opt_lifetimes"):
        REPL[k + "_" + p] = REPL[k] + [(OLD96, "#pragma %s off\n" % p + OLD96 + "#pragma %s reset\n" % p)]
def _pr(p):
    return [("RwImage *fn_8048A96C(const", "#pragma %s off\nRwImage *fn_8048A96C(const" % p), ("    return dstImage;\n}\n", "    return dstImage;\n}\n#pragma %s reset\n" % p)]
for k in ("e11_reassign", "e11b_reassign"):
    for p in ("opt_propagation", "opt_lifetimes"):
        REPL[k + "_" + p] = _pr(p) + REPL[k]
