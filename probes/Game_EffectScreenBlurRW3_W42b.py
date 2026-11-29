"""Wave 42: UnkScreenBlur_8042DA00::Draw - the u/v pairs written member-wise or as plain floats."""
SCORE = ["Draw__22UnkScreenBlur_8042DA00Fv"]
U = """    RwV2d_8042DA00 u = {(0.5f + x) / (u32)screen->width, (0.5f + (x + width)) / (u32)screen->width};
    RwV2d_8042DA00 v = {(0.5f + y) / (u32)screen->height,
                        (0.5f + (y + height)) / (u32)screen->height};
"""
REPL = {
  "memberwise": [(U, """    RwV2d_8042DA00 u;
    RwV2d_8042DA00 v;
    u.x = (0.5f + x) / (u32)screen->width;
    u.y = (0.5f + (x + width)) / (u32)screen->width;
    v.x = (0.5f + y) / (u32)screen->height;
    v.y = (0.5f + (y + height)) / (u32)screen->height;
""")],
  "floats": [(U, """    float u0 = (0.5f + x) / (u32)screen->width;
    float u1 = (0.5f + (x + width)) / (u32)screen->width;
    float v0 = (0.5f + y) / (u32)screen->height;
    float v1 = (0.5f + (y + height)) / (u32)screen->height;
    RwV2d_8042DA00 u = {u0, u1};
    RwV2d_8042DA00 v = {v0, v1};
""")],
  "v_first": [(U, """    RwV2d_8042DA00 v = {(0.5f + y) / (u32)screen->height,
                        (0.5f + (y + height)) / (u32)screen->height};
    RwV2d_8042DA00 u = {(0.5f + x) / (u32)screen->width, (0.5f + (x + width)) / (u32)screen->width};
""")],
}
