# Wave 44: RtCharsetSetColors (fn_80478C14): W44's body (no helper, 24 rows) as a static function
# that the public function wraps (an inline's parameters rank above its caller's, RwString), with
# its parameters in other orders; and the colours copied to locals declared first.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RtCharset_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80478C14"]
HEAD = "RtCharset *fn_80478C14(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {"
P = {"c": ("RtCharset *charSet", "charSet"), "f": ("const RwRGBA *foreGround", "foreGround"), "b": ("const RwRGBA *backGround", "backGround")}
REPL = {}
for decl in ("sxricwnypfl", "ricwnypflsx", "risxcwnypfl", "sxrifcwnypl"):
    base = _m.body(decl, "do1", "chain", 1, 1, "c")
    REPL["plain_" + decl] = [(_m.OLD, base)]
    for po in itertools.permutations("cfb"):
        for kw in ("static", "static inline"):
            inner = base.replace(HEAD, kw + " RtCharset *CharsetSetColors(" + ", ".join(P[k][0] for k in po) + ") {")
            wrap = HEAD + "\n    return CharsetSetColors(" + ", ".join(P[k][1] for k in po) + ");\n}\n"
            inner = inner.replace("#pragma opt_strength_reduction reset\n", wrap + "#pragma opt_strength_reduction reset\n")
            REPL["wrap_%s_%s_%s" % (decl, "".join(po), kw.replace(" ", ""))] = [(_m.OLD, inner)]
    for lo in ("fb", "bf"):
        D = {"f": "    const RwRGBA *fg = foreGround;\n", "b": "    const RwRGBA *bg = backGround;\n"}
        b2 = base.replace(HEAD + "\n", HEAD + "\n" + "".join(D[k] for k in lo)).replace("palette[0] = *backGround;", "palette[0] = *bg;").replace("palette[1] = *foreGround;", "palette[1] = *fg;")
        REPL["copy_%s_%s" % (decl, lo)] = [(_m.OLD, b2)]
