/* RenderWare 3.7 world plugin: worlds, 0x8045F9E8-0x80460974 (wave 41 re-cut of the size-cut
 * Game/RwCpp24). The file owns the world plugin registry (.data 0x8056D898; the binary-world reader
 * uses it too, so it keeps its address name), the world free list (.bss 0x805E1618), the world
 * module record (.sbss 0x805F1500) and one literal (.sdata2 0x805FB178, 0.0f plus padding).
 *
 * Names are inferred from behaviour and the public RenderWare API:
 *   fn_8045F9E8 / fn_8045FA50  world module close / open (plugin 0x507)
 *   fn_8045FB10  default world-sector render callback (instance pipeline)
 *   fn_8045FBA4  spread the world's bounding box down the sector tree
 *   fn_8045FFA0  RpWorldDestroy   fn_80460120  RpWorldSetSectorRenderCallBack
 *   fn_80460138  RpWorldCreate    fn_80460790 / fn_804607D0  RpWorldRegisterPlugin(Stream)
 *   fn_8046080C  RpWorldPluginAttach
 * RpWorldDestroy frees the sectors' meshes through an inline function (WorldDestroySectorMeshes):
 * written in place, GC/2.7 gives the walk's zero its own li where retail copies the zeroed counter.
 * Its walk of the world list is an inline function of its own too (WorldRemoveFromList, through
 * a list pointer): retail expands RpWorldDestroy into RpWorldCreate's failure path, and only that
 * shape gives the sentinel and the cursor retail's registers in both places. Built with
 * cflags_rw_r3 (configure.py); cflags_rw_c gives the same code. Matching (wave 42): fn_8045FBA4
 * pops the sector before the box and pushes the right subtree before the box
 * (probes/RenderWare_RpWorld*.py); the mesh setup returns NULL from an else branch. Several older
 * functions are still untyped drafts. */
#include <dolphin/types.h>
#include "Game/rw/r3.h"

void *memset(void *, int, u32);
void *memcpy(void *, const void *, u32);

/* The untyped functions below still index the engine block by offset. */
#define RWENGINEBYTES ((u8 *)lbl_805F15B4)

#define rwLinkListInitialize(list) ((list)->link.next = &(list)->link, (list)->link.prev = &(list)->link)

/* The plugin registry of worlds (0x70 bytes each). */
RwPluginRegistry lbl_8056D898 = { sizeof(RpWorld), sizeof(RpWorld), 0, 0, NULL, NULL };

/* The world free list. */
static RwFreeList worldFreeList;

/* The module record (plugin 0x507). */
static RwModuleInfo worldModule;

/* The module's globals in the engine block: the free list of the world list's entries and the
 * list of the worlds that exist. */
typedef struct rpWorldGlobals {
    RwFreeList *entryFreeList; /* 0x00 */
    RwLinkList worldList;      /* 0x04 */
} rpWorldGlobals;

/* An entry of that list: a world and the size of its allocation. */
typedef struct rpWorldListEntry {
    RpWorld *world; /* 0x00 */
    s32 size;       /* 0x04 */
    RwLLLink link;  /* 0x08 */
} rpWorldListEntry;

#define RPWORLDGLOBAL(member) (RWPLUGINGLOBAL(rpWorldGlobals, worldModule).member)

extern RwPluginRegistry lbl_8056D880; /* world-sector plugin registry (world-sector file) */

s32 fn_80462798(void);
extern u32 lbl_805F1690;
u32 *fn_8049B674(u32 *, u32 *, u32);
RpBuildMesh *fn_8045C144(u32 bufferSize);
RpWorld *fn_8045F458(RpWorld *world, RpBuildMesh *buildMesh, RpWorldSector *sector,
                     RpMaterial **materials);
u32 *fn_804606F0(u32 *object, u32 (*callback)(u32 *, u32 *), u32 *argument);
u32 fn_8045F374(u32 value, u32 *object);
extern u32 lbl_805F1518;
u32 *fn_8045F390(u32 *object);
void fn_804624E8(u8 *, u32, u32 *, u32);
void fn_80462130(u32 *, u32 *);
void fn_8047FCDC(u32 *table);
void fn_80462770(void);
s32 fn_8045C2D4(RpMeshHeader *header);
void fn_8045B6F0(u32 *);
void fn_80482144(u8 *, u32 *);
void fn_8045F6E0(u32 *);
void fn_8045F7D0(void *);
void fn_8045B788(u32 *);
void fn_8048209C(u8 *, u32 *);
void fn_80481DC8(u8 *, u32, u32, u32, u32, u32);
extern u32 lbl_805F1508;
void fn_804815F0(u8 *, u32, u32, u32, u32);
s32 fn_80485D78(u32, u32, void *, void *);
s32 fn_80461E20(void);
s32 fn_80456B48(void);
s32 fn_8046318C(void);
void fn_8045B048(void);
void fn_8045B0D8(void);
void fn_8045BFBC(void);
void fn_8045BF64(void);
void fn_80458CF8(void);
void fn_80458D10(void);
void fn_80456A50(void);
void fn_80456994(void);
void fn_8045AE98(void);
void fn_8045AE20(void);
void fn_8045F2A0(void);
void fn_8045F2B4(void);
u32 *fn_8045FA50(u32 *, u32);
void fn_80455CF8(void);
void fn_80455CE4(void);

u32 *fn_8045F9E8(u32 *object) {
    u32 *table = *(u32 **)(RWENGINEBYTES + worldModule.globalsOffset);
    if (table != NULL) {
        fn_8047FCDC(table);
        *(u32 **)(RWENGINEBYTES + worldModule.globalsOffset) = NULL;
    }
    fn_80462770();
    worldModule.numInstances--;
    return object;
}

u32 *fn_8045FA50(u32 *object, u32 offset) {
    worldModule.globalsOffset = offset;
    if (fn_80462798() == 0) {
        return NULL;
    }
    *(u32 **)(RWENGINEBYTES + worldModule.globalsOffset) =
        (u32 *)fn_8047FC04(16, 8, 4, 1, (u32)&worldFreeList, 0x4000B);
    {
    u32 *table = (u32 *)(RWENGINEBYTES + worldModule.globalsOffset);
    if (table[0] == 0) {
        return NULL;
    }
    *(u32 *)(RWENGINEBYTES + worldModule.globalsOffset + 4) = (u32)(RWENGINEBYTES + worldModule.globalsOffset + 4);
    *(u32 *)(RWENGINEBYTES + worldModule.globalsOffset + 8) = (u32)(RWENGINEBYTES + worldModule.globalsOffset + 4);
    worldModule.numInstances++;
    return object;
}}

u32 *fn_8045FB10(u32 *object) {
    if (((u16 *)object)[66] == 0) {
        return object;
    }
    {
    u32 *callback;
    if (object[31] != 0) {
        callback = (u32 *)object[31];
    } else {
        u32 *engine = *(u32 **)(RWENGINEBYTES + 4);
        if (engine[27] != 0) {
            callback = (u32 *)engine[27];
        } else {
            callback = *(u32 **)(RWENGINEBYTES + lbl_805F1690 + 64);
        }
    }
    if (fn_8049B674(callback, object, 1) != 0) {
        return object;
    }
    return NULL;
}}

/* Spreads the world's bounding box down its sector tree: each plane splits its box at its left and
 * right values, each world sector gets the box of its leaf. */
RpWorld *fn_8045FBA4(RpWorld *world) {
    RwBBox bbox;
    RpSector *stack[64];
    RwBBox bboxStack[64];
    s32 depth = 0;
    RpSector *sector;
    bbox = world->boundingBox;
    sector = world->rootSector;
    while (depth >= 0) {
        if (sector->type < 0) {
            ((RpWorldSector *)sector)->boundingBox = bbox;
            sector = stack[depth];
            bbox = bboxStack[depth];
            depth--;
        } else {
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
}

void fn_8045FCFC(u32 first, u32 second) {
    u32 *node = ((u32 *(*)(u32 *, u32))*(u32 *)(RWENGINEBYTES + 0x118))(
        *(u32 **)(RWENGINEBYTES + worldModule.globalsOffset), 0x40507);
    if (node != NULL) {
        node[0] = first;
        node[1] = second;
        node[2] = *(u32 *)(RWENGINEBYTES + worldModule.globalsOffset + 4);
        node[3] = (u32)(RWENGINEBYTES + worldModule.globalsOffset + 4);
        *(u32 *)(*(u32 *)(RWENGINEBYTES + worldModule.globalsOffset + 4) + 4) = (u32)(node + 2);
        *(u32 **)(RWENGINEBYTES + worldModule.globalsOffset + 4) = node + 2;
    }
}

/* Builds the mesh of every world sector that has none, walking the sector tree with a stack. */
RpWorld *fn_8045FDB0(RpWorld *world) {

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
                if (buildMesh != NULL) {
                    world = fn_8045F458(world, buildMesh, worldSector, materials);
                    if (world == NULL) {
                        return NULL;
                    }
                } else {
                    return NULL;
                }
            }
            sector = stack[depth--];
        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            depth++;
            sector = plane->leftSubTree;
            stack[depth] = plane->rightSubTree;
        }
    } while (depth >= 0);
    return world;
}


u32 *fn_8045FEA0(u32 target) {
    u32 *sentinel = (u32 *)(RWENGINEBYTES + worldModule.globalsOffset + 4);
    u32 *current = (u32 *)sentinel[0];
    while (current != sentinel) {
        if (((u8 *)current[-2])[3] & 1) {
            if (target < (u32)current[-2] || target >= (u32)((u8 *)current[-2] + current[-1])) {
                goto advance;
            }
            return (u32 *)current[-2];
        }
        {
        s32 search[2];
        search[0] = (s32)target;
        search[1] = 0;
        fn_804606F0((u32 *)current[-2], (u32 (*)(u32 *, u32 *))fn_8045F374, (u32 *)search);
        if (search[1] != 0) {
            return (u32 *)current[-2];
        }
advance:
        current = (u32 *)current[0];
    }}
    return NULL;
}

u32 *fn_8045FF5C(u32 *object, u32 unused_a, u32 unused_b, u32 last) {
    fn_804624E8(*(u8 **)RWENGINEBYTES, (u32)fn_8045F390, object, last);
    return object;
}

/* Frees the mesh of every world sector of a world's sector tree (walked with a stack). */
static inline void WorldDestroySectorMeshes(RpWorld *world) {
    RpSector *stack[64];
    RpSector *sector = world->rootSector;
    s32 depth = 0;
    if (sector != NULL) {
        do {
            if (sector->type < 0) {
                RpWorldSector *worldSector = (RpWorldSector *)sector;
                if (worldSector->mesh != NULL) {
                    fn_8045C2D4(worldSector->mesh);
                    worldSector->mesh = NULL;
                }
                sector = stack[depth--];
            } else {
                RpPlaneSector *plane = (RpPlaneSector *)sector;
                depth++;
                stack[depth] = plane->rightSubTree;
                sector = plane->leftSubTree;
            }
        } while (depth >= 0);
    }
}

/* Takes a world off the module's list of worlds. */
static inline void WorldRemoveFromList(RpWorld *world) {
    RwLinkList *list = &RPWORLDGLOBAL(worldList);
    RwLLLink *current = list->link.next;
    while (current != &list->link) {
        rpWorldListEntry *entry = (rpWorldListEntry *)((u8 *)current - 8);
        if (entry->world == world) {
            entry->link.prev->next = entry->link.next;
            entry->link.next->prev = entry->link.prev;
            RwFreeListFree(RPWORLDGLOBAL(entryFreeList), entry);
            break;
        }
        current = current->next;
    }
}

/* RpWorldDestroy: takes the world off the module's list, frees the sectors' meshes, the material
 * list, the sector tree, the plugin data and the world. */
s32 fn_8045FFA0(RpWorld *world) {
    WorldRemoveFromList(world);
    WorldDestroySectorMeshes(world);
    fn_8045B6F0((u32 *)&world->matList);
    if (world->object.privateFlags & 1) {
        if (world->rootSector != NULL) {
            fn_8045F6E0((u32 *)world->rootSector);
        }
        fn_80482144((u8 *)&lbl_8056D898, (u32 *)world);
        RwFree(world);
    } else {
        if (world->rootSector != NULL) {
            fn_8045F7D0(world->rootSector);
        }
        fn_80482144((u8 *)&lbl_8056D898, (u32 *)world);
        RwFree(world);
    }
    return 1;
}

void fn_80460120(u32 *object, void (*callback)(void)) {
    if (callback == NULL) {
        callback = (void (*)(void))fn_8045FB10;
    }
    object[0x1A] = (u32)callback;
}

/* RpWorldCreate: a world with one empty world sector that spans the given box. Retail expands the
 * world's list link, the mesh setup and, on failure, RpWorldDestroy (all defined above). */
RpWorld *fn_80460138(RwBBox *boundingBox) {
    RpWorld *world;
    RpWorldSector *worldSector;

    world = (RpWorld *)RwMalloc(lbl_8056D898.sizeOfStruct, 0x3000B);
    if (world == NULL) {
        RWERROR((E_RW_NOMEM, lbl_8056D898.sizeOfStruct));
        return NULL;
    }
    world->object.type = 7;
    world->object.subType = 0;
    world->object.flags = 0;
    world->object.privateFlags = 0;
    world->object.parent = NULL;
    fn_8045B788((u32 *)&world->matList);
    world->renderOrder = 2;
    world->flags = 0;
    worldSector = (RpWorldSector *)RwMalloc(lbl_8056D880.sizeOfStruct, 0x3000B);
    if (worldSector == NULL) {
        RWERROR((E_RW_NOMEM, sizeof(RpWorldSector *)));
        RwFree(world);
        return NULL;
    }
    worldSector->type = -1;
    worldSector->repEntry = NULL;
    worldSector->mesh = NULL;
    rwLinkListInitialize(&worldSector->collAtomicsInWorldSector);
    rwLinkListInitialize(&worldSector->lightsInWorldSector);
    worldSector->numVertices = 0;
    worldSector->numPolygons = 0;
    worldSector->vertices = NULL;
    worldSector->polygons = NULL;
    worldSector->normals = NULL;
    memset(worldSector->texCoords, 0, sizeof(worldSector->texCoords));
    worldSector->preLitLum = NULL;
    worldSector->boundingBox.inf = boundingBox->inf;
    worldSector->boundingBox.sup = boundingBox->sup;
    worldSector->tightBoundingBox.inf = boundingBox->inf;
    worldSector->tightBoundingBox.sup = boundingBox->sup;
    worldSector->pipeline = NULL;
    world->rootSector = (RpSector *)worldSector;
    world->numTexCoordSets = 0;
    world->worldOrigin.x = world->worldOrigin.y = world->worldOrigin.z = 0.0f;
    world->boundingBox.inf = boundingBox->inf;
    world->boundingBox.sup = boundingBox->sup;
    rwLinkListInitialize(&world->clumpList);
    world->numClumpsInWorld = 0;
    world->currentClumpLink = &world->clumpList.link;
    rwLinkListInitialize(&world->lightList);
    rwLinkListInitialize(&world->directionalLightList);
    world->renderCallBack = (RpWorldSector *(*)(RpWorldSector *))fn_8045FB10;
    world->pipeline = NULL;
    fn_8045FCFC((u32)world, lbl_8056D898.sizeOfStruct);
    fn_8048209C((u8 *)&lbl_8056D898, (u32 *)world);
    fn_8048209C((u8 *)&lbl_8056D880, (u32 *)worldSector);
    if (fn_8045FDB0(world) == NULL) {
        fn_8045FFA0(world);
        return NULL;
    }
    return world;
}

u32 *fn_8046066C(u32 *object, u32 (*callback)(u32 *, u32 *), u32 *argument) {
    s32 count = object[5];
    { s32 i; for (i = 0; i < count; i++) {
        if (callback(((u32 **)object[4])[i], argument) == 0) {
            return object;
        }
    }}
    return object;
}

u32 *fn_804606F0(u32 *object, u32 (*callback)(u32 *, u32 *), u32 *argument) {
    u32 buffer[62];
    u32 *node = (u32 *)object[7];
    s32 index = 0;
    do {
        if (*(s32 *)node < 0) {
            if (callback(node, argument) == 0) {
                return object;
            }
            node = (u32 *)buffer[index--];
        } else {
            buffer[++index] = node[3];
            node = (u32 *)node[2];
        }
    } while (index >= 0);
    return object;
}

void fn_80460790(u32 first, u32 second, u32 third, u32 fourth, u32 fifth) {
    fn_80481DC8((u8 *)&lbl_8056D898, first, second, third, fourth, fifth);
}

void fn_804607D0(u32 first, u32 second, u32 third, u32 fourth) {
    fn_804815F0((u8 *)&lbl_8056D898, first, second, third, fourth);
}

u32 fn_8046080C(void) {
    s32 status = fn_80485D78(4, 1281, fn_8045B048, fn_8045B0D8);
    status |= fn_80485D78(48, 1282, fn_8045BFBC, fn_8045BF64);
    status |= fn_80485D78(4, 1283, fn_80458CF8, fn_80458D10);
    status |= fn_80485D78(8, 1284, fn_80456A50, fn_80456994);
    status |= fn_80485D78(4, 1285, fn_8045AE98, fn_8045AE20);
    status |= fn_80485D78(0, 1290, fn_8045F2A0, fn_8045F2B4);
    status |= fn_80485D78(12, 1287, (void *)fn_8045FA50, (void *)fn_8045F9E8);
    status |= fn_80485D78(0, 1291, fn_80455CF8, fn_80455CE4);
    if (status < 0) {
        return 0;
    }
    if (fn_80461E20() == 0) {
        return 0;
    }
    if (fn_80456B48() == 0) {
        return 0;
    }
    return fn_8046318C() != 0;
}
