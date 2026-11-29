# Wave 42: RtFSystDVD read (fn_8047AC10), round 2: the position as a structure for OSReport, the
# clipped size as a 64-bit difference, and the declaration orders of the counters.
import itertools
src = open("src/RenderWare/RtFSystDVD.c", encoding="utf-8").read().replace("\r\n", "\n")
OLD_OS = '            OSReport("File pointer offset not multiple of 32 %d\\n", file->position);'
NEW_OS = '            OSReport("File pointer offset not multiple of 32 %d\\n", *(R5Int64 *)&file->position);'
TYPES = "typedef struct R5Int64 {\n    s64 value;\n} R5Int64;\n\n"
ANCH = "/* Reads from a file on the DVD: whole aligned blocks"
OLD_SZ = "        size = (u32)file->length - (u32)file->position;"
NEW_SZ = "        size = file->length - file->position;"
OLD_DECL = """    s32 retries = 0;
    s32 remaining;
    s32 bufferMisalign;
    s32 fileMisalign;
"""
OLD_SM = """        s32 sizeMisalign = (s32)size % 32;

"""
NEW_SM = """        sizeMisalign = (s32)size % 32;
"""
DECL = {"r": "s32 retries", "m": "s32 remaining", "b": "s32 bufferMisalign", "f": "s32 fileMisalign",
        "s": "s32 sizeMisalign"}
REPL = {}
base = [(ANCH, TYPES + ANCH), (OLD_OS, NEW_OS), (OLD_SZ, NEW_SZ)]
REPL["base"] = base
for perm in itertools.permutations("rmbfs"):
    decls = "".join("    %s;\n" % DECL[k] for k in perm)
    REPL["d_" + "".join(perm)] = base + [(OLD_DECL, decls + "\n    retries = 0;\n"), (OLD_SM, NEW_SM)]
SCORE = ["fn_8047AC10"]
