# Wave 57 (C6): W57c6p found every `for` loop of fn_8040A630 written as `while` costs one @N
# less with the same code. Ours has 5 @N more than retail before fn_8040A4A8's 1.0f (@113 vs
# @108), and fn_80409E1C, fn_8040A0E0 and fn_8040A30C have five for loops between them: each
# written as a while loop in turn, and all five.
import os, re, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")


def fn_text(name):
    a = re.search(r"void " + name + r"\([^;{]*\) \{" + "\n", SRC).start()
    e = SRC.index("\n}\n", a) + 3
    return SRC[a:e]


def towhile(f, init, cond, step, ind):
    """`for (init; cond; step) {` ... matching `}` -> init; while (cond) { ... step; }"""
    head = "%sfor (%s; %s; %s) {\n" % (ind, init, cond, step)
    a = f.index(head)
    close = "\n" + ind + "}\n"
    e = f.index(close, a)
    body = f[a + len(head):e + 1]
    return f[:a] + "%s%s;\n%swhile (%s) {\n%s%s    %s;\n%s}\n" % (ind, init, ind, cond, body, ind, step, ind) + f[e + len(close):]


E1C = fn_text("fn_80409E1C")
A0E = fn_text("fn_8040A0E0")
A30 = fn_text("fn_8040A30C")
LOOPS = {
    "e": (E1C, ("i = 0", "i < 256", "i++", "    ")),
    "ay": (A0E, ("y = 0", "y < bh", "y++", "    ")),
    "ax": (A0E, ("x = 0", "x < bw", "x++", "        ")),
    "by": (A30, ("y = 0", "y < bh", "y++", "    ")),
    "bx": (A30, ("x = 0", "x < bw", "x++", "        ")),
}
REPL = {"base": []}
for k, (f, sp) in LOOPS.items():
    REPL["w_" + k] = [(f, towhile(f, *sp))]
e2 = towhile(E1C, *LOOPS["e"][1])
a2 = towhile(towhile(A0E, *LOOPS["ay"][1]), *LOOPS["ax"][1])
b2 = towhile(towhile(A30, *LOOPS["by"][1]), *LOOPS["bx"][1])
REPL["w_all"] = [(E1C, e2), (A0E, a2), (A30, b2)]
SCORE = ["fn_80409E1C", "fn_8040A0E0", "fn_8040A30C", "fn_8040A044", "fn_8040A4A8"]
# fn_8040A044's if/else (atn: if/else costs 3 numbers, an if with an early return or a
# conditional-expression statement 2), on top of the four while loops of fn_8040A0E0/fn_8040A30C.
A44 = fn_text("fn_8040A044")
IFE = ("    if (m == NULL) {\n        fn_8040A30C(&dst, &arg);\n    } else {\n        fn_8040A0E0(&dst, &arg, m);\n    }\n")
assert A44.count(IFE) == 1
W4 = [(A0E, a2), (A30, b2)]
A44V = {
    "ret": "    if (m == NULL) {\n        fn_8040A30C(&dst, &arg);\n        return;\n    }\n    fn_8040A0E0(&dst, &arg, m);\n",
    "retn": "    if (m != NULL) {\n        fn_8040A0E0(&dst, &arg, m);\n        return;\n    }\n    fn_8040A30C(&dst, &arg);\n",
    "tern": "    m == NULL ? fn_8040A30C(&dst, &arg) : fn_8040A0E0(&dst, &arg, m);\n",
    "ifn": "    if (m != NULL) {\n        fn_8040A0E0(&dst, &arg, m);\n    } else {\n        fn_8040A30C(&dst, &arg);\n    }\n",
    "ifm": "    if (m) {\n        fn_8040A0E0(&dst, &arg, m);\n    } else {\n        fn_8040A30C(&dst, &arg);\n    }\n",
}
REPL["w4"] = list(W4)
for k, t in A44V.items():
    REPL["w4_" + k] = W4 + [(IFE, t)]
