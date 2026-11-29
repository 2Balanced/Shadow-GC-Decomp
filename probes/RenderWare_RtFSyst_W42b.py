# Wave 42: RtFSManagerGetFileSystemFromFileName (fn_8047A044): the loop's increment order x the
# declaration orders of its locals.
import itertools
SYMBOLS = {"fn_8047A044": "RtFileSystem *fn_8047A044(const char *name) {"}
DECL = {"p": "const char *p", "l": "u32 length", "f": "RtFileSystem *fs", "q": "char *q", "i": "u32 i"}
INC = {"p": "p++", "q": "q++", "i": "i++"}
B = {}
for inc in itertools.permutations("qip"):
    for perm in itertools.permutations("plfqi"):
        decls = "        char device[100];\n" + "".join("        %s;\n" % DECL[k] for k in perm)
        B["%s_%s" % ("".join(inc), "".join(perm))] = """    if (lbl_805E2A40.numFS != 0) {
""" + decls + """
        length = RWSRCGLOBAL(vecStrlen)(name);
        p = name;
        q = device;
        for (i = 0; i < length; """ + ", ".join(INC[k] for k in inc) + """) {
            if (*p == ':') {
                fn_803ACABC(device, name, i + 1);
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
