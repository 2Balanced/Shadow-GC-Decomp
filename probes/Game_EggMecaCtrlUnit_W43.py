"""Wave 43: IronBall::GetThrowVelocity. Retail's stack, high to low: the distance (40), the call's
return slot (32), the start point (24), the end point (16), with the end point built first: the
shape of an operator call on two temporaries (the difference fn_8040CBF8 as an operator)."""
SCORE = ["GetThrowVelocity__24EggMecaCtrlUnit_IronBallFPC5Vec3fPC5Vec3fP5Vec3fff"]
G = "    Vec2f distance;\n    Vec2f start(from->x, from->z);\n    Vec2f end(to->x, to->z);\n    distance = fn_8040CBF8(&start, &end);\n"
CMT = "/* The launch velocity that throws a body from from to to through height under gravity (name\n * inferred). */\n"
OPF = "Vec2f operator-(const Vec2f &a, const Vec2f &b);\n"
FLAT = """struct FlatVec_ {
    FlatVec_() {}
    FlatVec_(float x_, float y_) : x(x_), y(y_) {}
    FlatVec_ operator-(const FlatVec_ &b) const;
    float x;
    float y;
};
float FlatLength_(const FlatVec_ *v);
"""
REPL = {
    "base": [],
    "op_free": [(CMT, OPF + CMT), (G, "    Vec2f distance;\n    distance = Vec2f(from->x, from->z) - Vec2f(to->x, to->z);\n")],
    "op_free_init": [(CMT, OPF + CMT), (G, "    Vec2f distance = Vec2f(from->x, from->z) - Vec2f(to->x, to->z);\n")],
    "addr_tmp": [(G, "    Vec2f distance;\n    distance = fn_8040CBF8(&Vec2f(from->x, from->z), &Vec2f(to->x, to->z));\n")],
    "op_member": [(CMT, FLAT + CMT), (G, "    FlatVec_ distance;\n    distance = FlatVec_(from->x, from->z) - FlatVec_(to->x, to->z);\n"),
                  ("fn_8040CCEC(&distance)", "FlatLength_(&distance)")],
    "op_member_init": [(CMT, FLAT + CMT), (G, "    FlatVec_ distance = FlatVec_(from->x, from->z) - FlatVec_(to->x, to->z);\n"),
                  ("fn_8040CCEC(&distance)", "FlatLength_(&distance)")],
}
# GC/2.7 calls the constructor of a temporary out of line at inline depth 1; at depth 2 (the
# deferred state at the end of the file) it is inlined.
SRC = open("src/Game/EggMecaCtrlUnit.cpp", encoding="utf-8").read()
END = SRC[SRC.rstrip().rfind("\n") + 1:]
D2 = (END, END.rstrip("\r\n") + "\n\n#pragma inline_depth(2)\n")
REPL.update({
    "d2_base": [D2],
    "d2_addr_tmp": [D2, (G, "    Vec2f distance;\n    distance = fn_8040CBF8(&Vec2f(from->x, from->z), &Vec2f(to->x, to->z));\n")],
    "d2_op_free": [D2, (CMT, OPF + CMT), (G, "    Vec2f distance;\n    distance = Vec2f(from->x, from->z) - Vec2f(to->x, to->z);\n")],
})
# The temporaries' constructors are inlined at depth 1 unless the call that takes them is itself
# the argument of an inline call: `distance = f(...)` is the implicit assignment's argument (and
# `Vec2f distance = f(...)` the copy constructor's). Bound to a reference first, it is not.
REPL.update({
    "ref_assign": [(G, "    Vec2f distance;\n    const Vec2f &difference = fn_8040CBF8(&Vec2f(from->x, from->z), &Vec2f(to->x, to->z));\n    distance = difference;\n")],
    "ref_init": [(G, "    const Vec2f &difference = fn_8040CBF8(&Vec2f(from->x, from->z), &Vec2f(to->x, to->z));\n    Vec2f distance = difference;\n")],
    "ref_op_assign": [(CMT, OPF + CMT), (G, "    Vec2f distance;\n    const Vec2f &difference = Vec2f(from->x, from->z) - Vec2f(to->x, to->z);\n    distance = difference;\n")],
})
DCLB = "Vec2f fn_8040CBF8(const Vec2f *a, const Vec2f *b);\n"
DCLR = "Vec2f fn_8040CBF8(const Vec2f &a, const Vec2f &b);\n"
REPL.update({
    "cref_assign": [(DCLB, DCLR), (G, "    Vec2f distance;\n    const Vec2f &difference = fn_8040CBF8(Vec2f(from->x, from->z), Vec2f(to->x, to->z));\n    distance = difference;\n")],
    "cref_init": [(DCLB, DCLR), (G, "    const Vec2f &difference = fn_8040CBF8(Vec2f(from->x, from->z), Vec2f(to->x, to->z));\n    Vec2f distance = difference;\n")],
    "cref_direct": [(DCLB, DCLR), (G, "    Vec2f distance;\n    distance = fn_8040CBF8(Vec2f(from->x, from->z), Vec2f(to->x, to->z));\n")],
})
