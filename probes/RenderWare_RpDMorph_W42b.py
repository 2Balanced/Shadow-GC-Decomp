"""Wave 42, RenderWare/RpDMorph.c: fn_80443A74, the colour deltas."""
import os
SCORE = ["fn_80443A74"]
NL = chr(10)
CUR = '                if (target->m_flags & 8) {\n                    u32 run;\n                    u32 point = 0;\n                    u32 k = 0;\n                    for (run = 0; run < target->m_runsSize; run++) {\n                        u8 code = target->m_runs[run];\n                        if (code & 0x80) {\n                            u8 j;\n                            for (j = 0; j < (target->m_runs[run] & 0x7F); j++) {\n                                u8 *change = &deltaPreLitLum[k * 4];\n                                u8 *colour = &preLitLum[point * 4];\n                                float current = data->m_currentValues[i];\n                                float value = atomicData->m_values[i];\n                                colour[3] -= (u8)(current * change[3]);\n                                colour[2] -= (u8)(current * change[2]);\n                                colour[1] -= (u8)(current * change[1]);\n                                colour[0] -= (u8)(current * change[0]);\n                                colour[3] += (u8)(value * change[3]);\n                                colour[2] += (u8)(value * change[2]);\n                                colour[1] += (u8)(value * change[1]);\n                                colour[0] += (u8)(value * change[0]);\n                                point++;\n                                k++;\n                            }\n                        } else {\n                            point += code & 0x7F;\n                        }\n                    }\n                }\n                if (target->m_flags & 4) {\n'  # the source snapshot this table was written against
BODY_OLD = CUR[CUR.index("                                u8 *colour = &preLitLum[point * 4];"):CUR.index("                                point++;")]
I = "                                "
def body(kind, decl_order="cv", ptr_order="cs"):
    d = {"c": I + "float current = data->m_currentValues[i];" + NL, "v": I + "float value = atomicData->m_values[i];" + NL}
    p = {"c": I + "u8 *colour = &preLitLum[point * 4];" + NL, "s": I + "u8 *change = &deltaPreLitLum[k * 4];" + NL}
    out = "".join(p[x] for x in ptr_order) + "".join(d[x] for x in decl_order)
    for w, var in (("-", "current"), ("+", "value")):
        for c in (3, 2, 1, 0):
            if kind == "op":
                out += I + "colour[%d] %s= (u8)(%s * change[%d]);" % (c, w, var, c) + NL
            elif kind == "full":
                out += I + "colour[%d] = colour[%d] %s (u8)(%s * change[%d]);" % (c, c, w, var, c) + NL
            elif kind == "int":
                out += I + "colour[%d] %s= (s32)(%s * change[%d]);" % (c, w, var, c) + NL
            elif kind == "u8tmp":
                out += I + "{ u8 t = (u8)(%s * change[%d]); colour[%d] %s= t; }" % (var, c, c, w) + NL
    return out
REPL = {"base": []}
for kind in ("op", "full", "int", "u8tmp"):
    for do in ("cv", "vc"):
        for po in ("cs", "sc"):
            REPL["%s_%s_%s" % (kind, do, po)] = [(BODY_OLD, body(kind, do, po))]
