"""Wave 51 (R3): fn_8048F1E4 calling fn_8048DAC8 itself (retail's depth-limited call goes there):
one body for both, over the channel declaration orders and the reciprocal's spelling."""
import itertools
SCORE = ["fn_8048DAC8", "fn_8048F1E4"]
_src = open(__file__.replace("probes", "src").rsplit("/", 1)[0] if False else
            __import__("os").path.join(__import__("os").path.dirname(__file__), "..", "src", "RenderWare",
                                       "RwPaletteQuantize.c"), encoding="utf-8", newline="").read()
NL = "\n"
_src = _src.replace("\r\n", "\n")
a = _src.index("void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {")
b = _src.index("    fn_8048D85C(&c);", a)
OLDHEAD = _src[a:b]
CALL = "            PalQuantLeafColour(&palette[index], &node->leaf);"
CALL2 = "            fn_8048DAC8(&palette[index], &node->leaf);"
REPL = {"base": [], "call": [(CALL, CALL2)]}
CH = ["r", "g", "b", "a"]
for recip in ("var", "inl"):
  for ty in ("s32", "int"):
   for cpos in ("first", "last"):
    for perm in itertools.permutations(CH):
        for style in ("one", "sep"):
            d = ("    %s " % ty + ", ".join(perm) + ";" + NL) if style == "one" else "".join("    %s %s;%s" % (ty, p, NL) for p in perm)
            cd = "    RwRGBAReal c;" + NL
            if cpos == "last":
                d, cd = d + cd, ""
            h = "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {" + NL + cd
            if recip == "var":
                h += "    f32 recip = 1.0f / leaf->weight;" + NL + d + NL
                h += "".join("    c.%s = leaf->%s * recip;%s" % (n, s, NL) for n, s in (("red", "r"), ("green", "g"), ("blue", "b"), ("alpha", "a")))
            else:
                h += d + NL
                h += "".join("    c.%s = leaf->%s * (1.0f / leaf->weight);%s" % (n, s, NL) for n, s in (("red", "r"), ("green", "g"), ("blue", "b"), ("alpha", "a")))
            REPL["%s_%s_%s_%s_%s" % (recip, ty, cpos, "".join(perm), style)] = [(CALL, CALL2), (OLDHEAD, h)]
