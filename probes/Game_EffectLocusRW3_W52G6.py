"""Wave 52 (agent G6): BuildVertices, the position and colour blocks with their loads first."""
SCORE = ["BuildVertices__Q36Effect3RW314EffectLocusRW3Fv"]
POS = "                m_vertices[index].x = position.x;\n                m_vertices[index].y = position.y;\n                m_vertices[index].z = position.z;\n"
COL = "            m_vertices[index].r = color[0] * section->m_color[0];\n            m_vertices[index].g = color[1] * section->m_color[1];\n            m_vertices[index].b = color[2] * section->m_color[2];\n            m_vertices[index].a = color[3] * section->m_color[3];\n"
P1 = "                float x = position.x;\n                float y = position.y;\n                float z = position.z;\n                m_vertices[index].x = x;\n                m_vertices[index].y = y;\n                m_vertices[index].z = z;\n"
C1 = "            u8 cr = section->m_color[0];\n            u8 cg = section->m_color[1];\n            u8 cb = section->m_color[2];\n            u8 ca = section->m_color[3];\n            m_vertices[index].r = color[0] * cr;\n            m_vertices[index].g = color[1] * cg;\n            m_vertices[index].b = color[2] * cb;\n            m_vertices[index].a = color[3] * ca;\n"
C2 = C1.replace("u8 c", "s32 c")
C3 = C1.replace("u8 c", "float c").replace("= section->m_color", "= section->m_color").replace("color[0] * cr", "color[0] * cr")
REPL = {"cur": [], "p1": [(POS, P1)], "c1": [(COL, C1)], "c2": [(COL, C2)], "c3": [(COL, C3)],
        "p1c1": [(POS, P1), (COL, C1)], "p1c2": [(POS, P1), (COL, C2)], "p1c3": [(POS, P1), (COL, C3)]}
COL3 = C3
REPL = {"cur": []}
CU = C1.replace("            m_vertices[index].r = color[0] * cr;\n            m_vertices[index].g = color[1] * cg;\n            m_vertices[index].b = color[2] * cb;\n            m_vertices[index].a = color[3] * ca;\n", "")
REPL["u8_then_f"] = [(COL3, CU + "            m_vertices[index].r = color[0] * cr;\n            m_vertices[index].g = color[1] * cg;\n            m_vertices[index].b = color[2] * cb;\n            m_vertices[index].a = color[3] * ca;\n")]
REPL["u8_castf"] = [(COL3, CU + "            m_vertices[index].r = color[0] * (float)cr;\n            m_vertices[index].g = color[1] * (float)cg;\n            m_vertices[index].b = color[2] * (float)cb;\n            m_vertices[index].a = color[3] * (float)ca;\n")]
REPL["inl"] = [(COL3, CU + "            m_vertices[index].r = ScaleByte(color[0], cr);\n            m_vertices[index].g = ScaleByte(color[1], cg);\n            m_vertices[index].b = ScaleByte(color[2], cb);\n            m_vertices[index].a = ScaleByte(color[3], ca);\n"),
    ("namespace Effect {\nnamespace RW3 {\n\nEffectLocusRW3::EffectLocusRW3", "inline u8 ScaleByte(float c, u8 b) {\n    return c * b;\n}\n\nnamespace Effect {\nnamespace RW3 {\n\nEffectLocusRW3::EffectLocusRW3")]
REPL["inlf"] = [(COL3, COL3.replace("color[0] * cr", "ScaleF(color[0], cr)").replace("color[1] * cg", "ScaleF(color[1], cg)").replace("color[2] * cb", "ScaleF(color[2], cb)").replace("color[3] * ca", "ScaleF(color[3], ca)")),
    ("namespace Effect {\nnamespace RW3 {\n\nEffectLocusRW3::EffectLocusRW3", "inline u8 ScaleF(float c, float b) {\n    return c * b;\n}\n\nnamespace Effect {\nnamespace RW3 {\n\nEffectLocusRW3::EffectLocusRW3")]
REPL = {"cur": []}
import itertools
DL = ["            float cr = section->m_color[0];\n", "            float cg = section->m_color[1];\n", "            float cb = section->m_color[2];\n", "            float ca = section->m_color[3];\n"]
for p in itertools.permutations(range(4)):
    if p != (0, 1, 2, 3):
        REPL["d" + "".join(map(str, p))] = [("".join(DL), "".join(DL[i] for i in p))]
REPL = {"cur": []}
CD = "    float color[4] = {lastR, lastG, lastB, lastA};\n"
REPL["ctop"] = [(CD, "    color[0] = lastR;\n    color[1] = lastG;\n    color[2] = lastB;\n    color[3] = lastA;\n"),
                ("    Mtx34f matrix;\n    Vec3f cameraPos;", "    Mtx34f matrix;\n    float color[4];\n    Vec3f cameraPos;")]
REPL["cmid"] = [(CD, "    color[0] = lastR;\n    color[1] = lastG;\n    color[2] = lastB;\n    color[3] = lastA;\n"),
                ("    float scaleR =", "    float color[4];\n    float scaleR =")]
REPL["cassign"] = [(CD, "    float color[4];\n    color[0] = lastR;\n    color[1] = lastG;\n    color[2] = lastB;\n    color[3] = lastA;\n")]
REPL = {"cur": []}
ST = "            m_vertices[index].r = color[0] * cr;\n            m_vertices[index].g = color[1] * cg;\n            m_vertices[index].b = color[2] * cb;\n            m_vertices[index].a = color[3] * ca;\n"
FC = "            float cr = section->m_color[0];\n"
REPL["k123"] = [(FC, "            float k1 = color[1];\n            float k2 = color[2];\n            float k3 = color[3];\n" + FC),
                (ST, ST.replace("color[1]", "k1").replace("color[2]", "k2").replace("color[3]", "k3"))]
REPL["k0123"] = [(FC, "            float k0 = color[0];\n            float k1 = color[1];\n            float k2 = color[2];\n            float k3 = color[3];\n" + FC),
                (ST, ST.replace("color[0]", "k0").replace("color[1]", "k1").replace("color[2]", "k2").replace("color[3]", "k3"))]
REPL["k321"] = [(FC, "            float k3 = color[3];\n            float k2 = color[2];\n            float k1 = color[1];\n" + FC),
                (ST, ST.replace("color[1]", "k1").replace("color[2]", "k2").replace("color[3]", "k3"))]
SL = "        section = desc->m_sections;\n"
REPL["o123"] = [(SL, "        float k1 = color[1];\n        float k2 = color[2];\n        float k3 = color[3];\n" + SL),
                (ST, ST.replace("color[1]", "k1").replace("color[2]", "k2").replace("color[3]", "k3"))]
REPL["o0123"] = [(SL, "        float k0 = color[0];\n        float k1 = color[1];\n        float k2 = color[2];\n        float k3 = color[3];\n" + SL),
                (ST, ST.replace("color[0]", "k0").replace("color[1]", "k1").replace("color[2]", "k2").replace("color[3]", "k3"))]
REPL["p0"] = [(SL, "        const float *c = color;\n" + SL), (ST, ST.replace("color[", "c["))]
REPL = {"cur": []}
TS = "            float t = (float)i / (float)m_pointCount;\n            float s = 1.0f - t;\n"
REPL["st"] = [(TS, "            float s;\n            float t = (float)i / (float)m_pointCount;\n            s = 1.0f - t;\n")]
REPL["st2"] = [(TS, "            float s, t;\n            t = (float)i / (float)m_pointCount;\n            s = 1.0f - t;\n")]
REPL = {"cur": []}
SRC = "source = (i + (m_removedCount + j * m_maxPoints)) * 2;"
for k, v in {"a": "source = (i + m_removedCount + j * m_maxPoints) * 2;",
             "b": "source = (m_removedCount + j * m_maxPoints + i) * 2;",
             "c": "source = (i + (j * m_maxPoints + m_removedCount)) * 2;",
             "d": "source = ((m_removedCount + j * m_maxPoints) + i) * 2;",
             "e": "source = (j * m_maxPoints + m_removedCount + i) * 2;",
             "f": "source = (i + (m_removedCount + m_maxPoints * j)) * 2;"}.items():
    REPL["src_" + k] = [(SRC, v)]
K = "        float k0 = color[0];\n        float k1 = color[1];\n        float k2 = color[2];\n        float k3 = color[3];\n        section = desc->m_sections;\n"
REPL["secfirst"] = [(K, "        section = desc->m_sections;\n        float k0 = color[0];\n        float k1 = color[1];\n        float k2 = color[2];\n        float k3 = color[3];\n")]
REPL["both"] = REPL["secfirst"] + REPL["src_a"]
REPL = {"cur": []}
TB = "        bool transform;\n        s32 world"
REPL["top0"] = [(TB, "        s32 world"), ("    Mtx34f matrix;\n", "    bool transform;\n    Mtx34f matrix;\n")]
REPL["topsec"] = [(TB, "        s32 world"), ("    const UnkLocusSection_80439B18 *section;\n", "    const UnkLocusSection_80439B18 *section;\n    bool transform;\n")]
REPL["topsec0"] = [(TB, "        s32 world"), ("    const UnkLocusSection_80439B18 *section;\n", "    bool transform;\n    const UnkLocusSection_80439B18 *section;\n")]
REPL["afterworld"] = [(TB + " = m_config & 0x800;\n", "        s32 world = m_config & 0x800;\n        bool transform;\n")]
REPL["topdesc"] = [(TB, "        s32 world"), ("    const UnkLocusDesc_80439B18 *desc =", "    bool transform;\n    const UnkLocusDesc_80439B18 *desc =")]
REPL["toppoint"] = [(TB, "        s32 world"), ("    UnkLocusPoint_80439B18 *point = ", "    bool transform;\n    UnkLocusPoint_80439B18 *point = ")]
REPL = {"cur": []}
TB = "        bool transform;\n"
IT = "            if (transform) {\n                position.x"
for t in ["int", "s32", "u32", "u8"]:
    for c in ["bool", "u8"]:
        REPL[t + "_" + c] = [(TB, "        %s transform;\n" % t), (IT, IT.replace("(transform)", "((%s)transform)" % c))]
REPL["bool_u8"] = [(IT, IT.replace("(transform)", "((u8)transform)"))]
REPL["bool_eq"] = [(IT, IT.replace("(transform)", "(transform == true)"))]
REPL = {"cur": []}
import itertools
BLK = "            float cr = section->m_color[0];\n            float cg = section->m_color[1];\n            float ca = section->m_color[3];\n            float cb = section->m_color[2];\n            m_vertices[index].r = k0 * cr;\n            m_vertices[index].g = k1 * cg;\n            m_vertices[index].b = k2 * cb;\n            m_vertices[index].a = k3 * ca;\n"
CH = ["r", "g", "b", "a"]
for ty in ["u8", "float"]:
    LD = "".join("            %s c%s = section->m_color[%d];\n" % (ty, c, i) for i, c in enumerate(CH))
    for p in itertools.permutations(range(4)):
        comp = "".join("            u8 w%s = k%d * c%s;\n" % (CH[i], i, CH[i]) for i in p)
        st = "".join("            m_vertices[index].%s = w%s;\n" % (c, c) for c in CH)
        REPL["%s_%s" % (ty, "".join(CH[i] for i in p))] = [(BLK, LD + comp + st)]
REPL = {"cur": []}
CP = "            if (previous >= 0) {\n                m_vertices[previous] = m_vertices[index];\n            }\n"
REPL["vlocal"] = [(CP, "            if (previous >= 0) {\n                UnkLocusVertex_80439B18 *vs = m_vertices;\n                vs[previous] = vs[index];\n            }\n")]
REPL["ptr"] = [(CP, "            if (previous >= 0) {\n                *(m_vertices + previous) = *(m_vertices + index);\n            }\n")]
REPL["gt"] = [(CP, CP.replace("previous >= 0", "previous > -1"))]
REPL = {"cur": []}
TB = "        bool transform;\n"
SECA = "        section = desc->m_sections;\n"
for ty in ["int", "s32", "u32", "u8"]:
    for t2 in ["bool", "u8"]:
        REPL["%s_%s" % (ty, t2)] = [(TB, "        %s transforming;\n" % ty),
            ("            transform = false;\n", "            transforming = false;\n"),
            ("            transform = true;\n", "            transforming = true;\n"),
            (SECA, SECA + "        %s transform = transforming;\n" % t2)]
REPL = {"cur": []}
ST = "            m_vertices[index].r = wr;\n            m_vertices[index].g = wg;\n            m_vertices[index].b = wb;\n            m_vertices[index].a = wa;\n"
CP = "                m_vertices[previous] = m_vertices[index];\n"
REPL["stptr"] = [(ST, ST.replace("m_vertices[index].", "(m_vertices + index)->"))]
REPL["cpptr"] = [(CP, "                *(m_vertices + previous) = *(m_vertices + index);\n")]
REPL["u32"] = [(ST, ST.replace("[index]", "[(u32)index]"))]
REPL["cpu32"] = [(CP, "                m_vertices[previous] = m_vertices[(u32)index];\n")]
REPL["both"] = REPL["u32"] + REPL["cpu32"]
