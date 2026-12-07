# Wave 55 (C6): cvFsOpen, the allocator's result in a const local copied into the handle.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cvfs_W55c6f.py")).read())
DECL = "    char path[300];\n    CvFsHn *hn;\n"
CALLS2 = {
 "c1": ("    CvFsHn *const h = cvfs_AllocHn();\n    hn = h;\n    if (h == NULL) {\n", "    char path[300];\n    CvFsHn *hn;\n"),
 "c2": ("    h = cvfs_AllocHn();\n    hn = h;\n    if (h == NULL) {\n", "    char path[300];\n    CvFsHn *hn;\n    CvFsHn *h;\n"),
 "c3": ("    h = cvfs_AllocHn();\n    hn = h;\n    if (h == NULL) {\n", "    char path[300];\n    CvFsHn *h;\n    CvFsHn *hn;\n"),
 "c4": ("    h = cvfs_AllocHn();\n    if (h == NULL) {\n", "    char path[300];\n    CvFsHn *hn;\n    CvFsHn *h;\n"),
}
PR2 = {
 "": ("", ""),
 "op": ("#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"),
 "ol": ("#pragma opt_propagation off\n#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n"),
}
REPL = {}
for ak in ("nol", "ih"):
    for ck, (c, d) in CALLS2.items():
        for pk, (p0, p1) in PR2.items():
            body = SRC[oa:oe]
            nb = body.replace(CALL, c).replace(DECL, d)
            if ck == "c4":
                nb = nb.replace("        return NULL;\n    }\n    hn->vtbl", "        return NULL;\n    }\n    hn = h;\n    hn->vtbl", 1)
            r = [(OLDA, ALLOC[ak]), (body, p0 + nb + p1)]
            REPL[ak + ck + pk] = r
SCORE = ["cvFsOpen"]
