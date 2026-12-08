"""Wave 58 (R2): fn_8046DA24 on W58R2g 'sum': the no-split copy as loops of its own counting with `i`
(no copied zero from the inline's k into the strip-offset induction variable), the pointer a local
stepped through a cast."""
SCORE = ["fn_8046DA24"]
src = open("build/t/sum.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
OLD = "    } else {\n        rwCopyStrip(out, attrIndices, numIndices, vertexSize, indexType);\n    }\n"
assert OLD in src
def loops(decl, init, st8, st16, step):
    return ("    } else {\n%s" % decl +
            "        if (indexType == 2) {\n%s            for (i = 0; i < numIndices; i++) {\n                %s\n                attrIndices++;\n                %s\n            }\n" % (init, st8, step) +
            "        } else if (indexType == 3) {\n%s            for (i = 0; i < numIndices; i++) {\n                %s\n                attrIndices++;\n                %s\n            }\n        }\n    }\n" % (init, st16, step))
REPL = {
 "base": [(orig, src)],
 "vp": [(orig, src.replace(OLD, loops("        void *dst = out;\n\n", "", "*(u8 *)dst = *attrIndices;", "*(u16 *)dst = *attrIndices;", "dst = (u8 *)dst + vertexSize;")))],
 "vp_in": [(orig, src.replace(OLD, loops("        void *dst;\n\n", "            dst = out;\n", "*(u8 *)dst = *attrIndices;", "*(u16 *)dst = *attrIndices;", "dst = (u8 *)dst + vertexSize;")))],
 "out_cast": [(orig, src.replace(OLD, loops("", "", "*out = *attrIndices;", "*(u16 *)out = *attrIndices;", "out = (u8 *)(out + vertexSize);")))],
}
