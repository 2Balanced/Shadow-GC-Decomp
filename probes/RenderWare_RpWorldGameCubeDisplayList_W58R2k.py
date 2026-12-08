"""Wave 58 (R2): @N count of the matching W58R2j 'sdnvt' source without fn_8046D8C8 (@579, retail @566):
number-only spellings that keep the code: each `for` as `while`, the no-split copy's forms.
Results (code identical, 0 rows): each single loop as `while` @578 (-1), all seven @572 (-7).
build/t/m0_nod8.c (scratch, not kept) is the W58R2j 'sdnvt' source with fn_8046D8C8 and CLOSE_STRIP removed.
"""
import re
SCORE = ["fn_8046DA24", "fn_8046E3E0", "fn_8046E594"]
src = open("build/t/m0_nod8.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def to_while(s, nth):
    """the nth `for (a; c; inc) {` (0-based) as `a; while (c) { ... inc; }` (body closed by matching brace)"""
    ms = list(re.finditer(r"^( *)for \(([^;]*); ([^;]*); ([^)]*)\) \{\n", s, re.M))
    m = ms[nth]
    ind, init, cond, inc = m.groups()
    # find the closing brace at the same indentation
    end = s.index("\n" + ind + "}\n", m.end())
    body = s[m.end():end + 1]
    inits = "".join("%s%s;\n" % (ind, x.strip()) for x in init.split(","))
    incs = "".join("%s    %s;\n" % (ind, x.strip()) for x in inc.split(","))
    return s[:m.start()] + inits + "%swhile (%s) {\n" % (ind, cond) + body + incs + ind + "}\n" + s[end + len(ind) + 3:]
REPL = {"base": [(orig, src)]}
for k in range(7):
    REPL["w%d" % k] = [(orig, to_while(src, k))]
s = src
for k in range(7):
    s = to_while(s, 0)
REPL["wall"] = [(orig, s)]
