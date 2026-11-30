"""Wave 43, RenderWare/RpPTankGameCubeRender: fn_80448D04 submit block, gqr zeroing, colour."""
SCORE = ["fn_80448D04"]
B = """        R2Geometry *geometry = atomic->geometry;
        R2PTank *data = PTANK_OF(atomic);
        u16 count = data->counts;
        void *arrays = data->locks;
        PTankWriter writer = (PTankWriter)data->submit;
        u32 flags = data->submitMask;
"""
B2 = """        R2Geometry *geometry = atomic->geometry;
        R2PTank *data = PTANK_OF(atomic);
        void *arrays = data->locks;
        PTankWriter writer = (PTankWriter)data->submit;
        u16 count = data->counts;
        u32 flags = data->submitMask;
"""
Z = "    gqr7 = gqr6 = 0;\n"
C = """                color.r = (u8)(255.0f * ambient[0] + 0.5f);
                color.g = (u8)(255.0f * ambient[1] + 0.5f);
                color.b = (u8)(255.0f * ambient[2] + 0.5f);
                color.a = (u8)(255.0f * ambient[3] + 0.5f);
"""
C2 = """                color.r = (u8)(ambient[0] * 255.0f + 0.5f);
                color.g = (u8)(ambient[1] * 255.0f + 0.5f);
                color.b = (u8)(ambient[2] * 255.0f + 0.5f);
                color.a = (u8)(ambient[3] * 255.0f + 0.5f);
"""
REPL = {
 "b2": [(B, B2)],
 "b2_z1": [(B, B2), (Z, "    gqr6 = 0;\n    gqr7 = gqr6;\n")],
 "b2_z2": [(B, B2), (Z, "    gqr6 = gqr7 = 0;\n")],
 "b2_z3": [(B, B2), ("""    register u32 gqr6;
    register u32 gqr7;

    gqr7 = gqr6 = 0;
""", """    register u32 gqr6 = 0;
    register u32 gqr7 = gqr6;

""")],
 "b2_c2": [(B, B2), (C, C2), (C, C2)],
}
