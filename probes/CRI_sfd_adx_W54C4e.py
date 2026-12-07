SCORE = ["fn_803EE504"]
R = "static inline s32 SfdAdxR(s32 r) {\n    return r;\n}\n\n"
A = "static inline SfdAdxInfo *SfdAdxGetInfo("
SITES = [
 "fn_803EF2A0(hn, out) != 1", "fn_803EF2A0(hn, in) == 1", "fn_803C1EE8(hn->work->adxt) == 3",
 "st2 = fn_803C132C(adxt);", "fn_803FC0D8(hn, 0x1A) == 0", "fn_803EF280(hn, hn->x200c) == 1 && len == 0",
 "ret = fn_803EF558(hn, hn->x200c, n);", "st = fn_803C1EE8(adxt);", "fn_803FC0D8(hn, 6) == 0", "fn_803EF280(hn, hn->x2010) == 1)",
 "err = fn_803EF8B8(hn, hn->x200c, &info);", "s32 v = fn_803FC0D8(hn, 0x1B);",
]
import re
REPL = {"base": []}
for i, s in enumerate(SITES):
    m = re.search(r"(fn_[0-9A-F]+\([^;]*?\))", s)
    call = m.group(1)
    # balance parens
    depth = 0
    for j, ch in enumerate(s[m.start():]):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                call = s[m.start():m.start() + j + 1]
                break
    new = s.replace(call, "SfdAdxR(%s)" % call, 1)
    REPL["s%d" % i] = [(A, R + A), (s, new)]
