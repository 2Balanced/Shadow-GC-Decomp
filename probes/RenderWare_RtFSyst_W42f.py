# Wave 42: fseek (fn_8047A470) with its file as a void * as well, inlined into fgets (fn_8047A518).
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


def fgets(decls, nest=True):
    loop = r"""        if (*p == '\r') {
            if (i < count - 1 && p[1] == '\n') {
                memcpy(p, p + 1, count - i - 1);
                count--;
            } else {
                i++;
            }
        } else {
            i++;
        }
""" if nest else r"""        if (*p == '\r' && i < count - 1 && p[1] == '\n') {
            memcpy(p, p + 1, count - i - 1);
            count--;
        } else {
            i++;
        }
"""
    return "char *fn_8047A518(char *buffer, s32 maxLength, void *fptr) {\n" + decls + r"""
    count = file->fs->fileRead(file, buffer, maxLength - 1);
    if (count == 0) {
        return 0;
    }
    while (count > i) {
        char *p = buffer + i;

        if (*p == '\n') {
            buffer[++i] = 0;
            fn_8047A470(file, i - count, 1);
            return buffer;
        }
""" + loop + """    }
    buffer[count] = 0;
    return buffer;
}
"""


SEEKS = {
    "seek_ptr": OLD_SEEK,
    "seek_void": "s32 fn_8047A470(void *fptr, s32 offset, s32 whence) {\n    RtFile *file = (RtFile *)fptr;\n" + SEEK_BODY,
    "seek_void2": "s32 fn_8047A470(void *fptr, s32 offset, s32 whence) {\n    RtFile *file = (RtFile *)fptr;\n    RtFileSystem *fs;\n\n" + SEEK_BODY.replace("    RtFileSystem *fs = file->fs;\n\n", "    fs = file->fs;\n"),
    "seek_void3": "s32 fn_8047A470(void *fptr, s32 offset, s32 whence) {\n    RtFileSystem *fs = ((RtFile *)fptr)->fs;\n    RtFile *file = (RtFile *)fptr;\n\n" + SEEK_BODY.replace("    RtFileSystem *fs = file->fs;\n\n", ""),
}
DL = {"f": "RtFile *file = (RtFile *)fptr;", "i": "s32 i = 0;", "c": "s32 count;"}
REPL = {}
for sk, sv in SEEKS.items():
    for perm in itertools.permutations("fic"):
        for nest in (True, False):
            d = "".join("    %s\n" % DL[k] for k in perm)
            REPL["%s_%s_%s" % (sk, "".join(perm), "n" if nest else "f")] = [(OLD_SEEK, sv), (OLD_FGETS, fgets(d, nest))]
SCORE = ["fn_8047A518", "fn_8047A470"]
