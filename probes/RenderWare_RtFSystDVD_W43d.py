# Wave 43: the DVD read (fn_8047AC10): with the bare asynchronous test, the declaration orders of
# the function's locals x the refill bounds' order.
import itertools
SCORE = ["fn_8047AC10"]
A_OLD = "        } else if (file->field_0x18 != 0) {"
A_NEW = "        } else if (file->field_0x18) {"
REF_OLD = """            s32 offset = file->position - fileMisalign;
            s32 end = (file->length + 31) & ~31;
            s32 count = file->bufferSize;
"""
REF_NEW = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;
            s32 count = file->bufferSize;
"""
DECLS_OLD = """    s32 remaining;
    s32 retries;
    s32 bufferMisalign;
    s32 fileMisalign;
    s32 sizeMisalign;
"""
D = {"r": "    s32 remaining;\n", "t": "    s32 retries;\n", "b": "    s32 bufferMisalign;\n",
     "f": "    s32 fileMisalign;\n", "s": "    s32 sizeMisalign;\n"}
REPL = {}
for perm in itertools.permutations("rtbfs"):
    for rk, rn in {"e": REF_NEW, "o": REF_OLD}.items():
        REPL["%s_%s" % ("".join(perm), rk)] = [(A_OLD, A_NEW), (REF_OLD, rn), (DECLS_OLD, "".join(D[k] for k in perm))]
