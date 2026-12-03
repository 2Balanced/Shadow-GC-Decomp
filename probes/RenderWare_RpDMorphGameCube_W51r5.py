"""Wave 51 (R5): fn_80444E7C - the quantised streams' target loops as inline functions (the copied
zero li i; mr off,i; mr val,i appears only for a loop expanded from an inline function)."""
SCORE = ["fn_80444E7C"]
src = open("src/RenderWare/RpDMorphGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("R1Atomic *fn_80444E7C(")
b = src.index("\n}\n", a)
F = src[a:b]

def loop(flag, field, sc):
    return """        source = data->m_sources[index];
        first = 1;
        for (i = 0; i < data->m_numTargets; i++) {
            R1DMorphTarget *target = &data->m_targets[i];
            if ((target->m_flags & %s) && atomicData->m_values[i] != 0.0f) {
                u32 *runs;
                float *deltas;
                void *dst;

                weight = atomicData->m_values[i];
                runs = (u32 *)&target->m_runs;
                deltas = (float *)target->%s;
                dst = instance->streams[index].data;
                if (first) {
                    fn_804459C0(dst, source, deltas, &weight, runs, componentSize, %s);
                    first = 0;
                } else {
                    fn_80445AE8(dst, dst, deltas, &weight, runs, componentSize, %s);
                }
            }
        }
        if (first) {""" % (flag, field, sc, sc)

INL = """static inline s32 DMorphBlend%(n)s(R1DMorphGeometryData *data, R1DMorphAtomicData *atomicData,
                                 R1GxInstance *instance, u32 index, u8 *source, u32 componentSize,
                                 %(sp)sfloat *weight) {
    s32 first = 1;
    u32 i;

    for (i = 0; i < data->m_numTargets; i++) {
        R1DMorphTarget *target = &data->m_targets[i];
        if ((target->m_flags & %(flag)s) && atomicData->m_values[i] != 0.0f) {
            u32 *runs;
            float *deltas;
            void *dst;

            *weight = atomicData->m_values[i];
            runs = (u32 *)&target->m_runs;
            deltas = (float *)target->%(field)s;
            dst = instance->streams[index].data;
            if (first) {
                fn_804459C0(dst, source, deltas, weight, runs, componentSize, %(sc)s);
                first = 0;
            } else {
                fn_80445AE8(dst, dst, deltas, weight, runs, componentSize, %(sc)s);
            }
        }
    }
    return first;
}

"""
P = dict(n="Positions", flag="2", field="m_vertices", sc="0", sp="")
N = dict(n="Normals", flag="0x10", field="m_normals", sc="scale", sp="u32 scale, ")

def call(d, scale):
    return """        source = data->m_sources[index];
        first = DMorphBlend%s(data, atomicData, instance, index, source, componentSize, %s&weight);
        if (first) {""" % (d["n"], scale)

def variant(pos, nrm):
    f = F
    pre = ""
    if pos:
        f = f.replace(loop("2", "m_vertices", "0"), call(P, ""))
        pre += INL % P
    if nrm:
        f = f.replace(loop("0x10", "m_normals", "scale"), call(N, "scale, "))
        pre += INL % N
    return [(F, f), ("/* The pipeline's instance callback:", pre + "/* The pipeline's instance callback:")]

REPL = {"base": [], "pos": variant(1, 0), "nrm": variant(0, 1), "both": variant(1, 1)}
import itertools, random
BASEV = variant(1, 1)
FB = BASEV[0][1]
PRE = BASEV[1][1]
PP = ["R1DMorphGeometryData *data", "R1DMorphAtomicData *atomicData", "R1GxInstance *instance", "u32 index", "u8 *source", "u32 componentSize"]
def inl2(d, params, locs):
    ps = list(params)
    if d is N:
        ps.insert(ps.index("u32 componentSize") + 1, "u32 scale")
    ps.append("float *weight")
    body = (INL % d).split("{\n", 1)[1]
    body = body.replace("    s32 first = 1;\n    u32 i;\n", "".join(locs) + ("    first = 1;\n" if "    s32 first;\n" in locs else ""))
    return "static inline s32 DMorphBlend%s(%s) {\n%s" % (d["n"], ", ".join(ps), body)
def call2(d, params):
    args = [p.split()[-1].lstrip("*") for p in params]
    if d is N:
        args.insert(args.index("componentSize") + 1, "scale")
    args.append("&weight")
    return "DMorphBlend%s(%s);" % (d["n"], ", ".join(args))
REPL = {}
random.seed(515)
LOCS = [["    s32 first = 1;\n", "    u32 i;\n"], ["    u32 i;\n", "    s32 first = 1;\n"], ["    u32 i;\n", "    s32 first;\n"], ["    s32 first;\n", "    u32 i;\n"]]
for n in range(120):
    pp = PP[:]
    if n:
        random.shuffle(pp)
    locs = LOCS[n % 4]
    f = FB
    for d, sc in ((P, ""), (N, "scale, ")):
        f = f.replace("DMorphBlend%s(data, atomicData, instance, index, source, componentSize, %s&weight);" % (d["n"], sc), call2(d, pp))
    pre = inl2(P, pp, locs) + "\n" + inl2(N, pp, locs) + "\n"
    REPL["p%d" % n] = [(F, f), ("/* The pipeline's instance callback:", pre + "/* The pipeline's instance callback:")]
