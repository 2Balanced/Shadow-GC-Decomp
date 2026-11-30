"""Wave 44 (w5): fn_80496408: the raster format dispatch as a real switch (retail ends its compare
tree with `beq` to the first case body and `b` to the default; the ladder of ifs gave `beq`, `bne`)."""
import os
SCORE = ["fn_80496408"]
_p = os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwGameCubeRaster.c")
_src = open(_p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
_a = _src.index("dispatch:\n    if (sub == 0x600) goto case600;")
_b = _src.index("caseA00: {")
LADDER = _src[_a:_b]
LAB = [("caseA00: {", "    case 0xA00: {"), ("case200: {", "    case 0x200: {"), ("case100:\ncase300: {", "    case 0x100:\n    case 0x300: {"),
       ("case600: {", "    case 0x600: {"), ("case500: {", "    case 0x500: {"), ("case400: {", "    case 0x400: {"),
       ("case700: {", "    case 0x700: {"), ("case800: {", "    case 0x800: {"), ("case900: {", "    case 0x900: {")]
TAIL = "invalid_sub:\n    RW_ERROR(0x8000000D);\n    return 0;\n\nlow_kind:"
REPL = {
    "switch": [(LADDER, "dispatch:\n    switch (sub) {\n")] + LAB + [(TAIL, "    default:\n        RW_ERROR(0x8000000D);\n        return 0;\n    }\n\nlow_kind:")],
    "last_goto": [("    if (sub == 0xA00) goto caseA00;\n    if (sub != 0xA00) goto invalid_sub;\n", "    if (sub == 0xA00) goto caseA00;\n    goto invalid_sub;\n")],
}
