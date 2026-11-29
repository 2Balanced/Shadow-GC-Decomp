"""Wave 42, RenderWare/RpPTankGameCube.c: fn_80448850, void* object, local declaration orders and
the returned atomic's variable."""
import os, itertools
SCORE = ["fn_80448850"]
NL = chr(10)
F = 'u32 fn_80448850(R2Atomic *atomic, s32 maxParticles, u32 unused, u32 dataFlags) {\n    u32 local[2];\n    R2SurfaceProperties surface;\n    R2MeshHeader *header;\n    R2Mesh *mesh;\n    R2Material *material;\n    R2Geometry *geometry;\n    R2VertexDesc *desc;\n    u32 geometryFlags;\n\n    desc = fn_8046301C();\n    geometryFlags = 0x2;\n    fn_80462F7C(desc, 4, 0);\n    if ((dataFlags & 0x10) == 0x10) {\n        geometryFlags |= 0x30;\n        fn_80462F88(desc, 4, 0);\n    }\n    if (dataFlags & 0x40042) {\n        geometryFlags |= 0x8;\n        fn_80462FA4(desc, 5);\n    }\n    if (dataFlags & 0x180180) {\n        geometryFlags |= 0x4;\n        fn_80462F94(desc, 1, 4, 0);\n    }\n\n    geometry = fn_80458D24(1.0f);\n    geometry->flags = geometryFlags;\n    geometry->numVertices = 1;\n    fn_80463104(geometry, desc);\n    fn_804630C0(desc);\n\n    material = fn_8045B13C();\n    surface.ambient = 0.3f;\n    surface.specular = 1.0f;\n    surface.diffuse = 1.0f;\n    material->surfaceProps = surface;\n    fn_8045905C(geometry, local, material);\n\n    header = fn_8045BF30(sizeof(R2MeshHeader) + sizeof(R2Mesh));\n    memset(header, 0, sizeof(R2MeshHeader) + sizeof(R2Mesh));\n    header->flags = (header->flags & ~0xFF) |\n                    ((R2MeshGlobals *)((u8 *)lbl_805F15B4 + lbl_805F14F0))->meshFlagsDefault;\n    mesh = (R2Mesh *)(header + 1);\n    mesh->indices = (u16 *)mesh;\n    mesh->material = material;\n    header->numMeshes = 1;\n    header->serialNum = fn_8045CA20();\n    header->firstMeshOffset = 0;\n    header->totalIndicesInMesh = 0;\n    geometry->mesh = header;\n\n    atomic = fn_80456F0C(atomic, geometry, 0);\n    fn_8045985C(geometry);\n    fn_8045B1F4(material);\n    fn_80448658(atomic);\n    atomic->pipeline = ptankPipeline;\n    return 1;\n}\n'  # the source snapshot this table was written against
SIG = "u32 fn_80448850(R2Atomic *atomic, s32 maxParticles, u32 unused, u32 dataFlags) {" + NL
DECL = ("    u32 local[2];" + NL + "    R2SurfaceProperties surface;" + NL + "    R2MeshHeader *header;" + NL + "    R2Mesh *mesh;" + NL +
        "    R2Material *material;" + NL + "    R2Geometry *geometry;" + NL + "    R2VertexDesc *desc;" + NL + "    u32 geometryFlags;" + NL)
M = {"h": "    R2MeshHeader *header;", "m": "    R2Material *material;", "g": "    R2Geometry *geometry;", "d": "    R2VertexDesc *desc;", "f": "    u32 geometryFlags;"}
RET = "    atomic = fn_80456F0C(atomic, geometry, 0);" + NL
REPL = {"base": []}
for perm in itertools.permutations("hmgdf"):
    o = "".join(perm)
    for retv in ("a", "o"):
        body = F.replace(SIG, "u32 fn_80448850(void *object, s32 maxParticles, u32 unused, u32 dataFlags) {" + NL + "    R2Atomic *atomic = (R2Atomic *)object;" + NL)
        body = body.replace(DECL, "    u32 local[2];" + NL + "    R2SurfaceProperties surface;" + NL + "    R2Mesh *mesh;" + NL + "".join(M[c] + NL for c in o))
        if retv == "o":
            body = body.replace(RET, "    atomic = fn_80456F0C((R2Atomic *)object, geometry, 0);" + NL)
        REPL[o + "_" + retv] = [(F, body)]
