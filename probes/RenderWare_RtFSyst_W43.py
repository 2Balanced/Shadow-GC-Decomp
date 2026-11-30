# Wave 43: RtFSManagerGetFileSystemFromFileName (fn_8047A044) with the name and the device buffer
# indexed by the loop counter (strength-reduced pointers), and the declaration orders of the rest.
import itertools
SYMBOLS = {"fn_8047A044": "RtFileSystem *fn_8047A044(const char *name) {"}
DECL = {"l": "u32 length", "f": "RtFileSystem *fs", "i": "u32 i", "d": "char device[100]"}
B = {}
for perm in itertools.permutations("lfid"):
    decls = "".join("        %s;\n" % DECL[k] for k in perm)
    for ty in ("u32", "s32"):
        body = """    if (lbl_805E2A40.numFS != 0) {
""" + decls.replace("u32 i", ty + " i").replace("u32 length", ty + " length") + """
        length = RWSRCGLOBAL(vecStrlen)(name);
        for (i = 0; i < length; i++) {
            if (name[i] == ':') {
                fn_803ACABC(device, name, i + 1);
                device[i + 1] = 0;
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
        B["idx_%s_%s" % (ty, "".join(perm))] = body
BODIES = {"fn_8047A044": B}
