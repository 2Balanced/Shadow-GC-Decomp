"""Wave 56 (agent G1): fn_80023B28's reloads of seg in the cross product (retail loads seg's three
components again inside CrossRw while the first three loads stay live for t). Spellings of the
cross product's seg argument and dead stores ahead of it.
Each table is written against the source as it stood before the table's best variant was applied
(the last table's is the source's state after wave 56)."""
SCORE = ["fn_80023B28"]
CR = "    CrossRw((RwV3d *)&n, (const RwV3d *)seg, move);\n"
CRI = "inline void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {\n"
REPL = {"cur": []}
REPL["dead0"] = [(CR, "    n.x = n.y = n.z = 0.0f;\n" + CR)]
REPL["addrx"] = [(CR, "    CrossRw((RwV3d *)&n, (const RwV3d *)&seg->x, move);\n")]
REPL["plus0"] = [(CR, "    CrossRw((RwV3d *)&n, (const RwV3d *)(seg + 0), move);\n")]
REPL["idx0"] = [(CR, "    CrossRw((RwV3d *)&n, (const RwV3d *)&seg[0], move);\n")]
REPL["ref"] = [(CRI, "inline void CrossRw(RwV3d *out, const RwV3d &ra, const RwV3d *b) {\n    const RwV3d *a = &ra;\n"),
               (CR, "    CrossRw((RwV3d *)&n, *(const RwV3d *)seg, move);\n")]
REPL["tmp"] = [(CRI + "    out->x = a->y * b->z - a->z * b->y;\n    out->y = a->z * b->x - a->x * b->z;\n    out->z = a->x * b->y - a->y * b->x;\n",
                CRI + "    float x = a->y * b->z - a->z * b->y;\n    float y = a->z * b->x - a->x * b->z;\n    float z = a->x * b->y - a->y * b->x;\n    out->x = x;\n    out->y = y;\n    out->z = z;\n")]
REPL["charp"] = [(CR, "    CrossRw((RwV3d *)&n, (const RwV3d *)((const char *)seg + 0), move);\n")]
REPL["movedead"] = [(CR, "    n = *seg;\n" + CR)]
REPL["nca"] = [(CRI, "inline void CrossRw(RwV3d *out, RwV3d *a, const RwV3d *b) {\n"), (CR, "    CrossRw((RwV3d *)&n, (RwV3d *)seg, move);\n")]
REPL["ncab"] = [(CRI, "inline void CrossRw(RwV3d *out, RwV3d *a, RwV3d *b) {\n"), (CR, "    CrossRw((RwV3d *)&n, (RwV3d *)seg, move);\n")]
REPL["vola"] = [(CRI, "inline void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {\n    const float *pa = &a->x;\n"), ]
REPL["arr"] = [(CRI + "    out->x = a->y * b->z - a->z * b->y;\n    out->y = a->z * b->x - a->x * b->z;\n    out->z = a->x * b->y - a->y * b->x;\n",
                CRI + "    const float *pa = &a->x;\n    out->x = pa[1] * b->z - pa[2] * b->y;\n    out->y = pa[2] * b->x - pa[0] * b->z;\n    out->z = pa[0] * b->y - pa[1] * b->x;\n")]

# register work after the non-const CrossRw (44 rows, float registers only; colsim greedy: t below
# np, nn's partial sum created after np's, rr above ss, sq above the B78 load of seg->x; then np/nn
# swapped)
SSL = "    float ss = seg->x * seg->x + seg->y * seg->y + seg->z * seg->z;\n"
RRL = "    float rr = radius * radius;\n"
NNP = "    float nn = nx * nx + ny * ny + nz * nz;\n    float np = n.x * p->x + n.y * p->y + n.z * p->z;\n"
PNN = "    float np = n.x * p->x + n.y * p->y + n.z * p->z;\n    float nn = nx * nx + ny * ny + nz * nz;\n"
TD = "    float t;\n"
TA = "        t = (seg->x * p->x + seg->y * p->y + seg->z * p->z) / ss;\n"
SQ = "    float sq = seg->x * q.x + seg->y * q.y + seg->z * q.z;\n    float u = sq / ss;\n"
SQE = "seg->x * q.x + seg->y * q.y + seg->z * q.z"
REPL = {"cur": []}
A = [(SSL, "    float rr;\n" + SSL), (RRL, "    rr = radius * radius;\n")]
B = [(NNP, PNN)]
C = [(TD, ""), (TA, "        float t = (seg->x * p->x + seg->y * p->y + seg->z * p->z) / ss;\n")]
D = [(SQ, "    float u = (%s) / ss;\n" % SQE), ("    if (sq <= 0.0f) {\n", "    if (%s <= 0.0f) {\n" % SQE)]
import itertools as _it
for mask in range(1, 16):
    r = []
    name = ""
    for bit, (k, v) in enumerate((("A", A), ("B", B), ("C", C), ("D", D))):
        if mask >> bit & 1:
            r += v
            name += k
    REPL[name] = r

# sq above the B78 seg->x load: an inline's result
DOTF = "/* a . b */\ninline float DotV(const Vec3f &a, const Vec3f &b) {\n    return a.x * b.x + a.y * b.y + a.z * b.z;\n}\n\n"
FN = "extern \"C\" bool fn_80023B28(const Vec3f *p, RwV3d *move, const Vec3f *seg, Vec3f *point, float *distance, s32 *type,\n"
REPL = {"cur": [], "AC": A + C}
REPL["ACdot"] = A + C + [(FN, DOTF + FN), (SQ, "    float sq = DotV(*seg, q);\n    float u = sq / ss;\n")]
REPL["ACsqlate"] = A + C + [(SQ, "    float u;\n    float sq = %s;\n    u = sq / ss;\n" % SQE)]
REPL["ACsqfield"] = A + C + [(SQ, "    float u = (%s) / ss;\n" % SQE)]
ACD = REPL["ACdot"]
REPL = {"cur": [], "ACdot": ACD}
REPL["ACdotB"] = ACD + B
REPL["ACdot_decl_np_nn"] = ACD + [(NNP, "    float np;\n    float nn;\n    nn = nx * nx + ny * ny + nz * nz;\n    np = n.x * p->x + n.y * p->y + n.z * p->z;\n")]
REPL["ACdot_decl_nn_np"] = ACD + [(NNP, "    float nn;\n    float np;\n    nn = nx * nx + ny * ny + nz * nz;\n    np = n.x * p->x + n.y * p->y + n.z * p->z;\n")]
REPL["ACdot_npdot"] = ACD + [(NNP, "    float nn = nx * nx + ny * ny + nz * nz;\n    float np = DotV(n, *p);\n")]
REPL["ACdot_nndot"] = ACD + [(NNP, "    float nn = DotV(n, n);\n    float np = n.x * p->x + n.y * p->y + n.z * p->z;\n")]
REPL["ACdot_bothdot"] = ACD + [(NNP, "    float nn = DotV(n, n);\n    float np = DotV(n, *p);\n")]
REPL["ACdot_nnn"] = ACD + [(NNP, "    float nn = n.x * n.x + n.y * n.y + n.z * n.z;\n    float np = nx * p->x + ny * p->y + nz * p->z;\n")]
REPL["ACdotB"] = ACD + B

# np's statement first (the partial sums in retail's order) with nn declared elsewhere
NN2 = "    float np = n.x * p->x + n.y * p->y + n.z * p->z;\n    nn = nx * nx + ny * ny + nz * nz;\n"
POS = {"top": "    Vec3f n;\n", "rr": "    float rr;\n", "nx": "    float nx = n.x;\n", "flag": "    bool flag = false;\n"}
REPL = {"cur": [], "ACdot": ACD, "ACdotB": ACD + B}
for k, anchor in POS.items():
    for before in (0, 1):
        new = ("    float nn;\n" + anchor) if before else (anchor + "    float nn;\n")
        REPL["B_nn_%s_%d" % (k, before)] = ACD + [(NNP, NN2), (anchor, new)]

# both declared ahead, np first (np numbered above nn)
NN3 = "    np = n.x * p->x + n.y * p->y + n.z * p->z;\n    nn = nx * nx + ny * ny + nz * nz;\n"
REPL = {"cur": []}
for k, anchor in POS.items():
    for before in (0, 1):
        for d, dn in (("pn", "    float np;\n    float nn;\n"), ("np", "    float nn;\n    float np;\n")):
            new = (dn + anchor) if before else (anchor + dn)
            REPL["D_%s_%s_%d" % (d, k, before)] = ACD + [(NNP, NN3), (anchor, new)]
    # np declared at the anchor, nn at its statement
    REPL["E_np_%s" % k] = ACD + [(NNP, "    np = n.x * p->x + n.y * p->y + n.z * p->z;\n    float nn = nx * nx + ny * ny + nz * nz;\n"), (anchor, anchor + "    float np;\n")]

# last batch on the 5-row form (np's statement first, nn declared at nx): nn and np spelled through
# the unit's inlines, nn's statement in the test, nx/ny/nz after np
BNN = ACD + [(NNP, NN2), ("    float nx = n.x;\n", "    float nn;\n    float nx = n.x;\n")]
NXYZ = "    float nx = n.x;\n    float ny = n.y;\n    float nz = n.z;\n"
NN2L = "    nn = nx * nx + ny * ny + nz * nz;\n"
NP2L = "    float np = n.x * p->x + n.y * p->y + n.z * p->z;\n"
REPL = {"cur": [], "BNN": BNN}
REPL["F_ls"] = BNN + [(NN2L, "    nn = LengthSq(n);\n")]
REPL["F_ls_dot"] = BNN + [(NN2L, "    nn = LengthSq(n);\n"), (NP2L, "    float np = DotV(n, *p);\n")]
REPL["F_dot_np"] = BNN + [(NP2L, "    float np = DotV(n, *p);\n")]
REPL["F_nnn"] = BNN + [(NN2L, "    nn = n.x * n.x + n.y * n.y + n.z * n.z;\n")]
REPL["F_npx"] = BNN + [(NP2L, "    float np = nx * p->x + ny * p->y + nz * p->z;\n")]
REPL["F_test"] = BNN + [(NN2L, ""), ("    if (nn < 0.001f) {\n", "    if ((nn = nx * nx + ny * ny + nz * nz) < 0.001f) {\n")]
REPL["F_xyzlate"] = ACD + [(NNP, ""), (NXYZ, "    float nn;\n" + NP2L + NXYZ + NN2L)]
REPL["F_xyzlate2"] = ACD + [(NNP, ""), (NXYZ, NP2L + NXYZ + "    float nn = nx * nx + ny * ny + nz * nz;\n")]
