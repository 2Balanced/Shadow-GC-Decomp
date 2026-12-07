H = "    Float32 a = m[0], b = m[1], c = m[2];\n"
REPL = {
 "detfirst": [(H, "    Float32 det;\n" + H), ("    Float32 det;\n    Float32 s = 1.0f;\n", "    Float32 s = 1.0f;\n")],
 "detsfirst": [(H, "    Float32 det;\n    Float32 s = 1.0f;\n" + H), ("    Float32 det;\n    Float32 s = 1.0f;\n    Float32 r0", "    Float32 r0")],
 "sdetfirst": [(H, "    Float32 s = 1.0f;\n    Float32 det;\n" + H), ("    Float32 det;\n    Float32 s = 1.0f;\n    Float32 r0", "    Float32 r0")],
}
SCORE = ["fn_8040A4A8"]
