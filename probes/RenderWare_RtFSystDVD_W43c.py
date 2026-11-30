# Wave 43: the DVD read (fn_8047AC10): with the refill's end computed first, spellings of the
# asynchronous test and the buffer test ahead of it.
import itertools
SCORE = ["fn_8047AC10"]
REF_OLD = """            s32 offset = file->position - fileMisalign;
            s32 end = (file->length + 31) & ~31;
            s32 count = file->bufferSize;
"""
REF_NEW = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;
            s32 count = file->bufferSize;
"""
A_OLD = "        } else if (file->field_0x18 != 0) {"
AS = {"ne": A_OLD, "bare": "        } else if (file->field_0x18) {"}
B_OLD = "        } else if (file->bufferValid == 1) {"
BS = {"eq": B_OLD, "rev": "        } else if (1 == file->bufferValid) {"}
CALL_OLD = "            if (fn_8047A978(file, file->buffer, count, offset, file->field_0x18) > 0) {"
CALLS = {"c0": CALL_OLD,
         "c1": "            s32 got = fn_8047A978(file, file->buffer, count, offset, file->field_0x18);\n\n            if (got > 0) {"}
REPL = {}
for ak, a in AS.items():
    for bk, b in BS.items():
        for ck, c in CALLS.items():
            for rk, (ro, rn) in {"e": (REF_OLD, REF_NEW), "o": (REF_OLD, REF_OLD)}.items():
                REPL["%s_%s_%s_%s" % (ak, bk, ck, rk)] = [(A_OLD, a), (B_OLD, b), (CALL_OLD, c), (ro, rn)]
