"""Wave 57 (agent G1): fn_800221A8 from k_asg of W57G1d (30 rows, all in the else branch).
colsim on the traced graph: retail's registers come out exactly when ox, oy and oz are numbered
anywhere above the block's common subexpressions (the loads of o and *move), z lowest: the
order of a struct's fields (RwV3d m: m.z, m.y, m.x). So the offset is a Vec3f. Results: p_top
(Vec3f p declared after m at the top) 0 rows (kept), p_blk (declared in the else block) 0; the
struct costs 4 @N numbers. Corner-test forms with more @N numbers: the three-local inline for
edgeMove only (mix) 27 rows, +12; a bool comparison inline (cmp) 0, -6; by pointer (ptr) 0, 0;
by value (val) 295."""
import importlib.util, os
_s = importlib.util.spec_from_file_location("d", os.path.join(os.path.dirname(os.path.abspath(__file__)), "Game_UnkSphereSweep_800221A8_W57G1d.py"))
_d = importlib.util.module_from_spec(_s); _s.loader.exec_module(_d)
SCORE = ["fn_800221A8"]
BASE = _d.BASE + _d.REPL["k_asg"][len(_d.BASE):]
OLD = """        float f = (a - radius) / a;
        float ox = o.x * f;
        float oy = o.y * f;
        float oz = o.z * f;
        float dm = ox * move->x + oy * move->y + oz * move->z;
        float oo = ox * ox + oy * oy + oz * oz;
"""
NEW = """        float f = (a - radius) / a;
        p.x = o.x * f;
        p.y = o.y * f;
        p.z = o.z * f;
        float dm = p.x * move->x + p.y * move->y + p.z * move->z;
        float oo = p.x * p.x + p.y * p.y + p.z * p.z;
"""
Q = """        q2.x = d.x + m.x + (o.x - ox);
        q2.y = d.y + m.y + (o.y - oy);
        q2.z = d.z + m.z + (o.z - oz);
"""
QN = """        q2.x = d.x + m.x + (o.x - p.x);
        q2.y = d.y + m.y + (o.y - p.y);
        q2.z = d.z + m.z + (o.z - p.z);
"""
TOP = "    RwV3d m; /* the move cut down to the face contact */\n"
REPL = {"kasg": BASE}
REPL["p_top"] = BASE + [(OLD, NEW), (Q, QN), (TOP, TOP + "    Vec3f p; /* o cut down to the radius */\n")]
REPL["p_top0"] = BASE + [(OLD, NEW), (Q, QN), ("    Vec3f d;\n", "    Vec3f p; /* o cut down to the radius */\n    Vec3f d;\n")]
REPL["p_blk"] = BASE + [(OLD, "        Vec3f p; /* o cut down to the radius */\n" + NEW), (Q, QN)]

# p_top matches (0 rows) but MoveLengthSq summed in one expression costs 24 @N numbers fewer than
# the old three-local form (start @1169, retail @1184). Forms of the corners' test with more.
PT = REPL["p_top"]
MB1 = _d.MB1
T = "            if (MoveLengthSq(edgeMove) <= MoveLengthSq(*move)) {\n"
def three(new):
    return [(T, new)] * 3
REPL = {"p_top": PT}
# the old three-local MoveLengthSq for edgeMove (expanded as statements, first), one expression for *move
REPL["mix"] = PT + [(MB1, MB1 + "\n/* The squared length of a move, summed without fusing. */\ninline float MoveLengthSqL(const RwV3d &v) {\n    float x = v.x * v.x;\n    float y = v.y * v.y;\n    float z = v.z * v.z;\n    return z + (x + y);\n}\n")] + three("            if (MoveLengthSqL(edgeMove) <= MoveLengthSq(*move)) {\n")
REPL["cmp"] = PT + [(MB1, MB1 + "\n/* Whether move a is no longer than move b. */\ninline bool NotLonger(const RwV3d &a, const RwV3d &b) {\n    return a.x * a.x + a.y * a.y + a.z * a.z <= b.x * b.x + b.y * b.y + b.z * b.z;\n}\n")] + three("            if (NotLonger(edgeMove, *move)) {\n")
REPL["ptr"] = PT + [(MB1, "inline float MoveLengthSq(const RwV3d *v) {\n    return v->x * v->x + v->y * v->y + v->z * v->z;\n}\n")] + three("            if (MoveLengthSq(&edgeMove) <= MoveLengthSq(move)) {\n")
REPL["val"] = PT + [(MB1, "inline float MoveLengthSq(RwV3d v) {\n    return v.x * v.x + v.y * v.y + v.z * v.z;\n}\n")]
