# Wave 57 (C6): cftcnv @N. Retail's first constant (fn_80408740's) is @55, ours @63: 8 more
# temporaries before it. In CRI/cft.c each `for` costs one @N more than the same `while` (W57c6p);
# fn_80408740 has four for loops, and the clamp is an expanded inline.
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")


def fn_text(name):
    a = re.search(r"void " + name + r"\([^;{]*\) \{" + "\n", SRC).start()
    e = SRC.index("\n}\n", a) + 3
    return SRC[a:e]


def towhile_all(f):
    out = []
    pos = 0
    for m in re.finditer(r"^( *)for \(([^;]*); ([^;]*); ([^)]*)\) \{\n", f, re.M):
        pass
    while True:
        m = re.search(r"^( *)for \(([^;]*); ([^;]*); ([^)]*)\) \{\n", f, re.M)
        if not m:
            return f
        ind, init, cond, step = m.groups()
        close = "\n" + ind + "}\n"
        e = f.index(close, m.end() - 1)
        body = f[m.end():e + 1]
        rep = (ind + init + ";\n" if init else "") + "%swhile (%s) {\n%s%s    %s;\n%s}\n" % (ind, cond, body, ind, step, ind)
        f = f[:m.start()] + rep + f[e + len(close):]


F740 = fn_text("fn_80408740")
FBB8 = fn_text("fn_80408BB8")
FF2C = fn_text("fn_80408F2C")
REPL = {"base": [],
        "w740": [(F740, towhile_all(F740))],
        "wall3": [(F740, towhile_all(F740)), (FBB8, towhile_all(FBB8)), (FF2C, towhile_all(FF2C))],
        }
SCORE = ["fn_80408680", "fn_80408740", "fn_80408BB8", "fn_80408F2C", "fn_80409C84", "fn_80409D20"]
# The clamp written out (an expanded inline costs its definition and each expansion numbers):
# lo/hi locals assigned hi first keep 255.0 ahead of 68.0 in the pool.
W740 = towhile_all(F740)
C1 = "        v = 4.6363635f * cft_clip((Float32)i - 68.0f, 0.0f, 255.0f) + 0.5f;\n"
C2 = "        v = 2.2972972f * cft_clip(247.0f - (Float32)i, 0.0f, 255.0f) + 0.5f;\n"
assert W740.count(C1) == 1 and W740.count(C2) == 1
def X(f, var):
    D = "    Sint32 i;\n    Float32 v;\n"
    assert f.count(D) == 1
    if var == "X1":
        f = f.replace(D, "    Sint32 i;\n    Float32 v, x, lo, hi;\n")
        f = f.replace(C1, "        hi = 255.0f;\n        lo = 0.0f;\n        x = (Float32)i - 68.0f;\n        v = 4.6363635f * (x < lo ? lo : (x > hi ? hi : x)) + 0.5f;\n")
        f = f.replace(C2, "        hi = 255.0f;\n        lo = 0.0f;\n        x = 247.0f - (Float32)i;\n        v = 2.2972972f * (x < lo ? lo : (x > hi ? hi : x)) + 0.5f;\n")
    if var == "X2":
        f = f.replace(D, "    Sint32 i;\n    Float32 v, x;\n")
        f = f.replace(C1, "        x = (Float32)i - 68.0f;\n        v = 4.6363635f * (x < 0.0f ? 0.0f : (x > 255.0f ? 255.0f : x)) + 0.5f;\n")
        f = f.replace(C2, "        x = 247.0f - (Float32)i;\n        v = 2.2972972f * (x < 0.0f ? 0.0f : (x > 255.0f ? 255.0f : x)) + 0.5f;\n")
    return f
REPL["X1"] = [(F740, X(W740, "X1"))]
REPL["X2"] = [(F740, X(W740, "X2"))]
