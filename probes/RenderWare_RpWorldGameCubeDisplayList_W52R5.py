"""Wave 52 (R5): fn_8046E3E0 - declaration order (autowant), header address, then the header stores' conversions."""
import itertools
SCORE = ["fn_8046E3E0"]
BS = chr(92)
def L(t, ind=8):
    return " " * ind + t + " " + BS + "\n"
A = "void fn_8046E3E0(u16 *indices, u32 numIndices, s32 split, u32 vertexSize, u32 command, s32 swap,\n                 u8 *out) {\n"
D = "    u32 numStrips = 0;\n    u32 numVertices = 0;\n    u32 run = 0;\n    u32 i;\n"
D2 = "    u32 numStrips = 0;\n    u32 i;\n    u32 numVertices = 0;\n    u32 run = 0;\n"
H = "        u8 *head = &out[numStrips * 3 + numVertices * vertexSize]; " + BS + "\n"
H2 = L("u8 *head = out + numStrips * 3 + numVertices * vertexSize;")
S1 = "        head[0] = command;                                         " + BS + "\n"
S2 = "        *(u16 *)(head + 1) = run + 2;                              " + BS + "\n"
V1 = {"a": S1, "b": L("head[0] = (u8)command;"), "c": L("*head = command;")}
V2 = {"a": S2, "b": L("*(u16 *)(head + 1) = (u16)(run + 2);"), "c": L("((u16 *)(head + 1))[0] = run + 2;"), "d": L("*(u16 *)&head[1] = run + 2;")}
REPL = {}
for (k1, v1), (k2, v2) in itertools.product(V1.items(), V2.items()):
    REPL[k1 + k2] = [(A + D, A + D2), (H, H2), (S1, v1), (S2, v2)]
REPL["sched_once"] = [(A + D, A + D2), (H, H2), (A, "#pragma scheduling once\n" + A)]
P1 = "void fn_8046E3E0(u16 *indices, u32 numIndices, s32 split, u32 vertexSize, u32 command, s32 swap,\n                 u8 *out);"
REPL = {
 "cmd_u8": [(A + D, A.replace("u32 command", "u8 command") + D2), (H, H2), (P1, P1.replace("u32 command", "u8 command"))],
 "run_u16": [(A + D, A + D2.replace("u32 run = 0;", "u16 run = 0;")), (H, H2)],
 "both": [(A + D, A.replace("u32 command", "u8 command") + D2.replace("u32 run = 0;", "u16 run = 0;")), (H, H2), (P1, P1.replace("u32 command", "u8 command"))],
}
U = "        numVertices += run + 2; " + BS + "\n        run = 0;                " + BS + "\n        numStrips++;            " + BS + "\n"
NV = {"split": ["numVertices += run;", "numVertices += 2;"], "split2": ["numVertices += 2;", "numVertices += run;"],
      "tmp": ["{ u32 n = run + 2; numVertices += n; }"]}
REPL = {}
for nk, nv in NV.items():
    for perm in itertools.permutations("vrs"):
        body = ""
        for p in perm:
            if p == "v":
                body += "".join(L(x) for x in nv)
            elif p == "r":
                body += L("run = 0;")
            else:
                body += L("numStrips++;")
        REPL[nk + "".join(perm)] = [(A + D, A + D2), (H, H2), (U, body)]
REPL["cmd_u8"] = [(A + D, A.replace("u32 command", "u8 command") + D2), (H, H2), (P1, P1.replace("u32 command", "u8 command"))]
DL = {"s": "    u32 numStrips = 0;\n", "v": "    u32 numVertices = 0;\n", "r": "    u32 run = 0;\n", "i": "    u32 i;\n"}
REPL = {}
for perm in itertools.permutations("svri"):
    REPL["d" + "".join(perm)] = [(A + D, A + "".join(DL[p] for p in perm)), (H, H2)]
