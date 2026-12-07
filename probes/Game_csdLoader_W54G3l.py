"""Wave 54 (agent G3): Interpolate in the out-pointer form: shapes that might keep out in r31 for the default call."""
R = "Interpolate__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
OLD = """    switch (k0->m_interp) {
    case 0:
        InterpolateConst(frame, out, k0, k1);
        break;
    case 1:
        InterpolateLinear(frame, out, k0, k1);
        break;
    case 2:
        InterpolateHermite(frame, out, k0, k1);
        break;
    default:
        InterpolateConst(frame, out, k0, k1);
        break;
    }
}"""
REPL = {"base": []}
C = "InterpolateConst(frame, out, k0, k1)"
REPL["ret"] = [(OLD, """    switch (k0->m_interp) {
    case 0:
        InterpolateConst(frame, out, k0, k1);
        return;
    case 1:
        InterpolateLinear(frame, out, k0, k1);
        return;
    case 2:
        InterpolateHermite(frame, out, k0, k1);
        return;
    }
    InterpolateConst(frame, out, k0, k1);
}""")]
REPL["copy"] = [(OLD, """    CValue *o = out;
    switch (k0->m_interp) {
    case 0:
        InterpolateConst(frame, out, k0, k1);
        return;
    case 1:
        InterpolateLinear(frame, out, k0, k1);
        return;
    case 2:
        InterpolateHermite(frame, out, k0, k1);
        return;
    }
    InterpolateConst(frame, o, k0, k1);
}""")]
REPL["ifs"] = [(OLD, """    s32 m = k0->m_interp;
    if (m == 0) {
        InterpolateConst(frame, out, k0, k1);
    } else if (m == 1) {
        InterpolateLinear(frame, out, k0, k1);
    } else if (m == 2) {
        InterpolateHermite(frame, out, k0, k1);
    } else {
        InterpolateConst(frame, out, k0, k1);
    }
}""")]
REPL["retptr"] = [(OLD, """    switch (k0->m_interp) {
    case 0:
        InterpolateConst(frame, out, k0, k1);
        break;
    case 1:
        InterpolateLinear(frame, out, k0, k1);
        break;
    case 2:
        InterpolateHermite(frame, out, k0, k1);
        break;
    default:
        InterpolateConst(frame, out, k0, k1);
        break;
    }
    return out;
}"""), ("void Interpolate(float frame, CValue *out, const SKey *k0, const SKey *k1) {", "CValue *Interpolate(float frame, CValue *out, const SKey *k0, const SKey *k1) {")]
REPL["value"] = [(OLD, """    CValue v;
    switch (k0->m_interp) {
    case 0:
        InterpolateConst(frame, &v, k0, k1);
        break;
    case 1:
        InterpolateLinear(frame, &v, k0, k1);
        break;
    case 2:
        InterpolateHermite(frame, &v, k0, k1);
        break;
    default:
        InterpolateConst(frame, &v, k0, k1);
        break;
    }
    *out = v;
}""")]
COPY = REPL["copy"][0][1]
import itertools
PR = ["opt_propagation off", "opt_lifetimes off", "opt_common_subs off", "opt_dead_assignments off", "opt_copy_propagation off"]
for r in (1, 2):
    for combo in itertools.combinations(PR, r):
        pre = "".join("#pragma %s\n" % c for c in combo)
        post = "".join("#pragma %s reset\n" % c.split()[0] for c in combo)
        for shape in ("copy",):
            REPL["%s_%s" % (shape, "_".join(c.split()[0][4:] for c in combo))] = [
                ("void Interpolate(float frame, CValue *out", pre + "void Interpolate(float frame, CValue *out"),
                (OLD, COPY + "\n" + post)]
