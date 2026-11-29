"""Wave 42, RenderWare/RpCollision.c: fn_80442210 (sphere query), const sphere."""
SCORE = ["fn_80442210", "fn_80442AA4"]
NL = chr(10)
SIG = "void fn_80442210(R1World *world, R1Sphere *sphere, void *intersection, R1CollCallback callback,"
REPL = {
    "base": [],
    "const": [(SIG, "void fn_80442210(R1World *world, const R1Sphere *sphere, void *intersection, R1CollCallback callback,")],
}
