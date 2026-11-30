"""Wave 43: fn_80415530 (float registers only). The float parameter's place among the pointer ones
(the EABI passes it in f1 wherever it stands; Coaster's call showed that the declared order is the
order the compiler works in)."""
SCORE = ["fn_80415530"]
D1 = "void fn_80415530(float *value, float *slope, const HalfKey *prev, const HalfKey *next, float time);"
DEF = """extern "C" void fn_80415530(float *value, float *slope, const HalfKey *prev, const HalfKey *next,
                            float time) {"""
AS = "    lbl_805E12C0.m_valueAndSlope = fn_80415530;"
def order(params):
    return [(D1, "void fn_80415530(%s);" % params),
            (DEF, 'extern "C" void fn_80415530(%s) {' % params),
            (AS, "    lbl_805E12C0.m_valueAndSlope = (HalfKeyEvalBothFn)fn_80415530;")]
REPL = {
    "base": [],
    "time_first": order("float time, float *value, float *slope, const HalfKey *prev, const HalfKey *next"),
    "time_2": order("float *value, float time, float *slope, const HalfKey *prev, const HalfKey *next"),
    "time_3": order("float *value, float *slope, float time, const HalfKey *prev, const HalfKey *next"),
    "time_4": order("float *value, float *slope, const HalfKey *prev, float time, const HalfKey *next"),
}
