"""Wave 44 (w3): fn_8046F6CC's texture cases. Retail computes the scale ahead of the array
record's address and keeps the shifted one in the register of its shift count; the scale through
inline functions, and the call through an inline wrapper."""
import os
import re

SCORE = ["fn_8046F6CC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldGameCubeVertexFormat.c"),
            encoding="utf-8").read()
_a = _src.index("void fn_8046F6CC(RwGameCubeVtxDesc *desc")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
HEAD = "/* Fills the attribute arrays"
CALLS = re.findall(r"( +)fn_8046A270\(header->arrays\[n\]\.data, arrays->data\[attr\], ([^\n]+),\n +arrays->num\[attr\], header->arrays\[n\]\.stride,\n +([^\n]+)\);\n", FN)
assert len(CALLS) == 8, len(CALLS)


def rewrite(fmt, pre=""):
    fn = FN
    for ind, typ, scale in CALLS:
        old = ("%sfn_8046A270(header->arrays[n].data, arrays->data[attr], %s,\n" % (ind, typ))
        i = fn.index(old)
        j = fn.index(");\n", i) + 3
        fn = fn[:i] + fmt(ind, typ, scale) + fn[j:]
    return [(FN, pre + fn)]


def call(ind, typ, sc):
    return ("%sfn_8046A270(header->arrays[n].data, arrays->data[attr], %s,\n%s            arrays->num[attr], header->arrays[n].stride,\n%s            %s);\n"
            % (ind, typ, ind, ind, sc))


def shift_of(sc):
    """(shift expression, masked-after) of a scale expression."""
    m = re.match(r"\(f32\)\(\(1 << \((.*)\)\) & 0x1F\)$", sc)
    if m:
        return m.group(1), True
    m = re.match(r"\(f32\)\(1 << \((.*)\)\)$", sc)
    assert m, sc
    return m.group(1), False


def v_pow(ty):
    pre = ("static f32 Scale(%s shift) {\n    return (f32)(1 << shift);\n}\n"
           "static f32 ScaleMasked(%s shift) {\n    return (f32)((1 << shift) & 0x1F);\n}\n\n" % (ty, ty))

    def f(ind, typ, sc):
        sh, masked = shift_of(sc)
        return call(ind, typ, "%s(%s)" % ("ScaleMasked" if masked else "Scale", sh))
    return rewrite(f, pre)


def v_tofloat(ty):
    pre = "static f32 ToFloat(%s v) {\n    return (f32)v;\n}\n\n" % ty

    def f(ind, typ, sc):
        return call(ind, typ, "ToFloat(%s)" % sc[len("(f32)"):])
    return rewrite(f, pre)


def v_wrap(ty, order):
    params = {"d": "void *dst", "s": "void *src", "t": "u32 type", "n": "u32 num", "r": "u32 stride",
              "c": "%s scale" % ty}
    pre = ("static void TexArray(%s) {\n    fn_8046A270(dst, src, type, num, stride, (f32)scale);\n}\n\n"
           % ", ".join(params[c] for c in order))

    def f(ind, typ, sc):
        args = {"d": "header->arrays[n].data", "s": "arrays->data[attr]", "t": typ, "n": "arrays->num[attr]",
                "r": "header->arrays[n].stride", "c": sc[len("(f32)"):]}
        return "%sTexArray(%s);\n" % (ind, ", ".join(args[c] for c in order))
    return rewrite(f, pre)


def v_stmt(decl):
    def f(ind, typ, sc):
        sh, masked = shift_of(sc)
        e = "(1 << shift) & 0x1F" if masked else "1 << shift"
        return ("%s{\n%s    %s shift = %s;\n\n%s    fn_8046A270(header->arrays[n].data, arrays->data[attr], %s, arrays->num[attr],\n"
                "%s                header->arrays[n].stride, (f32)(%s));\n%s}\n" % (ind, ind, decl, sh, ind, typ, ind, e, ind))
    return rewrite(f)


REPL = {"cur": [],
        "pow_s32": v_pow("s32"), "pow_u32": v_pow("u32"),
        "tofloat_s32": v_tofloat("s32"), "tofloat_u32": v_tofloat("u32"),
        "wrap_s32": v_wrap("s32", "dstnrc"), "wrap_c_first": v_wrap("s32", "cdstnr"),
        "shift_s32": v_stmt("s32"), "shift_u32": v_stmt("u32"), "shift_u8": v_stmt("u8")}


def v_pow2(body, bodym, ty="s32"):
    pre = ("static f32 Scale(%s shift) {\n%s}\nstatic f32 ScaleMasked(%s shift) {\n%s}\n\n" % (ty, body, ty, bodym))

    def f(ind, typ, sc):
        sh, masked = shift_of(sc)
        return call(ind, typ, "%s(%s)" % ("ScaleMasked" if masked else "Scale", sh))
    return rewrite(f, pre)


REPL.update({
    "pow_local": v_pow2("    s32 v = 1 << shift;\n    return (f32)v;\n", "    s32 v = (1 << shift) & 0x1F;\n    return (f32)v;\n"),
    "pow_local2": v_pow2("    s32 v = 1 << shift;\n    return (f32)v;\n", "    s32 v = 1 << shift;\n    return (f32)(v & 0x1F);\n"),
    "pow_reuse": v_pow2("    shift = 1 << shift;\n    return (f32)shift;\n", "    shift = 1 << shift;\n    return (f32)(shift & 0x1F);\n"),
    "pow_reuse_u": v_pow2("    shift = 1 << shift;\n    return (f32)(s32)shift;\n", "    shift = 1 << shift;\n    return (f32)(s32)(shift & 0x1F);\n", "u32"),
    "pow_one": v_pow2("    s32 one = 1;\n    return (f32)(one << shift);\n", "    s32 one = 1;\n    return (f32)((one << shift) & 0x1F);\n"),
    "pow_nest": [(FN, "static s32 Pow2(s32 shift) {\n    return 1 << shift;\n}\n" + v_pow2("    return (f32)Pow2(shift);\n", "    return (f32)(Pow2(shift) & 0x1F);\n")[0][1])],
    "pow_nest2": [(FN, "static f32 ToFloat(s32 v) {\n    return (f32)v;\n}\n" + v_pow2("    return ToFloat(1 << shift);\n", "    return ToFloat((1 << shift) & 0x1F);\n")[0][1])],
    "pow_u8": v_pow2("    return (f32)(1 << shift);\n", "    return (f32)((1 << shift) & 0x1F);\n", "u8"),
})


def v_int(rt, pt, cast="(f32)", maskin=False):
    pre = "static %s Pow2(%s shift) {\n    return 1 << shift;\n}\n\n" % (rt, pt)
    if maskin:
        pre += "static %s Pow2Masked(%s shift) {\n    return (1 << shift) & 0x1F;\n}\n\n" % (rt, pt)

    def f(ind, typ, sc):
        sh, masked = shift_of(sc)
        if masked and maskin:
            return call(ind, typ, "%sPow2Masked(%s)" % (cast, sh))
        return call(ind, typ, ("%s(Pow2(%s) & 0x1F)" if masked else "%sPow2(%s)") % (cast, sh))
    return rewrite(f, pre)


REPL.update({"int_ss": v_int("s32", "s32"), "int_uu": v_int("u32", "u32", "(f32)(s32)"), "int_su": v_int("s32", "u32"),
             "int_us": v_int("u32", "s32", "(f32)(s32)"), "int_ss_m": v_int("s32", "s32", maskin=True),
             "int_su_m": v_int("s32", "u32", maskin=True)})


def v_fscope(decl, mode, pre=""):
    """A function-scope variable shared by the texture cases: mode 'scale' holds the shifted
    one, 'shift' the shift count, 'scalef' the float."""
    def f(ind, typ, sc):
        sh, masked = shift_of(sc)
        if mode == "scale":
            return "%sscale = 1 << (%s);\n" % (ind, sh) + call(ind, typ, "(f32)(scale & 0x1F)" if masked else "(f32)scale")
        if mode == "scale_m":
            return ("%sscale = %s;\n" % (ind, "(1 << (%s)) & 0x1F" % sh if masked else "1 << (%s)" % sh)
                    + call(ind, typ, "(f32)scale"))
        if mode == "shift":
            return "%sshift = %s;\n" % (ind, sh) + call(ind, typ, "(f32)((1 << shift) & 0x1F)" if masked else "(f32)(1 << shift)")
        if mode == "scalef":
            return "%sscale = %s;\n" % (ind, sc) + call(ind, typ, "scale")
        if mode == "inl":
            return "%sscale = 1 << (%s);\n" % (ind, sh) + call(ind, typ, "ToFloat(scale & 0x1F)" if masked else "ToFloat(scale)")
    r = rewrite(f, pre)
    old = "    u32 n = 0;\n\n    for (attr = GX_VA_POS;"
    assert old in r[0][1]
    return [(FN, r[0][1].replace(old, "    u32 n = 0;\n    %s;\n\n    for (attr = GX_VA_POS;" % decl, 1))]


TOF = "static f32 ToFloat(s32 v) {\n    return (f32)v;\n}\n\n"
REPL.update({"fs_scale_s": v_fscope("s32 scale", "scale"), "fs_scale_u": v_fscope("u32 scale", "scale"),
             "fs_scale_m": v_fscope("s32 scale", "scale_m"), "fs_shift_s": v_fscope("s32 shift", "shift"),
             "fs_shift_u": v_fscope("u32 shift", "shift"), "fs_scalef": v_fscope("f32 scale", "scalef"),
             "fs_inl": v_fscope("s32 scale", "inl", TOF)})


def v_fs2(decl, mode):
    def f(ind, typ, sc):
        sh, masked = shift_of(sc)
        if mode == "one":
            a = "%sone = 1 << (%s);\n%sscale = %s;\n" % (ind, sh, ind, "(f32)(one & 0x1F)" if masked else "(f32)one")
        elif mode == "shift":
            a = "%sshift = %s;\n%sscale = %s;\n" % (ind, sh, ind, "(f32)((1 << shift) & 0x1F)" if masked else "(f32)(1 << shift)")
        elif mode == "shift2":
            a = "%sshift = %s;\n%sshift = 1 << shift;\n%sscale = %s;\n" % (ind, sh, ind, ind, "(f32)(shift & 0x1F)" if masked else "(f32)shift")
        elif mode == "vat":
            m = re.search(r"desc->(vat[ABC])", sh)
            a = "%svat = desc->%s;\n%sscale = %s;\n" % (ind, m.group(1), ind, sc.replace("desc->" + m.group(1), "vat"))
            typ = typ.replace("desc->" + m.group(1), "vat") if m.group(1) in typ else typ
        return a + call(ind, typ, "scale")
    r = rewrite(f)
    old = "    u32 n = 0;\n\n    for (attr = GX_VA_POS;"
    return [(FN, r[0][1].replace(old, "    u32 n = 0;\n%s\n    for (attr = GX_VA_POS;" % "".join("    %s;\n" % d for d in decl), 1))]


REPL.update({"fs2_one": v_fs2(["f32 scale", "s32 one"], "one"), "fs2_one_r": v_fs2(["s32 one", "f32 scale"], "one"),
             "fs2_shift": v_fs2(["f32 scale", "s32 shift"], "shift"), "fs2_shift_u": v_fs2(["f32 scale", "u32 shift"], "shift"),
             "fs2_shift2": v_fs2(["f32 scale", "s32 shift"], "shift2"), "fs2_vat": v_fs2(["f32 scale", "u32 vat"], "vat")})


def v_fs3(fmt, fmtm, decl=("f32 scale",), setup=None):
    """fs_scalef (a function-scope float) with the scale expression spelled by fmt / fmtm."""
    def f(ind, typ, sc):
        sh, masked = shift_of(sc)
        a = (setup(ind, sh) if setup else "") + "%sscale = %s;\n" % (ind, (fmtm if masked else fmt) % sh)
        return a + call(ind, typ, "scale")
    r = rewrite(f)
    old = "    u32 n = 0;\n\n    for (attr = GX_VA_POS;"
    return [(FN, r[0][1].replace(old, "    u32 n = 0;\n%s\n    for (attr = GX_VA_POS;" % "".join("    %s;\n" % d for d in decl), 1))]


REPL.update({
    "fs3_1u": v_fs3("(f32)(s32)(1U << (%s))", "(f32)(s32)((1U << (%s)) & 0x1F)"),
    "fs3_1u_b": v_fs3("(f32)(s32)(1U << (%s))", "(f32)((s32)(1U << (%s)) & 0x1F)"),
    "fs3_1l": v_fs3("(f32)(1L << (%s))", "(f32)((1L << (%s)) & 0x1F)"),
    "fs3_s32sh": v_fs3("(f32)(1 << (s32)(%s))", "(f32)((1 << (s32)(%s)) & 0x1F)"),
    "fs3_u8sh": v_fs3("(f32)(1 << (u8)(%s))", "(f32)((1 << (u8)(%s)) & 0x1F)"),
    "fs3_s32cast": v_fs3("(f32)(s32)(1 << (%s))", "(f32)(s32)((1 << (%s)) & 0x1F)"),
    "fs3_dbl": v_fs3("(f32)(f64)(1 << (%s))", "(f32)(f64)((1 << (%s)) & 0x1F)"),
    "fs3_mask2": v_fs3("(f32)(1 << (%s))", "(f32)(s32)((u32)(1 << (%s)) & 0x1F)"),
})


def prag(variant, names):
    old, new = variant[0]
    return [(old, "".join("#pragma %s off\n" % n for n in names) + new + "".join("#pragma %s reset\n" % n for n in names))]


for _b in ("fs_scalef", "fs2_one", "fs2_shift", "pow_s32", "pow_local", "cur0"):
    _v = REPL[_b] if _b != "cur0" else [(FN, FN)]
    REPL[_b + "_prop"] = prag(_v, ["opt_propagation"])
    REPL[_b + "_dead"] = prag(_v, ["opt_dead_assignments"])
    REPL[_b + "_propdead"] = prag(_v, ["opt_propagation", "opt_dead_assignments"])

REPL["cur0_sched"] = [(FN, "#pragma scheduling off\n" + FN + "#pragma scheduling reset\n")]
REPL["fs_scalef_sched"] = [(FN, "#pragma scheduling off\n" + REPL["fs_scalef"][0][1] + "#pragma scheduling reset\n")]


def v_ord(decl, stmts, args):
    """Function-scope variables assigned in a chosen order ahead of the call."""
    def f(ind, typ, sc):
        sh, masked = shift_of(sc)
        m = re.search(r"desc->(vat[ABC])", sh)
        d = {"type": typ, "scale": sc, "sh": sh, "int": sc[len("(f32)"):], "dst": "header->arrays[n].data",
             "stride": "header->arrays[n].stride", "num": "arrays->num[attr]", "src": "arrays->data[attr]",
             "rec": "&header->arrays[n]", "vat": "desc->" + m.group(1),
             "scale_i": "(f32)i", "scale_sh": "(f32)((1 << s) & 0x1F)" if masked else "(f32)(1 << s)"}
        out = "".join("%s%s = %s;\n" % (ind, v, d[k]) for v, k in stmts)
        have = [v for v, k in stmts]
        a = [x if (x in have or x.startswith("rec->")) else d[x] for x in args]
        return out + "%sfn_8046A270(%s);\n" % (ind, ", ".join(a))
    r = rewrite(f)
    old = "    u32 n = 0;\n\n    for (attr = GX_VA_POS;"
    return [(FN, r[0][1].replace(old, "    u32 n = 0;\n%s\n    for (attr = GX_VA_POS;" % "".join("    %s;\n" % x for x in decl), 1))]


STD = ["dst", "src", "type", "num", "stride", "scale"]
REPL.update({
    "ord_type_scale": v_ord(["f32 scale", "s32 type"], [("type", "type"), ("scale", "scale")], ["dst", "src", "type", "num", "stride", "scale"]),
    "ord_scale_type": v_ord(["f32 scale", "s32 type"], [("scale", "scale"), ("type", "type")], ["dst", "src", "type", "num", "stride", "scale"]),
    "ord_dst_scale": v_ord(["f32 scale", "void *dst"], [("dst", "dst"), ("scale", "scale")], ["dst", "src", "type", "num", "stride", "scale"]),
    "ord_scale_dst": v_ord(["f32 scale", "void *dst"], [("scale", "scale"), ("dst", "dst")], ["dst", "src", "type", "num", "stride", "scale"]),
    "ord_rec_scale": v_ord(["f32 scale", "RwGameCubeArrayRecord *rec"], [("rec", "rec"), ("scale", "scale")], ["rec->data", "src", "type", "num", "rec->stride", "scale"]),
    "ord_scale_rec": v_ord(["f32 scale", "RwGameCubeArrayRecord *rec"], [("scale", "scale"), ("rec", "rec")], ["rec->data", "src", "type", "num", "rec->stride", "scale"]),
    "ord_stride_scale": v_ord(["f32 scale", "u32 stride"], [("stride", "stride"), ("scale", "scale")], STD),
    "ord_scale_stride": v_ord(["f32 scale", "u32 stride"], [("scale", "scale"), ("stride", "stride")], STD),
    "ord_all": v_ord(["f32 scale", "s32 type", "void *dst", "u32 stride"], [("dst", "dst"), ("type", "type"), ("stride", "stride"), ("scale", "scale")], STD),
    "ord_all_r": v_ord(["f32 scale", "s32 type", "void *dst", "u32 stride"], [("scale", "scale"), ("stride", "stride"), ("type", "type"), ("dst", "dst")], STD),
})
