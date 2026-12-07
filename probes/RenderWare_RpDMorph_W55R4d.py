"""Wave 55 (R4): fn_804443A0. Retail's `lwz r0,0(r31) ... mr r31,r0` read as a strength-reduced
pointer started from the weights local: the weights stored as values[i] instead of walked."""
SCORE = ["fn_804443A0"]
OLDB = """        values = data->m_values;
        state = data->m_animation;
"""
REPL = {}
for vk, vo in (("vs", OLDB), ("sv", "        state = data->m_animation;\n        values = data->m_values;\n")):
    for ik, ix in (("idx", "values[i]"), ("ptr", "*(values + i)")):
        REPL[vk + "_" + ik] = [(OLDB, vo), ("                *values = animation", "                %s = animation" % ix),
                               ("                *values = 0.0f;\n", "                %s = 0.0f;\n" % ix), ("            values++;\n", "")]
ANCH = "R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {\n"
END = "    return atomic;\n}\n\n/* Advances"
import itertools as _it
_P = ["opt_lifetimes off", "opt_propagation off", "opt_dead_assignments off", "opt_common_subs off", "opt_loop_invariants off", "opt_pointer_analysis on", "opt_strength_reduction off"]
for _base in ("vs_idx", "sv_idx"):
    for _r in (1, 2):
        for _c in _it.combinations(_P, _r):
            REPL[_base + "+" + "+".join(p.split()[0][4:] for p in _c)] = REPL[_base] + [
                (ANCH, "".join("#pragma %s\n" % p for p in _c) + ANCH),
                (END, "    return atomic;\n}\n" + "".join("#pragma %s reset\n" % p.split()[0] for p in _c) + "\n/* Advances")]
_DV = """        float *values;
        u32 i;
"""
for _ix in ("data->m_values[i]", "R1DMorphAtomicGetData(atomic)->m_values[i]"):
    _k = "dv" if _ix.startswith("data") else "gv"
    _base = [(_DV, "        u32 i;\n"), (OLDB, "        state = data->m_animation;\n"), ("                *values = animation", "                %s = animation" % _ix),
             ("                *values = 0.0f;\n", "                %s = 0.0f;\n" % _ix), ("            values++;\n", "")]
    REPL[_k] = _base
    for _c in (("opt_pointer_analysis on",), ("opt_loop_invariants off",), ("opt_lifetimes off",), ("opt_common_subs off",)):
        REPL[_k + "+" + _c[0].split()[0][4:]] = _base + [
            (ANCH, "".join("#pragma %s\n" % p for p in _c) + ANCH),
            (END, "    return atomic;\n}\n" + "".join("#pragma %s reset\n" % p.split()[0] for p in _c) + "\n/* Advances")]
_S = {
 "const": [("        float *values;\n", "        float *const values = data->m_values;\n"), ("        values = data->m_values;\n", "")],
 "cv": [("        float *values;\n", "        float *values = data->m_values;\n"), ("        values = data->m_values;\n", "")],
 "cv2": [("        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n", "        float *values = data->m_values;\n        R1DMorphAtomicAnimation *state = data->m_animation;\n        u32 i;\n"), ("        values = data->m_values;\n        state = data->m_animation;\n", "")],
 "ord1": [("        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n", "        u32 i;\n        R1DMorphAtomicAnimation *state;\n        float *values;\n")],
 "ord2": [("        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n", "        R1DMorphAtomicAnimation *state;\n        float *values;\n        u32 i;\n")],
 "ord3": [("        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n", "        u32 i;\n        float *values;\n        R1DMorphAtomicAnimation *state;\n")],
}
for _k, _r in _S.items():
    REPL["vs_idx_" + _k] = REPL["vs_idx"][1:] + _r if _k.startswith("c") else REPL["vs_idx"] + _r
_CV = "    if (data->m_values == NULL && R1DMorphAtomicCreateValues(atomic, R1DMorphAtomicGetData(atomic)) == NULL) {\n        return NULL;\n    }\n"
_FORMS = {
 "comma": "    if (data->m_values == NULL && (bytes = fn_80443A54(atomic->m_geometry) * sizeof(float), R1DMorphAtomicCreateValuesSized(atomic, R1DMorphAtomicGetData(atomic), bytes)) == NULL) {\n        return NULL;\n    }\n",
 "nest": "    if (data->m_values == NULL) {\n        bytes = fn_80443A54(atomic->m_geometry) * sizeof(float);\n        if (R1DMorphAtomicCreateValuesSized(atomic, R1DMorphAtomicGetData(atomic), bytes) == NULL) {\n            return NULL;\n        }\n    }\n",
}
_DATA = "    R1DMorphAtomicData *data = R1DMorphAtomicGetData(atomic);\n    if (animation == NULL) {\n"
_ELSE = "    } else {\n    if (data->m_animation == NULL"
_POS = {
 "top0": [(_DATA, "    u32 bytes;\n" + _DATA)],
 "top1": [(_DATA, _DATA.replace("\n    if", "\n    u32 bytes;\n    if"))],
 "else": [(_ELSE, "    } else {\n    u32 bytes;\n    if (data->m_animation == NULL")],
 "blk_first": [("    {\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n        float *values;\n", "    {\n        u32 bytes;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n        float *values;\n")],
}
for _fk, _f in _FORMS.items():
    for _pk, _p in _POS.items():
        REPL["sz_%s_%s" % (_fk, _pk)] = REPL["vs_idx_ord1"] + [(_CV, _f)] + _p
_HELP_ANCH = "/* Atomic copy callback: the weights"
_HELP = """static inline R1Atomic *R1DMorphAtomicCreateValuesAt(R1Atomic *atomic, R1DMorphAtomicData *data, u32 *bytes) {
    *bytes = fn_80443A54(atomic->m_geometry) * sizeof(float);
    data->m_values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(*bytes, 0x30122);
    if (data->m_values == NULL) {
        u32 error[2];
        error[0] = 0x122;
        error[1] = fn_8047DC28(0x80000013, *bytes);
        fn_8047DB84(error);
        return NULL;
    }
    memset(data->m_values, 0, *bytes);
    return atomic;
}

"""
_PF = "    if (data->m_values == NULL && R1DMorphAtomicCreateValuesAt(atomic, R1DMorphAtomicGetData(atomic), &bytes) == NULL) {\n        return NULL;\n    }\n"
for _pk, _p in _POS.items():
    if _pk.startswith("blk"):
        continue
    REPL["at_" + _pk] = REPL["vs_idx_ord1"] + [(_CV, _PF), (_HELP_ANCH, _HELP + _HELP_ANCH)] + _p
