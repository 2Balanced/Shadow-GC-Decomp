# Wave 42: fgets (fn_8047A518): buffer and file as void * locals, the carriage-return test nested.
import itertools
SIG_OLD = "char *fn_8047A518(char *buffer, s32 maxLength, RtFile *file) {"
src = open("src/RenderWare/RtFSyst.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index(SIG_OLD)
b = src.index("\n}\n", a) + 3
OLD = src[a:b]
LOOP_FLAT = r"""        if (*p == '\r' && i < count - 1 && p[1] == '\n') {
            memcpy(p, p + 1, count - i - 1);
            count--;
        } else {
            i++;
        }
"""
LOOP_NEST = r"""        if (*p == '\r') {
            if (i < count - 1 && p[1] == '\n') {
                memcpy(p, p + 1, count - i - 1);
                count--;
            } else {
                i++;
            }
        } else {
            i++;
        }
"""


def make(sig, decls, loop, buf="buffer", ret="buffer"):
    return sig + "\n" + decls + r"""
    if (count == 0) {
        return 0;
    }
    while (count > i) {
        char *p = BUF + i;

        if (*p == '\n') {
            BUF[++i] = 0;
            fn_8047A470(file, i - count, 1);
            return RET;
        }
""".replace("BUF", buf).replace("RET", ret) + loop + """    }
    BUF[count] = 0;
    return RET;
}
""".replace("BUF", buf).replace("RET", ret)


REPL = {}
SIGS = {
    "cc": "char *fn_8047A518(char *buffer, s32 maxLength, RtFile *file) {",
    "cv": "char *fn_8047A518(char *buffer, s32 maxLength, void *fptr) {",
    "vv": "void *fn_8047A518(void *buffer, s32 maxLength, void *fptr) {",
}
DL = {"f": "RtFile *file = (RtFile *)fptr;", "i": "s32 i = 0;", "b": "char *buf = (char *)buffer;",
      "c": "s32 count;"}
for loopn, loop in (("flat", LOOP_FLAT), ("nest", LOOP_NEST)):
    REPL["cc_" + loopn] = [(OLD, make(SIGS["cc"], "    s32 i = 0;\n    s32 count = file->fs->fileRead(file, buffer, maxLength - 1);\n", loop))]
    for perm in itertools.permutations("fic"):
        d = "".join("    %s\n" % DL[k] for k in perm) + "\n    count = file->fs->fileRead(file, buffer, maxLength - 1);\n"
        REPL["cv_%s_%s" % (loopn, "".join(perm))] = [(OLD, make(SIGS["cv"], d, loop))]
    for perm in itertools.permutations("fibc"):
        d = "".join("    %s\n" % DL[k] for k in perm) + "\n    count = file->fs->fileRead(file, buf, maxLength - 1);\n"
        REPL["vv_%s_%s" % (loopn, "".join(perm))] = [(OLD, make(SIGS["vv"], d, loop, "buf", "buf"))]
SCORE = ["fn_8047A518"]
