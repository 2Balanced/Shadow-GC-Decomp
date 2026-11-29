"""Wave 42, RenderWare/RpClump: fn_80457698 (RpClumpStreamRead) with RpClumpCreate and
RpClumpDestroy expanded (retail has eight copies of RpClumpDestroy in it)."""
SCORE = ["fn_80457698", "fn_80457090", "fn_80457468", "fn_804573A8"]
A = [("\nu32 *fn_804573A8(u32 *object) {", "\ninline u32 *fn_804573A8(u32 *object) {"),
     ("\nu32 fn_80457468(u32 *node) {", "\ninline u32 fn_80457468(u32 *node) {")]
B = [("static u32 *RwCpp19Fail(", "static inline u32 *RwCpp19Fail(")]
REPL = {"base": [], "a": A, "ab": A + B}
