"""Wave 58 (R3): @N cost measurement (not shapes): parts of fn_804754F4 replaced by calls."""
SCORE = ["fn_804754F4"]
ANCH = "void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth) {"
X = "void ExtLine(Rt2dPath *sub, const RwV2d *pos);\nvoid ExtLine2(Rt2dPath *sub, const RwV2d *pos);\n"
REPL = {
    "no_flatline": [(ANCH, X + ANCH), ("            SubPathLinetoFlat(sub, &p[3]);\n", "            ExtLine(sub, &p[3]);\n")],
    "no_stopline": [(ANCH, X + ANCH), ("        SubPathLineto(sub, &p[3]);\n", "        ExtLine(sub, &p[3]);\n")],
    "no_lines": [(ANCH, X + ANCH), ("            SubPathLinetoFlat(sub, &p[3]);\n", "            ExtLine(sub, &p[3]);\n"), ("        SubPathLineto(sub, &p[3]);\n", "        ExtLine2(sub, &p[3]);\n")],
    "no_close_diff": [("static inline f32 Diff(f32 a, f32 b) {\n    return a - b;\n}\n", "#define Diff(a, b) ((a) - (b))\n")],
}
