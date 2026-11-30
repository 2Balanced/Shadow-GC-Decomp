# Wave 43: the DVD read (fn_8047AC10): the position test's spelling x the order of the refill
# bounds (the end of the file, the refill offset, the buffer size).
import itertools
SCORE = ["fn_8047AC10"]
TEST_OLD = "        if (file->position < 0 || !(file->position < file->length)) {"
TESTS = {
    "a": TEST_OLD,
    "b": "        if (file->position < 0 || file->position >= file->length) {",
    "c": "        if (!(file->position >= 0 && file->position < file->length)) {",
    "d": "        if (0 > file->position || file->length <= file->position) {",
    "e": "        if (file->position < 0 || file->length <= file->position) {",
}
REF_OLD = """            s32 offset = file->position - fileMisalign;
            s32 end = (file->length + 31) & ~31;
            s32 count = file->bufferSize;
"""
R = {"o": "            s32 offset = file->position - fileMisalign;\n",
     "e": "            s32 end = (file->length + 31) & ~31;\n",
     "c": "            s32 count = file->bufferSize;\n"}
REPL = {}
for tk, t in TESTS.items():
    for perm in itertools.permutations("oec"):
        REPL["%s_%s" % (tk, "".join(perm))] = [(TEST_OLD, t), (REF_OLD, "".join(R[k] for k in perm))]
