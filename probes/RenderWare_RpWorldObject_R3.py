"""RenderWare/RpWorldObject.c round 3 (wave 42): fn_80460E74 typed, the walk that ties an atomic to
every world sector the box around its world bounding sphere overlaps."""
import os
import re

_src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src",
                         "RenderWare", "RpWorldObject.c"), encoding="utf-8").read()
_a = _src.index("void fn_80460E74(u32 *tree, u8 *object) {\n")
_b = _src.index("\n}}}\n", _a) + 5
OLD = _src[_a:_b]

BOX = {
    "b_chain": """    bbox.sup = bbox.inf = sphere->center;
    bbox.inf.x -= sphere->radius;
    bbox.inf.y -= sphere->radius;
    bbox.inf.z -= sphere->radius;
    bbox.sup.x += sphere->radius;
    bbox.sup.y += sphere->radius;
    bbox.sup.z += sphere->radius;
""",
    "b_two": """    bbox.inf = sphere->center;
    bbox.sup = sphere->center;
    bbox.inf.x -= sphere->radius;
    bbox.inf.y -= sphere->radius;
    bbox.inf.z -= sphere->radius;
    bbox.sup.x += sphere->radius;
    bbox.sup.y += sphere->radius;
    bbox.sup.z += sphere->radius;
""",
    "b_two_assign": """    bbox.inf = sphere->center;
    bbox.sup = sphere->center;
    bbox.inf.x = bbox.inf.x - sphere->radius;
    bbox.inf.y = bbox.inf.y - sphere->radius;
    bbox.inf.z = bbox.inf.z - sphere->radius;
    bbox.sup.x = bbox.sup.x + sphere->radius;
    bbox.sup.y = bbox.sup.y + sphere->radius;
    bbox.sup.z = bbox.sup.z + sphere->radius;
""",
}
WALK = """    sector = world->rootSector;
    do {
        if (sector->type < 0) {
            RpWorldSector *worldSector = (RpWorldSector *)sector;
            RpTie *tie = (RpTie *)RwFreeListAlloc(RPWORLDOBJGLOBAL(atomicTieFreeList), 0x30507);
            tie->worldSector = worldSector;
            tie->apAtom = atomic;
            sector = stack[depth--];
            rwLinkListAddLLLink(&worldSector->collAtomicsInWorldSector, &tie->lAtomicInWorldSector);
            rwLinkListAddLLLink(&atomic->llWorldSectorsInAtomic, &tie->lWorldSectorInAtomic);
        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            if (*(f32 *)((u8 *)&bbox.inf + plane->type) < plane->leftValue) {
                sector = plane->leftSubTree;
                if (plane->rightValue < *(f32 *)((u8 *)&bbox.sup + plane->type)) {
                    depth++;
                    stack[depth] = plane->rightSubTree;
                }
            } else if (plane->rightValue < *(f32 *)((u8 *)&bbox.sup + plane->type)) {
                sector = plane->rightSubTree;
            } else {
                sector = stack[depth--];
            }
        }
    } while (depth >= 0);
}
"""
HEAD = """/* Ties an atomic to every world sector that the box around its world bounding sphere overlaps. */
void fn_80460E74(RpWorld *world, RpAtomic *atomic) {
    RpSector *stack[64];
    RwBBox bbox;
    const RwSphere *sphere;
    RpSector *sector;
    s32 depth = 0;
    sphere = fn_804566D0(atomic);
"""
DECLS = [("void fn_80460E74(u32 *tree, u8 *object);\n", "void fn_80460E74(RpWorld *world, RpAtomic *atomic);\n"),
         ("u32 *fn_804566D0(u32);\n", "RwSphere *fn_804566D0(RpAtomic *atomic); /* RpAtomicGetWorldBoundingSphere */\n"),
         ("            fn_80460E74((u32 *)result, object);", "            fn_80460E74((RpWorld *)result, (RpAtomic *)object);")]
REPL = {}
for n, t in BOX.items():
    REPL[n] = DECLS + [(OLD, HEAD + t + WALK)]
SCORE = ["fn_80460E74", "fn_80461030"]

LEAF_OLD = """            RpWorldSector *worldSector = (RpWorldSector *)sector;
            RpTie *tie = (RpTie *)RwFreeListAlloc(RPWORLDOBJGLOBAL(atomicTieFreeList), 0x30507);
            tie->worldSector = worldSector;
            tie->apAtom = atomic;
            sector = stack[depth--];
            rwLinkListAddLLLink(&worldSector->collAtomicsInWorldSector, &tie->lAtomicInWorldSector);
            rwLinkListAddLLLink(&atomic->llWorldSectorsInAtomic, &tie->lWorldSectorInAtomic);
"""
LEAVES = {
    "L1": """            RpTie *tie = (RpTie *)RwFreeListAlloc(RPWORLDOBJGLOBAL(atomicTieFreeList), 0x30507);
            tie->worldSector = (RpWorldSector *)sector;
            tie->apAtom = atomic;
            rwLinkListAddLLLink(&((RpWorldSector *)sector)->collAtomicsInWorldSector, &tie->lAtomicInWorldSector);
            rwLinkListAddLLLink(&atomic->llWorldSectorsInAtomic, &tie->lWorldSectorInAtomic);
            sector = stack[depth--];
""",
    "L2": """            RpTie *tie = (RpTie *)RwFreeListAlloc(RPWORLDOBJGLOBAL(atomicTieFreeList), 0x30507);
            tie->worldSector = (RpWorldSector *)sector;
            tie->apAtom = atomic;
            rwLinkListAddLLLink(&tie->worldSector->collAtomicsInWorldSector, &tie->lAtomicInWorldSector);
            rwLinkListAddLLLink(&atomic->llWorldSectorsInAtomic, &tie->lWorldSectorInAtomic);
            sector = stack[depth--];
""",
    "L3": """            RpTie *tie = (RpTie *)RwFreeListAlloc(RPWORLDOBJGLOBAL(atomicTieFreeList), 0x30507);
            RwLinkList *list = &((RpWorldSector *)sector)->collAtomicsInWorldSector;
            tie->worldSector = (RpWorldSector *)sector;
            tie->apAtom = atomic;
            sector = stack[depth--];
            rwLinkListAddLLLink(list, &tie->lAtomicInWorldSector);
            rwLinkListAddLLLink(&atomic->llWorldSectorsInAtomic, &tie->lWorldSectorInAtomic);
""",
}
for bn in ("b_two", "b_chain"):
    for ln, lt in LEAVES.items():
        REPL[bn + ln] = DECLS + [(OLD, HEAD + BOX[bn] + WALK.replace(LEAF_OLD, lt))]

# Round 3b: the box's inf address is hoisted into r31 by GC/2.7; retail forms it in the loop.
L1 = LEAVES["L1"]
W1 = WALK.replace(LEAF_OLD, L1)
HEAD_V3 = HEAD.replace("    RwBBox bbox;\n", "    RwV3d inf;\n    RwV3d sup;\n")
BOX_V3 = BOX["b_two"].replace("bbox.inf", "inf").replace("bbox.sup", "sup")
W_V3 = W1.replace("&bbox.inf", "&inf").replace("&bbox.sup", "&sup")
REPL["v3_locals"] = DECLS + [(OLD, HEAD_V3 + BOX_V3 + W_V3)]
REPL["v3_locals_chain"] = DECLS + [(OLD, HEAD_V3 + BOX["b_chain"].replace("bbox.inf", "inf").replace("bbox.sup", "sup") + W_V3)]
W_TYPE = W1.replace("""            RpPlaneSector *plane = (RpPlaneSector *)sector;
""", """            RpPlaneSector *plane = (RpPlaneSector *)sector;
            s32 type = plane->type;
""").replace("+ plane->type)", "+ type)")
REPL["type_local"] = DECLS + [(OLD, HEAD + BOX["b_two"] + W_TYPE)]
W_BOXPTR = W1.replace("(u8 *)&bbox.inf + plane->type", "(u8 *)&bbox + 12 + plane->type").replace(
    "(u8 *)&bbox.sup + plane->type", "(u8 *)&bbox + plane->type")
REPL["boxbase"] = DECLS + [(OLD, HEAD + BOX["b_two"] + W_BOXPTR)]
W_WHILE = W1.replace("    do {\n", "    while (depth >= 0) {\n").replace("    } while (depth >= 0);\n}\n", "    }\n}\n")
REPL["while_loop"] = DECLS + [(OLD, HEAD + BOX["b_two"] + W_WHILE)]
W_ARR = W1.replace("*(f32 *)((u8 *)&bbox.inf + plane->type)", "((f32 *)((u8 *)&bbox.inf + plane->type))[0]")
REPL["arr0"] = DECLS + [(OLD, HEAD + BOX["b_two"] + W_ARR)]
