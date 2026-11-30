"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C format table declarations (stack order)."""
SCORE = ["fn_80444E7C"]
P = """            u8 types[5] = {4, 6, 5, 7, 0};
            u8 sizes[5] = {1, 1, 2, 2, 4};

            gqr = types[desc->type[0]] | (desc->frac[0] << 8);
            gqr |= gqr << 16;
            componentSize = sizes[desc->type[0]];
"""
N = """            u8 types[5] = {4, 6, 5, 7, 0};
            u8 sizes[5] = {1, 1, 2, 2, 4};
            u8 fracs[5] = {0, 6, 0, 14, 0};
"""
REPL = {
 "p_rev": [(P, """            u8 sizes[5] = {1, 1, 2, 2, 4};
            u8 types[5] = {4, 6, 5, 7, 0};

            gqr = types[desc->type[0]] | (desc->frac[0] << 8);
            gqr |= gqr << 16;
            componentSize = sizes[desc->type[0]];
""")],
 "p_nest": [(P, """            u8 types[5] = {4, 6, 5, 7, 0};
            {
            u8 sizes[5] = {1, 1, 2, 2, 4};

            gqr = types[desc->type[0]] | (desc->frac[0] << 8);
            gqr |= gqr << 16;
            componentSize = sizes[desc->type[0]];
            }
""")],
 "p_size1st": [(P, """            u8 types[5] = {4, 6, 5, 7, 0};
            u8 sizes[5] = {1, 1, 2, 2, 4};

            componentSize = sizes[desc->type[0]];
            gqr = types[desc->type[0]] | (desc->frac[0] << 8);
            gqr |= gqr << 16;
""")],
 "n_rev": [(N, """            u8 fracs[5] = {0, 6, 0, 14, 0};
            u8 sizes[5] = {1, 1, 2, 2, 4};
            u8 types[5] = {4, 6, 5, 7, 0};
""")],
}
