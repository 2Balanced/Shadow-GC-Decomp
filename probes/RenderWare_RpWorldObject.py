"""RenderWare/RpWorldObject.c (wave 42): fn_80461B60, the geometry mesh write callback (retail loads
the mesh before forming the material list's address)."""
OLD = """void fn_80461B60(u32 first, u32 second, u32 *third) {
    fn_8045C56C(third[0x15], (u32)third, first, (u32)third + 0x20);
}
"""
DECL = "void fn_8045C56C(u32, u32, u32, u32);\n"
NDECL = "RwStream *fn_8045C56C(const RpMeshHeader *meshHeader, const void *owner, RwStream *stream,\n                      const RpMaterialList *matList);\n"
def v(body, decl=NDECL):
    return [(DECL, decl), (OLD, body), ("void fn_80461B60(u32 first, u32 second, u32 *third);\n", ""),
            ("    fn_8045C56C(object[0x1E], value, (u32)stream, value + 0x10);",
             "    fn_8045C56C((const RpMeshHeader *)object[0x1E], (const void *)value, (RwStream *)stream,\n"
             "                (const RpMaterialList *)(value + 0x10));")]
REPL = {
    "typed_const": v("""RwStream *fn_80461B60(RwStream *stream, s32 binaryLength, const void *object) {
    const RpGeometry *geometry = (const RpGeometry *)object;
    return fn_8045C56C(geometry->mesh, geometry, stream, &geometry->matList);
}
"""),
    "typed_nonconst": v("""RwStream *fn_80461B60(RwStream *stream, s32 binaryLength, void *object) {
    RpGeometry *geometry = (RpGeometry *)object;
    return fn_8045C56C(geometry->mesh, geometry, stream, &geometry->matList);
}
"""),
    "typed_geomparam": v("""RwStream *fn_80461B60(RwStream *stream, s32 binaryLength, const RpGeometry *geometry) {
    return fn_8045C56C(geometry->mesh, geometry, stream, &geometry->matList);
}
"""),
    "typed_geomparam_nc": v("""RwStream *fn_80461B60(RwStream *stream, s32 binaryLength, RpGeometry *geometry) {
    return fn_8045C56C(geometry->mesh, geometry, stream, &geometry->matList);
}
"""),
    "typed_5args": v("""RwStream *fn_80461B60(RwStream *stream, s32 binaryLength, const void *object, s32 offsetInObject,
                       s32 sizeInObject) {
    const RpGeometry *geometry = (const RpGeometry *)object;
    return fn_8045C56C(geometry->mesh, geometry, stream, &geometry->matList);
}
"""),
    "void_typed": v("""void fn_80461B60(RwStream *stream, s32 binaryLength, const void *object) {
    const RpGeometry *geometry = (const RpGeometry *)object;
    fn_8045C56C(geometry->mesh, geometry, stream, &geometry->matList);
}
"""),
    "local_stream": v("""RwStream *fn_80461B60(RwStream *stream, s32 binaryLength, const void *object) {
    const RpGeometry *geometry = (const RpGeometry *)object;
    stream = fn_8045C56C(geometry->mesh, geometry, stream, &geometry->matList);
    return stream;
}
"""),
}
SCORE = ["fn_80461B60", "fn_80461D28"]
