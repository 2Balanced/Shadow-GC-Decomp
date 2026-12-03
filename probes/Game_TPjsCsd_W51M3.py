"""Wave 51 (M3): fn_8003CEF8. Retail ands ok with fn_8003D080's result and truncates with clrlwi
(no operand clrlwi, no != 0) and returns ok as it is: ok and the return type are u8 (ok_u8_ret:
the and and the return match). Then the scene test, which retail materialises as a bool before the
GetScene temporary's destructor."""
SCORE = ["fn_8003CEF8"]
HEAD = 'extern "C" bool fn_8003CEF8(UnkCsdSceneSet_8003D5D8 *set'
OK = "    bool ok = true;\n"
V = "        bool valid = tour->GetScene() != lbl_805EE118;\n"
IFV = "        if (valid) {\n"
AND = "            ok = ok & fn_8003D080(set, tour, names[i]);\n"
F = '/* Adds the scenes of list named names (fn_8003CEF8); false when one is missing. */\n'
END = "/* The scene named name, or 0 (fn_8003CEAC). */"
def P(p):
    return [(F, "#pragma %s off\n" % p + F), (END, "#pragma %s reset\n" % p + END)]
HDR_U8 = {"Game/CsdSceneSet.h": [("bool fn_8003CEF8(", "u8 fn_8003CEF8(")]}
B = [(OK, "    u8 ok = true;\n"), (HEAD, HEAD.replace("bool", "u8", 1))]
REPL = {"base": [], "ok_u8_ret": B}
HDR = {"ok_u8_ret": HDR_U8}
VS = {
    "vb": V,
    "vu8": "        u8 valid = tour->GetScene() != lbl_805EE118;\n",
    "vint": "        int valid = tour->GetScene() != lbl_805EE118;\n",
    "vg": "        bool valid = tour->GetScene().Get() != lbl_805EE118.Get();\n",
    "vgu8": "        u8 valid = tour->GetScene().Get() != lbl_805EE118.Get();\n",
}
for vn, vv in VS.items():
    for pn in ["", "opt_propagation", "opt_common_subs", "opt_dead_assignments", "opt_lifetimes"]:
        n = vn + ("_" + pn if pn else "")
        REPL[n] = B + [(V, vv)] + (P(pn) if pn else [])
        HDR[n] = HDR_U8
