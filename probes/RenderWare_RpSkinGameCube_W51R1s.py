"""Wave 51 (R1): fn_80450938: retail keeps the flush size as a copy of the size (mr r23,r20)."""
SCORE = ["fn_80450938"]
A = "    instSize = size;\n    instData = (u8 *)(entry + 1);\n    memset(instData, 0, size);\n"
D = "    s32 instSize;\n"
V = {
 "after": "    instData = (u8 *)(entry + 1);\n    instSize = size;\n    memset(instData, 0, size);\n",
 "aftermem": "    instData = (u8 *)(entry + 1);\n    memset(instData, 0, size);\n    instSize = size;\n",
 "useinst": "    instSize = size;\n    instData = (u8 *)(entry + 1);\n    memset(instData, 0, instSize);\n",
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(A, v)]
for t in ("u32", "int", "u16", "s16", "unsigned int", "long"):
    REPL["t_" + t.replace(" ", "_")] = [(D, "    %s instSize;\n" % t)]
    REPL["t_" + t.replace(" ", "_") + "_after"] = [(D, "    %s instSize;\n" % t), (A, V["after"])]
REPL["entrysize"] = [(A, "    instData = (u8 *)(entry + 1);\n    memset(instData, 0, size);\n"), ("DCFlushRange(header, instSize);", "DCFlushRange(header, entry->size);")]
