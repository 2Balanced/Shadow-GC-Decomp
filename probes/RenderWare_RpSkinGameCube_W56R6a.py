"""Wave 56 (R6): fn_8044D6E8 - the vertex loop through indices (W53r2e idx_all: retail's increment
order and flush multiply) and the format set-up read in another order (retail loads desc->frac[0]
right after desc->type[0], ahead of the job stores)."""
SCORE = ["fn_8044D6E8"]
LOOP = """        for (i = 0; i < numVertices; i++) {
            matrix = &matrices[(u8)skin->indices[i]];
            fn_80482458(dstPos, srcPos, matrix);
            fn_80482504(dstNrm, srcNrm, matrix);
            srcPos++;
            dstPos++;
            srcNrm++;
            dstNrm++;
        }
"""
IDX = """        for (i = 0; i < numVertices; i++) {
            matrix = &matrices[(u8)skin->indices[i]];
            fn_80482458(&dstPos[i], &srcPos[i], matrix);
            fn_80482504(&dstNrm[i], &srcNrm[i], matrix);
        }
"""
SET0 = """        job.componentSize = sizes[desc->type[0]];
        job.unk14 = sizes[desc->type[1]];
        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
"""
SETS = {
 "g6first": """        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        job.componentSize = sizes[desc->type[0]];
        job.unk14 = sizes[desc->type[1]];
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
""",
 "g6first2": """        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        job.componentSize = sizes[desc->type[0]];
        job.unk14 = sizes[desc->type[1]];
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        gqr7 |= gqr7 << 16;
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
""",
 "g6g7first": """        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
        job.componentSize = sizes[desc->type[0]];
        job.unk14 = sizes[desc->type[1]];
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
""",
 "g6cs": """        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        job.componentSize = sizes[desc->type[0]];
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        job.unk14 = sizes[desc->type[1]];
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
""",
 "fr0": """        u32 frac0 = desc->frac[0];

        job.componentSize = sizes[desc->type[0]];
        job.unk14 = sizes[desc->type[1]];
        gqr6 = types[desc->type[0]] | (frac0 << 8);
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
""",
 "g6sh": """        gqr6 = desc->frac[0] << 8;
        job.componentSize = sizes[desc->type[0]];
        job.unk14 = sizes[desc->type[1]];
        gqr6 = types[desc->type[0]] | gqr6;
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
""",
}
REPL = {"idx": [(LOOP, IDX)]}
for k, v in SETS.items():
    REPL[k] = [(LOOP, IDX), (SET0, v)]
