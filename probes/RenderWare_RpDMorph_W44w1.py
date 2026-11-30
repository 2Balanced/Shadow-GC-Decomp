"""Wave 44 (agent w1), RenderWare/RpDMorph. fn_80444088 (d1-d3: `void *` parameters, an inline body behind the callback, the source reused
as its data pointer; 13 rows at best) and fn_804443A0 (d4: `s32` is the kept 30 -> 20; d5-d7:
the weights through temporaries, indexed, the loop in a helper).

Each section below is one table as it was run with the agent's one-process harness (the same
REPL shape tools/pprobe.py reads: name -> [(old, new), ...]). The anchors are the source as it
stood when the section was run; a section whose anchors are gone is skipped, not an error.
"""
import itertools

SRC = open("src/RenderWare/RpDMorph.c", newline="").read().replace("\r\n", "\n")
REPL = {}
SCORE = []


def _section(name, text):
    ns = {"SRC": SRC, "itertools": itertools}
    try:
        exec(text, ns)
    except Exception:  # the section's anchors are no longer in the source
        return
    for key, pairs in ns.get("V", {}).items():
        REPL[name + "_" + key] = pairs
    for sym in ns.get("SYMS", []):
        if sym not in SCORE:
            SCORE.append(sym)


_section('d1', r'''
import itertools
SYMS = ["fn_80444088"]
SIG = "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n"
D = "    u32 count;\n    R1DMorphAtomicData *dstData;\n    const R1DMorphAtomicData *srcData;\n"
assert SIG + D in SRC
LOC = {"c": "    u32 count;\n", "d": "    R1DMorphAtomicData *dstData;\n", "s": "    const R1DMorphAtomicData *srcData;\n",
       "D": "    R1Atomic *dst = (R1Atomic *)dstObject;\n", "S": "    const R1Atomic *src = (const R1Atomic *)srcObject;\n"}
V = {}
for mode, sig, keys in [("ds", "void *fn_80444088(void *dstObject, const void *srcObject) {\n", "DScds"),
                        ("d", "void *fn_80444088(void *dstObject, const R1Atomic *src) {\n", "Dcds"),
                        ("s", "void *fn_80444088(R1Atomic *dst, const void *srcObject) {\n", "Scds")]:
    for perm in itertools.permutations(keys):
        V[mode + "_" + "".join(perm)] = [(SIG + D, sig + "".join(LOC[k] for k in perm))]
''')

_section('d2', r'''
import itertools
SYMS = ["fn_80444088"]
SIG = "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n"
D = "    u32 count;\n    R1DMorphAtomicData *dstData;\n    const R1DMorphAtomicData *srcData;\n"
a = SRC.index(SIG)
e = SRC.index("\n}\n", a) + 3
BODY = SRC[a:e]
LOC = {"c": "    u32 count;\n", "d": "    R1DMorphAtomicData *dstData;\n", "s": "    const R1DMorphAtomicData *srcData;\n"}
V = {}
for perm in itertools.permutations("cds"):
    for ps, pa in [("R1Atomic *dst, const R1Atomic *src", "dst, src"), ("const R1Atomic *src, R1Atomic *dst", "src, dst")]:
        inl = BODY.replace(SIG, "static inline void *R1DMorphAtomicCopy(" + ps + ") {\n").replace(D, "".join(LOC[k] for k in perm))
        V["w_%s_%s" % ("".join(perm), pa[0])] = [(BODY, inl + "\n" + SIG + "    return R1DMorphAtomicCopy(" + pa + ");\n}\n")]
''')

_section('d3', r'''
import itertools
SYMS = ["fn_80444088"]
SIG = "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n"
a = SRC.index(SIG)
e = SRC.index("\n}\n", a) + 3
BODY = SRC[a:e]
def body(sig, decls, pre, getsrc, getdst, order, srcname="srcData"):
    asg = {"s": getsrc, "d": getdst}
    return sig + decls + pre + """    if (src->m_geometry != NULL) {
        count = fn_80443A54(src->m_geometry);
        if (count != 0) {
""" + "".join(asg[c] for c in order) + """            if (R1DMorphAtomicCreateValues(dst, dstData) != NULL) {
                if (SD->m_values != NULL) {
                    memcpy(dstData->m_values, SD->m_values, count * sizeof(float));
                } else {
                    memset(dstData->m_values, 0, count * sizeof(float));
                }
            }
            dstData->m_animation = NULL;
            dstData->m_renderCallBack = SD->m_renderCallBack;
        }
    }
    return dst;
}
""".replace("SD", srcname)
GS = "            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n"
GD = "            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n"
V = {}
# src reused as the data pointer
for order in ("sd", "ds"):
    V["reuse_" + order] = [(BODY, body(SIG, "    u32 count;\n    R1DMorphAtomicData *dstData;\n", "",
        "            src = (const R1Atomic *)((const u8 *)src + lbl_805F1430);\n", GD, order, "((const R1DMorphAtomicData *)src)"))]
    V["reuse2_" + order] = [(BODY, body(SIG, "    R1DMorphAtomicData *dstData;\n    u32 count;\n", "",
        "            src = (const R1Atomic *)((const u8 *)src + lbl_805F1430);\n", GD, order, "((const R1DMorphAtomicData *)src)"))]
# void* params with typed locals
SIGV = "void *fn_80444088(void *dstObject, const void *srcObject) {\n"
for decl in itertools.permutations(["    u32 count;\n", "    R1DMorphAtomicData *dstData;\n", "    const R1DMorphAtomicData *srcData;\n", "    R1Atomic *dst;\n", "    const R1Atomic *src;\n"]):
    for pre in ["    dst = (R1Atomic *)dstObject;\n    src = (const R1Atomic *)srcObject;\n", "    src = (const R1Atomic *)srcObject;\n    dst = (R1Atomic *)dstObject;\n"]:
        nm = "v_" + "".join(d.split()[-1][0:2].replace("*", "") + d.split()[-1][-5] for d in decl) + ("_d" if pre.startswith("    dst") else "_s")
        V[nm] = [(BODY, body(SIGV, "".join(decl), pre, GS, GD, "sd"))]
''')

_section('d4', r'''
import itertools
SYMS = ["fn_804443A0"]
a = SRC.index("R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {")
A = SRC.index("    {\n        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;", a)
B = SRC.index("    return atomic;\n}", A)
OLD = SRC[A:B]
BY = "    u32 bytes = count * (sizeof(float) + sizeof(R1DMorphFrame *)) + sizeof(R1DMorphAtomicAnimation);\n"
assert BY in SRC
DL = {"v": "        float *values;\n", "i": "        u32 i;\n", "s": "        R1DMorphAtomicAnimation *state;\n", "8": "        u32 frameOffset;\n", "4": "        u32 offset;\n"}
def blk(decl, init, inc, two):
    if two:
        idx8 = "*(R1DMorphFrame **)((u8 *)&animation->m_interpolators->m_frames + frameOffset)"
        cur = "*(R1DMorphFrame **)((u8 *)state->m_currentFrames + offset)"
        tim = "*(float *)((u8 *)state->m_frameTimes + offset)"
    return ("    {\n" + "".join(DL[c] for c in decl) + """        values = data->m_values;
        state = data->m_animation;
        state->m_animation = animation;
        state->m_time = 0.0f;
        for (""" + init + """; i < fn_80443A54(atomic->m_geometry); """ + inc + """) {
            if (i < animation->m_numInterpolators && """ + idx8 + """ != NULL) {
                """ + cur + """ = """ + idx8 + """;
                """ + tim + """ = 0.0f;
                *values = (""" + idx8 + """)->m_startValue;
            } else {
                """ + cur + """ = NULL;
                """ + tim + """ = 0.0f;
                *values = 0.0f;
            }
        }
    }
""")
V = {"s32": [(BY, BY.replace("u32 bytes", "s32 bytes"))]}
for decl in itertools.permutations("vis84"):
    V["x_" + "".join(decl)] = [(BY, BY.replace("u32 bytes", "s32 bytes")), (OLD, blk(decl, "i = 0, frameOffset = 0, offset = 0", "frameOffset += 8, offset += 4, values++, i++", 1))]
''')

_section('d5', r'''
SYMS = ["fn_804443A0"]
a = SRC.index("R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {")
D = "        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n        values = data->m_values;\n"
assert D in SRC[a:]
V = {
 "two": [(D, "        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n        void *raw = data->m_values;\n        values = (float *)raw;\n")],
 "two_b": [(D, "        void *raw;\n        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n        raw = data->m_values;\n        values = (float *)raw;\n")],
 "two_c": [(D, "        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n        void *raw;\n        raw = data->m_values;\n        values = (float *)raw;\n")],
 "u32p": [(D, "        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;\n        u32 *raw = (u32 *)data->m_values;\n        values = (float *)raw;\n")],
}
INL = "static inline void *R1DMorphAtomicValues(R1DMorphAtomicData *data) {\n    return data->m_values;\n}\n\n"
SIG = "R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {"
V["inl"] = [(SIG, INL + SIG), (D, D.replace("values = data->m_values;", "values = (float *)R1DMorphAtomicValues(data);"))]
INL2 = "static inline float *R1DMorphAtomicValues(R1DMorphAtomicData *data) {\n    return data->m_values;\n}\n\n"
V["inl2"] = [(SIG, INL2 + SIG), (D, D.replace("values = data->m_values;", "values = R1DMorphAtomicValues(data);"))]
''')

_section('d6', r'''
SYMS = ["fn_804443A0"]
a = SRC.index("R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {")
A = SRC.index("    {\n        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;", a)
B = SRC.index("    return atomic;\n}", A)
OLD = SRC[A:B]
NEW = OLD.replace("*values = ", "values[i] = ").replace("            values++;\n", "")
assert NEW != OLD
V = {"idx": [(OLD, NEW)]}
import itertools
DL = {"v": "        float *values;\n", "i": "        u32 i;\n", "s": "        R1DMorphAtomicAnimation *state;\n"}
D = DL["v"] + DL["i"] + DL["s"]
for p in itertools.permutations("vis"):
    V["idx_" + "".join(p)] = [(OLD, NEW.replace(D, "".join(DL[c] for c in p)))]
''')

_section('d7', r'''
import itertools
SYMS = ["fn_804443A0"]
SIG = "R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {"
a = SRC.index(SIG)
A = SRC.index("    {\n        float *values;\n        u32 i;\n        R1DMorphAtomicAnimation *state;", a)
B = SRC.index("    return atomic;\n}", A)
OLD = SRC[A:B]
LOOP = """    state->m_animation = animation;
    state->m_time = 0.0f;
    for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {
        if (i < animation->m_numInterpolators && animation->m_interpolators[i].m_frames != NULL) {
            state->m_currentFrames[i] = animation->m_interpolators[i].m_frames;
            state->m_frameTimes[i] = 0.0f;
            *values = animation->m_interpolators[i].m_frames->m_startValue;
        } else {
            state->m_currentFrames[i] = NULL;
            state->m_frameTimes[i] = 0.0f;
            *values = 0.0f;
        }
        values++;
    }
}

"""
P = {"a": ("R1Atomic *atomic", "atomic"), "n": ("R1DMorphAnimation *animation", "animation"), "v": ("float *values", "data->m_values"), "s": ("R1DMorphAtomicAnimation *state", "data->m_animation")}
V = {}
for perm in itertools.permutations("anvs"):
    h = "static inline void R1DMorphAtomicStartAnimation(" + ", ".join(P[c][0] for c in perm) + ") {\n    u32 i;\n\n" + LOOP
    V["h_" + "".join(perm)] = [(SIG, h + SIG), (OLD, "    R1DMorphAtomicStartAnimation(" + ", ".join(P[c][1] for c in perm) + ");\n")]
# helper taking data
h2 = "static inline void R1DMorphAtomicStartAnimation(R1Atomic *atomic, R1DMorphAtomicData *data, R1DMorphAnimation *animation) {\n" + OLD[len("    {\n"):-len("    }\n")].replace("\n    ", "\n") + "}\n\n"
h2 = h2.replace("    float *values;", "float *values;", 1) if False else h2
V["h2"] = [(SIG, h2 + SIG), (OLD, "    R1DMorphAtomicStartAnimation(atomic, data, animation);\n")]
''')
