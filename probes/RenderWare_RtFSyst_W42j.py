# Wave 42: fn_8047A044: the scanning pointer as a local of another type than the parameter (a copy of
# the same type is merged into the parameter), and the parameter's own type.
import itertools
SYMBOLS = {"fn_8047A044": "RtFileSystem *fn_8047A044(const char *name) {"}
REPL = {}
src = open("src/RenderWare/RtFSyst.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index(SYMBOLS["fn_8047A044"])
b = src.index("\n}\n", a) + 3
OLD = src[a:b]
TEMPLATE = """RtFileSystem *fn_8047A044(PARAM) {
    if (lbl_805E2A40.numFS != 0) {
DECLS
        length = RWSRCGLOBAL(vecStrlen)(NAMEC);
        p = PINIT;
        q = device;
        for (i = 0; i < length; q++, i++, p++) {
            if (*p == ':') {
                fn_803ACABC(device, NAMEC, i + 1);
                q[1] = 0;
                fs = fn_80479FD0(device);
                if (fs != 0) {
                    return fs;
                }
            }
        }
        if (lbl_805F1548 != 0) {
            return lbl_805F1548;
        }
    }
    if (lbl_805E2A40.errorCallback != 0) {
        lbl_805E2A40.errorCallback(6);
    }
    return 0;
}
"""
PTYPES = {"cc": "const char *", "c": "char *", "uc": "const u8 *", "sc": "const s8 *", "u": "u8 *"}
PARAMS = {"pc": ("const char *name", "name"), "pv": ("const void *name", "(const char *)name"),
          "pn": ("char *name", "name")}
for pk, (param, namec) in PARAMS.items():
    for tk, ptype in PTYPES.items():
        for order in ("plfqi", "lpfqi", "pflqi", "fplqi"):
            decl = {"p": ptype + "p", "l": "u32 length", "f": "RtFileSystem *fs", "q": "char *q", "i": "u32 i"}
            decls = "        char device[100];\n" + "".join("        %s;\n" % decl[k] for k in order)
            body = (TEMPLATE.replace("PARAM", param).replace("DECLS", decls).replace("NAMEC", namec)
                    .replace("PINIT", "(%s)name" % ptype.strip()))
            REPL["%s_%s_%s" % (pk, tk, order)] = [(OLD, body), ("RtFileSystem *fn_8047A044(const char *name);", "RtFileSystem *fn_8047A044(%s);" % param)]
SCORE = ["fn_8047A044"]
