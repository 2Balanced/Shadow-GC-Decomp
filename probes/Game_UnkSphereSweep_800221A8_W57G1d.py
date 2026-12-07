"""Wave 57 (agent G1): fn_800221A8 from nl_le of W57G1c (MoveLengthSq summed in one expression:
76 rows, the corners' squared lengths now retail's). The corners' and the last edge's shifts:
retail stores the edge's three components first, then d's. Results: sep (all three blocks) 36
rows (kept), sep1 (the first only) 61. Then the k block: k as a common subexpression (k_cse,
k_cse2) 40 (the product and n.x right, h and k swapped); f as a later web of scale, a, h or k
36; k assigned inside o.x's product (k_asg) 30 (kept), (k = ...) * n.x (k_asg2) 32."""
SCORE = ["fn_800221A8"]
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
NL = [(MB, MB1)]
def shift(a, b, ind):
    old = "".join("%s%s.%s -= %s.%s;\n%sd.%s -= %s.%s;\n" % (ind, a, c, b, c, ind, c, b, c) for c in "xyz")
    new1 = "".join("%s%s.%s -= %s.%s;\n" % (ind, a, c, b, c) for c in "xyz") + "".join("%sd.%s -= %s.%s;\n" % (ind, c, b, c) for c in "xyz")
    return old, new1
S1 = shift("e1", "e2", "            ")
S2 = shift("e2", "e1", "            ")
S3 = shift("e2", "e1", "        ")
REPL = {"cur": [], "nl": NL}
REPL["sep"] = NL + [S1, S2, S3]
REPL["sep1"] = NL + [S1]

# From sep (36 rows: the k block and the else branch). k: retail colours inv * h (f2) before n.x
# (f3) and k after them (f5); the else branch's f is coloured before the loads of o (wave 56).
BASE = NL + [S1, S2, S3]
K = """    float k = -(inv * h);
    o.x = n.x * k;
    o.y = n.y * k;
    o.z = n.z * k;
"""
F = """        float f = (a - radius) / a;
        float ox = o.x * f;
        float oy = o.y * f;
        float oz = o.z * f;
"""
REPL = {"sep": BASE}
REPL["k_cse"] = BASE + [(K, """    o.x = n.x * -(inv * h);
    o.y = n.y * -(inv * h);
    o.z = n.z * -(inv * h);
""")]
REPL["k_cse2"] = BASE + [(K, """    o.x = -(inv * h) * n.x;
    o.y = -(inv * h) * n.y;
    o.z = -(inv * h) * n.z;
""")]
REPL["f_scale"] = BASE + [(F, """        scale = (a - radius) / a;
        float ox = o.x * scale;
        float oy = o.y * scale;
        float oz = o.z * scale;
""")]
REPL["f_a"] = BASE + [(F, """        a = (a - radius) / a;
        float ox = o.x * a;
        float oy = o.y * a;
        float oz = o.z * a;
""")]
REPL["f_h"] = BASE + [(F, """        h = (a - radius) / a;
        float ox = o.x * h;
        float oy = o.y * h;
        float oz = o.z * h;
""")]
REPL["f_k"] = BASE + [(F, """        k = (a - radius) / a;
        float ox = o.x * k;
        float oy = o.y * k;
        float oz = o.z * k;
""")]

# k_cse fixes inv * h (f2) and n.x (f3) but k, now a CSE temporary, is coloured before h (f4/f5
# swapped): k must stay a declared local while its product is made after n.x's load.
REPL = {"sep": BASE}
REPL["k_asg"] = BASE + [(K, """    float k;
    o.x = n.x * (k = -(inv * h));
    o.y = n.y * k;
    o.z = n.z * k;
""")]
REPL["k_asg2"] = BASE + [(K, """    float k;
    o.x = (k = -(inv * h)) * n.x;
    o.y = k * n.y;
    o.z = k * n.z;
""")]
