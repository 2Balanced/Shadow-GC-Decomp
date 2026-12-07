"""Wave 57 (R2): fn_8046DA24 - retail's unrolled copies step one register per copy (a chain of adds,
hoisted by the scheduler); ours step one pointer in place.  The tail loops (no split) show the same
chain in retail, so they are the place to test it.  Rows in the tail window (440-623) / function:
base 49/420; post, inc1, postp the same; tmp 55, srci 55, idx and addr 109 (a mullw per copy),
idxp 103.  Scoped pragmas: optimization_level 3, register_coloring off, global_optimizer on,
opt_common_subs on, scheduling 750 change nothing; scheduling off, peephole off, levels 0-2 and
optimize_for_size are worse.  GC 1.3 to 2.7 build the unit identically (fn_8046DA24 420 rows,
the other three functions 0); 1.2.5n and 3.0a3 are further off."""
SCORE = ["fn_8046DA24"]
T8 = "        for (i = 0; i < numIndices; i++) {\n            *out = *attrIndices;\n            attrIndices++;\n            out += vertexSize;\n        }\n"
T16 = "        for (i = 0; i < numIndices; i++) {\n            *(u16 *)out = *attrIndices;\n            attrIndices++;\n            out += vertexSize;\n        }\n"
F = {
 "idx": ("out[i * vertexSize] = attrIndices[i];", "*(u16 *)&out[i * vertexSize] = attrIndices[i];"),
 "srci": ("*out = attrIndices[i];\n            out += vertexSize;", "*(u16 *)out = attrIndices[i];\n            out += vertexSize;"),
 "post": ("*out = *attrIndices++;\n            out += vertexSize;", "*(u16 *)out = *attrIndices++;\n            out += vertexSize;"),
 "tmp": ("u8 *p = out;\n            out += vertexSize;\n            *p = *attrIndices;\n            attrIndices++;",
         "u8 *p = out;\n            out += vertexSize;\n            *(u16 *)p = *attrIndices;\n            attrIndices++;"),
 "inc1": ("*out = *attrIndices;\n            out += vertexSize;\n            attrIndices++;", "*(u16 *)out = *attrIndices;\n            out += vertexSize;\n            attrIndices++;"),
 "addr": ("*(out + i * vertexSize) = attrIndices[i];", "*(u16 *)(out + i * vertexSize) = attrIndices[i];"),
 "idxp": ("out[i * vertexSize] = *attrIndices;\n            attrIndices++;", "*(u16 *)&out[i * vertexSize] = *attrIndices;\n            attrIndices++;"),
 "postp": ("*out = *attrIndices++;\n            out = out + vertexSize;", "*(u16 *)out = *attrIndices++;\n            out = out + vertexSize;"),
}
REPL = {"base": []}
for k, (a, b) in F.items():
    REPL[k] = [(T8, "        for (i = 0; i < numIndices; i++) {\n            %s\n        }\n" % a),
               (T16, "        for (i = 0; i < numIndices; i++) {\n            %s\n        }\n" % b)]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8").read()
A = src.index("/* Writes one attribute's indices into the vertices of the strips")
B = src.index("\n}\n", src.index("void fn_8046DA24(", A)) + 3
FN = src[A:B]
for name, pre, post in (("lvl3", "#pragma optimization_level 3\n", "#pragma optimization_level reset\n"),
                        ("sched_off", "#pragma scheduling off\n", "#pragma scheduling reset\n"),
                        ("peep_off", "#pragma peephole off\n", "#pragma peephole reset\n"),
                        ("regcol_off", "#pragma register_coloring off\n", "#pragma register_coloring reset\n"),
                        ("size_on", "#pragma optimize_for_size on\n", "#pragma optimize_for_size reset\n")):
    REPL[name] = [(FN, pre + FN + post)]
