"""Wave 43, round 4: EffBelt::Impl::Draw - the colour setter's parameter types (a callee's declared
parameter types steer argument scheduling, Game/Coaster this wave): int, unsigned, s32 and mixed
types for the colour bytes, the alpha as int."""
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
SET = """inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 g, u8 b, u8 a) {
    vert->color[0] = r;
    vert->color[1] = g;
    vert->color[2] = b;
    vert->color[3] = a;
}
"""


def v(params):
    return [(SET, SET.replace("u8 r, u8 g, u8 b, u8 a", params))]


REPL = {
    "int_all": v("int r, int g, int b, int a"),
    "u32_all": v("u32 r, u32 g, u32 b, u32 a"),
    "u8_int_a": v("u8 r, u8 g, u8 b, int a"),
    "int_rgb_u8a": v("int r, int g, int b, u8 a"),
    "u16_all": v("u16 r, u16 g, u16 b, u16 a"),
    "s8_all": v("s8 r, s8 g, s8 b, s8 a"),
    "u8_u32a": v("u8 r, u8 g, u8 b, u32 a"),
    "rgb_int_g": v("u8 r, int g, u8 b, u8 a"),
    "rgb_int_b": v("u8 r, u8 g, int b, u8 a"),
}
