"""Wave 57 (R5): @N counts of RwMatrix.c's functions (which shapes consume how many names)."""
SCORE = ["fn_8047E990"]
src = open("src/RenderWare/RwMatrix.c", encoding="utf-8").read().replace("\r\n", "\n")
def body(fn):
    a = src.index(fn)
    a = src.index("{\n", a) + 2
    b = src.index("\n}\n", a) + 1
    return src[a:b]
REPL = {}
REPL["n_E990"] = [(body("RwMatrix *fn_8047E990("), "    return matrix;\n")]
REPL["n_E750"] = [(body("f32 fn_8047E750("), "    return 0.0f;\n")]
REPL["n_E7A8"] = [(body("f32 fn_8047E7A8("), "    return 1.0f;\n")]
REPL["n_E704"] = [(body("f32 fn_8047E704("), "    return 0.0f;\n")]
REPL["n_ECD4"] = [(body("RwMatrix *fn_8047ECD4("), "    return matrix;\n")]
REPL["n_E88C"] = [(body("void *fn_8047E88C("), "    return instance;\n")]
