# Wave 42: RwMatrix fn_8047E298 (the orthonormalise worker): spellings of the absolute dot products.
OLD = """                f32 upAt = up.x * at.x + up.y * at.y + up.z * at.z;
                f32 atRight;
                f32 rightUp;

                upAt = R5ABS(upAt);
                atRight = at.x * right.x + at.y * right.y + at.z * right.z;
                atRight = R5ABS(atRight);
                rightUp = right.x * up.x + right.y * up.y + right.z * up.z;
                rightUp = R5ABS(rightUp);
"""
DOTS = {"upAt": "up.x * at.x + up.y * at.y + up.z * at.z",
        "atRight": "at.x * right.x + at.y * right.y + at.z * right.z",
        "rightUp": "right.x * up.x + right.y * up.y + right.z * up.z"}
ORDER = ["upAt", "atRight", "rightUp"]


def decl(names):
    return "".join("                f32 %s;\n" % n for n in names) + "\n"


V = {}
V["if_neg"] = decl(ORDER) + "".join(
    "                %s = %s;\n                if (%s < 0.0f) {\n                    %s = -%s;\n                }\n" % (n, DOTS[n], n, n, n)
    for n in ORDER)
V["tern_ge"] = decl(ORDER) + "".join(
    "                %s = %s;\n                %s = (%s >= 0.0f) ? %s : -%s;\n" % (n, DOTS[n], n, n, n, n) for n in ORDER)
V["tern_lt"] = decl(ORDER) + "".join(
    "                %s = %s;\n                %s = (%s < 0.0f) ? -%s : %s;\n" % (n, DOTS[n], n, n, n, n) for n in ORDER)
V["macro_expr"] = decl(ORDER) + "".join(
    "                %s = R5ABS(%s);\n" % (n, DOTS[n]) for n in ORDER)
V["macro_init"] = "".join("                f32 %s = R5ABS(%s);\n" % (n, DOTS[n]) for n in ORDER) + "\n"
V["fn_abs"] = decl(ORDER) + "".join("                %s = RealAbs(%s);\n" % (n, DOTS[n]) for n in ORDER)
V["fn_abs_init"] = "".join("                f32 %s = RealAbs(%s);\n" % (n, DOTS[n]) for n in ORDER) + "\n"
V["ifelse"] = decl(ORDER) + "".join(
    "                %s = %s;\n                if (%s >= 0.0f) {\n                } else {\n                    %s = -%s;\n                }\n" % (n, DOTS[n], n, n, n)
    for n in ORDER)
V["alldots_first"] = decl(ORDER) + "".join("                %s = %s;\n" % (n, DOTS[n]) for n in ORDER) + "".join(
    "                %s = R5ABS(%s);\n" % (n, n) for n in ORDER)
V["fn_abs2"] = decl(ORDER) + "".join(
    "                %s = %s;\n                %s = RealAbs(%s);\n" % (n, DOTS[n], n, n) for n in ORDER)
V["ptr_abs"] = decl(ORDER) + "".join(
    "                %s = %s;\n                AbsInPlace(&%s);\n" % (n, DOTS[n], n) for n in ORDER)
V["ifelse_self"] = decl(ORDER) + "".join(
    "                %s = %s;\n                if (%s >= 0.0f) {\n                    %s = %s;\n                } else {\n                    %s = -%s;\n                }\n" % (n, DOTS[n], n, n, n, n, n)
    for n in ORDER)
V["ifnot"] = decl(ORDER) + "".join(
    "                %s = %s;\n                if (!(%s >= 0.0f)) {\n                    %s = -%s;\n                }\n" % (n, DOTS[n], n, n, n)
    for n in ORDER)
V["ternstmt"] = decl(ORDER) + "".join(
    "                %s = %s;\n                (%s >= 0.0f) ? (void)0 : (void)(%s = -%s);\n" % (n, DOTS[n], n, n, n)
    for n in ORDER)
V["ternassign"] = decl(ORDER) + "".join(
    "                %s = %s;\n                %s >= 0.0f ? %s : (%s = -%s);\n" % (n, DOTS[n], n, n, n, n)
    for n in ORDER)
DOTF = {"upAt": "Dot(&up, &at)", "atRight": "Dot(&at, &right)", "rightUp": "Dot(&right, &up)"}
V["dotfn_absfn"] = decl(ORDER) + "".join("                %s = RealAbs(%s);\n" % (n, DOTF[n]) for n in ORDER)
V["dotfn_absfn_init"] = "".join("                f32 %s = RealAbs(%s);\n" % (n, DOTF[n]) for n in ORDER) + "\n"
V["dotfn_tern"] = decl(ORDER) + "".join(
    "                %s = %s;\n                %s = (%s >= 0.0f) ? %s : -%s;\n" % (n, DOTF[n], n, n, n, n) for n in ORDER)
V["dotfn_ternassign"] = decl(ORDER) + "".join(
    "                %s = %s;\n                %s >= 0.0f ? %s : (%s = -%s);\n" % (n, DOTF[n], n, n, n, n) for n in ORDER)
V["dotfn_macro"] = decl(ORDER) + "".join("                %s = R5ABS(%s);\n" % (n, DOTF[n]) for n in ORDER)
V["absdot"] = decl(ORDER) + "".join("                %s = AbsDot(%s);\n" % (n, DOTF[n][4:-1]) for n in ORDER)
HELPER = ("static f32 RealAbs(f32 x) {\n    return (x >= 0.0f) ? x : -x;\n}\n\n"
          "static void AbsInPlace(f32 *x) {\n    *x = (*x >= 0.0f) ? *x : -*x;\n}\n\n"
          "static f32 Dot(const RwV3d *a, const RwV3d *b) {\n    return a->x * b->x + a->y * b->y + a->z * b->z;\n}\n\n"
          "static f32 AbsDot(const RwV3d *a, const RwV3d *b) {\n    f32 d = a->x * b->x + a->y * b->y + a->z * b->z;\n\n    return (d >= 0.0f) ? d : -d;\n}\n\n")
ANCH = "/* Orthonormalises a matrix"
REPL = {}
for k, v in V.items():
    rep = [(OLD, v)]
    if "RealAbs" in v or "AbsInPlace" in v or "Dot(" in v:
        rep.append((ANCH, HELPER + ANCH))
    REPL[k] = rep
SCORE = ["fn_8047E298"]
