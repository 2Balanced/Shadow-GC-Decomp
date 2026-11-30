# Wave 43: the DVD read (fn_8047AC10): one variable for the size's misalignment and the bytes taken
# from the buffer, in every declaration order of the function's locals.
import itertools, os
SCORE = ["fn_8047AC10"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtFSystDVD.c"), encoding="utf-8").read()
HEAD = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
_a = _src.index(HEAD)
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
DECLS_OLD = """    s32 remaining;
    s32 retries;
    s32 bufferMisalign;
    s32 fileMisalign;
    s32 sizeMisalign;
"""
D = {"r": "    s32 remaining;\n", "t": "    s32 retries;\n", "b": "    s32 bufferMisalign;\n",
     "f": "    s32 fileMisalign;\n", "n": "    s32 n;\n"}
BODY = OLD.replace(DECLS_OLD, "@DECLS@").replace("sizeMisalign", "n")
BODY = BODY.replace("""        } else if (file->bufferValid == 1) {
            s32 count = file->bufferSize - file->bufferPos;

            if (remaining < count) {
                count = remaining;
            }
            memcpy(buffer, file->buffer + file->bufferPos, count);
            bufferMisalign += count;
            bufferMisalign %= 32;
            file->bufferPos += count;
            if (file->bufferPos >= file->bufferSize) {
                file->bufferValid = 0;
                file->bufferPos = 0;
            }
            file->position += count;
            fileMisalign += count;
            fileMisalign %= 32;
            remaining -= count;
            buffer = (u8 *)buffer + count;""", """        } else if (file->bufferValid == 1) {
            n = file->bufferSize - file->bufferPos;
            if (remaining < n) {
                n = remaining;
            }
            memcpy(buffer, file->buffer + file->bufferPos, n);
            bufferMisalign += n;
            bufferMisalign %= 32;
            file->bufferPos += n;
            if (file->bufferPos >= file->bufferSize) {
                file->bufferValid = 0;
                file->bufferPos = 0;
            }
            file->position += n;
            fileMisalign += n;
            fileMisalign %= 32;
            remaining -= n;
            buffer = (u8 *)buffer + n;""")
assert "n = file->bufferSize - file->bufferPos" in BODY
REPL = {"asis": []}
for perm in itertools.permutations("rtbfn"):
    REPL["one_" + "".join(perm)] = [(OLD, BODY.replace("@DECLS@", "".join(D[k] for k in perm)))]
# with the bare asynchronous test as well
A_OLD = "        } else if (file->field_0x18 != 0) {"
A_NEW = "        } else if (file->field_0x18) {"
for perm in itertools.permutations("rtbfn"):
    REPL["onebare_" + "".join(perm)] = [(OLD, BODY.replace("@DECLS@", "".join(D[k] for k in perm)).replace(A_OLD, A_NEW))]
# types of the remaining count and of the shared byte count
for rt in ("s32", "u32"):
    for nt in ("s32", "u32"):
        D2 = dict(D)
        D2["r"] = "    %s remaining;\n" % rt
        D2["n"] = "    %s n;\n" % nt
        for perm in ("rtbfn", "rnbft", "nrbft"):
            REPL["ty_%s%s_%s" % (rt[0], nt[0], perm)] = [(OLD, BODY.replace("@DECLS@", "".join(D2[k] for k in perm)).replace(A_OLD, A_NEW))]
# the size's misalignment local to the asynchronous block, the buffered count at function scope
BODY2 = BODY.replace("""    if (file->field_0x18 != 0) {
        n = (s32)size % 32;""", """    if (file->field_0x18 != 0) {
        s32 sizeMisalign = (s32)size % 32;
""").replace("n == 0) {\n            while", "sizeMisalign == 0) {\n            while").replace("if (n != 0) {\n                OSReport", "if (sizeMisalign != 0) {\n                OSReport")
assert "s32 sizeMisalign = (s32)size % 32;" in BODY2, "b2"
for perm in itertools.permutations("rtbfn"):
    REPL["blk_" + "".join(perm)] = [(OLD, BODY2.replace("@DECLS@", "".join(D[k] for k in perm)).replace(A_OLD, A_NEW))]
# blk_rnbft with the refill bounds' order and the position test's spellings
REF_OLD = """            s32 offset = file->position - fileMisalign;
            s32 end = (file->length + 31) & ~31;
            s32 count = file->bufferSize;
"""
RR = {"o": "            s32 offset = file->position - fileMisalign;\n",
      "e": "            s32 end = (file->length + 31) & ~31;\n",
      "c": "            s32 count = file->bufferSize;\n"}
TEST_OLD = "        if (file->position < 0 || !(file->position < file->length)) {"
TESTS = {
    "a": TEST_OLD,
    "b": "        if (file->position < 0 || file->position >= file->length) {",
    "c": "        if (!(file->position >= 0 && file->position < file->length)) {",
    "d": "        if (0 > file->position || file->length <= file->position) {",
}
BV_OLD = "        } else if (file->bufferValid == 1) {"
BVS = {"eq": BV_OLD, "rev": "        } else if (1 == file->bufferValid) {"}
B3 = BODY2.replace("@DECLS@", "".join(D[k] for k in "rnbft")).replace(A_OLD, A_NEW)
for rperm in itertools.permutations("oec"):
    for tk, t in TESTS.items():
        for bk, bv in BVS.items():
            REPL["fin_%s_%s_%s" % ("".join(rperm), tk, bk)] = [(OLD, B3.replace(REF_OLD, "".join(RR[k] for k in rperm)).replace(TEST_OLD, t).replace(BV_OLD, bv))]
# the position read into a local for the test
LOOP_OLD = """    while (remaining > 0 && retries < 1) {
        fn_80377BC0();
        if (file->position < 0 || !(file->position < file->length)) {
            return 0;
        }"""
LOOPS = {
 "p1": """    while (remaining > 0 && retries < 1) {
        s64 position;

        fn_80377BC0();
        position = file->position;
        if (position < 0 || !(position < file->length)) {
            return 0;
        }""",
 "p2": """    while (remaining > 0 && retries < 1) {
        s64 position;
        s64 length;

        fn_80377BC0();
        position = file->position;
        length = file->length;
        if (position < 0 || !(position < length)) {
            return 0;
        }""",
 "p3": """    while (remaining > 0 && retries < 1) {
        fn_80377BC0();
        if (!(file->position >= 0) || !(file->position < file->length)) {
            return 0;
        }""",
 "p4": """    while (remaining > 0 && retries < 1) {
        fn_80377BC0();
        if (!(0 <= file->position && file->position < file->length)) {
            return 0;
        }""",
}
for rperm in ("coe", "eoc", "oec"):
    for lk, lp in LOOPS.items():
        REPL["pos_%s_%s" % (rperm, lk)] = [(OLD, B3.replace(REF_OLD, "".join(RR[k] for k in rperm)).replace(LOOP_OLD, lp))]
# position/length locals, used by the refill too
LP = {
 "pl": ("        s64 position;\n        s64 length;\n", "        position = file->position;\n        length = file->length;\n"),
 "lp": ("        s64 length;\n        s64 position;\n", "        position = file->position;\n        length = file->length;\n"),
 "pl2": ("        s64 position;\n        s64 length;\n", "        length = file->length;\n        position = file->position;\n"),
 "lp2": ("        s64 length;\n        s64 position;\n", "        length = file->length;\n        position = file->position;\n"),
}
RR2 = {"o": "            s32 offset = position - fileMisalign;\n",
       "e": "            s32 end = (length + 31) & ~31;\n",
       "c": "            s32 count = file->bufferSize;\n"}
for lk, (dcl, asg) in LP.items():
    lp = """    while (remaining > 0 && retries < 1) {
""" + dcl + """
        fn_80377BC0();
""" + asg + """        if (position < 0 || !(position < length)) {
            return 0;
        }"""
    for rperm in ("coe", "eoc", "oec", "oce", "eco", "ceo"):
        for use in ("f", "l"):
            rr = RR if use == "f" else RR2
            REPL["pl_%s_%s_%s" % (lk, rperm, use)] = [(OLD, B3.replace(REF_OLD, "".join(rr[k] for k in rperm)).replace(LOOP_OLD, lp))]
