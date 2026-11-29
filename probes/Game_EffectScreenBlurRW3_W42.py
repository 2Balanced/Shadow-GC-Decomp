"""Wave 42: UnkScreenBlur_8042DA00::Draw (retail: x r0, width r10, y r8, height r11) - where the width
and the height are read."""
SCORE = ["Draw__22UnkScreenBlur_8042DA00Fv"]
W = "    s32 width = frameBuffer->width;\n    s32 height = frameBuffer->height;\n"
S = "    RwRaster_8042DA00 *screen = frameBuffer->parent;\n"
U = """    RwV2d_8042DA00 u = {(0.5f + x) / (u32)screen->width, (0.5f + (x + width)) / (u32)screen->width};
    RwV2d_8042DA00 v = {(0.5f + y) / (u32)screen->height,
                        (0.5f + (y + height)) / (u32)screen->height};
"""
UD = U.replace("(x + width)", "(x + frameBuffer->width)").replace("(y + height)", "(y + frameBuffer->height)")
D = "    float dx = 0.5f * ((m_param.scale - 1.0f) * width);\n    float dy = 0.5f * ((m_param.scale - 1.0f) * height);\n"
REPL = {
  "wh_after_uv": [(W + S + U, S + UD + W)],
  "no_wh": [(W + S + U, S + UD), (D, D.replace("* width", "* frameBuffer->width").replace("* height", "* frameBuffer->height")),
            ("    m_quad.v[1].y = height + dy;", "    m_quad.v[1].y = frameBuffer->height + dy;"),
            ("    m_quad.v[2].x = width + dx;", "    m_quad.v[2].x = frameBuffer->width + dx;"),
            ("    m_quad.v[3].x = width + dx;", "    m_quad.v[3].x = frameBuffer->width + dx;"),
            ("    m_quad.v[3].y = height + dy;", "    m_quad.v[3].y = frameBuffer->height + dy;")],
  "xy_first": [(W, "    s32 sx = x;\n    s32 sy = y;\n" + W), (U, U.replace("x)", "sx)").replace("(x +", "(sx +").replace("y)", "sy)").replace("(y +", "(sy +"))],
  "x_w_y_h": [(W, "    s32 sx = x;\n    s32 width = frameBuffer->width;\n    s32 sy = y;\n    s32 height = frameBuffer->height;\n"), (U, U.replace("x)", "sx)").replace("(x +", "(sx +").replace("y)", "sy)").replace("(y +", "(sy +"))],
  "wh_after_uv_s": [(W + S + U, S + UD + W)],
}
