"""Wave 47 (r3): fn_8047AC10 on W47j s32_bytes: the end and offset through inline helpers."""
import importlib.util, os, itertools
SCORE = ["fn_8047AC10"]
_d = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("j", os.path.join(_d, "RenderWare_RtFSystDVD_W47j.py")); J = importlib.util.module_from_spec(s); s.loader.exec_module(J)
BASE = J.REPL["s32_bytes"]
ANCH = J.ANCH
E0 = "            s32 end = (file->length + 31) & ~31;\n"
O0 = "            s32 offset = file->position - fileMisalign;\n"
H = {
 "r64": ("static inline s32 DVDFileRoundUp(s64 n) { return (n + 31) & ~31; }\n", E0, "            s32 end = DVDFileRoundUp(file->length);\n"),
 "rf": ("static inline s32 DVDFileEnd(RtFile *file) { return (file->length + 31) & ~31; }\n", E0, "            s32 end = DVDFileEnd(file);\n"),
 "r64b": ("static inline s64 DVDFileRoundUp(s64 n) { return (n + 31) & ~31; }\n", E0, "            s32 end = DVDFileRoundUp(file->length);\n"),
 "of": ("static inline s32 DVDFileOffset(RtFile *file, s32 misalign) { return file->position - misalign; }\n", O0, "            s32 offset = DVDFileOffset(file, fileMisalign);\n"),
 "len": ("static inline s64 DVDFileLength(RtFile *file) { return file->length; }\n", E0, "            s32 end = (DVDFileLength(file) + 31) & ~31;\n"),
}
REPL = {}
for n in (1, 2):
    for combo in itertools.combinations(H, n):
        olds = [H[k][1] for k in combo]
        if len(set(olds)) < len(olds): continue
        r = []
        for a, b in BASE:
            if a == ANCH:
                b = "".join(H[k][0] for k in combo) + b
            for k in combo:
                b = b.replace(H[k][1], H[k][2])
            r.append((a, b))
        REPL["+".join(combo)] = r
