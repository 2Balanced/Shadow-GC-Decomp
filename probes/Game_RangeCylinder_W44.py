"""Wave 44: RangeCylinder.cpp's fn_800315C4. Retail keeps c1.x * c1.x, which two of the axis tests
share, in f24, below the four half sizes (f28-f25); GC/2.7 gives its own common subexpression f28.
The product as a named local declared behind the sizes."""
SCORE = ["fn_800315C4"]
D = "        float s;\n        float c;\n\n        if (std::fabs(t.x) > 0.001f + (ra + rb + hb * std::fabs(c2.x))) {\n"
K1 = "            float k = fn_8000FEE4(c1.z * c1.z + c1.x * c1.x);\n"
K3 = "            float k = fn_8000FEE4(c1.y * c1.y + c1.x * c1.x);\n"
def v(decl, k1, k3):
    return [(D, decl + "\n        if (std::fabs(t.x) > 0.001f + (ra + rb + hb * std::fabs(c2.x))) {\n"), (K1, k1), (K3, k3)]
REPL = {
    "base": [],
    "named_after": v("        float s;\n        float c;\n        float xx;\n", "            float k = fn_8000FEE4(c1.z * c1.z + (xx = c1.x * c1.x));\n", "            float k = fn_8000FEE4(c1.y * c1.y + xx);\n"),
    "named_before_s": v("        float xx;\n        float s;\n        float c;\n", "            float k = fn_8000FEE4(c1.z * c1.z + (xx = c1.x * c1.x));\n", "            float k = fn_8000FEE4(c1.y * c1.y + xx);\n"),
    "named_stmt": v("        float s;\n        float c;\n        float xx;\n", "            xx = c1.x * c1.x;\n            float k = fn_8000FEE4(c1.z * c1.z + xx);\n", "            float k = fn_8000FEE4(c1.y * c1.y + xx);\n"),
    "named_init": v("        float s;\n        float c;\n        float xx = c1.x * c1.x;\n", "            float k = fn_8000FEE4(c1.z * c1.z + xx);\n", "            float k = fn_8000FEE4(c1.y * c1.y + xx);\n"),
}
