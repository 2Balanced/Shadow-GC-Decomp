"""Wave 43, RenderWare/RpPTankGameCubeRender: fn_80448D04 GQR expression orders."""
SCORE = ["fn_80448D04"]
H = """        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 = types[desc->type[1]] | (normalFracs[desc->type[1]] << 8);
        gqr7 |= gqr7 << 16;
"""
V = {
 "o1": """        gqr6 = (desc->frac[0] << 8) | types[desc->type[0]];
        gqr6 |= gqr6 << 16;
        gqr7 = types[desc->type[1]] | (normalFracs[desc->type[1]] << 8);
        gqr7 |= gqr7 << 16;
""",
 "o2": """        gqr6 = (desc->frac[0] << 8) | types[desc->type[0]];
        gqr6 |= gqr6 << 16;
        gqr7 = (normalFracs[desc->type[1]] << 8) | types[desc->type[1]];
        gqr7 |= gqr7 << 16;
""",
 "o3": """        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 = (normalFracs[desc->type[1]] << 8) | types[desc->type[1]];
        gqr7 |= gqr7 << 16;
""",
 "o4": """        gqr6 = types[desc->type[0]];
        gqr6 |= desc->frac[0] << 8;
        gqr6 |= gqr6 << 16;
        gqr7 = types[desc->type[1]];
        gqr7 |= normalFracs[desc->type[1]] << 8;
        gqr7 |= gqr7 << 16;
""",
}
REPL = {k: [(H, v)] for k, v in V.items()}
