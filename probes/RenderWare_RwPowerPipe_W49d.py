"""Wave 49 (r1): fn_8049B350's output walk init, types of the copy."""
SCORE = ["fn_8049B350"]
OLD = "            for (i = 0, ioff = i; i < pipeline->numNodes - 1;"
D = "        RwUInt32 ioff;\n"
REPL = {
 "si": [(D, "        RwInt32 ioff;\n")],
 "si_c": [(D, "        RwInt32 ioff;\n"), (OLD, "            for (i = 0, ioff = (RwInt32)i; i < pipeline->numNodes - 1;")],
 "cast": [(OLD, "            for (i = 0, ioff = (RwInt32)i; i < pipeline->numNodes - 1;")],
 "ptr": [(D, "        RwUInt8 *ioff;\n"), (OLD, "            for (i = 0, ioff = (RwUInt8 *)i; i < pipeline->numNodes - 1;")],
 "vol": [(OLD, "            for (i = 0, ioff = i * 1; i < pipeline->numNodes - 1;")],
 "mul": [(OLD, "            for (i = 0, ioff = i * sizeof(RwDlPipelineNode); i < pipeline->numNodes - 1;")],
 "ix": [(OLD, "            for (i = 0, ioff = (RwUInt32)&((RwDlPipelineNode *)0)[i]; i < pipeline->numNodes - 1;")],
}
