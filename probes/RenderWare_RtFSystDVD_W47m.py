"""Wave 47 (r3): fn_8047AC10 on W47j s32_bytes: the rounded end as a 64-bit value kept to its use."""
import importlib.util, os
SCORE = ["fn_8047AC10"]
_d = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("j", os.path.join(_d, "RenderWare_RtFSystDVD_W47j.py")); J = importlib.util.module_from_spec(s); s.loader.exec_module(J)
BASE = J.REPL["s32_bytes"]
E0 = "            s32 end = (file->length + 31) & ~31;\n"
C0 = "            if (end < bytes + offset) {\n                bytes = end - offset;\n"
V = {
 "s64": ("            s64 end = (file->length + 31) & ~31;\n", "            if ((s32)end < bytes + offset) {\n                bytes = (s32)end - offset;\n"),
 "s64b": ("            s64 end = (file->length + 31) & ~31;\n", "            if (end < bytes + offset) {\n                bytes = end - offset;\n"),
 "mask": ("            s32 end = (file->length + 31) & 0xFFFFFFE0;\n", C0),
 "mask64": ("            s32 end = (file->length + 31) & 0xFFFFFFFFFFFFFFE0LL;\n", C0),
 "u64": ("            s32 end = ((u64)file->length + 31) & ~31;\n", C0),
 "div": ("            s32 end = (file->length + 31) / 32 * 32;\n", C0),
 "sep": ("            s32 end;\n", C0),
}
REPL = {}
for k, (e, c) in V.items():
    r = []
    for a, b in BASE:
        b = b.replace(E0, e).replace(C0, c)
        if k == "sep":
            b = b.replace("            bytes = DVDFileBufferSize(file);\n", "            end = (file->length + 31) & ~31;\n            bytes = DVDFileBufferSize(file);\n")
        r.append((a, b))
    REPL[k] = r
