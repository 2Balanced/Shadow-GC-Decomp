"""Wave 52 (R4): fn_8047832C on W52R4c's fb1_s32_l1 (walking copies): the skipped character read
before the string's character; the byte stores' block."""
import os
SCORE = ["fn_8047832C"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_RtCharset_W52R4c.py")).read())
BASE = REPL["fb1_s32_l1"]
(F0, F1), = BASE
C0 = "        s32 c = *str;\n"
I0 = "        if (lbl_805EDE70 == c) {\n            continue;\n        }\n"
assert C0 in F1 and I0 in F1
def v(*pairs):
    f = F1
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    return [(F0, f)]
REPL = {"base": BASE,
    "assign_in_if": v((C0, "        s32 c;\n"), (I0, "        if (lbl_805EDE70 == (c = *str)) {\n            continue;\n        }\n")),
    "assign_in_if_r": v((C0, "        s32 c;\n"), (I0, "        if ((c = *str) == lbl_805EDE70) {\n            continue;\n        }\n")),
    "skip_local": v((C0, "        s8 skip = lbl_805EDE70;\n        s32 c = *str;\n"), (I0, "        if (skip == c) {\n            continue;\n        }\n")),
    "skip_local2": v((C0, "        s32 skip = lbl_805EDE70;\n        s32 c = *str;\n"), (I0, "        if (skip == c) {\n            continue;\n        }\n")),
    "cmp_direct": v((I0, "        if (lbl_805EDE70 == *str) {\n            continue;\n        }\n")),
    "c_char": v((C0, "        char c = *str;\n")),
    "c_s8": v((C0, "        s8 c = *str;\n")),
}
