# Wave 43: the DVD read (fn_8047AC10), from the wave 43 source (one byte count, the size's
# misalignment local to the asynchronous block, the bare asynchronous test): the loop-top test with
# the position in a local and the length read in the test, x the refill bounds' order.
import itertools, os
SCORE = ["fn_8047AC10"]
LOOP_OLD = """        s64 position;
        s64 length;

        fn_80377BC0();
        position = file->position;
        length = file->length;
        if (position < 0 || !(position < length)) {"""
TESTS = {
 "q1": """        s64 position;

        fn_80377BC0();
        position = file->position;
        if (position < 0 || !(position < file->length)) {""",
 "q2": """        s64 position;

        fn_80377BC0();
        position = file->position;
        if (position < 0 || position >= file->length) {""",
 "q3": """        s64 position;
        s64 length;

        fn_80377BC0();
        position = file->position;
        length = file->length;
        if (position < 0 || !(position < length)) {""",
 "q4": """        fn_80377BC0();
        if (file->position < 0 || !(file->position < file->length)) {""",
}
REF_OLD = """            s32 offset = file->position - fileMisalign;
            s32 end = (file->length + 31) & ~31;
            s32 count = file->bufferSize;
"""
RR = {"o": "            s32 offset = file->position - fileMisalign;\n",
      "e": "            s32 end = (file->length + 31) & ~31;\n",
      "c": "            s32 count = file->bufferSize;\n"}
RRP = dict(RR)
RRP["o"] = "            s32 offset = position - fileMisalign;\n"
REPL = {}
for tk, t in TESTS.items():
    for rperm in itertools.permutations("oec"):
        for rk, rr in {"f": RR, "p": RRP}.items():
            if rk == "p" and tk == "q4":
                continue
            REPL["%s_%s_%s" % (tk, "".join(rperm), rk)] = [(LOOP_OLD, t), (REF_OLD, "".join(rr[k] for k in rperm))]
