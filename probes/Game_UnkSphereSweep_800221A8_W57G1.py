"""Wave 57 (agent G1): fn_80023B28's nn/np swap (5 rows). colsim on the traced graph: retail needs
np coloured before nn (np's index above nn's) while nn is still pushed in the first pass, which
needs one more of nn's neighbours below it: dd (LengthSq's result, v78), np's partial sum or the
colinear block's temporaries. Several tables, each REPL replacing the last (only the last runs).
Results (rows of fn_80023B28; @N relative to the old source, whose window @1189..@1473 ran one
short of retail's 284): np above nn (np) 17; dd plain or split, with np above nn, 0 rows but -5
@N; np summed in two statements (np2) 19; np above nn under each optimizer pragma 10 to 188;
np and nn both through DotV (dv_pn, dv_pn2, dv_nxyz) 0 rows, +2 @N (kept: dv_nxyz); nn first
(dv_np) 14; dv_pn2 with sq written out (dv_sq) 11, +1; with dd written out (dv_dd) 0, -3. The
window was then brought to retail's 284 by LengthSq with two named squares
(Game_UnkSphereSweep_800221A8_W57G1f.py, ls_xy)."""
SCORE = ["fn_80023B28"]
NN = """    float nn;
    float nx = n.x;
    float ny = n.y;
    float nz = n.z;
    float np = n.x * p->x + n.y * p->y + n.z * p->z;
    nn = nx * nx + ny * ny + nz * nz;
"""
NN2 = """    float np;
    float nn;
    float nx = n.x;
    float ny = n.y;
    float nz = n.z;
    np = n.x * p->x + n.y * p->y + n.z * p->z;
    nn = nx * nx + ny * ny + nz * nz;
"""
DD = "        float dd = LengthSq(d);\n"
DDS = [
    ("plain", "        float dd = d.x * d.x + d.y * d.y + d.z * d.z;\n"),
    ("split", "        float dx2 = d.x * d.x;\n        float dy2 = d.y * d.y;\n        float dz2 = d.z * d.z;\n        float dd = dz2 + (dx2 + dy2);\n"),
    ("split2", "        float dd;\n        float dx2 = d.x * d.x;\n        float dy2 = d.y * d.y;\n        float dz2 = d.z * d.z;\n        dd = dz2 + (dx2 + dy2);\n"),
    ("decl", "        float dd;\n        dd = LengthSq(d);\n"),
]
REPL = {"cur": [], "np": [(NN, NN2)]}
for name, dd in DDS:
    REPL[name] = [(DD, dd)]
    REPL["np_" + name] = [(NN, NN2), (DD, dd)]

# np summed in two statements: its first web (the partial sum, at np's declared index) is one
# more of nn's neighbours below nn, its second web is numbered above every declared local (so
# above nn); a split web also costs one @N number, and this unit's names run one behind retail's
# between @1189 and @1473.
NPL = "    float np = n.x * p->x + n.y * p->y + n.z * p->z;\n"
NNL = "    nn = nx * nx + ny * ny + nz * nz;\n"
REPL = {"cur": []}
REPL["np2"] = [(NPL, "    float np = n.x * p->x + n.y * p->y;\n    np += n.z * p->z;\n")]
REPL["np2b"] = [(NPL + NNL, "    float np = n.x * p->x + n.y * p->y;\n" + NNL + "    np += n.z * p->z;\n")]
REPL["nn2"] = [(NNL, "    nn = nx * nx + ny * ny;\n    nn += nz * nz;\n")]
REPL["np2nn2"] = [(NPL, "    float np = n.x * p->x + n.y * p->y;\n    np += n.z * p->z;\n"), (NNL, "    nn = nx * nx + ny * ny;\n    nn += nz * nz;\n")]

# np above nn (NN2) with one optimizer pragma on the function (ox/oy/oz kept as block locals?).
FN = "extern \"C\" bool fn_80023B28("
FNEND = "/* Whether a sphere of the given radius at the origin, moved by move, touches the segment from p to\n"
REPL = {"cur": [], "np": [(NN, NN2)]}
for pr in ["opt_propagation off", "opt_lifetimes off", "opt_common_subs off", "opt_loop_invariants off", "opt_dead_assignments off", "opt_pointer_analysis on", "opt_strength_reduction off", "optimization_level 3", "optimization_level 2"]:
    n_ = pr.split()[0]
    REPL["np_" + n_ + pr.split()[1]] = [(NN, NN2), (FN, "#pragma %s\n" % pr + FN)]

# colsim: nn and np both numbered above dd (v78) with np above nn also gives retail's pair: both as
# results of the inline dot product (expansions are numbered above the declared locals).
REPL = {"cur": []}
NN3 = """    float nn;
    float nx = n.x;
    float ny = n.y;
    float nz = n.z;
    float np = DotV(n, *p);
    nn = DotV(n, n);
"""
NN4 = """    float nn;
    float nx = n.x;
    float ny = n.y;
    float nz = n.z;
    nn = DotV(n, n);
    float np = DotV(n, *p);
"""
NN5 = """    float nx = n.x;
    float ny = n.y;
    float nz = n.z;
    float np = DotV(n, *p);
    float nn = DotV(n, n);
"""
NN6 = """    float nx = n.x;
    float ny = n.y;
    float nz = n.z;
    float nn = DotV(n, n);
    float np = DotV(n, *p);
"""
for k, v in (("dv_pn", NN3), ("dv_np", NN4), ("dv_pn2", NN5), ("dv_np2", NN6)):
    REPL[k] = [(NN, v)]

# dv_pn2 (0 rows) costs two @N numbers (+2: the window @1189..@1473 then runs one past retail's,
# where the old source ran one short). Variants that pay one back.
dv = [(NN, NN5)]
SQ = "    float sq = DotV(*seg, q);\n"
REPL = {"cur": [], "dv_pn2": dv}
REPL["dv_sq"] = dv + [(SQ, "    float sq = seg->x * q.x + seg->y * q.y + seg->z * q.z;\n")]
REPL["dv_dd"] = dv + [("        float dd = LengthSq(d);\n", "        float dd = d.x * d.x + d.y * d.y + d.z * d.z;\n")]
REPL["dv_nxyz"] = [(NN, """    float np = DotV(n, *p);
    float nn = DotV(n, n);
""")] + [("    q.x = p->x - nx * f;\n    q.y = p->y - ny * f;\n    q.z = p->z - nz * f;\n", "    q.x = p->x - n.x * f;\n    q.y = p->y - n.y * f;\n    q.z = p->z - n.z * f;\n")]
