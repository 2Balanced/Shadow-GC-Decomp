"""Wave 42: IronBall::GetThrowVelocity. Retail's stack, high to low: the distance (40), the call's
return slot (32), the start point (24), the end point (16), with the end point built first."""
SCORE = ["GetThrowVelocity__24EggMecaCtrlUnit_IronBallFPC5Vec3fPC5Vec3fP5Vec3fff"]
G = "    Vec2f distance;\n    Vec2f start(from->x, from->z);\n    Vec2f end(to->x, to->z);\n    distance = fn_8040CBF8(&start, &end);\n"
GV = {
    "refs": "    Vec2f distance;\n    const Vec2f &start = Vec2f(from->x, from->z);\n    const Vec2f &end = Vec2f(to->x, to->z);\n    distance = fn_8040CBF8(&start, &end);\n",
    "block": "    Vec2f distance;\n    {\n        Vec2f start(from->x, from->z);\n        Vec2f end(to->x, to->z);\n        distance = fn_8040CBF8(&start, &end);\n    }\n",
    "block_endfirst": "    Vec2f distance;\n    {\n        Vec2f end(to->x, to->z);\n        Vec2f start(from->x, from->z);\n        distance = fn_8040CBF8(&start, &end);\n    }\n",
    "comma_decl": "    Vec2f distance;\n    Vec2f start(from->x, from->z), end(to->x, to->z);\n    distance = fn_8040CBF8(&start, &end);\n",
    "copy_ctor": "    Vec2f start(from->x, from->z);\n    Vec2f end(to->x, to->z);\n    Vec2f distance(fn_8040CBF8(&start, &end));\n",
    "dist_decl_mid": "    Vec2f start(from->x, from->z);\n    Vec2f distance;\n    Vec2f end(to->x, to->z);\n    distance = fn_8040CBF8(&start, &end);\n",
    "block_refs": "    Vec2f distance;\n    {\n        const Vec2f &start = Vec2f(from->x, from->z);\n        const Vec2f &end = Vec2f(to->x, to->z);\n        distance = fn_8040CBF8(&start, &end);\n    }\n",
    "assign_members": "    Vec2f distance;\n    Vec2f start;\n    Vec2f end;\n    end.x = to->x;\n    end.y = to->z;\n    start.x = from->x;\n    start.y = from->z;\n    distance = fn_8040CBF8(&start, &end);\n",
    "block_assign_members": "    Vec2f distance;\n    {\n        Vec2f start;\n        Vec2f end;\n        end.x = to->x;\n        end.y = to->z;\n        start.x = from->x;\n        start.y = from->z;\n        distance = fn_8040CBF8(&start, &end);\n    }\n",
}
REPL = {k: [(G, b)] for k, b in GV.items()}
DCL = "float fn_8040CCEC(const Vec2f *vector);\n"
DCLV = "float fn_8040CCEC(Vec2f vector);\n"
SP = "    float speed = fn_8040CCEC(&distance) / time;\n"
BV = {
    "byval_named": [(DCL, DCLV), (SP, "    float speed = fn_8040CCEC(distance) / time;\n")],
    "byval_init": [(DCL, DCLV), (G + SP, "    Vec2f start(from->x, from->z);\n    Vec2f end(to->x, to->z);\n    Vec2f distance = fn_8040CBF8(&start, &end);\n    float speed = fn_8040CCEC(distance) / time;\n")],
    "byval_direct": [(DCL, DCLV), (G + SP, "    Vec2f start(from->x, from->z);\n    Vec2f end(to->x, to->z);\n    float speed = fn_8040CCEC(fn_8040CBF8(&start, &end)) / time;\n")],
    "byval_direct_endfirst": [(DCL, DCLV), (G + SP, "    Vec2f end(to->x, to->z);\n    Vec2f start(from->x, from->z);\n    float speed = fn_8040CCEC(fn_8040CBF8(&start, &end)) / time;\n")],
    "ptr_direct": [(G + SP, "    Vec2f start(from->x, from->z);\n    Vec2f end(to->x, to->z);\n    float speed = fn_8040CCEC(&(const Vec2f &)fn_8040CBF8(&start, &end)) / time;\n")],
}
REPL.update(BV)
DB = "Vec2f fn_8040CBF8(const Vec2f *a, const Vec2f *b);\n"
DBV = "Vec2f fn_8040CBF8(Vec2f a, Vec2f b);\n"
REPL.update({
    "sub_byval_tmps": [(DB, DBV), (G, "    Vec2f distance;\n    distance = fn_8040CBF8(Vec2f(from->x, from->z), Vec2f(to->x, to->z));\n")],
    "sub_byval_named": [(DB, DBV), (G, "    Vec2f distance;\n    Vec2f start(from->x, from->z);\n    Vec2f end(to->x, to->z);\n    distance = fn_8040CBF8(start, end);\n")],
    "sub_byval_tmps_init": [(DB, DBV), (G, "    Vec2f distance = fn_8040CBF8(Vec2f(from->x, from->z), Vec2f(to->x, to->z));\n")],
})
CMT = "/* The launch velocity that throws a body from from to to through height under gravity (name\n * inferred). */\n"
FDX = """struct FlatPoint_ {
    float x;
    float y;
};
inline Vec2f FlatDifferenceX_(const Vec3f *from, const Vec3f *to) {
    FlatPoint_ start;
    FlatPoint_ end;
    start.x = from->x;
    start.y = from->z;
    end.x = to->x;
    end.y = to->z;
    return fn_8040CBF8((const Vec2f *)&start, (const Vec2f *)&end);
}

"""
REPL["fdx"] = [(CMT, FDX + CMT), (G, "    Vec2f distance;\n    distance = FlatDifferenceX_(from, to);\n")]
REPL["fdx_init"] = [(CMT, FDX + CMT), (G, "    Vec2f distance = FlatDifferenceX_(from, to);\n")]
REPL["fdx_endfirst"] = [(CMT, FDX.replace("    start.x = from->x;\n    start.y = from->z;\n    end.x = to->x;\n    end.y = to->z;\n", "    end.x = to->x;\n    end.y = to->z;\n    start.x = from->x;\n    start.y = from->z;\n") + CMT), (G, "    Vec2f distance;\n    distance = FlatDifferenceX_(from, to);\n")]
