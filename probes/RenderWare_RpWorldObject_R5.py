r'''RenderWare/RpWorldObject.c round 5 (wave 42): fn_80461658 typed, the camera's frustum sector list
(walks the sector tree with the camera's frustum box, tests each world sector's box against the six
frustum planes and collects the visible ones, ordered by the world's render order).'''
import os

_src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src",
                         "RenderWare", "RpWorldObject.c"), encoding="utf-8").read()
_a = _src.index("void *fn_80461658(void *argument, u8 *object) {\n")
_b = _src.index("\n}}}\n", _a) + 5
OLD = _src[_a:_b]

TYPES = r'''/* A camera's frustum plane (0x14 bytes): the plane and which corner of a box (0 sup, 1 inf) lies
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

'''

BODY = r'''/* Collects the world sectors in a camera's frustum: the sector tree is walked with the frustum's
 * box (both subtrees in render order where it spans a plane), and each world sector's box is
 * tested against the six frustum planes at its corner furthest along each normal. */
RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {
    RpSector *stack[64];
    RwV3d pos;
    RwV3d inf;
    RwV3d sup;
    rpCameraWorldExt *ext = CAMERAWORLDEXT(camera);
    s32 depth = 0;
    s32 count = 0;
    s32 offset = 0;
    RwMatrix *ltm = (RwMatrix *)RwFrameGetLTM(camera->object.object.parent);
    s32 backToFront = world->renderOrder == 2;
    rpWorldObjFrustumPlane *planes = camera->frustumPlanes;
    RpSector *sector;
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
                count++;
                *(RpWorldSector **)((u8 *)ext->frustumSectors + offset) = (RpWorldSector *)sector;
                offset += sizeof(RpWorldSector *);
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
'''
DECLS = [("void *fn_80461658(void *argument, u8 *object);\n", ""),
         ("void *RwFrameGetLTM(void *);\n", "void *RwFrameGetLTM(void *);\n" + TYPES +
          "RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera);\n"),
         ("            fn_80461658(child, (u8 *)object);", "            fn_80461658((RpWorld *)child, (rpWorldObjCamera *)object);")]
REPL = {"v1": DECLS + [(OLD, BODY)]}
SCORE = ["fn_80461658", "fn_80460BA4"]

B2 = BODY.replace(r'''            } else if (FLOATBITS(left) < 0) {
                sector = plane->leftSubTree;
            } else {
                sector = plane->rightSubTree;
            }''', r'''            } else {
                sector = (FLOATBITS(left) < 0) ? plane->leftSubTree : plane->rightSubTree;
            }''')
REPL["v2_tern"] = DECLS + [(OLD, B2)]
def prodswap(b):
    for k in ("0", "1"):
        b = b.replace("corners[plane[%s].closestX].x * plane[%s].normal.x" % (k, k), "plane[%s].normal.x * corners[plane[%s].closestX].x" % (k, k))
        b = b.replace("corners[plane[%s].closestY].y * plane[%s].normal.y" % (k, k), "plane[%s].normal.y * corners[plane[%s].closestY].y" % (k, k))
        b = b.replace("corners[plane[%s].closestZ].z * plane[%s].normal.z" % (k, k), "plane[%s].normal.z * corners[plane[%s].closestZ].z" % (k, k))
    return b
REPL["v3_tern_swap"] = DECLS + [(OLD, prodswap(B2))]
B4 = B2.replace("            s32 i;\n            for (i = 0; i < 3; i++) {", "            u32 i;\n            for (i = 0; i < 3; i++) {")
REPL["v4_u32i"] = DECLS + [(OLD, prodswap(B4))]
