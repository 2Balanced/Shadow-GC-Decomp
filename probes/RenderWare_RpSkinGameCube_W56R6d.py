"""Wave 56 (R6): fn_8044D6E8 - sw6 of W56R6c (2 rows: the flush size's first mullw ahead of the
second product's add, pass 0's order; retail's needs the block rescheduled or other heights)."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6c.py").read())
B = REPL["sw6"]
FL = """    DCFlushRange(dstPositions, ((numVertices * (job.componentSize * 3) + 31) & ~31) +
                                   numVertices * (job.unk18 + job.unk14 * 3));
"""
FLS = {
 "loc": """    {
        u32 size = ((numVertices * (job.componentSize * 3) + 31) & ~31) +
                   numVertices * (job.unk18 + job.unk14 * 3);
        DCFlushRange(dstPositions, size);
    }
""",
 "two": """    {
        u32 size = (numVertices * (job.componentSize * 3) + 31) & ~31;
        size += numVertices * (job.unk18 + job.unk14 * 3);
        DCFlushRange(dstPositions, size);
    }
""",
 "nrm": """    {
        u32 nrm = numVertices * (job.unk18 + job.unk14 * 3);
        DCFlushRange(dstPositions, ((numVertices * (job.componentSize * 3) + 31) & ~31) + nrm);
    }
""",
 "rev": """    DCFlushRange(dstPositions, numVertices * (job.unk18 + job.unk14 * 3) +
                                   ((numVertices * (job.componentSize * 3) + 31) & ~31));
""",
 "u14": """    DCFlushRange(dstPositions, ((numVertices * (job.componentSize * 3) + 31) & ~31) +
                                   numVertices * (job.unk14 * 3 + job.unk18));
""",
 "cs3": """    DCFlushRange(dstPositions, ((numVertices * job.componentSize * 3 + 31) & ~31) +
                                   numVertices * (job.unk18 + job.unk14 * 3));
""",
 "dst": """    DCFlushRange(job.dst, ((numVertices * (job.componentSize * 3) + 31) & ~31) +
                                   numVertices * (job.unk18 + job.unk14 * 3));
""",
}
REPL = {"sw6": B}
for k, v in FLS.items():
    REPL[k] = B + [(FL, v)]
