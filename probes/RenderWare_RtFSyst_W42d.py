# Wave 42: fn_8047A044: function-scope versus block-scope declarations (increments q, i, p).
import itertools
SYMBOLS = {"fn_8047A044": "RtFileSystem *fn_8047A044(const char *name) {"}
DECL = {"d": "char device[100]", "p": "const char *p", "l": "u32 length", "f": "RtFileSystem *fs", "q": "char *q", "i": "u32 i"}
B = {}
for order in ["dplfqi", "pdlfqi", "plfqid", "dpflqi", "dlpfqi"]:
    for mask in range(64):
        outer = [k for j, k in enumerate(order) if mask >> j & 1]
        inner = [k for j, k in enumerate(order) if not mask >> j & 1]
        body = "".join("    %s;\n" % DECL[k] for k in outer) + ("\n" if outer else "") + "    if (lbl_805E2A40.numFS != 0) {\n" + "".join("        %s;\n" % DECL[k] for k in inner) + """
        length = RWSRCGLOBAL(vecStrlen)(name);
        p = name;
        q = device;
        for (i = 0; i < length; q++, i++, p++) {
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
        B["%s_%02d" % (order, mask)] = body
BODIES = {"fn_8047A044": B}
