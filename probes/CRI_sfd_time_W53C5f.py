SCORE = ["fn_803FCB28"]
F = """void fn_803FCB28(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = (tc->f + (tc->h * 215892 + (tc->m * 3598 + tc->m / 10 * 2 + tc->s * 60) + tc->f_18)) * 1000 +
         tc->half * 500;
    *unit = rate;
}
"""
FR = "tc->m * 3598 + tc->f_18 + tc->h * 215892 + tc->m / 10 * 2 + tc->s * 60 + tc->f"
FR0 = "tc->f + (tc->h * 215892 + (tc->m * 3598 + tc->m / 10 * 2 + tc->s * 60) + tc->f_18)"
def W(body):
    return [(F, "void fn_803FCB28(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {\n" + body + "    *unit = rate;\n}\n")]
REPL = {}
for k, fr in (("a", FR), ("b", FR0)):
    REPL[k+"1"] = W("    *t = (%s) * 1000 + tc->half * 1000 / 2;\n" % fr)
    REPL[k+"2"] = W("    s32 hf = tc->half;\n    *t = (%s) * 1000 + hf * 500;\n" % fr)
    REPL[k+"3"] = W("    s32 hf = tc->half * 500;\n    *t = (%s) * 1000 + hf;\n" % fr)
    REPL[k+"4"] = W("    s32 fr = %s;\n    s32 hf = tc->half;\n    *t = fr * 1000 + hf * 500;\n" % fr)
    REPL[k+"5"] = W("    s32 hf = tc->half;\n    s32 fr = %s;\n    *t = fr * 1000 + hf * 500;\n" % fr)
    REPL[k+"6"] = W("    s32 m = tc->m;\n    *t = (%s) * 1000 + tc->half * 500;\n" % fr.replace("tc->m", "m"))
    REPL[k+"7"] = W("    s32 fr;\n    s32 m = tc->m;\n    fr = %s;\n    *t = fr * 1000 + tc->half * 500;\n" % fr.replace("tc->m", "m"))
    REPL[k+"8"] = W("    *t = (%s) * 1000 + (tc->half * 1000 >> 1);\n" % fr)
