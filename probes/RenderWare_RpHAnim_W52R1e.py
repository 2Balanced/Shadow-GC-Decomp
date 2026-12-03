"""Wave 52 (R1), RpHAnim slerp: a cosecant over the x3 sine, its parameter written."""
SCORE = ["fn_80445E08", "fn_8044621C"]
exec(open("probes/RenderWare_RpHAnim_W52R1.py").read().split("RECIPS = {")[0])
NEWR = "        recip = HAnimCosec(theta);\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"
C = {
 "c1": "static inline float HAnimCosec(float x) {\n    x = HAnimSin(x);\n    return 1.0f / x;\n}",
 "c2": "static inline float HAnimCosec(float x) {\n    float s = HAnimSin(x);\n    return 1.0f / s;\n}",
}
REPL = {k: [(SIN, X3 + "\n\n" + v), (OLD, NEWR), (OLD, NEWR)] for k, v in C.items()}
