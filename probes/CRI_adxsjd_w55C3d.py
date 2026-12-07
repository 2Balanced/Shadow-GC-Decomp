"""Wave 55 (C3): fn_803B67C0 from decapdt1 (pad/decode/takeback inlines): len as a second web."""
import os
SCORE = ["fn_803B67C0"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "build", "pprobe", "decapdt1", "adxsjd.c"), encoding="utf-8").read().replace("\r\n", "\n")
_o = open(os.path.join(_root, "src", "CRI", "adxsjd.c"), encoding="utf-8").read().replace("\r\n", "\n")
BASE = [(_o, _s)]
def sub(pairs):
    t = _s
    for a, b in pairs:
        assert a in t, a
        t = t.replace(a, b)
    return [(_o, t)]
DECL = "    SjChunk ck%s;\n    s32 i;\n    s32 n;\n    s32 m;\n    s32 len;\n\n"
REPL = {"base": BASE}
for nm, (lenv, mv) in {"nl": ("n", "m"), "il": ("i", "m")}.items():
    pairs = []
    for sfx in ["", "2"]:
        pairs.append(("    m = n / 2;\n    len = m * 2;\n    if (len > 0) {\n", "    m = n / 2;\n    %s = m * 2;\n    if (%s > 0) {\n" % (lenv, lenv)))
    REPL[nm] = sub([("    m = n / 2;\n    len = m * 2;\n    if (len > 0) {\n", "    m = n / 2;\n    %s = m * 2;\n    if (%s > 0) {\n" % (lenv, lenv)),
                    (", 0, len, &ck);\n            memset(ck.data, 0, len);", ", 0, %s, &ck);\n            memset(ck.data, 0, %s);" % (lenv, lenv)),
                    (", 1, len, &ck2);", ", 1, %s, &ck2);" % lenv),
                    (DECL % "", DECL.replace("    s32 len;\n", "") % ""), (DECL % "2", DECL.replace("    s32 len;\n", "") % "2")])
