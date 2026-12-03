A = "AimBarrel__9EggCannonFQ25boost21shared_ptr<8CharInfo>f"
SCORE = [A]
OLD = "    return degrees * (lbl_805FAD38 / 180.0f);"
REPL = {
    "base": [],
    "cptr": [(OLD, "    return degrees * (*(const float *)&lbl_805FAD38 / 180.0f);")],
    "cref": [(OLD, "    const float &pi = lbl_805FAD38;\n    return degrees * (pi / 180.0f);")],
}
HDR = {"hconst": {"Game/GadgetUtil.h": [("extern float lbl_805FAD38; /* pi */", "extern const float lbl_805FAD38; /* pi */")]}}
