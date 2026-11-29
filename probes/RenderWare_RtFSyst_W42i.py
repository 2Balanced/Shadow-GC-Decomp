# Wave 42: fgets (fn_8047A518) from void_cbfi_rf of W42h: the read through fread, the seek offset.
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

TEMPLATE = r"""void *fn_8047A518(void *buffer, s32 maxLength, void *fptr) {
    s32 count;
    char *buf = (char *)buffer;
    RtFile *file = (RtFile *)fptr;
    s32 i = 0;

READ
    if (count == 0) {
        return 0;
    }
    while (count > i) {
        if (buf[i] == '\n') {
            buf[++i] = 0;
SEEK
            return buffer;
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
    }
    buf[count] = 0;
    return buffer;
}
"""
READS = {
    "direct": "    count = file->fs->fileRead(file, buf, maxLength - 1);",
    "fread": "    count = fn_8047A3E0(buf, 1, maxLength - 1, file);",
    "freadb": "    count = fn_8047A3E0(buffer, 1, maxLength - 1, fptr);",
    "freadsz": "    count = fn_8047A3E0(buf, sizeof(char), maxLength - 1, file);",
}
SEEKS = {
    "plain": "            fn_8047A470(file, i - count, 1);",
    "isub": "            i -= count;\n            fn_8047A470(file, i, 1);",
    "local": "            {\n                s32 offset = i - count;\n\n                fn_8047A470(file, offset, 1);\n            }",
    "neg": "            fn_8047A470(file, -(count - i), 1);",
}
HELPERS = {
    "h1": "static u32 FileRead(RtFile *file, void *buffer, u32 size) {\n    return file->fs->fileRead(file, buffer, size);\n}\n\n",
    "h2": "static u32 FileRead(void *fptr, void *buffer, u32 size) {\n    RtFile *file = (RtFile *)fptr;\n\n    return file->fs->fileRead(file, buffer, size);\n}\n\n",
    "h3": "static u32 FileRead(RtFile *file, void *buffer, u32 size) {\n    RtFileSystem *fs = file->fs;\n\n    return fs->fileRead(file, buffer, size);\n}\n\n",
    "h4": "static s32 FileRead(RtFile *file, void *buffer, s32 size) {\n    return file->fs->fileRead(file, buffer, size);\n}\n\n",
    "h5": "static u32 FileRead(void *fptr, void *buffer, s32 size) {\n    RtFile *file = (RtFile *)fptr;\n\n    return file->fs->fileRead(file, buffer, size);\n}\n\n",
    "h6": "static s32 FileRead(void *fptr, void *buffer, s32 size) {\n    RtFile *file = (RtFile *)fptr;\n\n    return file->fs->fileRead(file, buffer, size);\n}\n\n",
    "h7": "static u32 FileRead(void *fptr, void *buffer, u32 size) {\n    RtFile *file = (RtFile *)fptr;\n    RtFileSystem *fs = file->fs;\n\n    return fs->fileRead(file, buffer, size);\n}\n\n",
    "h8": "static u32 FileRead(void *buffer, u32 size, void *fptr) {\n    RtFile *file = (RtFile *)fptr;\n\n    return file->fs->fileRead(file, buffer, size);\n}\n\n",
}
REPL = {}
for rk, rv in READS.items():
    for sk, sv in SEEKS.items():
        body = TEMPLATE.replace("READ", rv).replace("SEEK", sv)
        rep = [(OLD_SEEK, NEW_SEEK), (OLD_FGETS, body)]
        REPL["%s_%s" % (rk, sk)] = rep
for hk, hv in HELPERS.items():
    for sk in ("isub", "plain"):
        call = "    count = FileRead(buf, maxLength - 1, file);" if hk == "h8" else "    count = FileRead(file, buf, maxLength - 1);"
        body = TEMPLATE.replace("READ", call).replace("SEEK", SEEKS[sk])
        REPL["%s_%s" % (hk, sk)] = [(OLD_SEEK, NEW_SEEK), (OLD_FGETS, hv + body)]
H2 = HELPERS["h2"]
CALLS = {
    "predec": "    count = FileRead(file, buf, --maxLength);",
    "dec": "    maxLength--;\n    count = FileRead(file, buf, maxLength);",
    "sz": "    {\n        s32 size = maxLength - 1;\n\n        count = FileRead(file, buf, size);\n    }",
}
for ck, cv in CALLS.items():
    body = TEMPLATE.replace("READ", cv).replace("SEEK", SEEKS["isub"])
    REPL["c_" + ck] = [(OLD_SEEK, NEW_SEEK), (OLD_FGETS, H2 + body)]
    REPL["cu_" + ck] = [(OLD_SEEK, NEW_SEEK), (OLD_FGETS, H2 + body.replace("s32 maxLength", "u32 maxLength"))]
body = TEMPLATE.replace("READ", "    count = FileRead(file, buf, maxLength - 1);").replace("SEEK", SEEKS["isub"])
REPL["u_plain"] = [(OLD_SEEK, NEW_SEEK), (OLD_FGETS, H2 + body.replace("s32 maxLength", "u32 maxLength"))]
REPL["countfirst"] = [(OLD_SEEK, NEW_SEEK), (OLD_FGETS, H2 + body.replace("    s32 count;\n    char *buf = (char *)buffer;\n    RtFile *file = (RtFile *)fptr;\n    s32 i = 0;\n\n    count = FileRead(file, buf, maxLength - 1);", "    char *buf = (char *)buffer;\n    RtFile *file = (RtFile *)fptr;\n    s32 i = 0;\n    s32 count = FileRead(file, buf, maxLength - 1);\n"))]
SCORE = ["fn_8047A518", "fn_8047A470"]
