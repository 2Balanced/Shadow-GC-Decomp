"""Wave 55 (R5): fn_80466194 on top of build/t/varC.c. colsim: the candidate vertex numbered
between v and size (47.5): its own declared local `j`, not a later web of offset."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
VA = open("build/t/varC.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = VA.index("u32 *fn_80466194(")
b = VA.index("\n}\n", a) + 3
C = VA[a:b]
LOOP = "            for (offset = v; offset < vertices; offset++) {\n                if (v == offset) continue;\n"
assert C.count(LOOP) == 1
body_start = C.index(LOOP) + len(LOOP)
# rename offset -> j inside the candidate loop body (until end of function)
tail = C[body_start:].replace("offset", "j")
def mk(after):
    f = C[:C.index(LOOP)] + LOOP.replace("offset", "j") + tail
    return f.replace(after, after + "    u32 j;\n", 1)
REPL = {"C": [(F, C)]}
for k, after in {"after_v": "    u32 v;\n", "after_size": "    u32 size;\n", "after_i": "    u32 i;\n",
                 "after_b": "    u8 *b;\n", "after_off": "    u32 offset;\n"}.items():
    REPL["j_" + k] = [(F, mk(after))]
