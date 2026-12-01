"""Wave 47 (r3): fn_8047AC10 on W47j s32_bytes (1 row: the dead `adde` takes r3 for retail's r4):
spellings of the rounded end."""
import importlib.util, os
SCORE = ["fn_8047AC10"]
_d = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("j", os.path.join(_d, "RenderWare_RtFSystDVD_W47j.py")); J = importlib.util.module_from_spec(s); s.loader.exec_module(J)
BASE = J.REPL["s32_bytes"]
E0 = "            s32 end = (file->length + 31) & ~31;\n"
SP = {
 "neg32": "(file->length + 31) & -32",
 "swap": "~31 & (file->length + 31)",
 "swapadd": "(31 + file->length) & ~31",
 "ll": "(file->length + 31) & ~31LL",
 "llswap": "~31LL & (file->length + 31)",
 "cast": "(s32)(file->length + 31) & ~31",
 "cast2": "(s32)((file->length + 31) & ~31)",
 "s64c": "(file->length + (s64)31) & ~(s64)31",
 "u": "(file->length + 31) & ~31U",
 "uswap": "~31U & (file->length + 31)",
 "neg32swap": "-32 & (file->length + 31)",
}
REPL = {}
for k, e in SP.items():
    REPL[k] = [(a, b.replace(E0, "            s32 end = %s;\n" % e)) for a, b in BASE]
    REPL[k + "_tmp"] = [(a, b.replace(E0, "            s64 len = file->length + 31;\n            s32 end = %s;\n" % e.replace("(file->length + 31)", "len").replace("(31 + file->length)", "len"))) for a, b in BASE]
