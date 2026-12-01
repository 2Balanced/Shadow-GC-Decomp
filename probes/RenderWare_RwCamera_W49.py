"""Wave 49 (r1): fn_804842C8, 2.0 first in the up doubling (retail fmuls f6,f5,f13)."""
SCORE = ["fn_804842C8"]
OLD = "    upX *= 2.0f;\n    upY *= 2.0f;\n    upZ *= 2.0f;\n"
REPL = {
 "c2first": [(OLD, "    upX = 2.0f * upX;\n    upY = 2.0f * upY;\n    upZ = 2.0f * upZ;\n")],
}
