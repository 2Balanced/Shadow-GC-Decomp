"""RenderWare/RpWorld.c round 4: fn_8045FDB0 (the world's mesh setup) typed, without the draft's
volatile stack: the failure branches and the order of the plane branch's loads and store."""
SYMBOLS = {"fn_8045FDB0": "RpWorld *fn_8045FDB0(RpWorld *world) {"}
HEAD = """
    RpSector *stack[64];
    RpSector *sector = world->rootSector;
    s32 depth = 0;
    if (sector == NULL) {
        return NULL;
    }
    do {
        if (sector->type < 0) {
            RpWorldSector *worldSector = (RpWorldSector *)sector;
            RpMaterial **materials = world->matList.materials + worldSector->matListWindowBase;
            if (worldSector->mesh == NULL) {
                RpBuildMesh *buildMesh = fn_8045C144(worldSector->numPolygons);
"""
FAIL_A = """                if (buildMesh == NULL) {
                    return NULL;
                }
                world = fn_8045F458(world, buildMesh, worldSector, materials);
                if (world == NULL) {
                    return NULL;
                }
"""
FAIL_B = """                if (buildMesh != NULL) {
                    world = fn_8045F458(world, buildMesh, worldSector, materials);
                    if (world == NULL) {
                        return NULL;
                    }
                } else {
                    return NULL;
                }
"""
MID = """            }
            sector = stack[depth--];
        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
"""
PL = {
    "p1": """            depth++;
            stack[depth] = plane->rightSubTree;
            sector = plane->leftSubTree;
""",
    "p2": """            RpSector *right = plane->rightSubTree;
            sector = plane->leftSubTree;
            stack[++depth] = right;
""",
    "p3": """            depth++;
            sector = plane->leftSubTree;
            stack[depth] = plane->rightSubTree;
""",
    "p4": """            stack[++depth] = plane->rightSubTree;
            sector = plane->leftSubTree;
""",
}
TAIL = """        }
    } while (depth >= 0);
    return world;
"""
BODIES = {"fn_8045FDB0": {}}
for fn, ft in (("A", FAIL_A), ("B", FAIL_B)):
    for pn, pt in PL.items():
        BODIES["fn_8045FDB0"][fn + pn] = HEAD + ft + MID + pt + TAIL
