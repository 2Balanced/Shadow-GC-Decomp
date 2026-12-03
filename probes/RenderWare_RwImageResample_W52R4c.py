"""Wave 52 (R4): fn_8048A790, a row local reused for the row's address terms (a shared virtual
register would order the zeroing behind the pixel address in the first scheduling pass)."""
import os
SCORE = ["fn_8048A790", "fn_8048A96C"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImageResample.c"), encoding="utf-8").read().replace("\r\n", "\n")
P0 = "        srcYEnd = srcY + yStep - 1;\n        pixel = destImage->cpPixels + destImage->stride * y;\n        srcX = 0;\n"
def v(new):
    assert P0 in _o
    return [(P0, new)]
REPL = {
    "cur": [],
    "sx_prod": v("        srcYEnd = srcY + yStep - 1;\n        srcX = destImage->stride * y;\n        pixel = destImage->cpPixels + srcX;\n        srcX = 0;\n"),
    "x_prod": v("        srcYEnd = srcY + yStep - 1;\n        x = destImage->stride * y;\n        pixel = destImage->cpPixels + x;\n        srcX = 0;\n"),
    "sx_cp": v("        srcYEnd = srcY + yStep - 1;\n        srcX = (s32)destImage->cpPixels;\n        pixel = (u8 *)srcX + destImage->stride * y;\n        srcX = 0;\n"),
    "sx_prod_x": v("        srcYEnd = srcY + yStep - 1;\n        srcX = destImage->stride * y;\n        x = (s32)destImage->cpPixels;\n        pixel = (u8 *)x + srcX;\n        srcX = 0;\n"),
    "x_cp_sx_prod": v("        srcYEnd = srcY + yStep - 1;\n        x = (s32)destImage->cpPixels;\n        srcX = destImage->stride * y;\n        pixel = (u8 *)x + srcX;\n        srcX = 0;\n"),
    "pix_cp": v("        srcYEnd = srcY + yStep - 1;\n        pixel = destImage->cpPixels;\n        pixel += destImage->stride * y;\n        srcX = 0;\n"),
}
