"""Wave 43, RenderWare/RpSkin: fn_8044C8C0, the shift's start copied from the zeroed counter."""
SCORE = ["fn_8044C8C0"]
L = "            for (j = 0, shift = 0; j < skin->maxWeights; j++) {\n"
V = {
 "a": "            for (shift = j = 0; j < skin->maxWeights; j++) {\n",
 "b": "            for (j = shift = 0; j < skin->maxWeights; j++) {\n",
 "c": "            j = 0;\n            shift = j;\n            for (; j < skin->maxWeights; j++) {\n",
 "d": "            shift = 0;\n            j = shift;\n            for (; j < skin->maxWeights; j++) {\n",
 "e": "            for (j = 0, shift = j; j < skin->maxWeights; j++) {\n",
}
REPL = {k: [(L, v)] for k, v in V.items()}
