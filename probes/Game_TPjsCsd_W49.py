"""Wave 49: fn_8003CEF8, the scene test spelled with Get()."""
SCORE = ["fn_8003CEF8"]
OK = "    bool ok = true;\n    for (int i = 0; i < count; i++) {\n"
OKI = "    int i;\n    bool ok = true;\n    for (i = 0; i < count; i++) {\n"
V = "        bool valid = tour->GetScene() != lbl_805EE118;\n"
AND = "            ok = ok & fn_8003D080(set, tour, names[i]);\n"
ANDEQ = "            ok &= fn_8003D080(set, tour, names[i]);\n"
VG = "        bool valid = tour->GetScene().Get() != lbl_805EE118.Get();\n"
VGr = "        bool valid = lbl_805EE118.Get() != tour->GetScene().Get();\n"
VGi = "        int valid = tour->GetScene().Get() != lbl_805EE118.Get();\n"
REPL = {}
for vn, vv in [("g", VG), ("gr", VGr), ("gi", VGi)]:
    REPL[vn] = [(V, vv)]
    REPL[vn + "_i"] = [(V, vv), (OK, OKI)]
    REPL[vn + "_i_andeq"] = [(V, vv), (OK, OKI), (AND, ANDEQ)]
    REPL[vn + "_andeq"] = [(V, vv), (AND, ANDEQ)]
