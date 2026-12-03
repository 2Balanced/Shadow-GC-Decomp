"""Wave 52 (R1), RpHAnim slerp: x3 sine plus forms that create the reciprocal's 1.0 later."""
SCORE = ["fn_80445E08", "fn_8044621C"]
exec(open("probes/RenderWare_RpHAnim_W52R1.py").read().split("RECIPS = {")[0])
RC = "static inline float HAnimRecip(float s) {\n    return 1.0f / s;\n}\n\n"
RC2 = "static inline float HAnimRecip(float s) {\n    float one = 1.0f;\n    return one / s;\n}\n\n"
RC3 = "static inline float HAnimCosec(float x) {\n    float s = HAnimSin(x);\n    return 1.0f / s;\n}\n\n"
RC4 = "static inline float HAnimCosec(float x) {\n    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    return 1.0f / (x + x3 * p);\n}\n\n" % POLY
SIGN = "/* Keyframe interpolate:"
V = {
 "recipfn": (RC, "        recip = HAnimRecip(HAnimSin(theta));\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"),
 "recipfn2": (RC2, "        recip = HAnimRecip(HAnimSin(theta));\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"),
 "recipfn3": (RC, "        recip = HAnimSin(theta);\n        recip = HAnimRecip(recip);\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"),
 "cosec3": (RC3, "        recip = HAnimCosec(theta);\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"),
 "cosec4": (RC4, "        recip = HAnimCosec(theta);\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"),
 "neg": ("", "        recip = -1.0f / -HAnimSin(theta);\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"),
 "sdiv": ("", "        {\n            float s = HAnimSin(theta);\n            beta = HAnimSin(beta);\n            alpha = HAnimSin(alpha);\n            recip = 1.0f / s;\n        }\n        beta *= recip;\n        alpha *= recip;\n"),
 "sdiv2": ("", "        {\n            float s = HAnimSin(theta);\n            recip = 1.0f / s;\n        }\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"),
}
REPL = {}
for k, (pre, r) in V.items():
    REPL[k] = [(SIN, X3), (SIGN, pre + SIGN), (OLD, r), (OLD, r)]
