"""Wave 57 (agent G1): fn_800221A8 with the planes loop as fn_80024AC8 has it (112 rows). The
three corner blocks' last test: retail squares edgeMove before *move (inline calls in an
expression are expanded right to left). Results: `>=` with the operands swapped (ge) 109;
edgeMove's square in a local (loc, loc2) 103; written out (plain) 76 rows, @N -30;
MoveLengthSq as one expression (nl_le) 76, @N -24 (kept); nl with ge 112, with loc 103;
MoveLengthSq with two named squares (xy_*): 103 to 112, @N -6."""
SCORE = ["fn_800221A8"]
T = "            if (MoveLengthSq(edgeMove) <= MoveLengthSq(*move)) {\n"
def three(new):
    return [(T, new)] * 3
REPL = {"cur": []}
REPL["ge"] = three("            if (MoveLengthSq(*move) >= MoveLengthSq(edgeMove)) {\n")
REPL["loc"] = three("            float edgeSq = MoveLengthSq(edgeMove);\n            if (edgeSq <= MoveLengthSq(*move)) {\n")
REPL["loc2"] = three("            float edgeSq = MoveLengthSq(edgeMove);\n            float moveSq = MoveLengthSq(*move);\n            if (edgeSq <= moveSq) {\n")
REPL["plain"] = three("            if (edgeMove.x * edgeMove.x + edgeMove.y * edgeMove.y + edgeMove.z * edgeMove.z <=\n                move->x * move->x + move->y * move->y + move->z * move->z) {\n")

# plain (76 rows) costs 30 @N numbers (5 per MoveLengthSq expansion): the unit's first constant
# moves from @1189 (retail @1184) to @1159. The inline summed without locals, in the three orders.
MB = """inline float MoveLengthSq(const RwV3d &v) {
    float x = v.x * v.x;
    float y = v.y * v.y;
    float z = v.z * v.z;
    return z + (x + y);
}
"""
MB1 = """inline float MoveLengthSq(const RwV3d &v) {
    return v.x * v.x + v.y * v.y + v.z * v.z;
}
"""
MB2 = """inline float MoveLengthSq(const RwV3d &v) {
    float x = v.x * v.x;
    float y = v.y * v.y;
    return v.z * v.z + (x + y);
}
"""
REPL = {"cur": []}
for mn, mb in (("nl", MB1), ("xy", MB2)):
    REPL[mn + "_le"] = [(MB, mb)]
    REPL[mn + "_ge"] = [(MB, mb)] + three("            if (MoveLengthSq(*move) >= MoveLengthSq(edgeMove)) {\n")
    REPL[mn + "_loc"] = [(MB, mb)] + three("            float edgeSq = MoveLengthSq(edgeMove);\n            if (edgeSq <= MoveLengthSq(*move)) {\n")
