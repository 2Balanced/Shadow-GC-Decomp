# Wave 58 (C6): fn_8040A0E0. W58c6i's q2 (propagation on, row 1 through *src++, rows 2-4 through
# compound s1..s3, @N retail, 112 rows) under other declaration orders (node indices).
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cft_W58c6i.py")).read())
REPL = {"base": []}
V = {"y": "    Sint32 y;\n", "bw": "    Sint32 bw;\n", "bh": "    Sint32 bh;\n", "out": "    Uint32 *out;\n",
     "src": "    Uint8 *src;\n", "pitch": "    Sint32 pitch;\n", "width": "    Sint32 width;\n",
     "xs": "    Sint32 x, skip;\n", "ab": "    Uint32 a, b;\n", "S": "    Sint32 s1, s2, s3, s4;\n",
     "R": "    Sint32 s4, s3, s2, s1;\n"}
ORD = {
 "j1": "src S y bw bh out pitch width xs ab",
 "j2": "y bw bh out src S pitch width xs ab",
 "j3": "y bw bh out src pitch width xs ab S",
 "j4": "y bw bh out src pitch width S xs ab",
 "j5": "R y bw bh out src pitch width xs ab",
 "j6": "y bw bh out S src pitch width xs ab",
 "j7": "S ab y bw bh out src pitch width xs",
 "j8": "pitch S y bw bh out src width xs ab",
}
for k, o in ORD.items():
    REPL[k] = wrapo(body2(R1A), "".join(V[t] for t in o.split()), pre="", post="")
