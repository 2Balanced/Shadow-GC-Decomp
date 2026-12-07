"""Wave 55 (agent G4): EffectShimmerRW3::Draw saved registers: retail keeps the quad loop's point
index, case 0's point offset and case 1's column in r30 and alpha in r29 (this r28, camera r31).
Variants: one function-scope point index reused, alpha's type and place."""
import os

SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp"),
            ).read()
_a = _src.index("void EffectShimmerRW3::Draw() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
NL = "\r\n" if "\r\n" in DRAW else "\n"


def ed(pairs, all_=()):
    d = DRAW
    for o, n in pairs:
        o = o.replace("\n", NL)
        n = n.replace("\n", NL)
        assert o in d, o
        d = d.replace(o, n, 1)
    for o, n in all_:
        d = d.replace(o, n)
    return [(DRAW, d)]


RENAME = [("m_vertices[index]", "m_vertices[vertex]"),
          ("int index = row * (count * 2)", "int vertex = row * (count * 2)")]
QIDX = ("    for (int i = 0; i < 4; i++) {\n        int index;\n", "    int index;\n    for (int i = 0; i < 4; i++) {\n")
C0OFF = ("                    int offset = column + count * (row + i);\n"
         "                    int vertex = row * (count * 2) + i + col * 2 - row;\n"
         "                    float waveY = m_waveY[row + i];\n"
         "                    float fx = m_points[offset].x",
         "                    index = column + count * (row + i);\n"
         "                    int vertex = row * (count * 2) + i + col * 2 - row;\n"
         "                    float waveY = m_waveY[row + i];\n"
         "                    float fx = m_points[index].x")
C0OFF_ALL = [("m_points[offset].y / (0.5f * field_0x110.y);\n                    float falloff = (1.0f - fx * fx) * (1.0f - fy * fy);\n                    float px = scale * m_points[offset].x",
              "m_points[index].y / (0.5f * field_0x110.y);\n                    float falloff = (1.0f - fx * fx) * (1.0f - fy * fy);\n                    float px = scale * m_points[index].x"),
             ("float py = scale * m_points[offset].y + screen[1];\n                    if (py < 0.0f) {\n                        m_vertices[vertex].v = v[0];\n                        m_vertices[vertex].y = 0.0f;\n                    } else if (py > rect.h) {\n                        m_vertices[vertex].v = vEnd;\n                        m_vertices[vertex].y = screenHeight;\n                    } else {\n                        m_vertices[vertex].v = vRange * (py / rect.h) + v[0];\n                        m_vertices[vertex].y = falloff * waveX + py;",
              "float py = scale * m_points[index].y + screen[1];\n                    if (py < 0.0f) {\n                        m_vertices[vertex].v = v[0];\n                        m_vertices[vertex].y = 0.0f;\n                    } else if (py > rect.h) {\n                        m_vertices[vertex].v = vEnd;\n                        m_vertices[vertex].y = screenHeight;\n                    } else {\n                        m_vertices[vertex].v = vRange * (py / rect.h) + v[0];\n                        m_vertices[vertex].y = falloff * waveX + py;")]
ALPHA = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"


def var(qidx=False, c0=False, alpha=None):
    pairs = []
    if qidx:
        pairs.append(QIDX)
    if c0:
        pairs.append(C0OFF)
        pairs += C0OFF_ALL
    if alpha == "int":
        pairs.append((ALPHA, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"))
    if alpha == "top":
        pairs.append((ALPHA, ""))
        pairs.append(("    for (int i = 0; i < 4; i++) {\n", ALPHA + "    for (int i = 0; i < 4; i++) {\n"))
    if alpha == "decl":
        pairs.append((ALPHA, "    alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"))
        pairs.append(("    float uRange = u[1] - u[0];\n", "    u8 alpha;\n    float uRange = u[1] - u[0];\n"))
    return ed([(o.replace("m_vertices[index]", "m_vertices[vertex]"), n) for o, n in pairs] if False else pairs, RENAME) \
        if not pairs else _apply(pairs)


def _apply(pairs):
    d = DRAW
    for o, n in RENAME:
        d = d.replace(o, n)
    for o, n in pairs:
        o = o.replace("\n", NL)
        n = n.replace("\n", NL)
        assert o in d, o[:80]
        d = d.replace(o, n, 1)
    return [(DRAW, d)]


REPL = {
    "base": [],
    "rename": _apply([]),
    "qidx": _apply([QIDX]),
    "qidx_c0": _apply([QIDX, C0OFF] + C0OFF_ALL),
    "alpha_int": _apply([(ALPHA, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")]),
    "alpha_top": _apply([(ALPHA, ""), ("    for (int i = 0; i < 4; i++) {\n", ALPHA + "    for (int i = 0; i < 4; i++) {\n")]),
    "alpha_decl": _apply([(ALPHA, "    alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"),
                          ("    float uRange = u[1] - u[0];\n", "    u8 alpha;\n    float uRange = u[1] - u[0];\n")]),
    "qidx_c0_alpha_decl": _apply([QIDX, C0OFF] + C0OFF_ALL + [
        (ALPHA, "    alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"),
        ("    float uRange = u[1] - u[0];\n", "    u8 alpha;\n    float uRange = u[1] - u[0];\n")]),
}

LT = ("#pragma pool_data on\nvoid EffectShimmerRW3::Draw() {", "#pragma pool_data on\n#pragma opt_lifetimes off\nvoid EffectShimmerRW3::Draw() {")
REPL["lt_off"] = [LT]
REPL["lt_off_qidx_c0"] = REPL["qidx_c0"] + [LT]
