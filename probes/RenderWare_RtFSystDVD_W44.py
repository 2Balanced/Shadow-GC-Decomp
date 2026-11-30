# Wave 44: the DVD read (fn_8047AC10): the refill's bounds in other orders (retail forms the
# rounded length first, with its dead high word, then the block's offset) and the loop's position
# test in other spellings.
import itertools
SCORE = ["fn_8047AC10"]
ROLD = """            s32 offset = file->position - fileMisalign;
            s32 end = (file->length + 31) & ~31;
            s32 count = file->bufferSize;
"""
R = {
 "r0": ROLD,
 "r1": "            s32 end = (file->length + 31) & ~31;\n            s32 offset = file->position - fileMisalign;\n            s32 count = file->bufferSize;\n",
 "r2": "            s32 end = (file->length + 31) & ~31;\n            s32 count = file->bufferSize;\n            s32 offset = file->position - fileMisalign;\n",
 "r3": "            s32 count = file->bufferSize;\n            s32 end = (file->length + 31) & ~31;\n            s32 offset = file->position - fileMisalign;\n",
 "r4": "            s32 offset;\n            s32 end;\n            s32 count;\n\n            end = (file->length + 31) & ~31;\n            offset = file->position - fileMisalign;\n            count = file->bufferSize;\n",
 "r5": "            s32 count;\n            s32 offset;\n            s32 end;\n\n            end = (file->length + 31) & ~31;\n            offset = file->position - fileMisalign;\n            count = file->bufferSize;\n",
}
TOLD = """        s64 position;
        s64 length;

        fn_80377BC0();
        position = file->position;
        length = file->length;
        if (position < 0 || !(position < length)) {
            return 0;
        }
"""
T = {
 "t0": TOLD,
 "t1": "        fn_80377BC0();\n        if (file->position < 0 || !(file->position < file->length)) {\n            return 0;\n        }\n",
 "t2": "        s64 position;\n\n        fn_80377BC0();\n        position = file->position;\n        if (position < 0 || !(position < file->length)) {\n            return 0;\n        }\n",
 "t3": "        fn_80377BC0();\n        if (file->position < 0 || file->position >= file->length) {\n            return 0;\n        }\n",
 "t4": "        s64 position;\n        s64 length;\n\n        fn_80377BC0();\n        position = file->position;\n        if (position < 0) {\n            return 0;\n        }\n        length = file->length;\n        if (!(position < length)) {\n            return 0;\n        }\n",
 "t5": "        s64 length;\n        s64 position;\n\n        fn_80377BC0();\n        position = file->position;\n        length = file->length;\n        if (position < 0 || !(position < length)) {\n            return 0;\n        }\n",
}
REPL = {}
for rk, tk in itertools.product(R, T):
    rep = []
    if rk != "r0": rep.append((ROLD, R[rk]))
    if tk != "t0": rep.append((TOLD, T[tk]))
    REPL[rk + "_" + tk] = rep
