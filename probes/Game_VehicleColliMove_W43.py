"""Wave 43: Settle with '#pragma opt_lifetimes off' scoped to it, over the orders of the world,
counter, filter pointer, object and hit list declared at the top (clear flag and node after)."""
import itertools, os
NL = chr(10)
src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "VehicleColliMove.cpp"), encoding="utf-8").read()
F = 'static UnkCopyVector3_800091EC Settle(const Vec3f &position, const Vec3f &direction,' + NL
i0 = src.index(F)
j0 = src.index(NL + '}' + NL, i0) + 3
B = src[i0:j0]
R = [
    ('    void *world = fn_80020D40();' + NL + '    int i;' + NL, '@DECL@    world = fn_80020D40();' + NL),
    ('    const UnkColliMoveFilter_80333AE4 *self = &filter;' + NL + '    void *object;' + NL + '    CollisionResultList *hits;' + NL, '    self = &filter;' + NL),
    ('        bool clear = true;' + NL + '        UnkColliContactNode_800587A0 *node;' + NL, '        clear = true;' + NL),
]
T = B
for o, n in R:
    assert o in T, o
    T = T.replace(o, n, 1)
DECL = {
    "w": '    void *world;' + NL,
    "i": '    int i;' + NL,
    "s": '    const UnkColliMoveFilter_80333AE4 *self;' + NL,
    "o": '    void *object;' + NL,
    "h": '    CollisionResultList *hits;' + NL,
    "c": '    bool clear;' + NL,
    "n": '    UnkColliContactNode_800587A0 *node;' + NL,
}
REPL = {"base": [], "lt_cur": [(B, "#pragma opt_lifetimes off" + NL + B + "#pragma opt_lifetimes reset" + NL)]}
for perm in itertools.permutations("wisoh"):
    order = "".join(perm) + "cn"
    body = T.replace('@DECL@', "".join(DECL[c] for c in order))
    REPL["L" + order] = [(B, "#pragma opt_lifetimes off" + NL + body + "#pragma opt_lifetimes reset" + NL)]
SCORE = ["Settle__FRC5Vec3fRC5Vec3ff"]
