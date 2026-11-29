"""Wave 42, RenderWare/RpDMorph.c: fn_80443A74, the colour deltas' byte conversion (retail keeps a
clrlwi before each add/subtract)."""
import os, re
SCORE = ["fn_80443A74"]
NL = chr(10)
CUR = '                if (target->m_flags & 8) {\n                    u32 run;\n                    u32 point = 0;\n                    u32 k = 0;\n                    for (run = 0; run < target->m_runsSize; run++) {\n                        u8 code = target->m_runs[run];\n                        if (code & 0x80) {\n                            u8 j;\n                            for (j = 0; j < (target->m_runs[run] & 0x7F); j++) {\n                                u8 *change = &deltaPreLitLum[k * 4];\n                                u8 *colour = &preLitLum[point * 4];\n                                float current = data->m_currentValues[i];\n                                float value = atomicData->m_values[i];\n                                colour[3] -= (u8)(current * change[3]);\n                                colour[2] -= (u8)(current * change[2]);\n                                colour[1] -= (u8)(current * change[1]);\n                                colour[0] -= (u8)(current * change[0]);\n                                colour[3] += (u8)(value * change[3]);\n                                colour[2] += (u8)(value * change[2]);\n                                colour[1] += (u8)(value * change[1]);\n                                colour[0] += (u8)(value * change[0]);\n                                point++;\n                                k++;\n                            }\n                        } else {\n                            point += code & 0x7F;\n                        }\n                    }\n                }\n                if (target->m_flags & 4) {\n'  # the source snapshot this table was written against
ANCH = "R1Atomic *fn_80443A74(R1Atomic *atomic) {"
def rewrite(fmt):
    out = CUR
    for w, var in (("-", "current"), ("+", "value")):
        for c in (3, 2, 1, 0):
            old = "colour[%d] %s= (u8)(%s * change[%d]);" % (c, w, var, c)
            out = out.replace(old, fmt.format(c=c, w=w, var=var))
    return out
REPL = {
    "base": [],
    "u32t": [(CUR, rewrite("{{ u32 t = (u8)({var} * change[{c}]); colour[{c}] {w}= t; }}"))],
    "mask": [(CUR, rewrite("colour[{c}] {w}= (s32)({var} * change[{c}]) & 0xFF;"))],
    "inl": [(ANCH, "static inline u8 R1RealToU8(float x) {" + NL + "    return (u8)x;" + NL + "}" + NL + NL + ANCH),
            (CUR, rewrite("colour[{c}] {w}= R1RealToU8({var} * change[{c}]);"))],
    "inl32": [(ANCH, "static inline u32 R1RealToU8(float x) {" + NL + "    return (u8)x;" + NL + "}" + NL + NL + ANCH),
            (CUR, rewrite("colour[{c}] {w}= R1RealToU8({var} * change[{c}]);"))],
    "intcol": [(CUR, rewrite("colour[{c}] = (u8)((s32)colour[{c}] {w} (s32)(u8)({var} * change[{c}]));"))],
}
