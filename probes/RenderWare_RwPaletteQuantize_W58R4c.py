"""Wave 58 (R4): fn_8048DAC8 standalone and its expansions in fn_8048F1E4 from ONE body (so that
fn_8048F1E4's depth-limited call goes to fn_8048DAC8 as in retail). Measured (build/t/dac.py): a
standalone function numbers its declared locals in reverse declaration order, an expansion in
declaration order; retail needs g > b > a in both (r anywhere). Generated forms: channels kept as
the conversion expression in the compare or the store (common subexpressions), declaration orders."""
import re as _re, itertools, os as _os
SCORE = ["fn_8048DAC8", "fn_8048F1E4"]
s = open("src/RenderWare/RwPaletteQuantize.c", "rb").read().decode().replace("\r\n", "\n")
DAC = _re.search(r"/\* The colour a leaf stands for\. \*/\nvoid fn_8048DAC8\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n", s, _re.S).group(0)
PLC = _re.search(r"/\* The same colour as expanded.*?\nstatic inline void PalQuantLeafColour\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n", s, _re.S).group(0)
CALL = ("PalQuantLeafColour(&palette[index], &node->leaf);", "fn_8048DAC8(&palette[index], &node->leaf);")
CH = (("red", "r"), ("green", "g"), ("blue", "b"), ("alpha", "a"))
def mix(decl, modes, recip="inl", conv="rgba", pre="", post=""):
    m = "recip" if recip == "var" else "(1.0f / leaf->weight)"
    h = "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {\n    RwRGBAReal c;\n"
    if recip == "var":
        h += "    f32 recip = 1.0f / leaf->weight;\n"
    h += "".join("    s32 %s;\n" % p for p in decl) + "\n"
    h += "".join("    c.%s = leaf->%s * %s;\n" % (n, s_, m) for n, s_ in CH)
    h += "    fn_8048D85C(&c);\n"
    nm = dict((s_, n) for n, s_ in CH)
    E = lambda p: "(s32)(255.99f * c.%s)" % nm[p]
    h += "".join("    %s = %s;\n" % (p, E(p)) for p in conv if p in decl)
    for p in "rgba":
        md = modes.get(p, "v")
        cmp_ = E(p) if md in ("e", "x") else p
        st = E(p) if md in ("c", "x") else p
        h += "    color->%s = 255;\n    if (%s < 255) {\n        color->%s = %s;\n    }\n" % (nm[p], cmp_, nm[p], st)
    return [(DAC, "/* The colour a leaf stands for. */\n" + pre + h + "}\n" + post), (PLC, ""), CALL]
REPL = {"cur": [], "one": mix(list("rabg"), {})}
for md in ("c", "e"):
    for pat in itertools.product("vc", repeat=4):
        if "c" not in pat:
            continue
        mods = {ch: (md if f == "c" else "v") for ch, f in zip("rgba", pat)}
        for dec in ("rabg", "rgba", "bagr", "abgr", "argb"):
            REPL["mx_%s_%s_%s" % (md, "".join(pat), dec)] = mix(list(dec), mods)
