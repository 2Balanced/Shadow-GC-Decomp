# Wave 42: fgets (fn_8047A518) with fseek's file as a void *: initialisation placement and loop forms.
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

LOOP = r"""        if (*p == '\n') {
            buffer[++i] = 0;
            fn_8047A470(file, i - count, 1);
            return buffer;
        }
        if (*p == '\r') {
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
LOOP_IDX = r"""        if (buffer[i] == '\n') {
            buffer[++i] = 0;
            fn_8047A470(file, i - count, 1);
            return buffer;
        }
        if (buffer[i] == '\r') {
            if (i < count - 1 && buffer[i + 1] == '\n') {
                memcpy(&buffer[i], &buffer[i + 1], count - i - 1);
                count--;
            } else {
                i++;
            }
        } else {
            i++;
        }
"""
REPL = {}
DECLSETS = {
    "A": ("    s32 i = 0;\n    RtFile *file = (RtFile *)fptr;\n    s32 count;\n\n    count = file->fs->fileRead(file, buffer, maxLength - 1);\n"),
    "B": ("    s32 i;\n    RtFile *file = (RtFile *)fptr;\n    s32 count;\n\n    i = 0;\n    count = file->fs->fileRead(file, buffer, maxLength - 1);\n"),
    "C": ("    s32 i;\n    RtFile *file = (RtFile *)fptr;\n    s32 count;\n\n    count = file->fs->fileRead(file, buffer, maxLength - 1);\n    i = 0;\n"),
    "D": ("    RtFile *file = (RtFile *)fptr;\n    s32 i;\n    s32 count;\n\n    count = file->fs->fileRead(file, buffer, maxLength - 1);\n    i = 0;\n"),
    "E": ("    s32 i = 0;\n    RtFile *file = (RtFile *)fptr;\n    s32 count = file->fs->fileRead(file, buffer, maxLength - 1);\n"),
    "F": ("    RtFile *file = (RtFile *)fptr;\n    s32 i = 0;\n    s32 count = file->fs->fileRead(file, buffer, maxLength - 1);\n"),
    "G": ("    RtFile *file;\n    s32 i;\n    s32 count;\n\n    file = (RtFile *)fptr;\n    i = 0;\n    count = file->fs->fileRead(file, buffer, maxLength - 1);\n"),
    "H": ("    s32 i = 0;\n    RtFile *file;\n    s32 count;\n\n    file = (RtFile *)fptr;\n    count = file->fs->fileRead(file, buffer, maxLength - 1);\n"),
}
for dk, dv in DECLSETS.items():
    for lk, lv in (("p", LOOP), ("x", LOOP_IDX)):
        for wk in ("while", "for"):
            if wk == "while":
                head = "    while (count > i) {\n" + ("        char *p = buffer + i;\n\n" if lk == "p" else "")
            else:
                head = "    for (; count > i;) {\n" + ("        char *p = buffer + i;\n\n" if lk == "p" else "")
            body = ("char *fn_8047A518(char *buffer, s32 maxLength, void *fptr) {\n" + dv +
                    "    if (count == 0) {\n        return 0;\n    }\n" + head + lv +
                    "    }\n    buffer[count] = 0;\n    return buffer;\n}\n")
            REPL["%s_%s_%s" % (dk, lk, wk)] = [(OLD_SEEK, NEW_SEEK), (OLD_FGETS, body)]
SCORE = ["fn_8047A518", "fn_8047A470"]
