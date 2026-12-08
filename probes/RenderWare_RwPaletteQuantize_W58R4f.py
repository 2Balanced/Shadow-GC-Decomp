# Wave 58 R4: fn_8048FAB0 with the width, column, height and destination declared once at function
# level (each case's uses are webs of them; colsim: retail's registers), the source pointer per
# row and the palette per case; plus wave 58's W58R4e levers (non-const image, unsigned counters,
# the high nibble masked, the 32-bit source stepped before the call). Generator: fabgen below.
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "build", "t"))
SCORE = ["fn_8048FAB0"]
SYMBOLS = {"fn_8048FAB0": "void fn_8048FAB0(u8 *dstPixels, s32 dstStride, s32 dstDepth, RwBool dstPacked, rwPalQuant *pq,"}
import fabgen as _fg
_src = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "src", "RenderWare", "RwPaletteQuantize.c"), "rb").read().decode().replace("\r\n", "\n")
_i = _src.index("void fn_8048FAB0(")
_OLD = _src[_i:_src.index("\n}\n", _i) + 3]
def _spec(perm, pre=False):
    return {"fdecl": [] if pre else list(perm), "pre": list(perm) if pre else [],
            "A": (["palette"], ["src"]), "B": ([], ["color"]), "C": (["palette"], ["src"]), "D": ([], ["color"])}
REPL = {}
for _p in (("width", "x", "height", "dst"), ("height", "width", "dst", "x"), ("dst", "x", "height", "width")):
    for _pre in (False, True):
        REPL[("pre_" if _pre else "post_") + "-".join(_p)] = [(_OLD, _fg.gen(_spec(_p, _pre)))]
# The palette cases' colour pointer and shift: retail colours the shift first (r8, pointer r9).
_BEST = _fg.gen(_spec(("width", "x", "height", "dst")))
_CP = "                    RwRGBA *color = &palette[*src++];\n                    s32 shift = 8 - palQuantDepth;\n"
assert _BEST.count(_CP) == 2
REPL["sw_init"] = [(_OLD, _BEST.replace(_CP, "                    s32 shift = 8 - palQuantDepth;\n                    RwRGBA *color = &palette[*src++];\n"))]
REPL["sw_decl"] = [(_OLD, _BEST.replace(_CP, "                    s32 shift;\n                    RwRGBA *color;\n\n                    color = &palette[*src++];\n                    shift = 8 - palQuantDepth;\n"))]
REPL["sw_decl2"] = [(_OLD, _BEST.replace(_CP, "                    s32 shift;\n                    RwRGBA *color;\n\n                    shift = 8 - palQuantDepth;\n                    color = &palette[*src++];\n"))]
REPL["no_color"] = [(_OLD, _BEST.replace(_CP, "                    s32 shift = 8 - palQuantDepth;\n").replace("PALQUANTADDRESS(color, shift), palQuantDepth);\n\n                    if", "PALQUANTADDRESS(&palette[*src], shift), palQuantDepth);\n\n                    src++;\n                    if"))]
