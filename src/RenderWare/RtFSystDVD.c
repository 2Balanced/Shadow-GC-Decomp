/* RenderWare file system toolkit (RtFSyst), the GameCube DVD file system, 0x8047A7C8..0x8047B720:
 * its file objects, open, close, reads through the file's 32-byte aligned buffer, seek, status and
 * abort, and its constructor (fn_8047B40C), which stores all of them in the file system object.
 *
 * One source file: its .data is the jump table of the read's status switch, the read's messages
 * and the two jump tables of the status function (0x8056DD80..0x8056DEE0, reached through one base
 * register), and its .sdata the last DVD error and the empty root path (0x805EDE90..0x805EDE98).
 *
 * NonMatching: fn_8047AC10 (the read), 1 row (98.4% after wave 44, 94.9% before): retail's instructions, with
 * the volatile registers of the loop's position test and of the refill's bounds numbered
 * differently (29 rows). Retail keeps the position's high word in r0 from the test to the refill
 * (so the test's zero, the buffer test and the refill's constants take r3) and the length's words
 * in r10/r8; GC/2.7 gives the zero r0, the position's high word r9 and the length r5/r10.
 * Wave 44 (probes/RenderWare_RtFSystDVD_W44*.py): the refill forms the rounded length before the
 * block's offset (retail's dead `adde` of the length and no `subfe` of the offset), the aligned
 * read's size is a variable set before the call (its `clrrwi` ahead of the argument moves), and
 * the loop tests the file's fields directly (locals for them load the length before the first
 * test). Tried on top of that: seven spellings of the test, locals for the position and length at
 * loop and function scope in both orders (with copy propagation off too), 32-bit spellings of
 * the bounds (other instructions), the optimizer pragmas alone and in pairs, and
 * tools/shapesearch.py (pragma, flags, hoist, decl, split, depth 2 and climbing: nothing below
 * the start).
 * Wave 47 (probes/RenderWare_RtFSystDVD_W47*.py, tools/alloctrace.py): 29 rows to 1. The position's
 * high word (degree 30, pushed at 27) has to be coloured ahead of the test's zero to take r0; the
 * refill's count read through an inline getter into the function-scope `bytes` gives it the
 * neighbours (a getter into a local of its own adds a `mr`, an offset helper merges the offset with
 * its argument register). Left: the dead `adde` of the rounded end takes r3 for retail's r4 (no
 * spelling of the end, the bound test, the refill's order or the optimizer and scheduling pragmas
 * moves it; retail's r3 must be held by a neighbour live across it, e.g. the -32 mask).
 * Wave 49: the trace shows the dead `adde` (node 133) interfering only with r5-r7 and the saved
 * values, not with the 31 or the -32 (the 64-bit AND of the high word is gone before the graph is
 * built); colsim finds no single renumbering or added neighbour that gives r4. Tried: `& -32`,
 * `& ~31LL`/`~31UL`/`~(s64)31`/`(s32)~31`, a mask local, an s64 sum local, operand orders (all
 * unchanged), and the (s32) cast before the mask (drops the adde, 24 rows).
 * Wave 50 (S1, tools/schedtrace.py): the 1 row is a register (the dead adde's r3 for retail's r4),
 * not an order: the refill blocks reach the scheduler in retail's order and the instruction
 * order in the object is retail's; an allocator question (tools/alloctrace.py, colsim).
 * Wave 52 (R3, schedtrace): retail's r4 needs a neighbour in r3 when the dead adde is coloured,
 * i.e. the -32 mask ahead of the adde in the first scheduling pass; the adde is urgent in cycle 2
 * (its carry chain runs through the offset's subfc to the compare) and the li is not, so no
 * pass-0 order of this block gives it. ReportError is `static inline` (a plain static left a
 * 60-byte out-of-line copy in .text that retail does not have).
 * Wave 53 (R3, alloctrace --ir/--node, schedtrace): at the graph build the refill block still holds
 * the 64-bit mask's high AND (`and v136, v133, v135`, deleted after allocation), which reads the
 * dead adde's v133 after the -32 (v134) is defined; yet v133 and v134 both take r3, so the graph
 * builder does not count uses by instructions whose results are dead. Retail's r4 is exactly what
 * counting that use gives (v133 then interferes with the -32 coloured r3 first), so the residue
 * looks like a liveness difference of retail's compiler build, not a source shape.
 * Wave 56 (R3, probes/RenderWare_RtFSystDVD_W56R3*.py): colsim's single changes are the 31's high
 * word (li 0, v131) numbered above the bound's sum (v142), or the sum's low word (v132) above the
 * -32 (v134); no type of the mask or the sum (high mask 0 or -1, unsigned, s64 constants) moves
 * them.
 * Wave 57 (R3, probes/RenderWare_RtFSystDVD_W57R3.py): why the high AND's use is not counted. The
 * graph builder skips the instructions that were flagged dead before allocation (the high AND and
 * the high mask's li have no neighbours at all), but not carry writers: the offset's dead subfe
 * keeps the shared zero (v131) live past the sum and the -32. A carry-writing consumer of the
 * end's high word (an s64 `end` subtracted in 64 bits, `bytes = end64 - offset`) does keep the
 * AND alive, but then the deletion after allocation (one pass, top down) keeps the AND (its result
 * was still used when it was visited) and the low half is a subfc where retail has subf: 140
 * rows. So retail's dead adde needs the AND flagged dead AND its use counted, which this compiler
 * does not do in one function: the wave 53 reading (a liveness difference of retail's build)
 * stands.
 * Wave 43 (probes/RenderWare_RtFSystDVD_W43*.py) gave it retail's saved registers: the size's
 * misalignment is local to the asynchronous block and one function-scope count serves the
 * buffered copy; the asynchronous test is bare (`else if (file->field_0x18)`), which lets the
 * refill pass the flag it already loaded.
 *
 * Written from the retail code; the fn_ symbols are kept because game code calls them by address.
 * C.
 * Flags: GC/2.7 -O4,p, no stmw/lmw, automatic inlining, -lang=c, writable pooled strings
 * (cflags_rw_r5). Measured per file against the other RenderWare flag sets: GC 2.0-2.7 give the
 * same code, GC 1.3.2, -O4,s, stmw/lmw and -inline noauto match fewer functions, and the
 * read-only string sets (cflags_rw_r3/r6/c) would move strings out of .data/.sdata. */
#include "Game/rw/r5.h"

void *memcpy(void *dst, const void *src, u32 n);
void OSReport(const char *format, ...);
s32 DVDGetDriveStatus(void);
RwBool fn_80379C58(const char *name, R5DVDFileInfo *info); /* DVDOpen */
RwBool fn_80379D20(R5DVDFileInfo *info);                   /* DVDClose */
RwBool fn_8037A0BC(R5DVDFileInfo *info, void *buffer, s32 length, s32 offset, void *callback, s32 prio);
                                                           /* DVDReadAsyncPrio */
s32 fn_8037C548(R5DVDFileInfo *info);                      /* DVDGetCommandBlockStatus */
s32 fn_8037C6A0(R5DVDFileInfo *info, void *callback);      /* DVDCancelAsync */
void fn_80377BC0(void);                                    /* waits for the drive */

const char *fn_80479698(const char *name);
char *fn_8047971C(char *buffer, s32 size, const char *prefix, const char *name, char separator);
RtFileSystem *fn_80479C74(const char *name);
s32 fn_80479598(RtFileSystem *fs, s32 maxNbOpenFiles, const char *name, const char *deviceName);
void fn_804799C8(RtFile *file);
RwBool fn_80479848(RtFile *file);

/* The last DVD error. */
volatile s32 lbl_805EDE90 = 1;

/* Its file objects. */
RtFile *fn_8047A7C8(RtFileSystem *fs, u32 index) {
    if (index < fs->maxNbOpenFiles) {
        return &fs->files[index];
    }
    return 0;
}

/* Its root path. */
const char *fn_8047A7EC(RtFileSystem *fs) {
    return "";
}

/* Closes it. */
void fn_8047A7F4(RtFileSystem *fs) {
    RWSRCGLOBAL(rwfree)(fs->files);
}

/* Opens a file on the DVD (reading only). Returns an RtFSyst error code. */
s32 fn_8047A824(RtFileSystem *fs, RtFile *file, const char *name, u32 flags) {
    char path[0x100];
    const char *fileName;

    if (flags & 0xE) {
        return 4;
    }
    fileName = fn_80479698(name);
    if (fn_8047971C(path, sizeof(path), fs->getRootPath(fs), fileName, '/') == 0) {
        return 5;
    }
    if (fn_80379C58(path, &file->dvdInfo) == 0) {
        return 3;
    }
    file->status = 2;
    file->field_0x24 = 1;
    file->position = 0;
    file->bufferValid = 0;
    file->bufferPos = 0;
    file->length = file->dvdInfo.length;
    if (flags & 0x10) {
        file->field_0x18 = 1;
        file->status = 3;
    } else {
        file->field_0x18 = 0;
        file->status = 2;
    }
    file->field_0x1C = 2;
    return 1;
}

/* Closes a file on the DVD. */
void fn_8047A938(RtFile *file) {
    fn_80379D20(&file->dvdInfo);
    file->status = 1;
}

/* The completion callback of the reads: keeps the result in the command block. */
void fn_8047A970(s32 result, R5DVDFileInfo *info) {
    info->userData = result;
}

/* Reads `size` bytes (rounded up to 32) at `offset`: returns at once for an asynchronous file,
 * else waits for the drive, reporting its errors through the file system's error callback. */
s32 fn_8047A978(RtFile *file, void *buffer, s32 size, s32 offset, s32 async) {
    s32 length = (size + 31) & ~31;
    RtFileSystem *fs = file->fs;
    s32 status;

    RwBool ok = fn_8037A0BC(&file->dvdInfo, buffer, length, offset, fn_8047A970, file->field_0x1C);

    if (file->field_0x18 != 0) {
        if (ok) {
            file->status = 3;
            lbl_805EDE90 = 1;
            return length;
        }
        return 0;
    }
    do {
        fn_80377BC0();
        status = DVDGetDriveStatus();
        switch (status) {
        case -1:
            file->status = 4;
            fs->status = 7;
            lbl_805EDE90 = 2;
            if (fs->errorCallBack != 0) {
                fs->errorCallBack(2, fs->errorCallBackData);
            }
            break;
        case 4:
            file->status = 4;
            fs->status = 4;
            lbl_805EDE90 = 3;
            if (fs->errorCallBack != 0) {
                fs->errorCallBack(3, fs->errorCallBackData);
            }
            break;
        case 5:
            file->status = 4;
            fs->status = 3;
            lbl_805EDE90 = 4;
            if (fs->errorCallBack != 0) {
                fs->errorCallBack(4, fs->errorCallBackData);
            }
            break;
        case 6:
            file->status = 4;
            fs->status = 5;
            lbl_805EDE90 = 5;
            if (fs->errorCallBack != 0) {
                fs->errorCallBack(5, fs->errorCallBackData);
            }
            break;
        case 11:
            file->status = 4;
            fs->status = 5;
            lbl_805EDE90 = 6;
            if (fs->errorCallBack != 0) {
                fs->errorCallBack(6, fs->errorCallBackData);
            }
            break;
        case 1:
            if (lbl_805EDE90 != 1 || file->status == 4) {
                if (status == 1) {
                    fs->status = 1;
                    lbl_805EDE90 = 8;
                } else {
                    fs->status = 2;
                    lbl_805EDE90 = 1;
                }
            } else {
                file->status = 3;
                lbl_805EDE90 = 1;
            }
            break;
        case 0:
        case 2:
        case 7:
        case 8:
            file->status = 4;
            if (fs->errorCallBack != 0) {
                fs->errorCallBack(7, fs->errorCallBackData);
            }
            break;
        default:
            if (fs->errorCallBack != 0) {
                fs->errorCallBack(7, fs->errorCallBackData);
            }
            break;
        }
    } while (status != 0);
    if (status == 0) {
        s32 result = file->dvdInfo.userData;

        if (result < 0) {
            result = 0;
        }
        file->status = 2;
        return result;
    }
    return 0;
}

/* The file position as the read's message passes it: retail copies the 64-bit position into the
 * frame with lfd/stfd and passes its address, which is how a structure goes to a variadic
 * function (an s64 would go in r5/r6); this is the 0x10 bytes by which retail's frame is larger. */
typedef struct R5Int64 {
    s64 value;
} R5Int64;

/* Reads from a file on the DVD: whole aligned blocks straight into `buffer`, the rest through
 * the file's 32-byte aligned buffer. Returns the number of bytes read. */
static inline s32 DVDFileBufferSize(RtFile *file) { return file->bufferSize; }

u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {
    s32 remaining;
    s32 bytes;
    s32 bufferMisalign;
    s32 fileMisalign;
    s32 retries;

    retries = 0;

    file->startPosition = file->position;
    if (file->field_0x18 != 0) {
        file->asyncStatus = 5;
    }
    if (size == 0) {
        return 0;
    }
    if (file->position + size > file->length) {
        size = file->length - file->position;
        if (file->field_0x18 != 0) {
            size = (size + 31) & ~31;
        }
    }
    if (size == 0) {
        return 0;
    }
    remaining = size;
    bufferMisalign = (u32)buffer & 31;
    fileMisalign = (u32)file->position & 31;
    if (file->field_0x18 != 0) {
        s32 sizeMisalign = (s32)size % 32;

        if (bufferMisalign == 0 && fileMisalign == 0 && sizeMisalign == 0) {
            while (remaining > 0 && retries < 1) {
                remaining = fn_8047A978(file, buffer, remaining, (u32)file->position, file->field_0x18);
                if (remaining > 0) {
                    file->position += remaining;
                    remaining = 0;
                    retries = 0;
                    file->bufferValid = 0;
                    file->bufferPos = 0;
                } else {
                    retries++;
                }
            }
            if (remaining > 0) {
                return 0;
            }
        } else {
            OSReport("Unaligned async read failed\n");
            if (bufferMisalign != 0) {
                OSReport("Buffer offset not multiple of 32 %p\n", buffer);
            }
            if (fileMisalign != 0) {
                OSReport("File pointer offset not multiple of 32 %d\n", *(R5Int64 *)&file->position);
            }
            if (sizeMisalign != 0) {
                OSReport("Num bytes to read not multiple of 32 %d\n", remaining);
            }
            return 0;
        }
        return size;
    }
    while (remaining > 0 && retries < 1) {
        fn_80377BC0();
        if (file->position < 0 || !(file->position < file->length)) {
            return 0;
        }
        if (bufferMisalign == 0 && fileMisalign == 0 && remaining >= 32) {
            s32 count = remaining & ~31;

            count = fn_8047A978(file, buffer, count, (u32)file->position, file->field_0x18);

            if (count > 0) {
                file->position += count;
                remaining -= count;
                buffer = (u8 *)buffer + count;
                retries = 0;
                file->bufferValid = 0;
                file->bufferPos = 0;
            } else {
                retries++;
            }
        } else if (file->field_0x18) {
            OSReport("Error: Unaligned async read failed\n");
            return 0;
        } else if (file->bufferValid == 1) {
            bytes = file->bufferSize - file->bufferPos;
            if (remaining < bytes) {
                bytes = remaining;
            }
            memcpy(buffer, file->buffer + file->bufferPos, bytes);
            bufferMisalign += bytes;
            bufferMisalign %= 32;
            file->bufferPos += bytes;
            if (file->bufferPos >= file->bufferSize) {
                file->bufferValid = 0;
                file->bufferPos = 0;
            }
            file->position += bytes;
            fileMisalign += bytes;
            fileMisalign %= 32;
            remaining -= bytes;
            buffer = (u8 *)buffer + bytes;
        } else {
            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if (end < bytes + offset) {
                bytes = end - offset;
            }
            if (fn_8047A978(file, file->buffer, bytes, offset, file->field_0x18) > 0) {
                file->bufferPos = fileMisalign;
                file->bufferValid = 1;
                retries = 0;
            } else {
                retries++;
            }
        }
    }
    if (file->field_0x18 == 0) {
        file->status = 2;
    } else {
        file->status = 3;
    }
    return size - remaining;
}

/* Writing is not supported on the DVD. */
u32 fn_8047B050(RtFile *file, const void *buffer, u32 size) {
    file->field_0x24 = 2;
    return 0;
}

/* Moves the file position: from the start (1), the current position (2) or the end (3). */
s64 fn_8047B060(RtFile *file, s32 offset, s32 whence) {
    switch (whence) {
    case 1:
        file->position = offset;
        file->bufferValid = 0;
        file->bufferPos = 0;
        break;
    case 2:
        file->position += offset;
        if (file->bufferValid != 0) {
            file->bufferPos += offset;
            if (file->bufferPos >= file->bufferSize || file->bufferPos < 0) {
                file->bufferValid = 0;
                file->bufferPos = 0;
            }
        }
        break;
    case 3:
        file->position = file->length + offset;
        file->bufferValid = 0;
        file->bufferPos = 0;
        break;
    }
    if (file->field_0x18 == 0) {
        file->status = 2;
    } else {
        file->status = 3;
    }
    return file->position;
}

/* Hands a DVD error to the file system's error callback. */
static inline void ReportError(RtFileSystem *fs, s32 error) {
    if (fs->errorCallBack != 0) {
        fs->errorCallBack(error, fs->errorCallBackData);
    }
}

/* Updates a file's status from the drive's, ending its asynchronous read when it is done. */
s32 fn_8047B154(RtFile *file, RwBool wait) {
    RtFileSystem *fs = file->fs;
    s32 status = DVDGetDriveStatus();

    switch (status) {
    case -1:
        file->status = 4;
        lbl_805EDE90 = 2;
        ReportError(fs, lbl_805EDE90);
        break;
    case 4:
        file->status = 4;
        lbl_805EDE90 = 3;
        ReportError(fs, lbl_805EDE90);
        break;
    case 5:
        file->status = 4;
        lbl_805EDE90 = 4;
        ReportError(fs, lbl_805EDE90);
        break;
    case 6:
        file->status = 4;
        lbl_805EDE90 = 5;
        ReportError(fs, lbl_805EDE90);
        break;
    case 11:
        file->status = 4;
        lbl_805EDE90 = 6;
        ReportError(fs, lbl_805EDE90);
        break;
    default: {
        RwBool ok;

        if (lbl_805EDE90 != 1 || file->status == 4) {
            if (status == 1) {
                fs->status = 1;
                ok = 0;
                lbl_805EDE90 = 8;
            } else {
                fs->status = 2;
                lbl_805EDE90 = ok = 1;
            }
            if (!ok) {
                break;
            }
        }
        switch (fn_8037C548(&file->dvdInfo)) {
        case 0:
            file->status = 2;
            break;
        case 1:
            file->status = 3;
            break;
        case 10:
            file->status = 2;
            break;
        case -1:
        case 2:
        case 3:
        case 11:
        default:
            file->status = 3;
            break;
        }
        break;
    }
    }
    if (file->field_0x18 != 0 && file->status == 2) {
        if (file->asyncStatus == 5) {
            file->asyncData = (void *)(u32)(file->position - file->startPosition);
        }
        fn_804799C8(file);
    }
    return file->status;
}

/* Abandons a file's read. */
void fn_8047B384(RtFile *file) {
    fn_8037C6A0(&file->dvdInfo, 0);
}

/* A file's status, brought up to date first. */
s32 fn_8047B3AC(RtFile *file) {
    if (file->status != 1) {
        fn_8047B154(file, 0);
    }
    return file->status;
}

RwBool fn_804797F0(RtFileSystem *fs, const char *name);

/* Whether a file exists on the DVD. */
RwBool fn_8047B3EC(RtFileSystem *fs, const char *name) {
    return fn_804797F0(fs, name);
}

/* Creates and registers the DVD file system: `maxNbOpenFiles` file objects, each with its slice
 * of `buffer` (`bufferSize` bytes each). */
RtFileSystem *fn_8047B40C(s32 maxNbOpenFiles, u8 *buffer, s32 bufferSize, const char *deviceName,
                          const char *name) {
    RtFileSystem *fs;
    s32 i;

    if (fn_80479C74(name) != 0) {
        return 0;
    }
    fs = (RtFileSystem *)RWSRCGLOBAL(rwmalloc)(sizeof(RtFileSystem), 0x401BE);
    fs->getFileObject = fn_8047A7C8;
    fs->close = fn_8047A7F4;
    fs->getRootPath = fn_8047A7EC;
    fs->fileOpen = fn_8047A824;
    fs->fileClose = fn_8047A938;
    fs->fileRead = fn_8047AC10;
    fs->fileWrite = fn_8047B050;
    fs->fileSetPosition = fn_8047B060;
    fs->fileSync = (s32 (*)(RtFile *))fn_8047B154;
    fs->fileAbort = fn_8047B384;
    fs->fileIsEOF = fn_80479848;
    fs->fileGetStatus = fn_8047B3AC;
    fs->fileExists = fn_8047B3EC;
    fs->files = (RtFile *)RWSRCGLOBAL(rwcalloc)(maxNbOpenFiles, sizeof(RtFile), 0x401BE);
    {
        RtFile *files = fs->files;

        for (i = 0; i < maxNbOpenFiles; i++) {
            files[i].fs = fs;
            files[i].buffer = buffer + i * bufferSize;
            files[i].bufferSize = bufferSize;
            files[i].bufferValid = 0;
            files[i].bufferPos = 0;
        }
    }
    if (fn_80479598(fs, maxNbOpenFiles, name, deviceName) != 1) {
        RWSRCGLOBAL(rwfree)(fs->files);
        RWSRCGLOBAL(rwfree)(fs);
        return 0;
    }
    return fs;
}
