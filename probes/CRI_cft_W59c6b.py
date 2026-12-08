# Wave 59 (C6): fn_8040A0E0. colsim (want: pitch r11, src r6, s1 r31, row-end r30, ...) asks for the
# row-end term pitch * 3 + (pitch - width) numbered among the declared locals and pitch declared
# between bh and out: the term as a named local, under several declaration orders.
DECL0 = ("    Sint32 s1, s2, s3, s4;\n    Sint32 y;\n    Sint32 bw;\n    Sint32 bh;\n    Uint32 *out;\n"
         "    Uint8 *src;\n    Sint32 pitch;\n    Sint32 width;\n    Sint32 x, skip;\n    Uint32 a, b;\n")
USE0 = "        src += pitch * 3 + (pitch - width);\n"
SET0 = "    skip = ((Sint32)arg->f0C - width) / 4;\n"
V = {"S": "    Sint32 s1, s2, s3, s4;\n", "y": "    Sint32 y;\n", "bw": "    Sint32 bw;\n", "bh": "    Sint32 bh;\n",
     "out": "    Uint32 *out;\n", "src": "    Uint8 *src;\n", "pitch": "    Sint32 pitch;\n", "width": "    Sint32 width;\n",
     "xs": "    Sint32 x, skip;\n", "ab": "    Uint32 a, b;\n", "R": "    Sint32 next;\n"}
def mk(order, set_after=SET0, setline="    next = pitch * 3 + (pitch - width);\n"):
    return [(DECL0, "".join(V[t] for t in order.split())), (set_after, set_after + setline),
            (USE0, "        src += next;\n")]
REPL = {"base": []}
ORD = {
 "r1": "S y bw bh out src pitch width xs ab R",
 "r2": "S y bw bh pitch out src width xs ab R",
 "r3": "S y bw bh pitch out src width xs R ab",
 "r4": "S y bw bh out src pitch width xs R ab",
 "r5": "S y bw bh pitch out src width R xs ab",
 "r6": "S y bw bh pitch out src R width xs ab",
}
for k, o in ORD.items():
    REPL[k] = mk(o)
SCORE = ["fn_8040A0E0"]
