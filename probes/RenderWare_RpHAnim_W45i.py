"""Wave 45 (w1), RpHAnim: the reciprocal of the angle's sine."""
SCORE = ["fn_80445E08", "fn_8044621C"]
OLD = "        recip = 1.0f / HAnimSin(theta);\n"
INL = "static inline float HAnimRecip(float x) {\n    return 1.0f / x;\n}\n\n/* The arc cosine"
V = {
 "inl": [("/* The arc cosine", INL), (OLD, "        recip = HAnimRecip(HAnimSin(theta));\n"), (OLD, "        recip = HAnimRecip(HAnimSin(theta));\n")],
 "local": [(OLD, "        recip = HAnimSin(theta);\n        recip = 1.0f / recip;\n"), (OLD, "        recip = HAnimSin(theta);\n        recip = 1.0f / recip;\n")],
 "one": [(OLD, "        recip = 1.0f;\n        recip /= HAnimSin(theta);\n"), (OLD, "        recip = 1.0f;\n        recip /= HAnimSin(theta);\n")],
 "first": [("        beta *= theta;\n        alpha *= theta;\n" + OLD, OLD + "        beta *= theta;\n        alpha *= theta;\n")] * 2,
 "decl": [("        float recip;\n        beta *= theta;\n        alpha *= theta;\n" + OLD, "        float recip = 1.0f / HAnimSin(theta);\n        beta *= theta;\n        alpha *= theta;\n")] * 2,
}
REPL = V
