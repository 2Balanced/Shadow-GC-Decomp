"""Wave 58 (R2): combinations on build/t/m0_nod8.c (@579) toward retail's @566: every loop as
`while` (W58R2k, -7), the copy's second test after an early return (W58R2l cpnoelse, -5), rwToF32
returning the conversion (-1), the split paths' early returns (-1 each).
Results: A (every loop `while`, cpnoelse, rwToF32 returning the conversion) @566/@568 with every
instruction retail's: kept in src (wave 58). B (cpnoelse + daret + e3ret + f32) @570.
"""
import runpy
SCORE = ["fn_8046DA24", "fn_8046E3E0", "fn_8046E594"]
N = runpy.run_path("probes/RenderWare_RpWorldGameCubeDisplayList_W58R2n.py")
K = runpy.run_path("probes/RenderWare_RpWorldGameCubeDisplayList_W58R2k.py")
src, orig, V = N["src"], N["orig"], N["V"]
CPNOELSE, DARET, E3RET, F32 = N["CPNOELSE"], N["DARET"], N["E3RET"], N["F32"]
NL = chr(10)
CPNOELSE_W = (NL.join(['        }', '    } else if (indexType == 3) {', '        u32 k;', '', '        k = 0;', '        while (k < n) {', '            *(u16 *)dst = *src;']), NL.join(['        }', '        return;', '    }', '    if (indexType == 3) {', '        u32 k;', '', '        k = 0;', '        while (k < n) {', '            *(u16 *)dst = *src;']))
def W(s, n):
    for _ in range(n):
        s = K["to_while"](s, 0)
    return s
allw = W(src, 7)
REPL = {
    "base": [(orig, src)],
    "A": [(orig, V(CPNOELSE_W, F32, s=allw))],
    "B": [(orig, V(CPNOELSE, DARET, E3RET, F32, s=src))],
}
