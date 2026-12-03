"""Wave 51 (R1): fn_8044DD1C: forms of the run read (u8 temporaries or not, at function scope or
in the block) with every position of j and the bytes among the function-scope locals."""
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
HEAD = """    counts = (const u8 *)skin->split.meshRLECount;
    start = (counts[meshIndex * 2] & 0x7F) * 2;
    numRuns = counts[meshIndex * 2 + 1];
    id = 0;

    for (i = 0; i < numRuns; i++) {
"""
D = {"counts": "    const u8 *counts;\n", "bone": "    u32 bone;\n", "count": "    u32 count;\n", "i": "    u8 i;\n",
     "start": "    u32 start;\n", "numRuns": "    u32 numRuns;\n", "id": "    u32 id;\n", "j": "    u32 j;\n",
     "bone8": "    u8 bone8;\n", "count8": "    u8 count8;\n"}
REPL = {}
base = ["bone", "count", "i", "start", "numRuns", "id", "counts"]
RD = "        bone = ((u8 *)skin->split.meshRLE)[i * 2 + start];\n        count = ((u8 *)skin->split.meshRLE)[i * 2 + start + 1];\n"
RD8 = "        bone8 = ((u8 *)skin->split.meshRLE)[i * 2 + start];\n        count8 = ((u8 *)skin->split.meshRLE)[i * 2 + start + 1];\n        bone = bone8;\n        count = count8;\n"
for jpos in range(0, 8):
    order = base[:]
    order.insert(jpos, "j")
    REPL["a_j%d" % jpos] = [(OLD, "".join(D[x] for x in order) + HEAD + RD + "\n")]
    for p8 in range(0, 9):
        o2 = order[:]
        o2.insert(p8, "count8")
        o2.insert(p8, "bone8")
        REPL["f8_j%d_b%d" % (jpos, p8)] = [(OLD, "".join(D[x] for x in o2) + HEAD + RD8 + "\n")]
        o3 = order[:]
        o3.insert(p8, "bone8")
        o3.insert(p8, "count8")
        REPL["f8r_j%d_b%d" % (jpos, p8)] = [(OLD, "".join(D[x] for x in o3) + HEAD + RD8 + "\n")]
