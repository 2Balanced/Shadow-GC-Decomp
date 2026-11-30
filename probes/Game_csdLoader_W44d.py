"""Wave 44: LoadFile.  Retail keeps the pointer of the 'CPAF' branch in data's register and the two
sizes in two registers, and gives the swapped branch a pointer of its own: locals per branch."""
SCORE = ["LoadFile__Q24Chao3CSDFPPvPUlPPvPUlPCvUl"]
H = "void LoadFile(void **project, u32 *projectSize, void **textures, u32 *texturesSize, const void *data, u32 size) {\n"
import re, io
src = open("src/Game/csdLoader.cpp", newline="").read().replace("\r\n", "\n")
i = src.index(H); j = src.index("\n}\n", i) + 3
OLD = src[i:j]
def fn(cond1, cond2, b1, b2):
    return H + """    if (%s) {
%s    } else if (%s) {
%s    } else {
        *textures = 0;
        *project = fn_80360564(size, "csdLoader.cpp", 0x200);
        *projectSize = size;
        *texturesSize = 0;
        memcpy(*project, data, size);
    }
}
""" % (cond1, b1, cond2, b2)
B1a = """        u32 projectLen = ((const u32 *)data)[1];
        const u8 *p = (const u8 *)data + 8;
        *project = fn_80360564(projectLen, "csdLoader.cpp", 0x1D7);
        *projectSize = projectLen;
        memcpy(*project, p, projectLen);
        p += projectLen;
        u32 texturesLen = *(const u32 *)p;
        *textures = fn_80360564(texturesLen, "csdLoader.cpp", 0x1E0);
        *texturesSize = texturesLen;
        memcpy(*textures, p + 4, texturesLen);
"""
B2a = """        u32 n = ((const u32 *)data)[1];
        const u8 *p = (const u8 *)data + 8;
        SwapEndian(&n, 4);
        *project = fn_80360564(n, "csdLoader.cpp", 0x1EE);
        *projectSize = n;
        memcpy(*project, p, n);
        p += n;
        n = *(const u32 *)p;
        SwapEndian(&n, 4);
        *textures = fn_80360564(n, "csdLoader.cpp", 0x1F8);
        *texturesSize = n;
        memcpy(*textures, p + 4, n);
"""
C1 = "*(const u32 *)data == 'CPAF'"; C2 = "*(const u32 *)data == 'FAPC'"
B1b = B1a.replace("        const u8 *p = (const u8 *)data + 8;\n", "        data = (const u8 *)data + 8;\n").replace("memcpy(*project, p, projectLen);\n        p += projectLen;", "memcpy(*project, data, projectLen);\n        data = (const u8 *)data + projectLen;").replace("*(const u32 *)p;", "*(const u32 *)data;").replace("p + 4", "(const u8 *)data + 4")
B1c = B1a.replace("u32 texturesLen = *(const u32 *)p;", "projectLen = *(const u32 *)p;").replace("texturesLen", "projectLen")
REPL = {
    "base": [],
    "a": [(OLD, fn(C1, C2, B1a, B2a))],
    "b": [(OLD, fn(C1, C2, B1b, B2a))],
    "c": [(OLD, fn(C1, C2, B1c, B2a))],
}
def di(x):
    return "#pragma dont_inline on\n" + x + "#pragma dont_inline reset\n"
B1d = """        size = ((const u32 *)data)[1];
        data = (const u8 *)data + 8;
        *project = fn_80360564(size, "csdLoader.cpp", 0x1D7);
        *projectSize = size;
        memcpy(*project, data, size);
        data = (const u8 *)data + size;
        u32 texturesLen = *(const u32 *)data;
        *textures = fn_80360564(texturesLen, "csdLoader.cpp", 0x1E0);
        *texturesSize = texturesLen;
        memcpy(*textures, (const u8 *)data + 4, texturesLen);
"""
B1e = B1d.replace("        u32 texturesLen = *(const u32 *)data;", "        size = *(const u32 *)data;").replace("texturesLen", "size")
P0 = "    const u32 *p = (const u32 *)data;\n"
REPL.update({
    "a_di": [(OLD, di(fn(C1, C2, B1a, B2a)))],
    "b_di": [(OLD, di(fn(C1, C2, B1b, B2a)))],
    "d_di": [(OLD, di(fn(C1, C2, B1d, B2a)))],
    "e_di": [(OLD, di(fn(C1, C2, B1e, B2a)))],
    "base_di": [(OLD, di(OLD))],
})
