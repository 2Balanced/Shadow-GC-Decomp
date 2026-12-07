# Wave 57 (C6): cvfs @N. Retail's cvFsGetStat string is @518 (ours @527) and cvFsSetDefDev's
# @830 (ours @854). A `for` costs one number more than the same `while` (CRI/cft, W57c6p), at an
# inline's definition and at each expansion. Every for loop as while; then by function.
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")


def towhile_one(f, m):
    ind, init, cond, step = m.groups()
    close = "\n" + ind + "}\n"
    e = f.index(close, m.end() - 1)
    body = f[m.end():e + 1]
    assert "continue" not in body
    inits = "".join(ind + x.strip() + ";\n" for x in init.split(",")) if init.strip() else ""
    steps = "".join(ind + "    " + x.strip() + ";\n" for x in step.split(","))
    return f[:m.start()] + inits + "%swhile (%s) {\n%s%s%s}\n" % (ind, cond, body, steps, ind) + f[e + len(close):]


PAT = re.compile(r"^( *)for \(([^;]*); ([^;]*); ([^)]*)\) \{\n", re.M)


def all_while(f, only=None):
    k = 0
    while True:
        ms = list(PAT.finditer(f))
        if only is not None:
            ms = [m for m in ms if m.start() >= 0]
        if not ms:
            return f
        f = towhile_one(f, ms[0])


def fn_span(src, name):
    m = re.search(r"^[^\n]*\b" + name + r"\([^;{]*\) \{\n", src, re.M)
    e = src.index("\n}\n", m.start()) + 3
    return src[m.start():e]


REPL = {"base": [], "allw": [(SRC, all_while(SRC))]}
for nm in ["cvfs_ToUpper", "cvfs_SplitName", "cvfs_SearchDev", "fn_803C7130", "cvfs_AllocHn", "cvfs_IsDev", "cvfs_FreeDev"]:
    f = fn_span(SRC, nm)
    REPL["w_" + nm] = [(f, all_while(f))]
SCORE = ["fn_803C6B98", "cvFsGetFileSize", "cvFsGetStat", "fn_803C7130", "cvFsStopTr", "cvFsReqRd", "cvFsSeek", "cvFsTell", "cvFsClose", "cvFsOpen", "cvFsSetDefDev", "cvFsAddDev", "fn_803C7F50"]
