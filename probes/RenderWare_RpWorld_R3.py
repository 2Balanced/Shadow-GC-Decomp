"""RenderWare/RpWorld.c round 3: fn_8045FBA4 with the leaf/plane orders of round 2's best (Lb, Pb);
only the sector type and the stack pointer trade r30/r31 there. Sweeps where the type lives."""
SYMBOLS = {"fn_8045FBA4": "RpWorld *fn_8045FBA4(RpWorld *world) {"}
LEAF = """            ((RpWorldSector *)sector)->boundingBox = bbox;
            sector = stack[depth];
            bbox = bboxStack[depth];
            depth--;
"""
def plane(t):
    return """            depth++;
            stack[depth] = plane->rightSubTree;
            bboxStack[depth] = bbox;
            *(f32 *)((u8 *)&bboxStack[depth].inf + %s) = plane->rightValue;
            *(f32 *)((u8 *)&bbox.sup + %s) = plane->leftValue;
            sector = plane->leftSubTree;
""" % (t, t)
DECLS = """    RwBBox bbox;
    RpSector *stack[64];
    RwBBox bboxStack[64];
    s32 depth = 0;
    RpSector *sector;
"""
def body(decls, typeline, test, t, planedecl="            RpPlaneSector *plane = (RpPlaneSector *)sector;\n", planeset=""):
    return ("\n" + decls + """    bbox = world->boundingBox;
    sector = world->rootSector;
    while (depth >= 0) {
""" + typeline + "        if (" + test + """ < 0) {
""" + LEAF + """        } else {
""" + planedecl + planeset + plane(t) + """        }
    }
    return world;
""")
BODIES = {"fn_8045FBA4": {
    "notype": body(DECLS, "", "sector->type", "plane->type"),
    "notype_sectortype": body(DECLS, "", "sector->type", "sector->type"),
    "type_first": body("    s32 type;\n" + DECLS, "        type = sector->type;\n", "type", "type"),
    "type_last": body(DECLS + "    s32 type;\n", "        type = sector->type;\n", "type", "type"),
    "type_after_depth": body(DECLS.replace("    s32 depth = 0;\n", "    s32 depth = 0;\n    s32 type;\n"), "        type = sector->type;\n", "type", "type"),
    "plane_top": body(DECLS + "    RpPlaneSector *plane;\n", "        s32 type = sector->type;\n", "type", "type", "", "            plane = (RpPlaneSector *)sector;\n"),
    "plane_top_notype": body(DECLS + "    RpPlaneSector *plane;\n", "", "sector->type", "plane->type", "", "            plane = (RpPlaneSector *)sector;\n"),
    "plane_first_notype": body("    RpPlaneSector *plane;\n" + DECLS, "", "sector->type", "plane->type", "", "            plane = (RpPlaneSector *)sector;\n"),
    "type_u32off": body(DECLS, "        s32 type = sector->type;\n", "type", "(u32)type"),
    "type_test_assign": body(DECLS + "    s32 type;\n", "", "(type = sector->type)", "type"),
}}
