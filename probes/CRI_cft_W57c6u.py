# Wave 57 (C6): fn_80409E1C's loop as an expanded inline (W57c6j: L1 matches) costs @N before
# the function's constants (@33 for retail's @26). The .bss-order stand-in before it is ours (4
# numbers); the loop as while saves one. Inline forms with and without the stand-in.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_80409E1C(Float32 (*tbl)[4]) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
L0 = F.index("    for (i = 0; i < 256; i++) {\n")
LOOP = F[L0:-2]
BODY = LOOP[LOOP.index("{\n") + 2:LOOP.rindex("    }\n")]
SB = SRC[SRC.index("/* Stand-in (dropped by the link): puts the table state"):SRC.index("/* SFX's table builder")]
V = {
 "L1": ("static inline void cft_fill(void) {\n    Sint32 i;\n" + LOOP + "}\n\n", "    cft_fill();\n"),
 "L2": ("static inline void cft_fill(Sint32 i) {\n    for (; i < 256; i++) {\n" + BODY + "    }\n}\n\n", "    cft_fill(0);\n"),
 "L4": ("static inline void cft_fill(void) {\n    Sint32 i;\n    i = 0;\n    while (i < 256) {\n" + BODY + "        i++;\n    }\n}\n\n", "    cft_fill();\n"),
 "L5": ("static inline void cft_fill(Sint32 i) {\n    while (i < 256) {\n" + BODY + "        i++;\n    }\n}\n\n", "    cft_fill(0);\n"),
}
REPL = {"base": [], "nosb": [(SB, "")]}
for k, (fn, call) in V.items():
    nf = fn + F.replace(LOOP, call).replace("    Sint32 i;\n", "")
    REPL[k] = [(F, nf)]
    REPL[k + "_nosb"] = [(F, nf), (SB, "")]
    REPL[k + "_sbin"] = [(F, nf), (SB, "")]
SCORE = ["fn_80409E1C"]
