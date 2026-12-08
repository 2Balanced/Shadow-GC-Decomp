"""Wave 58 (R2): fn_8046DA24 on the W58R2d inl_for form (register-blind 0): the copy's destination
written as fn_8046E3E0 writes its header address (retail adds the strip and vertex offsets first,
then the list; &out[a + b] gives (b + out) + a)."""
SCORE = ["fn_8046DA24"]
src = open("build/t/inl_for.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
OLD = "rwCopyStrip(&out[numStrips * 3 + numVertices * vertexSize]"
assert OLD in src
REPL = {"base": [(orig, src)]}
for k, new in {"sum": "rwCopyStrip(out + numStrips * 3 + numVertices * vertexSize",
               "sum2": "rwCopyStrip(out + (numStrips * 3 + numVertices * vertexSize)",
               "sumvs": "rwCopyStrip(out + numVertices * vertexSize + numStrips * 3",
               "idxvs": "rwCopyStrip(&out[numVertices * vertexSize + numStrips * 3]",
               "idx3": "rwCopyStrip(&out[3 * numStrips + numVertices * vertexSize]"}.items():
    REPL[k] = [(orig, src.replace(OLD, new))]
