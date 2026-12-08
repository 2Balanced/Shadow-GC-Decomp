SCORE = ["fn_803F6A70", "fn_803F5858"]
D = "    s32 odd;\n    s32 sec;\n"
DN = "    s32 odd;\n"
S = "    sec = n / fps;\n    s = tc->v.s + sec;\n"
F = "    f = n - sec * fps;\n"
REPL = {"base": []}
REPL["a"] = [(D, DN), (S, "    s = tc->v.s + n / fps;\n"), (F, "    f = n % fps;\n")]
REPL["b"] = [(D, DN), (S, "    s = tc->v.s + n / fps;\n"), (F, "    f = n - n / fps * fps;\n")]
REPL["c"] = [(D, DN), (S, "    f = n % fps;\n    s = tc->v.s + n / fps;\n"), (F, "")]
REPL["d"] = [(D, DN), (S, "    s = n / fps;\n    f = n % fps;\n    s += tc->v.s;\n"), (F, "")]
REPL["e"] = [(D, DN), (S, "    s = n / fps;\n    s += tc->v.s;\n"), (F, "    f = n % fps;\n")]
REPL["g"] = [(D, DN), (S, "    s = tc->v.s + n / fps;\n"), (F, "    f = n - fps * (n / fps);\n")]
