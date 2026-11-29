"""Wave 42, RenderWare/RpSkinGameCube: fn_8044DE74, the shapes that matched fn_80451BCC."""
SCORE = ["fn_8044DE74"]
TOP = """    node->resEntry->instance.token = lbl_805EDF40;
    list = (R2DisplayList *)&instance->normals + (instance->numArrays - 1);
    ltm = RwFrameGetLTM(atomic->object.parent);
    fn_80462C30(VERTEX_DESC(atomic->geometry), node);"""
TOP1 = """    list = (R2DisplayList *)&instance->normals + (instance->numArrays - 1);
    node->resEntry->instance.token = lbl_805EDF40;
    ltm = RwFrameGetLTM(atomic->object.parent);
    fn_80462C30(VERTEX_DESC(atomic->geometry), node);"""
LOOP = """        u32 id = 0;
        u32 i;

        for (i = 0; i < skin->numUsedBones; i++) {
            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache"""
LOOP1 = """        u32 id;
        u32 i;

        for (i = 0, id = 0; i < skin->numUsedBones; i++) {
            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache"""
REPL = {"base": [], "t": [(TOP, TOP1)], "l": [(LOOP, LOOP1)], "tl": [(TOP, TOP1), (LOOP, LOOP1)]}
