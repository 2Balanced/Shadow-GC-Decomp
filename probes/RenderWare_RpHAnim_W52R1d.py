"""Wave 52 (R1), RpHAnim slerp: theta's sine through an inline that writes to its parameter (res2:
4 rows, the beta/alpha results then lose their registers), the other two with the x3 sine."""
SCORE = ["fn_80445E08", "fn_8044621C"]
exec(open("probes/RenderWare_RpHAnim_W52R1.py").read().split("RECIPS = {")[0])
def f(name, body):
    return "static inline float %s(float x) {\n" % name + body + "}"
B_RES2 = "    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    x += x3 * p;\n    return x;\n" % POLY
B_X3 = "    float x2 = x * x;\n    float x3 = x2 * x;\n    float p = %s;\n    return x + x3 * p;\n" % POLY
TWO = {
 "a": f("HAnimSin", B_X3) + "\n\n" + f("HAnimSinTheta", B_RES2),
 "b": f("HAnimSinTheta", B_RES2) + "\n\n" + f("HAnimSin", B_X3),
}
NEWR = "        recip = 1.0f / HAnimSinTheta(theta);\n        beta = HAnimSin(beta);\n        alpha = HAnimSin(alpha);\n        beta *= recip;\n        alpha *= recip;\n"
REPL = {}
for k, s in TWO.items():
    REPL[k] = [(SIN, s), (OLD, NEWR), (OLD, NEWR)]
# cosec form with the parameter written
REPL["cosec"] = [(SIN, X3 + "\n\nstatic inline float HAnimCosec(float x) {\n" + B_RES2.replace("    return x;\n", "    return 1.0f / x;\n") + "}"),
                 (OLD, NEWR.replace("1.0f / HAnimSinTheta(theta)", "HAnimCosec(theta)"))] * 1
REPL["cosec"].append(REPL["cosec"][1])
