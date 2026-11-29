# Wave 42: fgets (fn_8047A518), indexed loop: the buffer as a void * parameter with a char * local.
import itertools
src = open("src/RenderWare/RtFSyst.c", encoding="utf-8").read().replace("\r\n", "\n")
SIG_OLD = "char *fn_8047A518(char *buffer, s32 maxLength, RtFile *file) {"
a = src.index(SIG_OLD)
b = src.index("\n}\n", a) + 3
OLD_FGETS = src[a:b]
SEEK_SIG = "s32 fn_8047A470(RtFile *file, s32 offset, s32 whence) {"
a = src.index(SEEK_SIG)
b = src.index("\n}\n", a) + 3
OLD_SEEK = src[a:b]
SEEK_BODY = OLD_SEEK[OLD_SEEK.index("\n") + 1:]
NEW_SEEK = "s32 fn_8047A470(void *fptr, s32 offset, s32 whence) {\n    RtFile *file = (RtFile *)fptr;\n" + SEEK_BODY

LOOP_IDX = r"""        if (buf[i] == '\n') {
            buf[++i] = 0;
            fn_8047A470(file, i - count, 1);
            return RET;
        }
        if (buf[i] == '\r') {
            if (i < count - 1 && buf[i + 1] == '\n') {
                memcpy(&buf[i], &buf[i + 1], count - i - 1);
                count--;
            } else {
                i++;
            }
        } else {
            i++;
        }
"""
DL = {"f": "RtFile *file = (RtFile *)fptr;", "i": "s32 i = 0;", "b": "char *buf = (char *)buffer;", "c": "s32 count;"}
REPL = {}
for sig, rett, ret in (("void *fn_8047A518(void *buffer, s32 maxLength, void *fptr) {", "void", "buffer"),
                       ("char *fn_8047A518(void *buffer, s32 maxLength, void *fptr) {", "char", "buf"),
                       ("char *fn_8047A518(char *buffer, s32 maxLength, void *fptr) {", "cc", "buf")):
    for perm in itertools.permutations("fibc"):
        d = "".join("    %s\n" % DL[k] for k in perm)
        if rett == "cc":
            d = d.replace("(char *)buffer", "buffer")
        for rk, rd in (("rb", "buffer"), ("rf", "buf")):
            body = (sig + "\n" + d + "\n    count = file->fs->fileRead(file, " + rd + ", maxLength - 1);\n" +
                    "    if (count == 0) {\n        return 0;\n    }\n    while (count > i) {\n" +
                    LOOP_IDX.replace("RET", ret) + "    }\n    buf[count] = 0;\n    return " + ret + ";\n}\n")
            REPL["%s_%s_%s" % (rett, "".join(perm), rk)] = [(OLD_SEEK, NEW_SEEK), (OLD_FGETS, body)]
SCORE = ["fn_8047A518", "fn_8047A470"]
