"""Wave 55 (R5): fn_80466194 variants kept as whole files under build/t (var*.c, named by the
W55R5FILES environment variable, comma-separated): the function and the pragmas right round it."""
import os
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
HEAD = "u32 *fn_80466194("
PRE = ["#pragma opt_common_subs off\n", "#pragma opt_propagation off\n", "#pragma opt_lifetimes off\n"]
POST = ["#pragma opt_common_subs reset\n", "#pragma opt_propagation reset\n", "#pragma opt_lifetimes reset\n"]


def piece(s):
    a = s.index(HEAD)
    moved = True
    while moved:
        moved = False
        for p in PRE:
            if s[:a].endswith(p):
                a -= len(p)
                moved = True
    b = s.index("\n}\n", s.index(HEAD)) + 3
    moved = True
    while moved:
        moved = False
        for p in POST:
            if s[b:].startswith(p):
                b += len(p)
                moved = True
    return s[a:b]


F = piece(src)
REPL = {}
for n in os.environ.get("W55R5FILES", "").split(","):
    if n:
        t = open("build/t/%s.c" % n, encoding="utf-8", newline="").read().replace("\r\n", "\n")
        REPL[n] = [(F, piece(t))]
