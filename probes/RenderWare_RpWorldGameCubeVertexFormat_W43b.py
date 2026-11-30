"""Wave 43: fn_8046F6CC's texture cases (retail keeps the shifted one in r3 and forms the array
record's address after it; TEX4, whose shift reads another field, matches)."""
import os
import re

SCORE = ["fn_8046F6CC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldGameCubeVertexFormat.c"),
            encoding="utf-8").read()
_a = _src.index("void fn_8046F6CC(RwGameCubeVtxDesc *desc")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
CALLS = re.findall(r"( +)fn_8046A270\(header->arrays\[n\]\.data, arrays->data\[attr\], ([^\n]+),\n +arrays->num\[attr\], header->arrays\[n\]\.stride,\n +([^\n]+)\);\n", FN)
assert len(CALLS) == 8, len(CALLS)


def rewrite(fmt):
    fn = FN
    for ind, typ, scale in CALLS:
        old = ("%sfn_8046A270(header->arrays[n].data, arrays->data[attr], %s,\n" % (ind, typ))
        i = fn.index(old)
        j = fn.index(");\n", i) + 3
        sc = scale
        new = fmt(ind, typ, sc)
        fn = fn[:i] + new + fn[j:]
    return [(FN, fn)]


def f_scale_local(ind, typ, sc):
    return ("%s{\n%s    f32 scale = %s;\n\n%s    fn_8046A270(header->arrays[n].data, arrays->data[attr], %s, arrays->num[attr],\n"
            "%s                header->arrays[n].stride, scale);\n%s}\n" % (ind, ind, sc, ind, typ, ind, ind))


def f_int_local(ind, typ, sc):
    inner = sc[len("(f32)"):]
    return ("%s{\n%s    s32 scale = %s;\n\n%s    fn_8046A270(header->arrays[n].data, arrays->data[attr], %s, arrays->num[attr],\n"
            "%s                header->arrays[n].stride, (f32)scale);\n%s}\n" % (ind, ind, inner, ind, typ, ind, ind))


def f_rec(ind, typ, sc):
    return ("%s{\n%s    RwGameCubeArrayRecord *rec = &header->arrays[n];\n\n%s    fn_8046A270(rec->data, arrays->data[attr], %s, arrays->num[attr], rec->stride,\n"
            "%s                %s);\n%s}\n" % (ind, ind, ind, typ, ind, sc, ind))


def f_s32cast(ind, typ, sc):
    return ("%sfn_8046A270(header->arrays[n].data, arrays->data[attr], %s,\n%s            arrays->num[attr], header->arrays[n].stride,\n%s            (f32)(s32)%s);\n"
            % (ind, typ, ind, ind, sc[len("(f32)"):]))


REPL = {"cur": [], "scale_local": rewrite(f_scale_local), "int_local": rewrite(f_int_local),
        "rec": rewrite(f_rec), "s32cast": rewrite(f_s32cast)}


def f_vat_local(ind, typ, sc):
    m = re.search(r"desc->(vat[ABC])", typ)
    m2 = re.search(r"desc->(vat[ABC])", sc)
    if not m or not m2 or m.group(1) != m2.group(1):
        return ("%sfn_8046A270(header->arrays[n].data, arrays->data[attr], %s,\n%s            arrays->num[attr], header->arrays[n].stride,\n%s            %s);\n"
                % (ind, typ, ind, ind, sc))
    f = m.group(1)
    t2 = typ.replace("desc->" + f, "vat")
    s2 = sc.replace("desc->" + f, "vat")
    return ("%s{\n%s    u32 vat = desc->%s;\n\n%s    fn_8046A270(header->arrays[n].data, arrays->data[attr], %s, arrays->num[attr],\n"
            "%s                header->arrays[n].stride, %s);\n%s}\n" % (ind, ind, f, ind, t2, ind, s2, ind))


REPL["vat_local"] = rewrite(f_vat_local)
