r'''RenderWare/RpWorldObject.c round 7 (wave 42): fn_80461658 (camera frustum sectors): no explicit
offset (retail's r23 is the strength-reduced index), declaration orders, and the plane test as an
inline helper.'''
import os
_src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src",
                         "RenderWare", "RpWorldObject.c"), encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {\n")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
HEAD_OLD = r'''    rpCameraWorldExt *ext = CAMERAWORLDEXT(camera);
    s32 depth = 0;
    s32 count = 0;
    s32 offset = 0;
    RwMatrix *ltm = (RwMatrix *)RwFrameGetLTM(camera->object.object.parent);
    s32 backToFront = world->renderOrder == 2;
    rpWorldObjFrustumPlane *planes = camera->frustumPlanes;
    RpSector *sector;
'''
STORE_OLD = r'''                count++;
                *(RpWorldSector **)((u8 *)ext->frustumSectors + offset) = (RpWorldSector *)sector;
                offset += sizeof(RpWorldSector *);
'''
STORE_NEW = r'''                ext->frustumSectors[count++] = (RpWorldSector *)sector;
'''
STORE_NEW2 = r'''                ext->frustumSectors[count] = (RpWorldSector *)sector;
                count++;
'''
def head(order):
    d = {
        "ext": "    rpCameraWorldExt *ext;\n",
        "depth": "    s32 depth;\n",
        "count": "    s32 count;\n",
        "ltm": "    RwMatrix *ltm;\n",
        "btf": "    s32 backToFront;\n",
        "planes": "    rpWorldObjFrustumPlane *planes;\n",
        "sector": "    RpSector *sector;\n",
    }
    s = "".join(d[o] for o in order)
    s += r'''    ext = CAMERAWORLDEXT(camera);
    depth = 0;
    count = 0;
    ltm = (RwMatrix *)RwFrameGetLTM(camera->object.object.parent);
    backToFront = world->renderOrder == 2;
    planes = camera->frustumPlanes;
'''
    return s
ORDERS = {
    "o1": ["sector", "planes", "ext", "btf", "depth", "count", "ltm"],
    "o2": ["ltm", "sector", "planes", "ext", "btf", "depth", "count"],
    "o3": ["sector", "planes", "ext", "btf", "depth", "count", "ltm"],
}
REPL = {
    "nooff": [(HEAD_OLD, HEAD_OLD.replace("    s32 offset = 0;\n", "")), (STORE_OLD, STORE_NEW)],
    "nooff2": [(HEAD_OLD, HEAD_OLD.replace("    s32 offset = 0;\n", "")), (STORE_OLD, STORE_NEW2)],
}
for on, ol in ORDERS.items():
    REPL["d_" + on] = [(HEAD_OLD, head(ol)), (STORE_OLD, STORE_NEW2)]
SCORE = ["fn_80461658"]
SIG = "RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {\n"
B1 = [(HEAD_OLD, head(ORDERS["o1"])), (STORE_OLD, STORE_NEW2)]
REPL["v_obj_first"] = B1 + [(SIG, "RpWorld *fn_80461658(RpWorld *world, void *object) {\n    rpWorldObjCamera *camera = (rpWorldObjCamera *)object;\n"),
                            ("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera);\n", "RpWorld *fn_80461658(RpWorld *world, void *object);\n")]
REPL["v_sector_first"] = [(HEAD_OLD, head(["sector", "planes", "ext", "btf", "depth", "count", "ltm"])), (STORE_OLD, STORE_NEW2),
                          ("    RpSector *stack[64];\n    RwV3d pos;\n    RwV3d inf;\n    RwV3d sup;\n    RpSector *sector;\n",
                           "    RpSector *stack[64];\n    RwV3d pos;\n    RwV3d inf;\n    RwV3d sup;\n    RpSector *sector;\n")]
