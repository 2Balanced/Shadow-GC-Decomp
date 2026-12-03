"""Wave 51 (R1): fn_8044DD1C (SR + propagation off, byte run list): locals at function scope in
the order colsim wants (bone, count, i, start, numRuns, id coloured in that order)."""
import itertools
SCORE = ["fn_8044DD1C"]
OLD = """    const u8 *counts = (const u8 *)skin->split.meshRLECount;
    u32 start = (counts[meshIndex * 2] & 0x7F) * 2;
    u32 numRuns = counts[meshIndex * 2 + 1];
    u32 id = 0;
    u8 i;

    for (i = 0; i < numRuns; i++) {
        u8 bone8 = ((u8 *)skin->split.meshRLE)[i * 2 + start];
        u8 count8 = ((u8 *)skin->split.meshRLE)[i * 2 + start + 1];
        u32 bone = bone8;
        u32 count = count8;
        u32 j;

"""
BODY = """    counts = (const u8 *)skin->split.meshRLECount;
    start = (counts[meshIndex * 2] & 0x7F) * 2;
    numRuns = counts[meshIndex * 2 + 1];
    id = 0;

    for (i = 0; i < numRuns; i++) {
        u8 bone8 = ((u8 *)skin->split.meshRLE)[i * 2 + start];
        u8 count8 = ((u8 *)skin->split.meshRLE)[i * 2 + start + 1];
%s
"""
D = {"counts": "    const u8 *counts;\n", "bone": "    u32 bone;\n", "count": "    u32 count;\n", "i": "    u8 i;\n",
     "start": "    u32 start;\n", "numRuns": "    u32 numRuns;\n", "id": "    u32 id;\n", "j": "    u32 j;\n"}
REPL = {}
base = ["bone", "count", "i", "start", "numRuns", "id"]
for cpos in range(0, 7):
    for jpos in (0, 6, 7):
        order = base[:]
        order.insert(cpos, "counts")
        order.insert(min(jpos, len(order)), "j")
        name = "c%d_j%d" % (cpos, jpos)
        decl = "".join(D[x] for x in order)
        REPL[name] = [(OLD, decl + BODY % "        bone = bone8;\n        count = count8;\n")]
REPL["rev"] = [(OLD, "".join(D[x] for x in reversed(["counts"] + base + ["j"])) + BODY % "        bone = bone8;\n        count = count8;\n")]
