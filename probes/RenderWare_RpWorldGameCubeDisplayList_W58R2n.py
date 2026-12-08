"""Wave 58 (R2): @N cost of a trailing `return;` (RenderWare's RWRETURNVOID()) in each function of
build/t/m0_nod8.c (@579), and of combinations of the W58R2l/m code-identical forms.
Results: a trailing `return;` costs nothing in any function (rcp, rda, re3, re5, rall @579);
c1 (cpnoelse + daret + e3ret + rwToF32's direct return) @570.
"""
SCORE = ["fn_8046DA24", "fn_8046E3E0", "fn_8046E594"]
exec(open("probes/RenderWare_RpWorldGameCubeDisplayList_W58R2m.py", encoding="utf-8").read().split("REPL = {")[0].split('SCORE = ')[0])
src = open("build/t/m0_nod8.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
exec("\n".join(l for l in open("probes/RenderWare_RpWorldGameCubeDisplayList_W58R2m.py", encoding="utf-8").read().split("REPL = {")[0].splitlines() if not l.startswith(("SCORE", "src =", "orig ="))))
RCP = ("            dst = (u8 *)dst + vertexSize;\n        }\n    }\n}\n\n#define COPY_STRIP()", "            dst = (u8 *)dst + vertexSize;\n        }\n    }\n    return;\n}\n\n#define COPY_STRIP()")
RDA = ("                dst = (u8 *)dst + vertexSize;\n            }\n        }\n    }\n}\n", "                dst = (u8 *)dst + vertexSize;\n            }\n        }\n    }\n    return;\n}\n")
RE3 = ("        *(u16 *)(out + 1) = numIndices;\n    }\n}\n", "        *(u16 *)(out + 1) = numIndices;\n    }\n    return;\n}\n")
RE5 = ("            break;\n        }\n    }\n}\n", "            break;\n        }\n    }\n    return;\n}\n")
E3RET = ("""        if (run != 0) {
            WRITE_STRIP();
        }
    } else {
        out[0] = command;
        *(u16 *)(out + 1) = numIndices;
    }
""", """        if (run != 0) {
            WRITE_STRIP();
        }
        return;
    }
    out[0] = command;
    *(u16 *)(out + 1) = numIndices;
""")
F32 = ("    f32 f = v;\n    return f;\n", "    return (f32)v;\n")
REPL = {
    "base": [(orig, src)],
    "rcp": [(orig, V(RCP))],
    "rda": [(orig, V(RDA))],
    "re3": [(orig, V(RE3))],
    "re5": [(orig, V(RE5))],
    "rall": [(orig, V(RCP, RDA, RE3, RE5))],
    "c1": [(orig, V(CPNOELSE, DARET, E3RET, F32))],
}
