# Wave 58 R4: fn_8048E748's float registers (45 rows: every float of the loop body differs; retail
# keeps lower.b/lower.a in f29/f28 and the reciprocals in f6/f5, ours the reciprocals in f29/f28).
SCORE = ["fn_8048E748"]
SYMBOLS = {"fn_8048E748": """f32 fn_8048E748(rwPalQuantNode *root, rwPalQuantBox *box, s32 axis, s32 *cut,
                rwPalQuantLeaf *whole) {"""}
HEAD = """    rwPalQuantBox half;
    s32 middle;
    s32 first, last;
    s32 range;
    f32 best;

    best = whole->var;
    half = *box;
    first = box->col0[axis];
    last = box->col1[axis];
    while ((range = last - first) > 1) {
        rwPalQuantLeaf lower;
        s32 pos[4];
        rwPalQuantLeaf upper;
        middle = first + (range >> 1);

        half.col1[axis] = middle;
        pos[0] = 0;
        pos[1] = 0;
        pos[2] = 0;
        pos[3] = 0;
        fn_8048D880(&lower);
        fn_8048E47C(root, pos, palQuantDepth, &half, &lower);
        upper.weight = whole->weight - lower.weight;
        upper.r = whole->r - lower.r;
        upper.g = whole->g - lower.g;
        upper.b = whole->b - lower.b;
        upper.a = whole->a - lower.a;
        upper.var = whole->var - lower.var;
        if (upper.weight > 0.0f && lower.weight > 0.0f) {
"""
TAIL = """        }
        if (0.0f == lower.weight) {
            first = middle;
        } else if (0.0f == upper.weight) {
            last = middle;
        } else {
            if (lower.var + upper.var < best) {
                best = lower.var + upper.var;
                cut[axis] = half.col1[axis];
            }
            if (lower.var < upper.var) {
                first = middle;
            } else {
                last = middle;
            }
        }
    }
    return best;
"""
CUR = """            f32 il = 1.0f / lower.weight;
            f32 iu = 1.0f / upper.weight;
            RwRGBAReal cl, cu;

            cl.red = lower.r * il;
            cl.green = lower.g * il;
            cl.blue = lower.b * il;
            cl.alpha = lower.a * il;
            cu.red = upper.r * iu;
            cu.green = upper.g * iu;
            cu.blue = upper.b * iu;
            cu.alpha = upper.a * iu;
            cl.red -= cu.red;
            cl.green -= cu.green;
            cl.blue -= cu.blue;
            cl.alpha -= cu.alpha;
            upper.var -= (cl.red * cl.red + cl.green * cl.green + cl.blue * cl.blue +
                          cl.alpha * cl.alpha) / (il + iu);
"""
V = {}
V["cur"] = CUR
# reciprocals in place, as PalQuantLeafColour (wave 47)
V["inpl"] = """            RwRGBAReal cl, cu;

            cl.red = lower.r * (1.0f / lower.weight);
            cl.green = lower.g * (1.0f / lower.weight);
            cl.blue = lower.b * (1.0f / lower.weight);
            cl.alpha = lower.a * (1.0f / lower.weight);
            cu.red = upper.r * (1.0f / upper.weight);
            cu.green = upper.g * (1.0f / upper.weight);
            cu.blue = upper.b * (1.0f / upper.weight);
            cu.alpha = upper.a * (1.0f / upper.weight);
            cl.red -= cu.red;
            cl.green -= cu.green;
            cl.blue -= cu.blue;
            cl.alpha -= cu.alpha;
            upper.var -= (cl.red * cl.red + cl.green * cl.green + cl.blue * cl.blue +
                          cl.alpha * cl.alpha) / ((1.0f / lower.weight) + (1.0f / upper.weight));
"""
# differences straight into scalars
V["diff4"] = """            f32 il = 1.0f / lower.weight;
            f32 iu = 1.0f / upper.weight;
            f32 dr = lower.r * il - upper.r * iu;
            f32 dg = lower.g * il - upper.g * iu;
            f32 db = lower.b * il - upper.b * iu;
            f32 da = lower.a * il - upper.a * iu;

            upper.var -= (dr * dr + dg * dg + db * db + da * da) / (il + iu);
"""
V["diff4_inpl"] = """            f32 dr = lower.r * (1.0f / lower.weight) - upper.r * (1.0f / upper.weight);
            f32 dg = lower.g * (1.0f / lower.weight) - upper.g * (1.0f / upper.weight);
            f32 db = lower.b * (1.0f / lower.weight) - upper.b * (1.0f / upper.weight);
            f32 da = lower.a * (1.0f / lower.weight) - upper.a * (1.0f / upper.weight);

            upper.var -= (dr * dr + dg * dg + db * db + da * da) /
                         ((1.0f / lower.weight) + (1.0f / upper.weight));
"""
V["scal8"] = """            f32 il = 1.0f / lower.weight;
            f32 iu = 1.0f / upper.weight;
            f32 lr, lg, lb, la;
            f32 ur, ug, ub, ua;

            lr = lower.r * il;
            lg = lower.g * il;
            lb = lower.b * il;
            la = lower.a * il;
            ur = upper.r * iu;
            ug = upper.g * iu;
            ub = upper.b * iu;
            ua = upper.a * iu;
            lr -= ur;
            lg -= ug;
            lb -= ub;
            la -= ua;
            upper.var -= (lr * lr + lg * lg + lb * lb + la * la) / (il + iu);
"""
V["cl_only"] = """            f32 il = 1.0f / lower.weight;
            f32 iu = 1.0f / upper.weight;
            RwRGBAReal d;

            d.red = lower.r * il - upper.r * iu;
            d.green = lower.g * il - upper.g * iu;
            d.blue = lower.b * il - upper.b * iu;
            d.alpha = lower.a * il - upper.a * iu;
            upper.var -= (d.red * d.red + d.green * d.green + d.blue * d.blue + d.alpha * d.alpha) /
                         (il + iu);
"""
V["iu_first"] = CUR.replace("""            f32 il = 1.0f / lower.weight;
            f32 iu = 1.0f / upper.weight;
""", """            f32 iu = 1.0f / upper.weight;
            f32 il = 1.0f / lower.weight;
""")
V["cucl"] = CUR.replace("RwRGBAReal cl, cu;", "RwRGBAReal cu, cl;")
V["rec_first"] = """            RwRGBAReal cl, cu;
            f32 il, iu;

            il = 1.0f / lower.weight;
            iu = 1.0f / upper.weight;
            cl.red = lower.r * il;
            cl.green = lower.g * il;
            cl.blue = lower.b * il;
            cl.alpha = lower.a * il;
            cu.red = upper.r * iu;
            cu.green = upper.g * iu;
            cu.blue = upper.b * iu;
            cu.alpha = upper.a * iu;
            cl.red -= cu.red;
            cl.green -= cu.green;
            cl.blue -= cu.blue;
            cl.alpha -= cu.alpha;
            upper.var -= (cl.red * cl.red + cl.green * cl.green + cl.blue * cl.blue +
                          cl.alpha * cl.alpha) / (il + iu);
"""
BODIES = {"fn_8048E748": {k: HEAD + v + TAIL for k, v in V.items()}}
# The split as a static inline (expansion locals are numbered above the loop's, in declaration
# order: colsim gives retail's float registers with the reciprocals above the upper half's fields).
SUB_FULL = """static inline void PalQuantLeafSub(rwPalQuantLeaf *dst, rwPalQuantLeaf *a, rwPalQuantLeaf *b) {
    dst->weight = a->weight - b->weight;
    dst->r = a->r - b->r;
    dst->g = a->g - b->g;
    dst->b = a->b - b->b;
    dst->a = a->a - b->a;
    dst->var = a->var - b->var;
    if (dst->weight > 0.0f && b->weight > 0.0f) {
        f32 ib = 1.0f / b->weight;
        f32 id = 1.0f / dst->weight;
        RwRGBAReal cb, cd;

        cb.red = b->r * ib;
        cb.green = b->g * ib;
        cb.blue = b->b * ib;
        cb.alpha = b->a * ib;
        cd.red = dst->r * id;
        cd.green = dst->g * id;
        cd.blue = dst->b * id;
        cd.alpha = dst->a * id;
        cb.red -= cd.red;
        cb.green -= cd.green;
        cb.blue -= cd.blue;
        cb.alpha -= cd.alpha;
        dst->var -= (cb.red * cb.red + cb.green * cb.green + cb.blue * cb.blue +
                     cb.alpha * cb.alpha) / (ib + id);
    }
}

"""
SUB_VAR = """static inline void PalQuantLeafSplitVar(rwPalQuantLeaf *lo, rwPalQuantLeaf *hi) {
    f32 il = 1.0f / lo->weight;
    f32 ih = 1.0f / hi->weight;
    RwRGBAReal cl, ch;

    cl.red = lo->r * il;
    cl.green = lo->g * il;
    cl.blue = lo->b * il;
    cl.alpha = lo->a * il;
    ch.red = hi->r * ih;
    ch.green = hi->g * ih;
    ch.blue = hi->b * ih;
    ch.alpha = hi->a * ih;
    cl.red -= ch.red;
    cl.green -= ch.green;
    cl.blue -= ch.blue;
    cl.alpha -= ch.alpha;
    hi->var -= (cl.red * cl.red + cl.green * cl.green + cl.blue * cl.blue + cl.alpha * cl.alpha) /
               (il + ih);
}

"""
_HEAD_NOSUB = HEAD[:HEAD.index("        upper.weight = whole->weight")]
_MID = HEAD[HEAD.index("        upper.weight = whole->weight"):]
BODIES["fn_8048E748"]["sub_full"] = _HEAD_NOSUB + "        PalQuantLeafSub(&upper, whole, &lower);\n" + TAIL[len("        }\n"):]
BODIES["fn_8048E748"]["sub_var"] = HEAD + "            PalQuantLeafSplitVar(&lower, &upper);\n" + TAIL
XTRA = {"fn_8048E748": SUB_FULL + SUB_VAR}
