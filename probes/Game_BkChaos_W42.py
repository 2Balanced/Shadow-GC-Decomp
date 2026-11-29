"""Wave 42: StretchCallback (retail: the callback's parameter r31, the chaos r28, the index r27 and
tested unsigned): the parameter through a const local copy declared first (the wave-40 lever)."""
SCORE = ["StretchCallback__7BkChaosFP19_stMtnCallbackParam"]
src = open("src/Game/BkChaos.cpp", encoding="utf-8").read()
S = "static void StretchCallback(_stMtnCallbackParam *param) {\n"
i0 = src.index(S)
i1 = src.index("\n}\n", i0) + 3
FN = src[i0:i1]
P0 = "#pragma opt_propagation off\n"
P1 = "#pragma opt_propagation reset\n"


def cp(fn, idx, const=True, prag=False):
    body = fn.replace(S, "static void StretchCallback(_stMtnCallbackParam *param_) {\n    _stMtnCallbackParam *" + ("const " if const else "") + "param = param_;\n", 1)
    body = body.replace("    int index = param->m_id == 0x1774 ? 0 : 1;\n", idx)
    return (P0 + body + P1) if prag else body


IDX = {
    "tern_u32": "    u32 index = param->m_id == 0x1774 ? 0 : 1;\n",
    "ne_u32": "    u32 index = param->m_id != 0x1774;\n",
    "tern_int": "    int index = param->m_id == 0x1774 ? 0 : 1;\n",
}
REPL = {}
for k, v in IDX.items():
    REPL["c_" + k] = [(FN, cp(FN, v))]
    REPL["cp_" + k] = [(FN, cp(FN, v, prag=True))]
    REPL["n_" + k] = [(FN, cp(FN, v, const=False))]
