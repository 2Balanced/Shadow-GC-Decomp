"""Wave 42, RenderWare/RpCollision.c: fn_80441188 (line query), the line's reciprocals and
tolerances."""
SCORE = ["fn_80441188"]
NL = chr(10)
I = "    "
R = "".join(I + "sectors.line.recip." + a + " = sectors.line.delta." + a + " == 0.0f ? 0.0f : 1.0f / sectors.line.delta." + a + ";" + NL for a in "xyz")
def r2(fmt): return "".join(I + fmt.replace("A", a) + NL for a in "xyz")
E = "".join(I + "sectors.line.epsilon." + a + " *= 0.000001f;" + NL for a in "xyz")
REPL = {
    "base": [],
    "ne": [(R, r2("sectors.line.recip.A = sectors.line.delta.A != 0.0f ? 1.0f / sectors.line.delta.A : 0.0f;"))],
    "ne0": [(R, r2("sectors.line.recip.A = 0.0f != sectors.line.delta.A ? 1.0f / sectors.line.delta.A : 0.0f;"))],
    "if": [(R, r2("sectors.line.recip.A = 0.0f;") .replace("", "") + "".join(I + "if (sectors.line.delta." + a + " != 0.0f) sectors.line.recip." + a + " = 1.0f / sectors.line.delta." + a + ";" + NL for a in "xyz"))],
    "eq0": [(R, r2("sectors.line.recip.A = 0.0f == sectors.line.delta.A ? 0.0f : 1.0f / sectors.line.delta.A;"))],
    "eps_c": [(E, r2("sectors.line.epsilon.A = 0.000001f * sectors.line.epsilon.A;"))],
}
REPL["ne_eps_c"] = REPL["ne"] + REPL["eps_c"]
REPL["eq0_eps_c"] = REPL["eq0"] + REPL["eps_c"]
