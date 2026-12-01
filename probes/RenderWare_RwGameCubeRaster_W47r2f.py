"""Wave 47 (r2): fn_8049572C's 32-bit case: lineOffset as one operation (scheduler)."""
SCORE = ["fn_8049572C"]
L = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            tileOffset = 0;\n"
SP = {"u1": "((RwUInt32)y & 3) << 2", "u2": "((RwUInt32)y << 2) & 12", "u3": "(RwUInt32)y % 4 * 4", "u4": "(RwInt32)(((RwUInt32)y & 3) << 2)",
      "s1": "(y << 2) & 12", "s2": "(y & 3) * 4", "s3": "y % 4 * 4", "s4": "4 * (y & 3)", "s5": "(y * 4) & 12", "s6": "(y << 2) & 0xF", "s7": "((y & 3) << 2) & 12"}
REPL = {}
for k, v in SP.items():
    REPL[k] = [(L, L.replace("(y & 3) << 2", v))]
    REPL[k + "_ln"] = [(L, "            line = src + srcRow;\n            lineOffset = %s;\n            tileOffset = 0;\n" % v)]
