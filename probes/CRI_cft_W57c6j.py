# Wave 57 (C6): fn_80409E1C. Retail's row offset init (li r4,0) is scheduled ahead of the three
# constant bases (r11/r10/r9); ours after the 255.0 load (bases r10/r9/r4). Wave 56: with
# opt_propagation off the init comes from the index (li r0,0; slwi r4,r0,4: early, bases right).
# W57c6h found an expanded inline's locals are not constant-propagated: the loop as an inline,
# its index a local or a parameter.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_80409E1C(Float32 (*tbl)[4]) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
L0 = F.index("    for (i = 0; i < 256; i++) {\n")
LOOP = F[L0:-2]
BODY = LOOP[LOOP.index("{\n") + 2:LOOP.rindex("    }\n")]
REPL = {"base": []}
V = {
 "L1": ("static inline void cft_fill(void) {\n    Sint32 i;\n" + LOOP + "}\n\n", "    cft_fill();\n"),
 "L2": ("static inline void cft_fill(Sint32 i) {\n    for (; i < 256; i++) {\n" + BODY + "    }\n}\n\n", "    cft_fill(0);\n"),
 "L3": ("static inline void cft_fill(void) {\n    Sint32 i;\n    i = 0;\n    for (; i < 256; i++) {\n" + BODY + "    }\n}\n\n", "    cft_fill();\n"),
 "L4": ("static inline void cft_fill(void) {\n    Sint32 i;\n    i = 0;\n    while (i < 256) {\n" + BODY + "        i++;\n    }\n}\n\n", "    cft_fill();\n"),
}
for k, (fn, call) in V.items():
    REPL[k] = [(F, fn + F.replace(LOOP, call).replace("    Sint32 i;\n", ""))]
SCORE = ["fn_80409E1C"]
