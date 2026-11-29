"""Wave 42: fn_80015B60 - the quadratic's locals in a nested block (retail puts -angle in the dead
sum's f26)."""
SCORE = ["fn_80015B60"]
OLD = """    float diff = length2 - length0;
    float dd = diff;
    dd *= dd;
    float sum = length0 + length2;
    float qa = 4.0f * length0 * length2;
    float qb = length1 * sum;
    dd += length1 * length1 - distance * distance;
    float disc = qb * qb - qa * dd;
    if (disc < 0.0f) {
        return 0.0f;
    }
    float t = (fn_8000FEE4(disc) - qb) / qa;
    float angle = fn_80015D68(t);
    float offset = fn_8000F3F8(diff * std::sin(angle) / (t * sum + length1));
    offset += angle;
    fn_8040B884(a, offset);
    fn_8040C148(b, a);
    fn_8040B52C(b, 0.0f, 0.0f, -length0);
    fn_8040B884(b, -angle);
    fn_8040C148(c, b);
    fn_8040B52C(c, 0.0f, 0.0f, -length1);
    fn_8040B884(c, -angle);
    return distance;
}
"""
Q = OLD[:OLD.index("    float t = ")]
REST = OLD[OLD.index("    offset += angle;"):]
REPL = {
  "blk_quad": [(OLD, "    float angle;\n    float offset;\n    {\n" + Q + "    float t = (fn_8000FEE4(disc) - qb) / qa;\n    angle = fn_80015D68(t);\n    offset = fn_8000F3F8(diff * std::sin(angle) / (t * sum + length1));\n    }\n" + REST)],
  "blk_tail": [(OLD, OLD[:OLD.index("    fn_8040B884(b, -angle);")] + "    {\n        float back = -angle;\n        fn_8040B884(b, back);\n        fn_8040C148(c, b);\n        fn_8040B52C(c, 0.0f, 0.0f, -length1);\n        fn_8040B884(c, back);\n    }\n    return distance;\n}\n")],
  "blk_quad_t": [(OLD, "    float t;\n    float angle;\n    float offset;\n    {\n" + Q + "    t = (fn_8000FEE4(disc) - qb) / qa;\n    angle = fn_80015D68(t);\n    offset = fn_8000F3F8(diff * std::sin(angle) / (t * sum + length1));\n    }\n" + REST)],
}
