# Wave 57 (C6): fn_8040A630 matches with five reused variables (W57c6o: lower ramp on i/v, upper
# ramp index/value/result on j/t/v or j/t/i), +5 @N. The 0.0f stand-in moved ahead of fn_8040AB94
# gives 4 back; here each loop is spelt for/while in turn to find the one number left (the
# code must stay the same: rows 0, @N @26 @27 @29 @113 @176).
import os, re, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
CI = SRC[SRC.index("/* Stand-in (dropped by the link): retail's .rodata has a 0.0f"):SRC.index("// lbl_8051A258: cft build")]
FIN = "/* Finish. */\nvoid fn_8040AB94(void) {\n}\n"
assert SRC.count(FIN) == 1


def fn(sp, decl="    Sint32 i, v, j, t, h0;\n", res="v"):
    L = []
    L.append(H + decl)
    L.append("    i = 0;\n    v = 0;\n")
    body1 = "        r0[i++] = v++;\n        r0[i++] = v;\n        v += 2;\n"
    L.append({"w": "    while (i < 16) {\n" + body1 + "    }\n",
              "f": "    for (; i < 16;) {\n" + body1 + "    }\n"}[sp[0]])
    def loop(k, init, cond, step, body):
        if sp[k] == "f":
            return "    for (%s; %s; %s) {\n%s    }\n" % (init, cond, step, body)
        return ("    %s;\n" % init if init else "") + "    while (%s) {\n%s        %s;\n    }\n" % (cond, body, step)
    L.append(loop(1, "", "i < 0xB0", "i += 2", "        r0[i] = v;\n        r0[i + 1] = v;\n        v++;\n"))
    L.append(loop(2, "", "i < 0xC0", "i++", "        r0[i] = v;\n        v++;\n"))
    L.append(loop(3, "", "i < 0x100", "i++", "        r0[i] = v < 0xFF ? v : 0xFF;\n        v += 2;\n"))
    L.append("    i = 0x80;\n    v = i;\n")
    L.append(loop(4, "", "i > 0x68", "i -= 3", "        r1[i] = v;\n        r2[i] = v;\n        r1[i - 1] = v;\n        r2[i - 1] = v;\n"
                  "        r1[i - 2] = v;\n        r2[i - 2] = v;\n        v--;\n"))
    L.append(loop(5, "j = i", "j >= 0", "j--", "        t = v * j / i;\n        r1[j] = t;\n        r2[j] = t;\n"))
    L.append("    j = 0x80;\n    t = j;\n")
    L.append(loop(6, "", "j < 0x98", "j += 3", "        r1[j] = t;\n        r2[j] = t;\n        r1[j + 1] = t;\n        r2[j + 1] = t;\n"
                  "        r1[j + 2] = t;\n        r2[j + 2] = t;\n        t++;\n"))
    L.append("    h0 = j;\n")
    L.append(loop(7, "", "j <= 0xFF", "j++", "        %s = t + (0xFF - t) * (j - h0) / (0xFF - h0);\n        r1[j] = %s;\n        r2[j] = %s;\n" % (res, res, res)))
    L.append("}\n")
    return "".join(L)


BASE = "wfffffff"
REPL = {"base": []}
for res in ["v", "i"]:
    for k in range(8):
        sp = BASE if k == 0 and False else BASE
        sp = list(BASE)
        if k > 0 or True:
            sp[k] = "f" if BASE[k] == "w" else "w"
        sp = "".join(sp)
        for mv in [0, 1]:
            r = [(F, fn(sp, res=res))]
            if mv:
                r += [(CI, ""), (FIN, CI + FIN)]
            REPL["%s_%s_%d" % (res, sp, mv)] = r
    for mv in [0, 1]:
        r = [(F, fn(BASE, res=res))]
        if mv:
            r += [(CI, ""), (FIN, CI + FIN)]
        REPL["%s_%s_%d" % (res, BASE, mv)] = r
SCORE = ["fn_8040A630"]
