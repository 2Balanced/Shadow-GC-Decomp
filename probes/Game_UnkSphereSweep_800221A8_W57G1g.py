"""Wave 57 (agent G1): the unit matches (fn_800221A8 0 rows) with its @N numbers 15 below the
game's map (@1169 for @1184; main's source 9 above). The corner tests as one inline comparison
with named squares (expanded once per corner, a then b in order), which would cost more numbers
than MoveLengthSq in one expression (1 per expansion). Results: c6 (six named squares) 0 rows,
@1181, 3 below the map (kept, as NotLonger); c2 (two sums) 0 rows, @1169; Sq per component 51
rows, +33; c6 with the contacts' test through Above 0 rows, @1187 (6 more); c6 with p an RwV3d
0 rows, @1180."""
SCORE = ["fn_800221A8", "fn_80023B28"]
T = "            if (MoveLengthSq(edgeMove) <= MoveLengthSq(*move)) {\n"
def three(new):
    return [(T, new)] * 3
ANCH = "/* ---- The tests ---- */\n"
C6 = """/* Whether move a is no longer than move b. */
inline bool NotLonger(const RwV3d &a, const RwV3d &b) {
    float ax = a.x * a.x;
    float ay = a.y * a.y;
    float az = a.z * a.z;
    float bx = b.x * b.x;
    float by = b.y * b.y;
    float bz = b.z * b.z;
    return az + (ax + ay) <= bz + (bx + by);
}

"""
C2 = """/* Whether move a is no longer than move b. */
inline bool NotLonger(const RwV3d &a, const RwV3d &b) {
    float aa = a.x * a.x + a.y * a.y + a.z * a.z;
    float bb = b.x * b.x + b.y * b.y + b.z * b.z;
    return aa <= bb;
}

"""
C2f = """/* Whether move a is no longer than move b. */
inline bool NotLonger(const RwV3d &a, const RwV3d &b) {
    return MoveLengthSq(a) <= MoveLengthSq(b);
}

"""
REPL = {"cur": []}
REPL["c6"] = [(ANCH, C6 + ANCH)] + three("            if (NotLonger(edgeMove, *move)) {\n")
REPL["c2"] = [(ANCH, C2 + ANCH)] + three("            if (NotLonger(edgeMove, *move)) {\n")
REPL["sq"] = [(ANCH, "/* A square. */\ninline float Sq(float x) {\n    return x * x;\n}\n\n" + ANCH)] + three("            if (Sq(edgeMove.x) + Sq(edgeMove.y) + Sq(edgeMove.z) <= Sq(move->x) + Sq(move->y) + Sq(move->z)) {\n")

# c6 (0 rows) brings the numbers to @1181 (3 below the map). The contacts' test of the results
# loop through Above as well (the priority -1 test already uses it), and p as an RwV3d.
C6R = REPL["c6"]
CT = """                    if (pn->x * (v[0]->x - p->x) + pn->y * (v[0]->y - p->y) + pn->z * (v[0]->z - p->z) < 0.0001f &&
                        pn->x * (v[1]->x - p->x) + pn->y * (v[1]->y - p->y) + pn->z * (v[1]->z - p->z) < 0.0001f &&
                        pn->x * (v[2]->x - p->x) + pn->y * (v[2]->y - p->y) + pn->z * (v[2]->z - p->z) < 0.0001f) {
"""
REPL = {"c6": C6R}
REPL["c6_above"] = C6R + [(CT, """                    if (Above(*v[0], *p, *pn) < 0.0001f && Above(*v[1], *p, *pn) < 0.0001f &&
                        Above(*v[2], *p, *pn) < 0.0001f) {
""")]
REPL["c6_rw"] = C6R + [("    Vec3f p; /* o cut down", "    RwV3d p; /* o cut down")]
