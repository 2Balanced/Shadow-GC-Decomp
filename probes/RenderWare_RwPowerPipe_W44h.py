"""Wave 44 (w5): fn_8049BC4C round 3: the sort data's address in three steps."""
SCORE = ["fn_8049BC4C"]
M = "RW_PIPE_GLOBAL(RwUInt32, 0x38)"
S = "        sort = (RwDlTopSortData *)((RwUInt32 *)(pipeline->nodes + %s) + %s * 32);\n        sort += pipeline->numNodes;\n" % (M, M)
REPL = {
 "three": [(S, "        sort = (RwDlTopSortData *)(pipeline->nodes + %s);\n        sort = (RwDlTopSortData *)((RwUInt32 *)sort + %s * 32);\n        sort += pipeline->numNodes;\n" % (M, M))],
 "blk": [(S, "        block = (RwUInt32 *)(pipeline->nodes + %s);\n        sort = (RwDlTopSortData *)(block + %s * 32);\n        sort += pipeline->numNodes;\n" % (M, M)), ("        RwDlTopSortData *sort;\n        outputs =", "        RwDlTopSortData *sort;\n        RwUInt32 *block;\n        outputs =")],
 "blk2": [(S, "        block = (RwUInt32 *)(pipeline->nodes + %s);\n        sort = (RwDlTopSortData *)(block + %s * 32) + pipeline->numNodes;\n" % (M, M)), ("        RwDlTopSortData *sort;\n        outputs =", "        RwDlTopSortData *sort;\n        RwUInt32 *block;\n        outputs =")],
}
