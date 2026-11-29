"""Wave 42: fn_80030E08 (cylinder against cylinder): the const lever on its parameters - retail
loads the cylinders' sizes between the stores of the third column, as through pointers to const."""
import os as _os
SCORE = ["fn_80030E08"]
_SRC = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "src", "Game", "RangeCylinder.cpp"), encoding="utf-8").read()
_S = _SRC.index('extern "C" bool fn_80030E08(RangeBase *self, RangeBase *other) {\n    RangeCylinder *a')
_E = _SRC.index("\n}\n", _S) + 3
BODY = _SRC[_S:_E]
DECL = 'extern "C" bool fn_80030E08(RangeBase *self, RangeBase *other);\n'
TAB = "static HitFn s_hitTable[] = {fn_800325D8, fn_80031EEC, fn_800315C4, fn_80030E08};"
TAB2 = "static HitFn s_hitTable[] = {fn_800325D8, fn_80031EEC, fn_800315C4, (HitFn)fn_80030E08};"
def v(cs, co):
    b = BODY
    sig_self = "const RangeBase *self" if cs else "RangeBase *self"
    sig_other = "const RangeBase *other" if co else "RangeBase *other"
    b = b.replace('extern "C" bool fn_80030E08(RangeBase *self, RangeBase *other) {',
                  'extern "C" bool fn_80030E08(%s, %s) {' % (sig_self, sig_other))
    if cs:
        b = b.replace("    RangeCylinder *a = static_cast<RangeCylinder *>(self);", "    const RangeCylinder *a = static_cast<const RangeCylinder *>(self);")
    if co:
        b = b.replace("    RangeCylinder *b = static_cast<RangeCylinder *>(other);", "    const RangeCylinder *b = static_cast<const RangeCylinder *>(other);")
    b = b.replace("fn_80029118(a, b)", "fn_80029118(const_cast<RangeCylinder *>(a), const_cast<RangeCylinder *>(b))")
    b = b.replace("b->GetMatrix()", "const_cast<RangeCylinder *>(b)->GetMatrix()")
    d = 'extern "C" bool fn_80030E08(%s, %s);\n' % (sig_self, sig_other)
    return [(DECL, d), (TAB, TAB2), (BODY, b)]
REPL = {
  "base": [],
  "c_both": v(True, True),
  "c_self": v(True, False),
  "c_other": v(False, True),
}
def v2():
    b = BODY.replace('extern "C" bool fn_80030E08(RangeBase *self, RangeBase *other) {',
                     'extern "C" bool fn_80030E08(const RangeBase *self, const RangeBase *other) {')
    b = b.replace("    RangeCylinder *a = static_cast<RangeCylinder *>(self);", "    RangeCylinder *a = (RangeCylinder *)self;")
    b = b.replace("    RangeCylinder *b = static_cast<RangeCylinder *>(other);", "    RangeCylinder *b = (RangeCylinder *)other;")
    d = 'extern "C" bool fn_80030E08(const RangeBase *self, const RangeBase *other);\n'
    return [(DECL, d), (TAB, TAB2), (BODY, b)]
REPL["c_params_only"] = v2()
_S2 = _SRC.index('extern "C" bool fn_800315C4(RangeBase *self, RangeBase *other) {')
_E2 = _SRC.index("\n}\n", _S2) + 3
BODY2 = _SRC[_S2:_E2]
DECL2 = 'extern "C" bool fn_800315C4(RangeBase *self, RangeBase *other);\n'
TAB3 = "static HitFn s_hitTable[] = {fn_800325D8, fn_80031EEC, (HitFn)fn_800315C4, fn_80030E08};"
def v3(cs, co):
    b = BODY2.replace('extern "C" bool fn_800315C4(RangeBase *self, RangeBase *other) {',
                      'extern "C" bool fn_800315C4(%s *self, %s *other) {' % ("const RangeBase" if cs else "RangeBase", "const RangeBase" if co else "RangeBase"))
    import re as _re
    b = _re.sub(r"static_cast<(Range\w+) \*>\(self\)", r"(\1 *)self", b)
    b = _re.sub(r"static_cast<(Range\w+) \*>\(other\)", r"(\1 *)other", b)
    d = 'extern "C" bool fn_800315C4(%s *self, %s *other);\n' % ("const RangeBase" if cs else "RangeBase", "const RangeBase" if co else "RangeBase")
    return [(DECL2, d), (TAB, TAB3), (BODY2, b)]
REPL["cap_both"] = v3(True, True)
REPL["cap_self"] = v3(True, False)
REPL["cap_other"] = v3(False, True)
SCORE = ["fn_80030E08", "fn_800315C4"]
