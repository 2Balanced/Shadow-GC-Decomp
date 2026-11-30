"""Wave 46 (r1): fn_8045E904, the final mesh header (retail r23, ours r21) declared in the final
block at each place."""
SCORE = ["fn_8045E904"]
HD = "    RpMeshHeader *header;\n"
B = ["        u16 *indices;\n", "        u32 totalIndices;\n", "        RpMesh *mesh;\n", "        u32 size;\n"]
OLDB = "".join(B)
REPL = {}
for k in range(5):
    nb = B[:k] + ["        RpMeshHeader *header;\n"] + B[k:]
    REPL["blk%d" % k] = [(HD, ""), (OLDB, "".join(nb))]
