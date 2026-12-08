"""Wave 58 (R3): fn_804754F4: shapes measured by the 0.5f constant's @N (retail @144, ours @159)."""
SCORE = ["fn_804754F4"]
STOP = """    RwBool stop = --depth < 0;

    if (stop) {
"""
FLATCALL = "            SubPathLinetoFlat(sub, &p[3]);\n"
FLATTEST = """        flat = blen * ((ax * ax + ay * ay) - tolerance) < dot * dot;
        if (flat) {
            f32 cx = p[2].x - x0;
            f32 cy = p[2].y - y0;

            dot = cx * bx + cy * by;
            flat = blen * ((cx * cx + cy * cy) - tolerance) < dot * dot;
        }
        if (flat) {
"""
REPL = {
    "base": [],
    "nostop": [(STOP, "    if (--depth < 0) {\n")],
    "lineto2": [(FLATCALL, "            SubPathLineto(sub, &p[3]);\n")],
}
