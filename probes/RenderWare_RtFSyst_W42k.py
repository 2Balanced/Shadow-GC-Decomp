# Wave 42: fn_8047A044: the parameter itself as the scanning pointer, the start kept in a local.
import itertools
SYMBOLS = {"fn_8047A044": "RtFileSystem *fn_8047A044(const char *name) {"}
DECL = {"s": "const char *start", "l": "u32 length", "f": "RtFileSystem *fs", "q": "char *q", "i": "u32 i"}
B = {}
for perm in itertools.permutations("slfqi"):
    for init in ("before", "after"):
        decls = "        char device[100];\n" + "".join("        %s;\n" % DECL[k] for k in perm)
        if init == "before":
            setup = "        start = name;\n        length = RWSRCGLOBAL(vecStrlen)(name);\n"
        else:
            setup = "        length = RWSRCGLOBAL(vecStrlen)(name);\n        start = name;\n"
        B["%s_%s" % (init, "".join(perm))] = """    if (lbl_805E2A40.numFS != 0) {
""" + decls + "\n" + setup + """        q = device;
        for (i = 0; i < length; q++, i++, name++) {
            if (*name == ':') {
                fn_803ACABC(device, start, i + 1);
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
"""
BODIES = {"fn_8047A044": B}
