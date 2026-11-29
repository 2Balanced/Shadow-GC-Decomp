/* RenderWare 3.7 world plugin: world objects, 0x80460974-0x804626F8 (wave 41 re-cut of the size-cut
 * Game/RwCpp24 tail and Game/RwCpp25). Atomics, clumps and lights in a world and the ties between
 * them and the world sectors: the world-object module (plugin 0x509) with its two free lists of
 * ties (.bss 0x805E1640, 0x805E1664) and their creation parameters (.sdata 0x805EDDC8-0x805EDDD8),
 * the plugin extensions it registers on world sectors, atomics, clumps and lights and its module
 * record (.sbss 0x805F1508-0x805F1520), the stream callbacks of the binary mesh (0x50E) and native
 * data (0x510) plugins, and the API that adds objects to worlds and removes them.
 *
 * Names are inferred from behaviour and the public RenderWare API:
 *   fn_80460974 / fn_80460A88  world-object module open / close
 *   fn_80461E20  registers the module, the extensions, the stream plugins and the rights callbacks
 *   fn_804622FC / fn_804623EC  RpWorldAddClump / RpWorldRemoveClump
 *   fn_80462578 / fn_80462618  RpWorldAddLight / RpWorldRemoveLight
 * Many older functions are still untyped drafts. Built with cflags_rw_r3 (configure.py).
 * Status (wave 42): 54 of 55 functions match. The world API, the atomic re-tie (fn_80460E74: its
 * box as two RwV3d locals; as an RwBBox GC/2.7 hoists the address of its inf half into r31), the
 * light's sync callback and RpWorldRemoveLight (fn_804612A8, fn_80462618: the removal of a light's
 * ties is an inline helper of its own, LightRemoveTies, whose list cursor and end are numbered
 * after the callback's locals and parameters, as retail's registers show) and the mesh write
 * callback are typed. Left: fn_80461658 (the camera's frustum sector list, typed at 95%: retail
 * keeps a dead plane-pair counter, coalesces the camera with the walk's sector in r30 and gives
 * the corner loads other float registers; probes/RenderWare_RpWorldObject_R5.py, _R7.py).
 */
#include <dolphin/types.h>
#include "Game/rw/r3.h"

void *memset(void *, int, u32);
void *memcpy(void *, const void *, u32);

/* The untyped functions below still index the engine block by offset. */
#define RWENGINEBYTES ((u8 *)lbl_805F15B4)

/* The tie free lists and their creation parameters. */
static u32 lbl_805EDDC8 = 256; /* atomic ties: block size */
static u32 lbl_805EDDCC = 1;   /* atomic ties: blocks to preallocate */
static u32 lbl_805EDDD0 = 32;  /* light ties: block size */
static u32 lbl_805EDDD4 = 1;   /* light ties: blocks to preallocate */
static RwFreeList lbl_805E1640;
static RwFreeList lbl_805E1664;

/* The module record and the offsets of the extensions (uninitialized statics come out in reverse
 * order). */
static RwModuleInfo lbl_805F1518;
static u32 lbl_805F1514; /* lights */
static u32 lbl_805F1510; /* clumps */
static u32 lbl_805F150C; /* atomics */
static u32 lbl_805F1508; /* world sectors */

/* The module's globals in the engine block: the free lists of atomic ties and light ties, and a
 * frame counter that clumps added to a world copy. */
typedef struct rpWorldObjGlobals {
    RwFreeList *atomicTieFreeList; /* 0x00 */
    RwFreeList *lightTieFreeList;  /* 0x04 */
    u32 frame;                     /* 0x08 */
} rpWorldObjGlobals;

#define RPWORLDOBJGLOBAL(member) (RWPLUGINGLOBAL(rpWorldObjGlobals, lbl_805F1518).member)

/* The leading fields of a clump. */
typedef struct rpWorldObjClump {
    RwObject object;      /* 0x00 */
    RwLinkList atomicList; /* 0x08 */
    RwLinkList lightList;  /* 0x10 */
    RwLinkList cameraList; /* 0x18 */
    RwLLLink inWorldLink;  /* 0x20 */
} rpWorldObjClump;

/* The extension of a clump: its world and the frame it was added in. */
typedef struct rpClumpWorldExt {
    RpWorld *world; /* 0x00 */
    u32 frame;      /* 0x04 */
} rpClumpWorldExt;

#define CLUMPWORLDEXT(clump) ((rpClumpWorldExt *)((u8 *)(clump) + lbl_805F1510))
#define ATOMICWORLD(atomic) (*(RpWorld **)((u8 *)(atomic) + lbl_805F150C))
#define LIGHTWORLD(light) (*(RpWorld **)((u8 *)(light) + lbl_805F1514))

#define rwLinkListAddLLLink(list, linkvar)                                                            ((linkvar)->next = (list)->link.next, (linkvar)->prev = &(list)->link,                             (list)->link.next->prev = (linkvar), (list)->link.next = (linkvar))
#define rwLinkListRemoveLLLink(linkvar)                                                               ((linkvar)->prev->next = (linkvar)->next, (linkvar)->next->prev = (linkvar)->prev)

/* Functions of this file. */
u32 *fn_80460974(u32 *object, u32 offset);
u32 *fn_80460A88(u32 *object);
void fn_80460B1C(u32 *object);
void fn_80460B68(u8 *object);
u32 *fn_80460BA4(u32 *object);
void fn_80460C48(u32 *object);
u32 *fn_80460CA4(u32 *object, u32 *engine);
u32 *fn_80460D00(u32 *object);
u32 fn_80460D80(u32 *object);
u32 fn_80460DF0(u32 *object);
void fn_80460E74(RpWorld *world, RpAtomic *atomic);
void *fn_80461030(u8 *object);
void fn_8046112C(u8 *object);
void fn_80461164(void);
void *fn_80461168(u8 *object);
u8 *fn_80461238(u8 *object);
void *fn_80461260(void *object, void *entry);
void fn_804612A4(void);
RpLight *fn_804612A8(RpLight *light);
void fn_80461548(u8 *object);
void *fn_80461570(void *object, void *entry);
void *fn_804615B4(u8 *object);
u32 fn_804619C8(u32 first, u32 second);
void *fn_80461A00(u8 *object, void *entry);
u32 fn_80461A50(u32 first, u32 second);
void *fn_80461A88(u8 *object, void *entry);
u32 fn_80461AD8(u32 first, u32 second);
void *fn_80461B10(u8 *object, void *entry);
void *fn_80461B94(void *stream, void *entry, u32 *object);
void fn_80461BF0(const u32 *object);
void fn_80461C18(u32 first, u32 second, u32 third);
void *fn_80461C3C(void *stream, void *entry, void *object);
void fn_80461C80(void);
void fn_80461CA0(u32 first, u32 second, u32 third);
void *fn_80461CC4(void *stream, void *entry, void *object);
void fn_80461D08(void);
void fn_80461D28(void *stream, void *entry, u32 *object);
void *fn_80461D7C(void *stream, void *entry, u32 *object);
u32 fn_80461DE8(u32 *object);
u32 fn_80461E20(void);
void *fn_80462130(u32 stream, u32 object);
u32 fn_80462184(u32 unused, u8 *object);
u32 fn_804621B0(u8 *object);
void *fn_804621C0(u32 stream, u32 object);
RpWorld *fn_8046221C(RpWorld *world, RpAtomic *atomic);
u32 fn_804622F0(u8 *object);
RpWorld *fn_804622FC(RpWorld *world, rpWorldObjClump *clump);
RpWorld *fn_804623EC(RpWorld *world, rpWorldObjClump *clump);
void *fn_804624E8(void *stream, void *callback, void *data);
u32 fn_8046256C(u8 *object);
RpWorld *fn_80462578(RpWorld *world, RpLight *light);
RpWorld *fn_80462618(RpWorld *world, RpLight *light);
u32 fn_804626EC(u8 *object);

void *fn_8047FC04(u32, u32, u32, u32, u32, u32);
RwSphere *fn_804566D0(RpAtomic *atomic); /* RpAtomicGetWorldBoundingSphere */
u32 fn_8045FEA0(u32 *);
u32 fn_8045C9C8(u32, u32);
void fn_80463244(void);
void fn_80463308(void);
void fn_804631D4(void);
void *RwFrameGetLTM(void *);
/* A camera's frustum plane (0x14 bytes): the plane and which corner of a box (0 sup, 1 inf) lies
 * furthest along its normal on each axis. */
typedef struct rpWorldObjFrustumPlane {
    RwV3d normal;  /* 0x00 */
    f32 distance;  /* 0x0C */
    u8 closestX;   /* 0x10 */
    u8 closestY;   /* 0x11 */
    u8 closestZ;   /* 0x12 */
    u8 pad;        /* 0x13 */
} rpWorldObjFrustumPlane;

/* The fields of a camera the frustum walk reads. */
typedef struct rpWorldObjCamera {
    RwObjectHasFrame object;                 /* 0x00 */
    u8 unk14[0x80];                          /* 0x14 */
    rpWorldObjFrustumPlane frustumPlanes[6]; /* 0x94 */
    RwBBox frustumBoundBox;                  /* 0x10C */
} rpWorldObjCamera;

/* The world extension of cameras: the world sectors in the frustum, the world, and the camera's
 * own callbacks. */
typedef struct rpCameraWorldExt {
    RpWorldSector **frustumSectors; /* 0x00 */
    s32 space;                      /* 0x04 */
    s32 numSectors;                 /* 0x08 */
    RpWorld *world;                 /* 0x0C */
} rpCameraWorldExt;

#define CAMERAWORLDEXT(camera) ((rpCameraWorldExt *)((u8 *)(camera) + lbl_805F1508))
#define FLOATBITS(f) (*(s32 *)&(f))

RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera);
/* The world extension of atomics and lights: the world they are in and the object's own sync
 * callback, which the module's callback calls first. */
typedef struct rpWorldObjExt {
    RpWorld *world;                                   /* 0x00 */
    RwObjectHasFrame *(*sync)(RwObjectHasFrame *object); /* 0x04 */
} rpWorldObjExt;

RwStream *fn_8045C56C(const RpMeshHeader *meshHeader, const void *owner, RwStream *stream,
                      const RpMaterialList *matList);
u32 *fn_8045C770(u8 *, u8 *, u32 *);
void fn_80465138(u32, u32);
void fn_80465200(u32, u32);
u32 fn_80465180(void *, void *, void *);
void fn_8046510C(void);
void fn_804651AC(void);
u32 fn_80465260(void *, void *, void *);
u32 fn_80485D78(u32, u32, void *, void *);
u32 fn_804859B8(u32, u32, void *, void *, void *);
u32 fn_80458B6C(u32, u32, void *, void *, void *);
u32 fn_80458BAC(u32, u32, void *, void *, void *);
u32 fn_8045AAA0(u32, u32, void *, void *, void *);
u32 fn_8045994C(u32, u32, void *, void *, void *);
u32 fn_8045F2F8(u32, u32, void *, void *, void *);
u32 fn_8045998C(u32, void *, void *, void *);
u32 fn_8045F338(u32, void *, void *, void *);
u32 fn_80458BEC(u32, void *, void *, void *);
u32 fn_80460790(u32, u32, void *, void *, void *);
u32 fn_804607D0(u32, void *, void *, void *);
u32 fn_8045B2CC(u32, u32, void *, void *, void *);
u32 fn_8045B30C(u32, void *, void *, void *);
void fn_80455D4C(void);
void fn_80455DC8(void);
void fn_80455E44(void);
void fn_80454AA4(void);
void fn_80454B20(void);
void fn_80454B9C(void);
void fn_80454BC4(void);
void fn_80454C40(void);
void fn_80454CBC(void);
void fn_8045AF28(void);
void fn_8045AFA4(void);
void fn_8045B020(void);
void fn_8048722C(u32);
void fn_8048071C(u32);
void fn_80456C54(void *, void *, void *);
void fn_80456D54(void *, void *, void *);
void fn_80456CD0(void *, void *, void *);
void fn_8047E990(u32, u32);

u32 *fn_80460974(u32 *object, u32 offset) {
    lbl_805F1518.globalsOffset = offset;
    *(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset) =
        (u32 *)fn_8047FC04(24, lbl_805EDDC8, 4, lbl_805EDDCC, (u32)&lbl_805E1640, 0x40507);
    if (*(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset) == NULL) {
        return NULL;
    }
    *(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset + 4) =
        (u32 *)fn_8047FC04(24, lbl_805EDDD0, 4, lbl_805EDDD4, (u32)&lbl_805E1664, 0x40507);
    if (*(u32 *)(RWENGINEBYTES + lbl_805F1518.globalsOffset + 4) == 0) {
        fn_8047FCDC(*(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset));
        *(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset) = NULL;
        return NULL;
    }
    ((u16 *)RWENGINEBYTES)[4] = 1;
    *(u32 *)(RWENGINEBYTES + lbl_805F1518.globalsOffset + 8) = 0;
    lbl_805F1518.numInstances++;
    return object;
}

u32 *fn_80460A88(u32 *object) {
    u32 *first = *(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset + 4);
    if (first != NULL) {
        fn_8047FCDC(first);
        *(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset + 4) = NULL;
    }
    {
    u32 *second = *(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset);
    if (second != NULL) {
        fn_8047FCDC(second);
        *(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset) = NULL;
    }
    lbl_805F1518.numInstances--;
    return object;
}}

void fn_80460B1C(u32 *object) {
    u8 *engine = RWENGINEBYTES;
    u32 offset = lbl_805F1508;
    u32 *table = (u32 *)((u8 *)object + offset);
    ((u32 *)engine)[1] = table[3];
    engine = RWENGINEBYTES;
    {
    u32 count = ((u16 *)engine)[4];
    ((u16 *)engine)[4] = count + 1;
    ((void (*)(u32 *, u32))table[4])(object, count);
}}

void fn_80460B68(u8 *object) {
    u32 offset = lbl_805F1508;
    u32 *target = (u32 *)(object + offset);
    ((u32 *)RWENGINEBYTES)[1] = 0;
    {
    void (*callback)(u8 *) = (void (*)(u8 *))target[5];
    callback(object);
}}

u32 *fn_80460BA4(u32 *object) {
    u32 *table = (u32 *)((u8 *)object + lbl_805F1508);
    if (((u32 (*)(u32 *))table[6])(object) != 0) {
        u32 *child = (u32 *)table[3];
        if (child != NULL) {
            void (*notify)(u32, u32, u32) = (void (*)(u32, u32, u32))*(u32 *)(RWENGINEBYTES + 0xA0);
            fn_80461658((RpWorld *)child, (rpWorldObjCamera *)object);
            notify(0, 0, child[3] == 1 ? 1 : 0);
        }
        return object;
    }
    return NULL;
}

void fn_80460C48(u32 *object) {
    u32 *table = (u32 *)((u8 *)object + lbl_805F1508);
    table[0] = 0;
    table[1] = 0;
    table[2] = 0;
    table[4] = object[6];
    table[5] = object[7];
    table[6] = object[4];
    object[4] = (u32)fn_80460BA4;
    object[6] = (u32)fn_80460B1C;
    object[7] = (u32)fn_80460B68;
    table[3] = 0;
}

u32 *fn_80460CA4(u32 *object, u32 *engine) {
    u32 offset = lbl_805F1508;
    u32 *table = (u32 *)((u8 *)object + offset);
    table[0] = 0;
    {
    u32 condition = *(u32 *)((u8 *)engine + offset + 12);
    table[1] = 0;
    table[2] = 0;
    if (condition != 0) {
        fn_80462130(condition, (u32)object);
    }
    return object;
}}

u32 *fn_80460D00(u32 *object) {
    u32 *table = (u32 *)((u8 *)object + lbl_805F1508);
    if (table[0] != 0) {
        ((void (*)(u32 *))*(u32 *)(RWENGINEBYTES + 0x10C))((u32 *)table[0]);
    }
    table[0] = 0;
    table[1] = 0;
    table[2] = 0;
    object[6] = table[4];
    object[7] = table[5];
    object[4] = table[6];
    return object;
}

u32 fn_80460D80(u32 *object) {
    ((u32 *)object[4])[0] = object[3];
    ((u32 *)object[3])[1] = object[4];
    ((u32 *)object[1])[0] = object[0];
    ((u32 *)object[0])[1] = object[1];
    ((void (*)(u32 *, u32 *))*(u32 *)(RWENGINEBYTES + 0x11C))(
        *(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset + 4), object);
    return 1;
}

u32 fn_80460DF0(u32 *object) {
    if (object[2] != 0 && object[5] != 0) {
        ((u32 *)object[4])[0] = object[3];
        ((u32 *)object[3])[1] = object[4];
        ((u32 *)object[1])[0] = object[0];
        ((u32 *)object[0])[1] = object[1];
        ((void (*)(u32 *, u32 *))*(u32 *)(RWENGINEBYTES + 0x11C))(
            *(u32 **)(RWENGINEBYTES + lbl_805F1518.globalsOffset), object);
    }
    return 1;
}

/* Ties an atomic to every world sector that the box around its world bounding sphere overlaps. */
void fn_80460E74(RpWorld *world, RpAtomic *atomic) {
    RpSector *stack[64];
    RwV3d inf;
    RwV3d sup;
    const RwSphere *sphere;
    RpSector *sector;
    s32 depth = 0;
    sphere = fn_804566D0(atomic);
    inf = sphere->center;
    sup = sphere->center;
    inf.x -= sphere->radius;
    inf.y -= sphere->radius;
    inf.z -= sphere->radius;
    sup.x += sphere->radius;
    sup.y += sphere->radius;
    sup.z += sphere->radius;
    sector = world->rootSector;
    do {
        if (sector->type < 0) {
            RpTie *tie = (RpTie *)RwFreeListAlloc(RPWORLDOBJGLOBAL(atomicTieFreeList), 0x30507);
            tie->worldSector = (RpWorldSector *)sector;
            tie->apAtom = atomic;
            rwLinkListAddLLLink(&((RpWorldSector *)sector)->collAtomicsInWorldSector,
                                &tie->lAtomicInWorldSector);
            rwLinkListAddLLLink(&atomic->llWorldSectorsInAtomic, &tie->lWorldSectorInAtomic);
            sector = stack[depth--];
        } else {
            /* A plane's type is the byte offset of its axis in a vector. */
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            if (*(f32 *)((u8 *)&inf + plane->type) < plane->leftValue) {
                sector = plane->leftSubTree;
                if (plane->rightValue < *(f32 *)((u8 *)&sup + plane->type)) {
                    depth++;
                    stack[depth] = plane->rightSubTree;
                }
            } else if (plane->rightValue < *(f32 *)((u8 *)&sup + plane->type)) {
                sector = plane->rightSubTree;
            } else {
                sector = stack[depth--];
            }
        }
    } while (depth >= 0);
}

/* Validate object, release its linked nodes, then call fn_80460E74.
 * NonMatching: the unlink loop and calls match; retail uses four individual register saves and
 * assigns r29/r28/r29/r30 to callbacks, result, link and sentinel instead of this build's r30/r30/
 * r28/r29. */
void *fn_80461030(u8 *object) {
    u32 *sentinel;
    u32 *link;
    u32 *callbacks;
    u8 *result;
    callbacks = (u32 *)(object + lbl_805F150C);
    if (((u32 (*)(u8 *))callbacks[1])(object) != 0) {
        result = (u8 *)callbacks[0];
        if (result != NULL) {
            link = ((u32 **)object)[0x19];
            sentinel = (u32 *)(object + 0x64);
            while (link != sentinel) {
                u32 *node = link - 3;
                link = (u32 *)*link;
                if (node[2] == 0 || node[5] == 0) {
                    continue;
                }
                {
                u32 value = node[3];
                *(u32 *)node[4] = value;
                value = node[4];
                *(u32 *)(node[3] + 4) = value;
                value = node[0];
                *(u32 *)node[1] = value;
                value = node[1];
                *(u32 *)(node[0] + 4) = value;
                ((void (*)(u32, u32 *))*(u32 *)(RWENGINEBYTES + 0x11C))(
                    *(u32 *)(RWENGINEBYTES + lbl_805F1518.globalsOffset), node);
            }}
            fn_80460E74((RpWorld *)result, (RpAtomic *)object);
        }
        return object;
    }
    return NULL;
}

void fn_8046112C(u8 *object) {
    u32 *target = (u32 *)(object + lbl_805F150C);
    target[0] = 0;
    ((u16 *)object)[0x30] = ((u16 *)RWENGINEBYTES)[4] - 1;
    target[1] = ((u32 *)object)[4];
    ((u32 *)object)[4] = (u32)fn_80461030;
}
void fn_80461164(void) {
}

/* Release object's linked nodes and install callback[1].
 * NonMatching: the entire loop and final store match; only the four individual saves at entry and
 * exit differ from this build's stmw/lmw pair. */
void *fn_80461168(u8 *object) {
    u32 *sentinel = (u32 *)(object + 0x64);
    u32 *link = ((u32 **)object)[0x19];
    u32 *callback = (u32 *)(object + lbl_805F150C);
    while (link != sentinel) {
        u32 *node = link - 3;
        link = (u32 *)*link;
        if (node[2] == 0 || node[5] == 0) {
            continue;
        }
        {
        u32 value = node[3];
        *(u32 *)node[4] = value;
        value = node[4];
        *(u32 *)(node[3] + 4) = value;
        value = node[0];
        *(u32 *)node[1] = value;
        value = node[1];
        *(u32 *)(node[0] + 4) = value;
        ((void (*)(u32, u32 *))*(u32 *)(RWENGINEBYTES + 0x11C))(
            *(u32 *)(RWENGINEBYTES + lbl_805F1518.globalsOffset), node);
    }}
    ((u32 *)object)[4] = callback[1];
    return object;
}

u8 *fn_80461238(u8 *object) {
    u32 *target = (u32 *)(object + lbl_805F1510);
    target[0] = 0;
    target[1] = *(u32 *)(RWENGINEBYTES + lbl_805F1518.globalsOffset + 8);
    return object;
}

void *fn_80461260(void *object, void *entry) {
    void *resource = *(void **)((u8 *)entry + lbl_805F1510);
    if (resource != NULL) {
        fn_804622FC(resource, object);
    }
    return object;
}

void fn_804612A4(void) {
}

/* Frees the ties of a light to the world sectors it lights. */
static inline void LightRemoveTies(RpLight *light) {
    RwLLLink *cur = light->WorldSectorsInLight.link.next;
    RwLLLink *end = &light->WorldSectorsInLight.link;
    while (cur != end) {
        RpLightTie *tie = (RpLightTie *)((u8 *)cur - 12);
        cur = cur->next;
        rwLinkListRemoveLLLink(&tie->WorldSectorInLight);
        rwLinkListRemoveLLLink(&tie->lightInWorldSector);
        RwFreeListFree(RPWORLDOBJGLOBAL(lightTieFreeList), tie);
    }
}

/* The sync callback of lights: after the light's own one, a positioned light in a world is tied
 * again to every world sector the box around its radius overlaps. */
RpLight *fn_804612A8(RpLight *light) {
    RpSector *stack[64];
    RwV3d inf;
    RwV3d sup;
    rpWorldObjExt *ext = (rpWorldObjExt *)((u8 *)light + lbl_805F1514);
    if (ext->sync(&light->object) != NULL) {
        RpWorld *world;
        void *frame;
        if ((s32)light->object.object.subType < 0x80) {
            return light;
        }
        world = ext->world;
        frame = light->object.object.parent;
        if (world != NULL && frame != NULL) {
            RpSector *sector;
            s32 depth = 0;
            f32 radius = light->radius;
            LightRemoveTies(light);
            {
                const RwV3d *pos = &((RwMatrix *)RwFrameGetLTM(frame))->pos;
                inf = *pos;
                sup = *pos;
            }
            sup.x += radius;
            sup.y += radius;
            sup.z += radius;
            inf.x -= radius;
            inf.y -= radius;
            inf.z -= radius;
            sector = world->rootSector;
            do {
                if (sector->type < 0) {
                    RpLightTie *tie =
                        (RpLightTie *)RwFreeListAlloc(RPWORLDOBJGLOBAL(lightTieFreeList), 0x30507);
                    tie->sect = (RpWorldSector *)sector;
                    tie->light = light;
                    rwLinkListAddLLLink(&((RpWorldSector *)sector)->lightsInWorldSector,
                                        &tie->lightInWorldSector);
                    rwLinkListAddLLLink(&light->WorldSectorsInLight, &tie->WorldSectorInLight);
                    sector = stack[depth--];
                } else {
                    RpPlaneSector *plane = (RpPlaneSector *)sector;
                    if (*(f32 *)((u8 *)&inf + plane->type) < plane->leftValue) {
                        sector = plane->leftSubTree;
                        if (plane->rightValue < *(f32 *)((u8 *)&sup + plane->type)) {
                            depth++;
                            stack[depth] = plane->rightSubTree;
                        }
                    } else if (plane->rightValue < *(f32 *)((u8 *)&sup + plane->type)) {
                        sector = plane->rightSubTree;
                    } else {
                        sector = stack[depth--];
                    }
                }
            } while (depth >= 0);
        }
    } else {
        RWERROR((0x80000016));
    }
    return light;
}

void fn_80461548(u8 *object) {
    u32 *target = (u32 *)(object + lbl_805F1514);
    target[0] = 0;
    target[1] = ((u32 *)object)[4];
    ((u32 *)object)[4] = (u32)fn_804612A8;
}

void *fn_80461570(void *object, void *entry) {
    void *resource = *(void **)((u8 *)entry + lbl_805F1514);
    if (resource != NULL) {
        fn_80462578(resource, object);
    }
    return object;
}

void *fn_804615B4(u8 *object) {
    u32 *sentinel = (u32 *)(object + 0x2C);
    u32 *link = ((u32 **)object)[0x0B];
    while (link != sentinel) {
        u32 *node = link - 3;
        link = (u32 *)*link;
        {
        u32 value = node[3];
        *(u32 *)node[4] = value;
        value = node[4];
        *(u32 *)(node[3] + 4) = value;
        value = node[0];
        *(u32 *)node[1] = value;
        value = node[1];
        *(u32 *)(node[0] + 4) = value;
        ((void (*)(u32, u32 *))*(u32 *)(RWENGINEBYTES + 0x11C))(
            *(u32 *)(RWENGINEBYTES + lbl_805F1518.globalsOffset + 4), node);
    }}
    return object;
}

/* Collect the tree nodes whose box the object's own box overlaps, appending every accepted
 * leaf to the growth pool of the stream entry block: entry[0] = pool, entry[1] = capacity in
 * nodes, entry[2] = collected count, entry[3] = tree. argument[3] == 2 selects the opposite
 * child of a node whose box contains the query box. A leaf tests six planes; each transforms
 * the node's 3x3 matrix at +0x48 with the plane record's three byte row selectors.
 * NonMatching: MWCC runs the plane loop through CTR/BDNZ, spills the two box differences and
 * every plane value to the stack for their integer sign tests, selects the child with
 * MFCTR/RLWINM on the CR0 field of the split compare, materialises the allocator result in a
 * register for the shared failure exit, and puts the nine bounds floats at r1+28 with the
 * parent stack at r1+64 in a 0x170 byte frame that saves no f31. */
/* Collects the world sectors in a camera's frustum: the sector tree is walked with the frustum's
 * box (both subtrees in render order where it spans a plane), and each world sector's box is
 * tested against the six frustum planes at its corner furthest along each normal. */
RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {
    RpSector *stack[64];
    RwV3d pos;
    RwV3d inf;
    RwV3d sup;
    RpSector *sector;
    rpWorldObjFrustumPlane *planes;
    rpCameraWorldExt *ext;
    s32 backToFront;
    s32 depth;
    s32 count;
    RwMatrix *ltm;
    ext = CAMERAWORLDEXT(camera);
    depth = 0;
    count = 0;
    ltm = (RwMatrix *)RwFrameGetLTM(camera->object.object.parent);
    backToFront = world->renderOrder == 2;
    planes = camera->frustumPlanes;
    pos = ltm->pos;
    inf = camera->frustumBoundBox.inf;
    sup = camera->frustumBoundBox.sup;
    sector = ext->world->rootSector;
    do {
        if (sector->type < 0) {
            const RwV3d *corners = (const RwV3d *)&((RpWorldSector *)sector)->boundingBox;
            const rpWorldObjFrustumPlane *plane = planes;
            s32 outside;
            s32 i;
            for (i = 0; i < 3; i++) {
                f32 d;
                d = corners[plane[0].closestX].x * plane[0].normal.x +
                    corners[plane[0].closestY].y * plane[0].normal.y +
                    corners[plane[0].closestZ].z * plane[0].normal.z - plane[0].distance;
                outside = (u32)(-FLOATBITS(d) & ~FLOATBITS(d)) >> 31;
                if (outside) {
                    break;
                }
                d = corners[plane[1].closestX].x * plane[1].normal.x +
                    corners[plane[1].closestY].y * plane[1].normal.y +
                    corners[plane[1].closestZ].z * plane[1].normal.z - plane[1].distance;
                outside = (u32)(-FLOATBITS(d) & ~FLOATBITS(d)) >> 31;
                if (outside) {
                    break;
                }
                plane += 2;
            }
            if (!outside) {
                if (count >= ext->space) {
                    u32 size = (ext->space + 50) * sizeof(RpWorldSector *);
                    RpWorldSector **sectors;
                    s32 ok;
                    if (ext->frustumSectors != NULL) {
                        sectors = (RpWorldSector **)RwRealloc(ext->frustumSectors, size, 0x1030507);
                    } else {
                        sectors = (RpWorldSector **)RwMalloc(size, 0x1030507);
                    }
                    if (sectors != NULL) {
                        ext->frustumSectors = sectors;
                        ok = 1;
                        ext->space += 50;
                    } else {
                        RWERROR((E_RW_NOMEM, size));
                        ok = 0;
                    }
                    if (!ok) {
                        ext->numSectors = count;
                        return world;
                    }
                }
                ext->frustumSectors[count] = (RpWorldSector *)sector;
                count++;
            }
            sector = stack[depth--];
        } else {
            RpPlaneSector *plane = (RpPlaneSector *)sector;
            f32 left = *(f32 *)((u8 *)&inf + plane->type) - plane->leftValue;
            f32 right = plane->rightValue - *(f32 *)((u8 *)&sup + plane->type);
            if (FLOATBITS(left) < 0 && FLOATBITS(right) < 0) {
                s32 inFront = *(f32 *)((u8 *)&pos + plane->type) > plane->value;
                if ((backToFront && inFront) || (!backToFront && !inFront)) {
                    depth++;
                    stack[depth] = plane->rightSubTree;
                    sector = plane->leftSubTree;
                } else {
                    depth++;
                    stack[depth] = plane->leftSubTree;
                    sector = plane->rightSubTree;
                }
            } else if (FLOATBITS(left) < 0) {
                sector = plane->leftSubTree;
            } else {
                sector = plane->rightSubTree;
            }
        }
    } while (depth >= 0);
    ext->numSectors = count;
    return world;
}

u32 fn_804619C8(u32 first, u32 second) {
    fn_804621C0(second, first);
    return first;
}

void *fn_80461A00(u8 *object, void *entry) {
    void *candidate = object + lbl_805F150C;
    if (candidate != NULL && entry == *(void **)candidate) {
        fn_8046221C(entry, (RpAtomic *)object);
    }
    return object;
}

u32 fn_80461A50(u32 first, u32 second) {
    fn_80462578((RpWorld *)second, (RpLight *)first);
    return first;
}

void *fn_80461A88(u8 *object, void *entry) {
    void *candidate = object + lbl_805F1514;
    if (candidate != NULL && entry == *(void **)candidate) {
        fn_80462618(entry, (RpLight *)object);
    }
    return object;
}

u32 fn_80461AD8(u32 first, u32 second) {
    fn_80462130(second, first);
    return first;
}

void *fn_80461B10(u8 *object, void *entry) {
    void *candidate = object + lbl_805F1508;
    if (candidate != NULL && entry == *(void **)((u8 *)candidate + 0x0C)) {
        fn_80462184((u32)entry, object);
    }
    return object;
}

RwStream *fn_80461B60(RwStream *stream, s32 binaryLength, const void *object) {
    const RpGeometry *geometry = (const RpGeometry *)object;
    return fn_8045C56C(geometry->mesh, geometry, stream, &geometry->matList);
}

void *fn_80461B94(void *stream, void *entry, u32 *object) {
    object[0x15] = (u32)fn_8045C770((u8 *)stream, (u8 *)object, object + 8);
    if (object[0x15] != 0) {
        return stream;
    }
    return NULL;
}

void fn_80461BF0(const u32 *object) {
    fn_8045C9C8(object[0x15], (u32)object);
}

void fn_80461C18(u32 first, u32 second, u32 third) {
    fn_80465138(first, third);
}

void *fn_80461C3C(void *stream, void *entry, void *object) {
    if (fn_80465180(stream, object, object) != 0) {
        return stream;
    }
    return NULL;
}

void fn_80461C80(void) {
    fn_8046510C();
}

void fn_80461CA0(u32 first, u32 second, u32 third) {
    fn_80465200(first, third);
}

void *fn_80461CC4(void *stream, void *entry, void *object) {
    if (fn_80465260(stream, object, object) != 0) {
        return stream;
    }
    return NULL;
}

void fn_80461D08(void) {
    fn_804651AC();
}

void fn_80461D28(void *stream, void *entry, u32 *object) {
    u32 value = fn_8045FEA0(object);
    fn_8045C56C((const RpMeshHeader *)object[0x1E], (const void *)value, (RwStream *)stream,
                (const RpMaterialList *)(value + 0x10));
}

void *fn_80461D7C(void *stream, void *entry, u32 *object) {
    u32 value = fn_8045FEA0(object);
    object[0x1E] = (u32)fn_8045C770((u8 *)stream, (u8 *)value, (u32 *)(value + 0x10));
    if (object[0x1E] != 0) {
        return stream;
    }
    return NULL;
}

u32 fn_80461DE8(u32 *object) {
    return fn_8045C9C8(object[0x1E], fn_8045FEA0(object));
}

/* Register the stream types and plugin records of this file: the boxed geometry record
 * (28 bytes) and the tree node, plane list and node pool records (8 bytes each) are registered
 * with their three stream callbacks under id 1289, the collection and attribute plugins under
 * 1294 and 1296, and four further plugin records under stream id 31. Each registration result
 * is stored in the global slot it owns and OR-ed into the running status, which is kept in one
 * register across the whole chain.
 * NonMatching: retail stores each result through the sdata21 base register (stw r3,0(r2)) and
 * ORs the return value straight into the accumulator; reloading every global for the OR would
 * add a load per registration. */
u32 fn_80461E20(void) {
    u32 status = fn_80485D78(12, 1289, (void *)fn_80460974, (void *)fn_80460A88);
    status |= (lbl_805F1508 =
                   fn_804859B8(28, 1289, (void *)fn_80460C48, (void *)fn_80460D00,
                               (void *)fn_80460CA4));
    status |= (lbl_805F150C = fn_80458B6C(8, 1289, (void *)fn_8046112C, (void *)fn_80461168,
                                          (void *)fn_80461164));
    status |= (lbl_805F1510 = fn_80458BAC(8, 1289, (void *)fn_80461238, (void *)fn_804612A4,
                                          (void *)fn_80461260));
    status |= (lbl_805F1514 = fn_8045AAA0(8, 1289, (void *)fn_80461548, (void *)fn_804615B4,
                                          (void *)fn_80461570));
    status |= fn_8045994C(0, 1294, NULL, NULL, NULL);
    status |= fn_8045F2F8(0, 1294, NULL, NULL, NULL);
    status |= fn_8045998C(1294, (void *)fn_80461B94, (void *)fn_80461B60, (void *)fn_80461BF0);
    status |= fn_8045F338(1294, (void *)fn_80461D7C, (void *)fn_80461D28, (void *)fn_80461DE8);
    status |= fn_8045994C(0, 1296, NULL, NULL, NULL);
    status |= fn_8045F2F8(0, 1296, NULL, NULL, NULL);
    status |= fn_8045998C(1296, (void *)fn_80461C3C, (void *)fn_80461C18, (void *)fn_80461C80);
    status |= fn_8045F338(1296, (void *)fn_80461CC4, (void *)fn_80461CA0, (void *)fn_80461D08);
    status |= fn_80458B6C(0, 31, NULL, NULL, NULL);
    status |= fn_80458BEC(31, (void *)fn_80455D4C, (void *)fn_80455DC8, (void *)fn_80455E44);
    status |= fn_80460790(0, 31, NULL, NULL, NULL);
    status |= fn_804607D0(31, (void *)fn_80454AA4, (void *)fn_80454B20, (void *)fn_80454B9C);
    status |= fn_8045F2F8(0, 31, NULL, NULL, NULL);
    status |= fn_8045F338(31, (void *)fn_80454BC4, (void *)fn_80454C40, (void *)fn_80454CBC);
    status |= fn_8045B2CC(0, 31, NULL, NULL, NULL);
    status |= fn_8045B30C(31, (void *)fn_8045AF28, (void *)fn_8045AFA4, (void *)fn_8045B020);
    if ((s32)status < 0) {
        return 0;
    }
    return fn_80462884() != 0;
}

void *fn_80462130(u32 stream, u32 object) {
    u32 value = *(u32 *)(object + 4);
    u32 *target = (u32 *)(object + lbl_805F1508);
    if (value != 0) {
        fn_8048722C(value);
    }
    target[3] = (u32)stream;
    return (void *)stream;
}

u32 fn_80462184(u32 world, u8 *object) {
    u32 *target = (u32 *)(object + lbl_805F1508);
    if (target[3] != 0) {
        target[3] = 0;
        target[2] = 0;
        return world;
    }
    return 0;
}

u32 fn_804621B0(u8 *object) {
    return *(u32 *)(object + lbl_805F1508 + 0x0C);
}

void *fn_804621C0(u32 stream, u32 object) {
    u32 value = *(u32 *)(object + 4);
    u32 *target = (u32 *)(object + lbl_805F150C);
    if (value != 0) {
        fn_8048722C(value);
    }
    *(u32 *)target = stream;
    return (void *)stream;
}

/* RpWorldRemoveAtomic: frees the atomic's instance data and the ties to the sectors it was in. */
RpWorld *fn_8046221C(RpWorld *world, RpAtomic *atomic) {
    RpWorld **atomicWorld = &ATOMICWORLD(atomic);
    if (atomic->repEntry != NULL) {
        fn_8048071C((u32)atomic->repEntry);
    }
    {
        RwLLLink *end = &atomic->llWorldSectorsInAtomic.link;
        RwLLLink *cur = atomic->llWorldSectorsInAtomic.link.next;
        while (cur != end) {
            RpTie *tie = (RpTie *)((u8 *)cur - 12);
            cur = cur->next;
            if (tie->apAtom != NULL && tie->worldSector != NULL) {
                rwLinkListRemoveLLLink(&tie->lWorldSectorInAtomic);
                rwLinkListRemoveLLLink(&tie->lAtomicInWorldSector);
                RwFreeListFree(RPWORLDOBJGLOBAL(atomicTieFreeList), tie);
            }
        }
    }
    *atomicWorld = NULL;
    return world;
}

u32 fn_804622F0(u8 *object) {
    return *(u32 *)(object + lbl_805F150C);
}

/* RpWorldAddClump: links the clump into the world and adds its atomics, lights and cameras. */
RpWorld *fn_804622FC(RpWorld *world, rpWorldObjClump *clump) {
    rpClumpWorldExt *ext = CLUMPWORLDEXT(clump);
    void *frame = clump->object.parent;
    rwLinkListAddLLLink(&world->clumpList, &clump->inWorldLink);
    world->numClumpsInWorld++;
    ext->world = world;
    fn_80456C54(clump, (void *)fn_804619C8, world);
    fn_80456D54(clump, (void *)fn_80461A50, world);
    fn_80456CD0(clump, (void *)fn_80461AD8, world);
    if (frame != NULL) {
        fn_8047E990((u32)frame + 0x10, 0);
        fn_8048722C((u32)frame);
    }
    ext->frame = RPWORLDOBJGLOBAL(frame);
    return world;
}

/* RpWorldRemoveClump. */
RpWorld *fn_804623EC(RpWorld *world, rpWorldObjClump *clump) {
    rpClumpWorldExt *ext = CLUMPWORLDEXT(clump);
    if (ext->world != NULL) {
        ext->world->numClumpsInWorld--;
        if (&clump->inWorldLink == ext->world->currentClumpLink) {
            ext->world->currentClumpLink = clump->inWorldLink.next;
        }
        rwLinkListRemoveLLLink(&clump->inWorldLink);
        fn_80456C54(clump, (void *)fn_80461A00, world);
        fn_80456D54(clump, (void *)fn_80461A88, world);
        fn_80456CD0(clump, (void *)fn_80461B10, world);
        ext->world = NULL;
        return world;
    }
    RWERROR((4));
    return NULL;
}

void *fn_804624E8(void *stream, void *callback, void *data) {
    u32 *entry = (u32 *)((u8 *)stream + lbl_805F1508);
    u32 *current = (u32 *)entry[0];
    s32 count = entry[2];
    while (count != 0) {
        if (((u32 (*)(u32, void *))callback)(current[0], data) == 0) {
            return stream;
        }
        current++;
        count--;
    }
    return stream;
}

u32 fn_8046256C(u8 *object) {
    return *(u32 *)(object + lbl_805F1510);
}

/* RpWorldAddLight: ambient and directional lights go on one list, positioned lights on the other. */
RpWorld *fn_80462578(RpWorld *world, RpLight *light) {
    LIGHTWORLD(light) = world;
    if (light->object.object.subType < 0x80) {
        rwLinkListAddLLLink(&world->directionalLightList, &light->inWorld);
    } else {
        void *frame = light->object.object.parent;
        if (frame != NULL) {
            fn_8048722C((u32)frame);
        }
        rwLinkListAddLLLink(&world->lightList, &light->inWorld);
    }
    return world;
}

/* RpWorldRemoveLight. */
RpWorld *fn_80462618(RpWorld *world, RpLight *light) {
    LIGHTWORLD(light) = NULL;
    LightRemoveTies(light);
    rwLinkListRemoveLLLink(&light->inWorld);
    return world;
}

u32 fn_804626EC(u8 *object) {
    return *(u32 *)(object + lbl_805F1514);
}
