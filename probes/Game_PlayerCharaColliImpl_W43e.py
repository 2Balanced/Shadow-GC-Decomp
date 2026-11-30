"""Wave 43: fn_80098224 (retail: i r30, AcceptHit's address r28, self r27) - declaration orders,
with and without `#pragma opt_lifetimes off` / `opt_propagation off`."""
import itertools
SCORE = ["fn_80098224"]
_src = open("src/Game/PlayerCharaColliImpl.cpp", encoding="utf-8").read()
_F = 'extern "C" UnkCopyVector3_800091EC fn_80098224(boost::shared_ptr<PlayerBase> *player,'
_s = _src.index(_F)
_e = _src.index("\n}\n", _s) + 3
FN = _src[_s:_e]
SELF = "    const UnkPlayerColliFilter_80097E74 *self = &filter;\n"
LOOP = "    for (int i = 3; i > 0; i--) {\n"
assert SELF in FN and LOOP in FN
REPL = {}
def wrap(fn, p):
    if not p:
        return fn
    return "#pragma %s off\n" % p + fn + "#pragma %s reset\n" % p
bodies = {
    "cur": FN,
    "i_top": FN.replace(LOOP, "    for (i = 3; i > 0; i--) {\n").replace("    void *world = fn_80020D40();\n", "    int i;\n    void *world = fn_80020D40();\n"),
    "i_before_self": FN.replace(LOOP, "    for (i = 3; i > 0; i--) {\n").replace(SELF, "    int i;\n" + SELF),
    "i_after_self": FN.replace(LOOP, "    for (i = 3; i > 0; i--) {\n").replace(SELF, SELF + "    int i;\n"),
    "self_top": FN.replace(SELF, "    self = &filter;\n").replace("    void *world = fn_80020D40();\n", "    const UnkPlayerColliFilter_80097E74 *self;\n    void *world = fn_80020D40();\n"),
    "nself": FN.replace(SELF, "").replace(", AcceptHit, self, &list)", ", AcceptHit, &filter, &list)").replace(", AcceptHit, self)", ", AcceptHit, &filter)"),
}
for (bn, b), p in itertools.product(bodies.items(), ("", "opt_lifetimes", "opt_propagation")):
    REPL[bn + ("_" + p if p else "")] = [(FN, wrap(b, p))]
