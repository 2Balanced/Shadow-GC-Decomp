"""Wave 43: SaveCycleMessage's DrawWindow - the frame rectangles' registers (retail: top r8,
height r7, the right frame's x r6, the inner left r9, the inner width r10; GC/2.7: r9, r8, r7, r6,
r10). The values as literals, as const locals, through inline functions (compiler temporaries),
and the rectangles built through an inline setter."""
SCORE = ["DrawWindow__23UnkSaveMessage_802E5B74CFv"]
SIG = [("top", r"^li\s+(r\d+),70$"), ("height", r"^li\s+(r\d+),330$"), ("inLeft", r"^addi\s+(r\d+),r29,4$"),
       ("inW", r"^addi\s+(r\d+),r30,-8$"), ("right", r"^add\s+(r\d+),r29,r0$")]
O = """    s32 top = 0x46;
    s32 height = 0x14A;
    RwRect window = {left + 5, top + 5, width - 10, height - 10};
    fn_800396D0(&window, &s_windowColor, 0);
    RwRect frame[4] = {
        {left, top, 4, height},
        {left + width - 4, top, 4, height},
        {left + 4, top, width - 8, 4},
        {left + 4, top + height - 4, width - 8, 4},
    };
"""
H = "void UnkSaveMessage_802E5B74::DrawWindow() const {\n"
SETR = ("static inline void SetRect(RwRect *r, s32 x, s32 y, s32 w, s32 h) {\n    r->x = x;\n    r->y = y;\n"
        "    r->w = w;\n    r->h = h;\n}\n")
HELP = ("static inline s32 Inset(s32 v, s32 d) {\n    return v + d;\n}\n")
REPL = {
    "literals": [(O, """    RwRect window = {left + 5, 0x46 + 5, width - 10, 0x14A - 10};
    fn_800396D0(&window, &s_windowColor, 0);
    RwRect frame[4] = {
        {left, 0x46, 4, 0x14A},
        {left + width - 4, 0x46, 4, 0x14A},
        {left + 4, 0x46, width - 8, 4},
        {left + 4, 0x46 + 0x14A - 4, width - 8, 4},
    };
""")],
    "const_locals": [(O, O.replace("    s32 top", "    const s32 top").replace("    s32 height", "    const s32 height"))],
    "setrect_frames": [(H, SETR + H), (O, """    s32 top = 0x46;
    s32 height = 0x14A;
    RwRect window = {left + 5, top + 5, width - 10, height - 10};
    fn_800396D0(&window, &s_windowColor, 0);
    RwRect frame[4];
    SetRect(&frame[0], left, top, 4, height);
    SetRect(&frame[1], left + width - 4, top, 4, height);
    SetRect(&frame[2], left + 4, top, width - 8, 4);
    SetRect(&frame[3], left + 4, top + height - 4, width - 8, 4);
""")],
    "fields_frames": [(O, """    s32 top = 0x46;
    s32 height = 0x14A;
    RwRect window = {left + 5, top + 5, width - 10, height - 10};
    fn_800396D0(&window, &s_windowColor, 0);
    RwRect frame[4];
    frame[0].x = left;
    frame[0].y = top;
    frame[0].w = 4;
    frame[0].h = height;
    frame[1].x = left + width - 4;
    frame[1].y = top;
    frame[1].w = 4;
    frame[1].h = height;
    frame[2].x = left + 4;
    frame[2].y = top;
    frame[2].w = width - 8;
    frame[2].h = 4;
    frame[3].x = left + 4;
    frame[3].y = top + height - 4;
    frame[3].w = width - 8;
    frame[3].h = 4;
""")],
    "inset_inline": [(H, HELP + H), (O, O.replace("{left + 4, top, width - 8, 4}", "{Inset(left, 4), top, Inset(width, -8), 4}")
                                     .replace("{left + 4, top + height - 4, width - 8, 4}", "{Inset(left, 4), top + height - 4, Inset(width, -8), 4}"))],
    "right_inline": [(H, HELP + H), (O, O.replace("{left + width - 4, top, 4, height}", "{Inset(left + width, -4), top, 4, height}"))],
    "all_inline": [(H, HELP + H), (O, O.replace("{left + 4, top, width - 8, 4}", "{Inset(left, 4), top, Inset(width, -8), 4}")
                                  .replace("{left + 4, top + height - 4, width - 8, 4}", "{Inset(left, 4), top + height - 4, Inset(width, -8), 4}")
                                  .replace("{left + width - 4, top, 4, height}", "{Inset(left + width, -4), top, 4, height}"))],
    "top_height_inline": [(H, "static inline s32 WindowTop() {\n    return 0x46;\n}\nstatic inline s32 WindowHeight() {\n    return 0x14A;\n}\n" + H),
                          (O, O.replace("    s32 top = 0x46;\n    s32 height = 0x14A;\n", "    s32 top = WindowTop();\n    s32 height = WindowHeight();\n"))],
}
