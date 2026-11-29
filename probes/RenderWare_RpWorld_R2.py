"""RenderWare/RpWorld.c round 2: fn_8045FBA4 with the type in a local (r30/r31 right), sweeping
the statement orders of the leaf and plane branches for the scratch registers."""
SYMBOLS = {"fn_8045FBA4": "RpWorld *fn_8045FBA4(RpWorld *world) {"}
HEAD = """
    RwBBox bbox;
    RpSector *stack[64];
    RwBBox bboxStack[64];
    s32 depth = 0;
    RpSector *sector;
    bbox = world->boundingBox;
    sector = world->rootSector;
    while (depth >= 0) {
        s32 type = sector->type;
        if (type < 0) {
"""
LEAVES = {
    "La": """            ((RpWorldSector *)sector)->boundingBox = bbox;
            bbox = bboxStack[depth];
            sector = stack[depth--];
""",
    "Lb": """            ((RpWorldSector *)sector)->boundingBox = bbox;
            sector = stack[depth];
            bbox = bboxStack[depth];
            depth--;
""",
    "Lc": """            ((RpWorldSector *)sector)->boundingBox = bbox;
            bbox = bboxStack[depth];
            sector = stack[depth];
            depth--;
""",
    "Ld": """            RpWorldSector *worldSector = (RpWorldSector *)sector;
            sector = stack[depth];
            worldSector->boundingBox = bbox;
            bbox = bboxStack[depth];
            depth--;
""",
    "Le": """            ((RpWorldSector *)sector)->boundingBox = bbox;
            sector = stack[depth];
            bbox = bboxStack[depth--];
""",
}
PLANES = {
    "Pa": """            depth++;
            bboxStack[depth] = bbox;
            stack[depth] = plane->rightSubTree;
            *(f32 *)((u8 *)&bboxStack[depth].inf + type) = plane->rightValue;
            *(f32 *)((u8 *)&bbox.sup + type) = plane->leftValue;
            sector = plane->leftSubTree;
""",
    "Pb": """            depth++;
            stack[depth] = plane->rightSubTree;
            bboxStack[depth] = bbox;
            *(f32 *)((u8 *)&bboxStack[depth].inf + type) = plane->rightValue;
            *(f32 *)((u8 *)&bbox.sup + type) = plane->leftValue;
            sector = plane->leftSubTree;
""",
    "Pc": """            depth++;
            bboxStack[depth] = bbox;
            *(f32 *)((u8 *)&bboxStack[depth].inf + type) = plane->rightValue;
            stack[depth] = plane->rightSubTree;
            *(f32 *)((u8 *)&bbox.sup + type) = plane->leftValue;
            sector = plane->leftSubTree;
""",
    "Pd": """            depth++;
            stack[depth] = plane->rightSubTree;
            bboxStack[depth] = bbox;
            *(f32 *)((u8 *)&bboxStack[depth].inf + type) = plane->rightValue;
            sector = plane->leftSubTree;
            *(f32 *)((u8 *)&bbox.sup + type) = plane->leftValue;
""",
    "Pe": """            depth++;
            bboxStack[depth] = bbox;
            stack[depth] = plane->rightSubTree;
            *(f32 *)((u8 *)&bbox.sup + type) = plane->leftValue;
            *(f32 *)((u8 *)&bboxStack[depth].inf + type) = plane->rightValue;
            sector = plane->leftSubTree;
""",
}
BODIES = {"fn_8045FBA4": {}}
for ln, lt in LEAVES.items():
    for pn, pt in PLANES.items():
        BODIES["fn_8045FBA4"][ln + pn] = (HEAD + lt + """        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
""" + pt + """        }
    }
    return world;
""")
