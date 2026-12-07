"""Wave 54 (R4): fn_8048A790 prologue volatiles: retail colours the height load after the width
load and its xoris (width r3, height r7)."""
SCORE = ["fn_8048A790"]
XS = "    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);\n"
YS = "    yStep = 65536.0f * ((f32)sourceImage->height / (f32)destHeight);\n"
FL = "    destImage->flags |= sourceImage->flags & 2;\n"
DW = "    destWidth = destImage->width;\n"
DH = "    destHeight = destImage->height;\n"
SY = "    srcY = 0;\n"
REPL = {
    "swap": [(XS + YS, YS + XS)],
    "fl_after": [(FL + XS + YS, XS + YS + FL)],
    "fl_mid": [(FL + XS + YS, XS + FL + YS)],
    "sy_after": [(SY + FL + XS + YS, FL + XS + YS + SY)],
    "dh_dw": [(DW + DH, DH + DW)],
    "sy_first": [(DW + DH + SY, SY + DW + DH)],
    "ws": [(XS, "    xStep = 65536.0f * ((f32)sourceImage->width / destWidth);\n")],
    "hs": [(YS, "    yStep = 65536.0f * ((f32)sourceImage->height / destHeight);\n")],
    "ws_c": [(XS, "    xStep = (f32)sourceImage->width / (f32)destWidth * 65536.0f;\n")],
    "both_c": [(XS + YS, "    xStep = (f32)sourceImage->width / (f32)destWidth * 65536.0f;\n    yStep = (f32)sourceImage->height / (f32)destHeight * 65536.0f;\n")],
}
