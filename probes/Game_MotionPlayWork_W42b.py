"""Wave 42: the const lever on the parameters of the register-only open functions (fn_80416198,
fn_8041A83C, fn_8041BE30, fn_8041DBD4, fn_8041ED8C): each pointer parameter declared const, with a
non-const local of the old name made from it (the const-ness that counts is the declaration's)."""
import os as _os, re as _re
_SRC = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "src", "Game", "MotionPlayWork.cpp"), encoding="utf-8").read()
SCORE = ["fn_80416198", "fn_8041A83C", "fn_8041BE30", "fn_8041DBD4", "fn_8041ED8C"]
def constify(src, fn, ptype, pname):
    # definition
    i = src.index('extern "C" ')
    pat = 'extern "C" '
    k = src.index(fn + "(", src.index(pat + "void " + fn + "(") if (pat + "void " + fn + "(") in src else src.index(pat + "int " + fn + "("))
    head_end = src.index("{", k)
    head = src[k:head_end]
    new_head = head.replace(ptype + " *" + pname, "const " + ptype + " *" + pname + "_c", 1)
    assert new_head != head, (fn, pname)
    body_start = head_end + 1
    src = src[:k] + new_head + "{\n    " + ptype + " *" + pname + " = (" + ptype + " *)" + pname + "_c;" + src[body_start:]
    # prototype (first declaration ending with ');' before the definition)
    m = _re.search(r"\n(void|int) " + fn + r"\(([^;]*)\);", src)
    if m and m.start() < k:
        proto = m.group(0)
        np = proto.replace(ptype + " *" + pname, "const " + ptype + " *" + pname, 1)
        src = src.replace(proto, np, 1)
    return src
REPL = {"base": []}
cases = [
  ("fn_80416198", "MotionPlayWork", "work"),
  ("fn_8041A83C", "MotionPlayWork", "work"),
  ("fn_8041A83C", "MotionModel", "model"),
  ("fn_8041BE30", "MotionPlayWork", "work"),
  ("fn_8041BE30", "MotionBlend", "blends"),
  ("fn_8041BE30", "MotionBody", "body"),
  ("fn_8041DBD4", "void", "data"),
  ("fn_8041ED8C", "void", "data"),
]
for fn, t, p in cases:
    try:
        s = constify(_SRC, fn, t, p)
    except Exception as e:
        continue
    if t == "void":
        s = s.replace("channel->m_function = " + fn + ";", "channel->m_function = (void (*)(void *))" + fn + ";")
    REPL["c_%s_%s" % (fn[-4:], p)] = [(_SRC, s)]
