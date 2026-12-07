"""Wave 57 (R4): fn_80470C54 (41 rows; W56R4 mw_e 30). Vertex 1 needs its factor numbered above its
red/green products and its blue sum above its alpha product (build/t/vperm.py on colsim's graph);
vertex 0 the opposite (factor below the blue product, blue sum below the alpha product).
Result: sc_a and sc_b (one col for the four vertices, declared in the glyph block) give 0 rows
with the @N count unchanged; sc_a was kept (the macro then takes the colour as a parameter)."""
SCORE = ["fn_80470C54"]
_s = open("src/RenderWare/Rt2dFont.c", encoding="utf-8").read()
_m0 = _s.index("#define FONTSHADE(out, base, d, t)")
MAC = _s[_m0:_s.index("    } while (0)\n", _m0) + len("    } while (0)\n")]
COLLINE = [l for l in MAC.split("\n") if "RwRGBAReal col;" in l][0] + "\n"
MAC_NOCOL = MAC.replace(COLLINE, "")
assert MAC_NOCOL != MAC
TD = "                f32 t;\n"
assert TD in _s
REPL = {"cur": []}
REPL["sc_a"] = [(MAC, MAC_NOCOL), (TD, TD + "                RwRGBAReal col;\n")]
REPL["sc_b"] = [(MAC, MAC_NOCOL), (TD, "                RwRGBAReal col;\n" + TD)]
