# Wave 42: RtFSystDVD read (fn_8047AC10), round 3: on top of W42b's d_mrbfs, the async branch's
# shared `return size`, 64-bit refill bounds, and the misalignment updates in two statements.
import itertools
exec(open("probes/RenderWare_RtFSystDVD_W42b.py").read())
BASE = [p for p in REPL["d_mrbfs"]]
OLD_ASYNC_END = """            if (remaining > 0) {
                return 0;
            }
            return size;
        }
        OSReport("Unaligned async read failed\\n");
        if (bufferMisalign != 0) {
            OSReport("Buffer offset not multiple of 32 %p\\n", buffer);
        }
        if (fileMisalign != 0) {
            OSReport("File pointer offset not multiple of 32 %d\\n", *(R5Int64 *)&file->position);
        }
        if (sizeMisalign != 0) {
            OSReport("Num bytes to read not multiple of 32 %d\\n", remaining);
        }
        return 0;
    }"""
NEW_ASYNC_END = """            if (remaining > 0) {
                return 0;
            }
        } else {
            OSReport("Unaligned async read failed\\n");
            if (bufferMisalign != 0) {
                OSReport("Buffer offset not multiple of 32 %p\\n", buffer);
            }
            if (fileMisalign != 0) {
                OSReport("File pointer offset not multiple of 32 %d\\n", *(R5Int64 *)&file->position);
            }
            if (sizeMisalign != 0) {
                OSReport("Num bytes to read not multiple of 32 %d\\n", remaining);
            }
            return 0;
        }
        return size;
    }"""
OLD_REFILL = """            s32 offset = (u32)file->position - fileMisalign;
            s32 end = ((u32)file->length + 31) & ~31;"""
NEW_REFILL = """            s32 offset = file->position - fileMisalign;
            s32 end = (file->length + 31) & ~31;"""
OLD_MIS1 = "            bufferMisalign = (bufferMisalign + count) % 32;"
NEW_MIS1 = "            bufferMisalign += count;\n            bufferMisalign %= 32;"
OLD_MIS2 = "            fileMisalign = (fileMisalign + count) % 32;"
NEW_MIS2 = "            fileMisalign += count;\n            fileMisalign %= 32;"
OPTS = {"a": [(OLD_ASYNC_END, NEW_ASYNC_END)], "r": [(OLD_REFILL, NEW_REFILL)],
        "m": [(OLD_MIS1, NEW_MIS1), (OLD_MIS2, NEW_MIS2)]}
REPL = {}
for n in range(4):
    for combo in itertools.combinations("arm", n):
        rep = list(BASE)
        for c in combo:
            rep += OPTS[c]
        REPL["c_" + ("".join(combo) or "none")] = rep
SCORE = ["fn_8047AC10"]
# all declaration orders on top of c_arm
ARM = OPTS["a"] + OPTS["r"] + OPTS["m"]
for perm in itertools.permutations("rmbfs"):
    decls = "".join("    %s;\n" % DECL[k] for k in perm)
    REPL["arm_" + "".join(perm)] = base + [(OLD_DECL, decls + "\n    retries = 0;\n"), (OLD_SM, NEW_SM)] + ARM
