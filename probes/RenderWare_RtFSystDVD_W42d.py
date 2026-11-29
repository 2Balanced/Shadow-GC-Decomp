# Wave 42: RtFSystDVD read (fn_8047AC10), round 4: one function-level `count` for the size's
# misalignment and the byte counts of the sync loop (retail keeps them all in r29).
import itertools
src = open("src/RenderWare/RtFSystDVD.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index("u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {")
b = src.index("\n}\n", a) + 3
OLD = src[a:b]
NEW = OLD.replace("    s32 sizeMisalign;\n", "    s32 count;\n").replace("sizeMisalign", "count")
NEW = NEW.replace("            s32 count = fn_8047A978(", "            count = fn_8047A978(")
NEW = NEW.replace("            s32 count = file->bufferSize - file->bufferPos;\n\n", "            count = file->bufferSize - file->bufferPos;\n")
NEW = NEW.replace("            s32 count = file->bufferSize;\n\n", "\n            count = file->bufferSize;\n")
DECL_OLD = "    s32 remaining;\n    s32 retries;\n    s32 bufferMisalign;\n    s32 fileMisalign;\n    s32 count;\n"
DECL = {"m": "    s32 remaining;\n", "r": "    s32 retries;\n", "b": "    s32 bufferMisalign;\n",
        "f": "    s32 fileMisalign;\n", "c": "    s32 count;\n"}
REPL = {}
for perm in itertools.permutations("mrbfc"):
    REPL["one_" + "".join(perm)] = [(OLD, NEW.replace(DECL_OLD, "".join(DECL[k] for k in perm)))]
SCORE = ["fn_8047AC10"]
