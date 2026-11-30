r'''RenderWare/RpClump.c (wave 43): optimizer pragmas around one function at a time.'''
# the pragma pairs tried around each function, one function at a time
import os
PRAGMAS = {
    "life": ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n"),
    "cse": ("#pragma opt_common_subs off\n", "#pragma opt_common_subs reset\n"),
    "licm": ("#pragma opt_loop_invariants off\n", "#pragma opt_loop_invariants reset\n"),
    "pa": ("#pragma opt_pointer_analysis on\n", "#pragma opt_pointer_analysis reset\n"),
    "prop": ("#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"),
    "dead": ("#pragma opt_dead_assignments off\n", "#pragma opt_dead_assignments reset\n"),
    "sr": ("#pragma opt_strength_reduction off\n", "#pragma opt_strength_reduction reset\n"),
    "unroll": ("#pragma opt_unroll_loops off\n", "#pragma opt_unroll_loops reset\n"),
    "sched": ("#pragma scheduling off\n", "#pragma scheduling reset\n"),
    "peep": ("#pragma peephole off\n", "#pragma peephole reset\n"),
    "life_cse": ("#pragma opt_lifetimes off\n#pragma opt_common_subs off\n", "#pragma opt_common_subs reset\n#pragma opt_lifetimes reset\n"),
}
def make(unit, funcs):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", unit + ".c")
    src = open(path, encoding="utf-8").read()
    repl = {}
    for sym, anchor in funcs.items():
        a = src.index(anchor)
        # the function ends at the first line that is exactly "}" after the anchor
        b = src.index("\n}\n", a) + 3
        body = src[a:b]
        for name, (pre, post) in PRAGMAS.items():
            repl["%s_%s" % (sym[-6:], name)] = [(body, pre + body + post)]
    return repl

FUNCS = {
    "fn_80456560": "inline void fn_80456560(u8 *object) {",
    "fn_804566D0": "u32 *fn_804566D0(u8 *object) {",
    "fn_80457090": "u32 fn_80457090(u32 *object) {",
    "fn_80457468": "inline u32 fn_80457468(u32 *node) {",
}
REPL = make("RenderWare/RpClump", FUNCS)
SCORE = list(FUNCS) + ["fn_80457698"]
# both functions together (fn_804566D0 expands fn_80456560 and is compiled with its own settings)
def both(pn):
    pre, post = PRAGMAS[pn]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpClump.c")
    src = open(path, encoding="utf-8").read()
    pairs = []
    for anchor in (FUNCS["fn_80456560"], FUNCS["fn_804566D0"]):
        a = src.index(anchor)
        b = src.index("\n}\n", a) + 3
        pairs.append((src[a:b], pre + src[a:b] + post))
    return pairs
for pn in ("dead", "prop"):
    REPL["both_" + pn] = both(pn)
def combo(p1, p2list):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpClump.c")
    src = open(path, encoding="utf-8").read()
    pre1, post1 = PRAGMAS[p1]
    a = src.index(FUNCS["fn_80456560"]); b = src.index("\n}\n", a) + 3
    pairs = [(src[a:b], pre1 + src[a:b] + post1)]
    pre = "".join(PRAGMAS[p][0] for p in p2list)
    post = "".join(PRAGMAS[p][1] for p in reversed(p2list))
    a = src.index(FUNCS["fn_804566D0"]); b = src.index("\n}\n", a) + 3
    pairs.append((src[a:b], pre + src[a:b] + post))
    return pairs
for p2 in (["prop", "dead"], ["prop", "cse"], ["prop", "life"], ["prop", "licm"], ["prop", "sched"], ["prop", "sr"], ["cse"], ["life"], ["dead", "cse"], ["prop", "pa"]):
    REPL["c_" + "_".join(p2)] = combo("prop", p2)
import itertools
I0 = '''        u32 *base = (u32 *)current[23];
        u32 *left = (u32 *)((u8 *)base + ((s16 *)object)[40] * 28);
        u32 *right = (u32 *)((u8 *)base + ((s16 *)object)[41] * 28);
        f32 factor = ((f32 *)object)[22] * ((f32 *)object)[23];
'''
DD = {"b": "        u32 *base;\n", "l": "        u32 *left;\n", "r": "        u32 *right;\n", "f": "        f32 factor;\n"}
ASSIGN = '''        base = (u32 *)current[23];
        left = (u32 *)((u8 *)base + ((s16 *)object)[40] * 28);
        right = (u32 *)((u8 *)base + ((s16 *)object)[41] * 28);
        factor = ((f32 *)object)[22] * ((f32 *)object)[23];
'''
for order in itertools.permutations("blrf"):
    o = "".join(order)
    pairs = combo("prop", ["prop"])
    pairs = [(old.replace(I0, "".join(DD[k] for k in o) + ASSIGN) if False else old, new) for old, new in pairs]
    # apply the declaration change inside both pragma-wrapped texts
    newpairs = []
    for old, new in pairs:
        newpairs.append((old, new.replace(I0, "".join(DD[k] for k in o) + ASSIGN)))
    REPL["d_" + o] = newpairs
_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpClump.c")
_s = open(_path, encoding="utf-8").read()
_a = _s.index(FUNCS["fn_80456560"]); _b = _s.index("\n}\n", _a) + 3
R0 = _s[_a:_b]
NAT = '''inline void fn_80456560(u8 *object) {
    u32 *fields = (u32 *)object;
    u32 *current = (u32 *)fields[6];
    if (current == NULL) {
        return;
    }
    if (((s16 *)object)[40] == ((s16 *)object)[41] || ((s16 *)object)[40] >= (s32)current[6] ||
        ((s16 *)object)[41] >= (s32)current[6]) {
        if (((s16 *)object)[40] >= (s32)current[6] || ((s16 *)object)[41] >= (s32)current[6]) {
            *(ClumpSphere *)(object + 0x1C) = ((ClumpMorphTarget *)current[23])[0].boundingSphere;
        } else {
            ClumpMorphTarget *target = (ClumpMorphTarget *)current[23] + ((s16 *)object)[40];
            *(ClumpSphere *)(object + 0x1C) = target->boundingSphere;
        }
    } else {
        u32 *base = (u32 *)current[23];
        u32 *left = (u32 *)((u8 *)base + ((s16 *)object)[40] * 28);
        u32 *right = (u32 *)((u8 *)base + ((s16 *)object)[41] * 28);
        f32 factor = ((f32 *)object)[22] * ((f32 *)object)[23];
        ((f32 *)object)[10] = factor * (((f32 *)right)[4] - ((f32 *)left)[4]) + ((f32 *)left)[4];
        ((f32 *)object)[7] = ((f32 *)right)[1] - ((f32 *)left)[1];
        ((f32 *)object)[8] = ((f32 *)right)[2] - ((f32 *)left)[2];
        ((f32 *)object)[9] = ((f32 *)right)[3] - ((f32 *)left)[3];
        ((f32 *)object)[7] *= factor;
        ((f32 *)object)[8] *= factor;
        ((f32 *)object)[9] *= factor;
        ((f32 *)object)[7] += ((f32 *)left)[1];
        ((f32 *)object)[8] += ((f32 *)left)[2];
        ((f32 *)object)[9] += ((f32 *)left)[3];
    }
    fields[19] &= ~2;
    object[3] |= 1;
}
'''
_a2 = _s.index(FUNCS["fn_804566D0"]); _b2 = _s.index("\n}\n", _a2) + 3
R1 = _s[_a2:_b2]
for pn in ("prop", "dead", None):
    pre, post = PRAGMAS[pn] if pn else ("", "")
    REPL["nat_%s" % pn] = [(R0, pre + NAT + post), (R1, pre + R1 + post)]
    REPL["nat1_%s" % pn] = [(R0, pre + NAT + post)]
