"""Wave 49 (r2): fn_8049572C's 32-bit row set-up: the line and line offset left inside the inner
loop for the loop-invariant pass to hoist (generated after the offset's zero)."""
SCORE = ["fn_8049572C"]
LO = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            tileOffset = 0;\n"
AT = "                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);\n                from = (u16 *)(line + offset);\n"
REPL = {
  "both": [(LO, "            tileOffset = 0;\n"), (AT, "                at = (tileOffset << 2) + ((((y & 3) << 2) + (x & 3)) << 1);\n                from = (u16 *)(src + srcRow + offset);\n")],
  "lo": [(LO, "            line = src + srcRow;\n            tileOffset = 0;\n"), (AT, "                at = (tileOffset << 2) + ((((y & 3) << 2) + (x & 3)) << 1);\n                from = (u16 *)(line + offset);\n")],
  "line": [(LO, "            lineOffset = (y & 3) << 2;\n            tileOffset = 0;\n"), (AT, "                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);\n                from = (u16 *)(src + srcRow + offset);\n")],
  "both2": [(LO, "            tileOffset = 0;\n"), (AT, "                at = (tileOffset << 2) + ((((y & 3) << 2) + (x & 3)) << 1);\n                from = (u16 *)((src + srcRow) + offset);\n")],
}
