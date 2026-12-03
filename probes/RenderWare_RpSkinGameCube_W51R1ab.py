"""Wave 51 (R1): fn_8044F9E4 (alloctrace): the skin coloured after the header, the flush size
before the second loop's counter (a later web of instSize)."""
SCORE = ["fn_8044F9E4"]
D = "    R2Skin *skin;\n    u32 listsSize;\n    SkinArrays arrays;\n    void *vertexData;\n    u32 i;\n    void **meshData;\n    u8 *data;\n    R2ResEntry *entry;\n    SkinInstHeader *header;\n    s32 instSize;\n"
D2 = "    u32 listsSize;\n    SkinArrays arrays;\n    void *vertexData;\n    u32 i;\n    void **meshData;\n    u8 *data;\n    R2ResEntry *entry;\n    SkinInstHeader *header;\n    R2Skin *skin;\n    s32 instSize;\n"
SIG = "R2ResEntry *fn_8044F9E4(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {\n"
I = "    instSize = size;\n    entry = lbl_805F15B4->memAlloc(size + sizeof(R2ResEntry), SKIN_HINT);\n"
REPL = {
 "skin": [(D, D2)],
 "skin_dead": [(D, D2), ("    fn_8044EEAC(geometry, &vertexData, &meshData);\n    desc = fn_8044F4D0(", "    instSize = 0;\n    fn_8044EEAC(geometry, &vertexData, &meshData);\n    desc = fn_8044F4D0(")],
 "dead": [("    fn_8044EEAC(geometry, &vertexData, &meshData);\n    desc = fn_8044F4D0(", "    instSize = 0;\n    fn_8044EEAC(geometry, &vertexData, &meshData);\n    desc = fn_8044F4D0(")],
}
