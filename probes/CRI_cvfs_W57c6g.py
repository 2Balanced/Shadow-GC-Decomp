# Wave 57 (C6): W57c6f F3 (every device search through cvfs_SearchDevQ) with the by-value search removed,
# and the path terminator through the same pointer as the copy.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cvfs_W57c6f.py")).read())
F3 = REPL["F3"]
s = SRC.index("static inline CvFsIf *cvfs_SearchDev(")
SD = SRC[s:SRC.index("\n}\n", s) + 4]
TERM = "    path[j - i] = Z;\n    cvfs_ToUpper(dev);\n".replace("Z", Z)
assert TERM in SRC
REPL = {
 "G0": F3 + [(SD, "")],
 "G1": F3 + [(SD, ""), (TERM, TERM.replace("path[j - i]", "q[j - i]"))],
 "G2": F3 + [(SD, ""), (TERM, TERM.replace("path[j - i]", "q[j - i]")), (L0, "    q = path;\n    for (j = i, p = &fname[i]; j < 297; p++, j++) {\n")],
}
SCORE = ["cvFsGetFileSize", "cvFsOpen", "cvFsAddDev"]
