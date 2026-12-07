"""Wave 53 (R5): fn_8046DA24 - the strip copy loop's spelling (retail's unrolled copies use a chain of pointers)."""
SCORE = ["fn_8046DA24"]
BS = chr(92)
def body(lines):
    return "".join("%-71s" % ("                " + l) + BS + "\n" for l in lines)
OLD8 = body(["*dst = *src;", "src++;", "dst += vertexSize;"])
OLD16 = body(["*(u16 *)dst = *src;", "src++;", "dst += vertexSize;"])
V = {
 "idx": (["dst[k * vertexSize] = src[k];"], ["*(u16 *)&dst[k * vertexSize] = src[k];"]),
 "srck": (["*dst = src[k];", "dst += vertexSize;"], ["*(u16 *)dst = src[k];", "dst += vertexSize;"]),
 "inl": (["*dst = *src++;", "dst += vertexSize;"], ["*(u16 *)dst = *src++;", "dst += vertexSize;"]),
 "addr": (["*(dst + k * vertexSize) = *src;", "src++;"], ["*(u16 *)(dst + k * vertexSize) = *src;", "src++;"]),
}
REPL = {}
for k, (a, b) in V.items():
    REPL[k] = [(OLD8, body(a)), (OLD16, body(b))]
