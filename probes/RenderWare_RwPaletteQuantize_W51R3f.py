"""Wave 51 (R3): one leaf-colour body for fn_8048DAC8 and its expansions in fn_8048F1E4: some
channels as declared locals (perm order), others left as the conversion expression (CSE temps)."""
import itertools, os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwPaletteQuantize_W51R3e.py")).read())
NAMES = {"r": "red", "g": "green", "b": "blue", "a": "alpha"}
REPL = {}
for recip in ("inl", "var"):
    for perm in itertools.permutations("rgba"):
        for mask in range(1, 16):
            temps = [p for i, p in enumerate(perm) if mask & (1 << i)]
            decl = [p for p in perm if p not in temps]
            h = "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {\n    RwRGBAReal c;\n"
            if recip == "var":
                h += "    f32 recip = 1.0f / leaf->weight;\n"
            h += "".join("    s32 %s;\n" % p for p in decl) + "\n"
            m = "recip" if recip == "var" else "(1.0f / leaf->weight)"
            h += "".join("    c.%s = leaf->%s * %s;\n" % (n, s, m) for n, s in (("red", "r"), ("green", "g"), ("blue", "b"), ("alpha", "a")))
            h += "    fn_8048D85C(&c);\n"
            h += "".join("    %s = (s32)(255.99f * c.%s);\n" % (p, NAMES[p]) for p in "rgba" if p in decl) + "\n"
            cl = CL
            for p in temps:
                cl = cl.replace("(%s < 255)" % p, "((s32)(255.99f * c.%s) < 255)" % NAMES[p])
                cl = cl.replace("= %s;" % p, "= (s32)(255.99f * c.%s);" % NAMES[p])
            h += cl + "}\n"
            if mask == 15 and perm != tuple("rgba"):
                continue
            REPL["t_%s_%s_%d" % (recip, "".join(perm), mask)] = [(CALL, CALL2), (OLD, h)]
