"""Wave 43, RenderWare/RpPTankGameCubeRender: fn_80448D04 GQR helper registers."""
SCORE = ["fn_80448D04"]
H = """    register u32 gqr6 = 0;
    register u32 gqr7 = gqr6;

    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 normalFracs[5] = {0, 6, 0, 14, 0};

        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 = types[desc->type[1]] | (normalFracs[desc->type[1]] << 8);
        gqr7 |= gqr7 << 16;
    }
"""
V = {
 "rev": """    register u32 gqr7;
    register u32 gqr6 = 0;

    gqr7 = gqr6;
    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 normalFracs[5] = {0, 6, 0, 14, 0};

        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 = types[desc->type[1]] | (normalFracs[desc->type[1]] << 8);
        gqr7 |= gqr7 << 16;
    }
""",
 "nrm1st": """    register u32 gqr6 = 0;
    register u32 gqr7 = gqr6;

    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 normalFracs[5] = {0, 6, 0, 14, 0};

        gqr7 = types[desc->type[1]] | (normalFracs[desc->type[1]] << 8);
        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
    }
""",
 "locals": """    register u32 gqr6 = 0;
    register u32 gqr7 = gqr6;

    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 normalFracs[5] = {0, 6, 0, 14, 0};
        u32 type = desc->type[1];

        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 = types[type] | (normalFracs[type] << 8);
        gqr7 |= gqr7 << 16;
    }
""",
 "sep": """    register u32 gqr6 = 0;
    register u32 gqr7 = gqr6;

    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 normalFracs[5] = {0, 6, 0, 14, 0};

        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr7 = types[desc->type[1]] | (normalFracs[desc->type[1]] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
    }
""",
}
REPL = {k: [(H, v)] for k, v in V.items()}
