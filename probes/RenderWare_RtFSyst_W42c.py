# Wave 42: fn_8047A044: where p, q and length are initialised (increments q, i, p).
import itertools
SYMBOLS = {"fn_8047A044": "RtFileSystem *fn_8047A044(const char *name) {"}
LOOPBODY = """            if (*p == ':') {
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
B = {}
DECLS = {
 "a": ["const char *p = name", "u32 length = RWSRCGLOBAL(vecStrlen)(name)", "RtFileSystem *fs", "char *q = device", "u32 i"],
 "b": ["u32 length = RWSRCGLOBAL(vecStrlen)(name)", "const char *p = name", "RtFileSystem *fs", "char *q = device", "u32 i"],
}
for k, dl in DECLS.items():
    for perm in itertools.permutations(range(5)):
        # keep initialiser dependencies valid: length's initialiser may come anywhere
        decl = "        char device[100];\n" + "".join("        %s;\n" % dl[j] for j in perm)
        B["%s_%s" % (k, "".join(str(j) for j in perm))] = "    if (lbl_805E2A40.numFS != 0) {\n" + decl + "\n        for (i = 0; i < length; q++, i++, p++) {\n" + LOOPBODY
# for-init forms
B["forinit"] = """    if (lbl_805E2A40.numFS != 0) {
        char device[100];
        const char *p;
        u32 length;
        RtFileSystem *fs;
        char *q;
        u32 i;

        length = RWSRCGLOBAL(vecStrlen)(name);
        for (i = 0, p = name, q = device; i < length; q++, i++, p++) {
""" + LOOPBODY
B["forinit2"] = B["forinit"].replace("i = 0, p = name, q = device", "p = name, q = device, i = 0")
B["forinit3"] = B["forinit"].replace("i = 0, p = name, q = device", "q = device, i = 0, p = name")
BODIES = {"fn_8047A044": B}
