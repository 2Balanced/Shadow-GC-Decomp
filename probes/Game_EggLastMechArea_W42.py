"""Wave 42: fn_803349A0 with the part as a pointer to const."""
SCORE = ["fn_803349A0"]
REPL = {
  "base": [],
  "cpart": [('extern "C" int fn_803349A0(UnkPart_80334C78 *part) {', 'extern "C" int fn_803349A0(const UnkPart_80334C78 *part) {'),
            ("    if (fn_8033496C(part) && playerRow", "    if (fn_8033496C((UnkPart_80334C78 *)part) && playerRow")],
}
