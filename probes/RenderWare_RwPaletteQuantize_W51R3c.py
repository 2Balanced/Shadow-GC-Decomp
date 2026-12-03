"""Wave 51 (R3): fn_8048F1E4 with its recursion through an inline walk copy whose leaf case calls
fn_8048DAC8 (retail's depth-limited call); PalQuantLeafColour's declaration orders for that nesting."""
import itertools, os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwPaletteQuantize_W51R3.py")).read())
SCORE = ["fn_8048F1E4", "fn_8048DAC8"]
BASEV = [AP, FR, (OLDF, NEWF % 2)]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwPaletteQuantize.c"),
            encoding="utf-8").read().replace("\r\n", "\n")
a = _src.index("static inline void PalQuantLeafColour(RwRGBA *color, rwPalQuantLeaf *leaf) {")
b = _src.index("    fn_8048D85C(&c);", a)
OLDHEAD = _src[a:b]
NL = "\n"
REPL = {"w2": BASEV}
for recip in ("var", "inl"):
  for ty in ("s32", "int"):
   for cpos in ("first", "last"):
    for perm in itertools.permutations("rgba"):
        for style in ("one", "sep"):
            d = ("    %s " % ty + ", ".join(perm) + ";" + NL) if style == "one" else "".join("    %s %s;%s" % (ty, p, NL) for p in perm)
            cd = "    RwRGBAReal c;" + NL
            if cpos == "last":
                d, cd = d + cd, ""
            h = "static inline void PalQuantLeafColour(RwRGBA *color, rwPalQuantLeaf *leaf) {" + NL + cd
            if recip == "var":
                h += "    f32 recip = 1.0f / leaf->weight;" + NL + d + NL
                h += "".join("    c.%s = leaf->%s * recip;%s" % (n, s, NL) for n, s in (("red", "r"), ("green", "g"), ("blue", "b"), ("alpha", "a")))
            else:
                h += d + NL
                h += "".join("    c.%s = leaf->%s * (1.0f / leaf->weight);%s" % (n, s, NL) for n, s in (("red", "r"), ("green", "g"), ("blue", "b"), ("alpha", "a")))
            REPL["%s_%s_%s_%s_%s" % (recip, ty, cpos, "".join(perm), style)] = BASEV + [(OLDHEAD, h)]
