"""Wave 52 (R3): fn_804886CC at 2 rows (the loop's size through ImagePathScratch, which writes its
parameter; the first branch's size a function local before `path`): the association of the
loop's sum, length + (strlen + extra) in retail, (strlen + length) + extra here."""
SCORE = ["fn_804886CC"]
S0 = "            buffer = ImagePathScratch(length + (RWSTRLEN(name) + extraSize));\n"
SIG = "const char *fn_804886CC(const char *name, s32 extraSize,"
NS = {
    "ns": "static inline s32 ImageNameSize(const char *name, s32 extraSize) {\n    return RWSTRLEN(name) + extraSize;\n}\n\n",
    "nw": "static inline s32 ImageNameSize(const char *name, s32 extraSize) {\n    extraSize = RWSTRLEN(name) + extraSize;\n    return extraSize;\n}\n\n",
    "nv": "static inline s32 ImageNameSize(const char *name, s32 extraSize) {\n    s32 size = RWSTRLEN(name) + extraSize;\n\n    return size;\n}\n\n",
}
REPL = {"base": []}
for k, v in NS.items():
    REPL[k] = [(SIG, v + SIG), (S0, "            buffer = ImagePathScratch(length + ImageNameSize(name, extraSize));\n")]
    REPL[k + "_r"] = [(SIG, v + SIG), (S0, "            buffer = ImagePathScratch(ImageNameSize(name, extraSize) + length);\n")]
    REPL[k + "_f"] = [(SIG, v + SIG), (S0, "            buffer = ImagePathScratch(length + ImageNameSize(name, extraSize));\n"),
                      ("        size = RWSTRLEN(name) + extraSize;\n", "        size = ImageNameSize(name, extraSize);\n")]
REPL["sz"] = [(S0, "            size = RWSTRLEN(name) + extraSize;\n            buffer = ImagePathScratch(length + size);\n")]
REPL["sz2"] = [(S0, "            size = RWSTRLEN(name) + extraSize;\n            size = length + size;\n            buffer = ImagePathScratch(size);\n")]
REPL["sz3"] = [(S0, "            size = RWSTRLEN(name) + extraSize;\n            buffer = ImagePathScratch(size += length);\n")]
REPL["sz4"] = [(S0, "            buffer = ImagePathScratch(length + (size = RWSTRLEN(name) + extraSize));\n")]
for k in ("sz", "sz2", "sz3", "sz4"):
    for pk, pv in (("lt", "#pragma opt_lifetimes off\n"), ("po", "#pragma opt_propagation off\n"), ("ltpo", "#pragma opt_lifetimes off\n#pragma opt_propagation off\n")):
        REPL[k + "_" + pk] = REPL[k] + [("#pragma auto_inline off\n", "#pragma auto_inline off\n" + pv)]
REPL = {k: v for k, v in REPL.items() if "_" in k and k.startswith("sz")}
