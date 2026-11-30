"""Wave 44 (g6): fn_8009339C's last rotation through an inline wrapper taking references. In a test
unit, with dead assignments off, the plain call forms the up vector's address ahead of the return
slot's, and the wrapper restores the order GC/2.7 has with the pass on (retail's)."""
SCORE = ["fn_8009339C"]
F = "#pragma opt_dead_assignments off\nextern \"C\" void fn_8009339C("
OLD = "                &(const Vec3f &)fn_8040B67C(&Fields(player->px)->field_0x198,\n                                            &(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)));\n"
W1 = "inline Vec3f RotateBy(const Mtx34f &matrix, const Vec3f &v) {\n    return fn_8040B67C(&matrix, &v);\n}\n\n"
W2 = "inline Vec3f RotateBy(const Mtx34f *matrix, const Vec3f &v) {\n    return fn_8040B67C(matrix, &v);\n}\n\n"
REPL = {
  "ref": [(F, W1 + F), (OLD, "                &(const Vec3f &)RotateBy(Fields(player->px)->field_0x198, Vec3f(0.0f, 1.0f, 0.0f)));\n")],
  "ptr": [(F, W2 + F), (OLD, "                &(const Vec3f &)RotateBy(&Fields(player->px)->field_0x198, Vec3f(0.0f, 1.0f, 0.0f)));\n")],
}
