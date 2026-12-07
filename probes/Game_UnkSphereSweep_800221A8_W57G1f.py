"""Wave 57 (agent G1): fn_800221A8 matches with p_top of W57G1e (0 rows), its unit's first
constant @1169 against retail's @1184. The three range blocks (y, x, z), whose gotos read like an
inline function's early returns, as one inline function (rg_*): 939 to 944 rows, @N 64 fewer.
The window from the sixth constant to the last: LengthSq (dd only) with two named squares (ls_xy)
gives retail's 284 with both functions at 0 rows (kept); ls_x 0 rows, 283; ls_yz 2 rows. k
forms (k_asg is contrived): h as a later web of scale with k written out or kept (hw_*) 10 to
11 rows; k written out (h_cse) 10."""
import importlib.util, os
_s = importlib.util.spec_from_file_location("e", os.path.join(os.path.dirname(os.path.abspath(__file__)), "Game_UnkSphereSweep_800221A8_W57G1e.py"))
_e = importlib.util.module_from_spec(_s); _s.loader.exec_module(_e)
SCORE = ["fn_800221A8", "fn_80023B28"]
PT = _e.REPL["p_top"]
def block(ax, lab):
    return """    {
        float hi;
        float lo = center->%(a)s - (0.001f + radius);
        hi = center->%(a)s + (0.001f + radius);
        bool below = false;
        bool down = move->%(a)s < 0.0f;
        if (down) {
            lo += move->%(a)s;
        }
        if (!down) {
            hi += move->%(a)s;
        }
        if (v[0]->%(a)s < lo) {
            below = true;
        } else if (v[0]->%(a)s <= hi) {
            goto %(l)s;
        }
        if (v[1]->%(a)s < lo) {
            if (!below) {
                goto %(l)s;
            }
        } else if (v[1]->%(a)s > hi) {
            if (below) {
                goto %(l)s;
            }
        } else {
            goto %(l)s;
        }
        if (v[2]->%(a)s < lo) {
            if (!below) {
                goto %(l)s;
            }
            return false;
        } else if (v[2]->%(a)s > hi) {
            if (below) {
                goto %(l)s;
            }
            return false;
        } else {
            goto %(l)s;
        }
    }
%(l)s:
""" % {"a": ax, "l": lab}
OLD = block("y", "insideY") + block("x", "insideX") + block("z", "insideZ")
def inline(sig, r):
    return """/* Whether the sweep of the sphere along one axis (its centre c moved by m, the radius r) meets
 * the span of the triangle's corners a, b and cc on that axis. */
inline bool Overlaps(%s) {
    float hi;
    float lo = c - (0.001f + %s);
    hi = c + (0.001f + %s);
    bool below = false;
    bool down = m < 0.0f;
    if (down) {
        lo += m;
    }
    if (!down) {
        hi += m;
    }
    if (a < lo) {
        below = true;
    } else if (a <= hi) {
        return true;
    }
    if (b < lo) {
        if (!below) {
            return true;
        }
    } else if (b > hi) {
        if (below) {
            return true;
        }
    } else {
        return true;
    }
    if (cc < lo) {
        if (!below) {
            return true;
        }
        return false;
    } else if (cc > hi) {
        if (below) {
            return true;
        }
        return false;
    } else {
        return true;
    }
}

""" % (sig, r, r)
USE = "".join("""    if (!Overlaps(center->%s, move->%s, v[0]->%s, v[1]->%s, v[2]->%s, radius)) {
        return false;
    }
""" % ((a,) * 5) for a in "yxz") + "\n"
ANCH = "/* ---- The sphere against a triangle ---- */\n"
REPL = {"p_top": PT}
REPL["rg_ref"] = PT + [(OLD, USE), (ANCH, inline("const float &c, const float &m, const float &a, const float &b, const float &cc, const float &r", "r") + ANCH)]
REPL["rg_val"] = PT + [(OLD, USE), (ANCH, inline("const float &c, const float &m, const float &a, const float &b, const float &cc, float r", "r") + ANCH)]
REPL["rg_allval"] = PT + [(OLD, USE), (ANCH, inline("float c, float m, float a, float b, float cc, float r", "r") + ANCH)]

# The @N window between the sixth constant and the last (fn_80023B28 and the functions emitted
# after it) is 285 with DotV for np and nn, retail's 284: LengthSq (dd only) with one local fewer.
LS = """inline float LengthSq(const Vec3f &v) {
    float x = v.x * v.x;
    float y = v.y * v.y;
    float z = v.z * v.z;
    return z + (x + y);
}
"""
REPL = {"p_top": PT}
REPL["ls_xy"] = PT + [(LS, """inline float LengthSq(const Vec3f &v) {
    float x = v.x * v.x;
    float y = v.y * v.y;
    return v.z * v.z + (x + y);
}
""")]
REPL["ls_yz"] = PT + [(LS, """inline float LengthSq(const Vec3f &v) {
    float y = v.y * v.y;
    float z = v.z * v.z;
    return z + (v.x * v.x + y);
}
""")]
REPL["ls_x"] = PT + [(LS, """inline float LengthSq(const Vec3f &v) {
    float x = v.x * v.x;
    return v.z * v.z + (x + v.y * v.y);
}
""")]

# k as the assignment inside o.x's product (k_asg) is contrived. k as a common subexpression
# (W57G1d k_cse) swaps h and k (h is a declared local, coloured after it): h as a later web of
# scale (numbered above the declared locals), k written out or kept.
LSX = REPL["ls_xy"]
H = """    float h = scale * inv;
    if (h <= -radius) {
        return false;
    }
    float k;
    o.x = n.x * (k = -(inv * h));
    o.y = n.y * k;
    o.z = n.z * k;
    float a = Abs(h);
"""
REPL = {"ls_xy": LSX}
REPL["hw_cse"] = LSX + [(H, """    scale *= inv;
    if (scale <= -radius) {
        return false;
    }
    o.x = n.x * -(inv * scale);
    o.y = n.y * -(inv * scale);
    o.z = n.z * -(inv * scale);
    float a = Abs(scale);
""")]
REPL["hw_k"] = LSX + [(H, """    scale *= inv;
    if (scale <= -radius) {
        return false;
    }
    float k = -(inv * scale);
    o.x = n.x * k;
    o.y = n.y * k;
    o.z = n.z * k;
    float a = Abs(scale);
""")]
REPL["hw_k2"] = LSX + [(H, """    scale = scale * inv;
    if (scale <= -radius) {
        return false;
    }
    float k = -(inv * scale);
    o.x = n.x * k;
    o.y = n.y * k;
    o.z = n.z * k;
    float a = Abs(scale);
""")]
REPL["h_cse"] = LSX + [(H, """    float h = scale * inv;
    if (h <= -radius) {
        return false;
    }
    o.x = n.x * -(inv * h);
    o.y = n.y * -(inv * h);
    o.z = n.z * -(inv * h);
    float a = Abs(h);
""")]
