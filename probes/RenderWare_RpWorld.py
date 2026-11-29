"""RenderWare/RpWorld.c (wave 42): fn_8045FBA4 (the bounding-box spread) has retail's instructions
but the sector type and the stack-slot pointer trade r30/r31."""
SYMBOLS = {"fn_8045FBA4": "RpWorld *fn_8045FBA4(RpWorld *world) {"}
HEAD = """
    RwBBox bbox;
    RpSector *stack[64];
    RwBBox bboxStack[64];
    s32 depth = 0;
    RpSector *sector;
    bbox = world->boundingBox;
    sector = world->rootSector;
"""
LEAF = """
            ((RpWorldSector *)sector)->boundingBox = bbox;
            bbox = bboxStack[depth];
            sector = stack[depth--];
"""
BODIES = {"fn_8045FBA4": {
    "type_local": HEAD + """    while (depth >= 0) {
        s32 type = sector->type;
        if (type < 0) {""" + LEAF + """        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            depth++;
            bboxStack[depth] = bbox;
            stack[depth] = plane->rightSubTree;
            *(f32 *)((u8 *)&bboxStack[depth].inf + type) = plane->rightValue;
            *(f32 *)((u8 *)&bbox.sup + type) = plane->leftValue;
            sector = plane->leftSubTree;
        }
    }
    return world;
""",
    "type_top": """
    s32 type;
""" + HEAD + """    while (depth >= 0) {
        type = sector->type;
        if (type < 0) {""" + LEAF + """        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            depth++;
            bboxStack[depth] = bbox;
            stack[depth] = plane->rightSubTree;
            *(f32 *)((u8 *)&bboxStack[depth].inf + type) = plane->rightValue;
            *(f32 *)((u8 *)&bbox.sup + type) = plane->leftValue;
            sector = plane->leftSubTree;
        }
    }
    return world;
""",
    "top_ptr": HEAD + """    while (depth >= 0) {
        if (sector->type < 0) {""" + LEAF + """        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            RwBBox *top;
            depth++;
            top = &bboxStack[depth];
            *top = bbox;
            stack[depth] = plane->rightSubTree;
            *(f32 *)((u8 *)&top->inf + plane->type) = plane->rightValue;
            *(f32 *)((u8 *)&bbox.sup + plane->type) = plane->leftValue;
            sector = plane->leftSubTree;
        }
    }
    return world;
""",
    "stack_first": HEAD + """    while (depth >= 0) {
        if (sector->type < 0) {""" + LEAF + """        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            depth++;
            stack[depth] = plane->rightSubTree;
            bboxStack[depth] = bbox;
            *(f32 *)((u8 *)&bboxStack[depth].inf + plane->type) = plane->rightValue;
            *(f32 *)((u8 *)&bbox.sup + plane->type) = plane->leftValue;
            sector = plane->leftSubTree;
        }
    }
    return world;
""",
    "sup_first": HEAD + """    while (depth >= 0) {
        if (sector->type < 0) {""" + LEAF + """        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            depth++;
            bboxStack[depth] = bbox;
            stack[depth] = plane->rightSubTree;
            *(f32 *)((u8 *)&bbox.sup + plane->type) = plane->leftValue;
            *(f32 *)((u8 *)&bboxStack[depth].inf + plane->type) = plane->rightValue;
            sector = plane->leftSubTree;
        }
    }
    return world;
""",
    "leaf_type": HEAD + """    while (depth >= 0) {
        if (sector->type < 0) {
            RpWorldSector *worldSector = (RpWorldSector *)sector;
            worldSector->boundingBox = bbox;
            bbox = bboxStack[depth];
            sector = stack[depth];
            depth--;
        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            depth++;
            bboxStack[depth] = bbox;
            stack[depth] = plane->rightSubTree;
            *(f32 *)((u8 *)&bboxStack[depth].inf + plane->type) = plane->rightValue;
            *(f32 *)((u8 *)&bbox.sup + plane->type) = plane->leftValue;
            sector = plane->leftSubTree;
        }
    }
    return world;
""",
    "type_local_plane_first": HEAD + """    while (depth >= 0) {
        RpPlaneSector *plane = (RpPlaneSector *)sector;
        s32 type = sector->type;
        if (type < 0) {""" + LEAF + """        } else {
            depth++;
            bboxStack[depth] = bbox;
            stack[depth] = plane->rightSubTree;
            *(f32 *)((u8 *)&bboxStack[depth].inf + type) = plane->rightValue;
            *(f32 *)((u8 *)&bbox.sup + type) = plane->leftValue;
            sector = plane->leftSubTree;
        }
    }
    return world;
""",
}}
