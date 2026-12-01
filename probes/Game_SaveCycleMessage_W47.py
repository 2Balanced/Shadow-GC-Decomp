"""Wave 47 (g3): SaveCycleMessage's data order. A never-called class with the last key function
(W43b) moves MessageDrawTask's RTTI behind the functions; unused functions (dropped by the link)
pool the shared 0.0f first and 0.5f, 0.3f ahead of fn_802E5570's 1.5f, and reference the class
name as a literal right behind the constructor's task name so that the late RTTI shares it."""
SCORE = ["DrawWindow__23UnkSaveMessage_802E5B74CFv"]
END = "    lbl_805F15B4->im2DRenderPrimitive(2, &vertices[2], 3);\n}\n"
DUMMY = """
/* Not original: never used (the linker drops it with its vtable and RTTI). Its key function is
 * the last one defined in the file, which keeps MessageDrawTask's RTTI behind the functions' data,
 * as retail has it. */
struct Late {
    virtual ~Late();
};
Late::~Late() {}
"""
ZERO = """
/* Not original: never called (the linker drops it); pools the 0.0f the functions share first. */
void SaveCycleMessageZero(float *value) {
    *value = 0.0f;
}
"""
FADE = """
/* Not original: never called (the linker drops it); pools fn_802E56D4's constants ahead of
 * fn_802E5570's. */
void SaveCycleMessageFade(float *value) {
    value[0] = 0.5f;
    value[1] = 0.3f;
}

"""
PS = "inline void PlaySound(int id) {\n"
NAME = """
/* Not original: never called (the linker drops it); puts the class name behind the task name, where
 * the late RTTI record reuses it. */
void SaveCycleMessageName(const char **name) {
    *name = "SaveCycle::MessageDrawTask";
}

"""
CT = "namespace SaveCycle {\n\nMessageDrawTask::MessageDrawTask(Task *parent) : Task(parent) {\n"
REPL = {
    "dummy": [(END, END + DUMMY)],
    "dummy_zero": [(END, END + ZERO + DUMMY)],
    "dummy_zero_fade": [(END, END + ZERO + DUMMY), (PS, FADE + PS)],
    "all_applied_before": [(END, END + ZERO + DUMMY), (PS, FADE + PS), (CT, NAME + CT)],
    "all_zero_after": [(END, END + DUMMY + ZERO), (PS, FADE + PS), (CT, NAME + CT)],
}

REPL = {"all": []}  # the data variant "all" is applied to the source since wave 47
# DrawWindow (trace): retail colours the frame values right edge, height, top, inner left, inner
# width (r6-r10); GC/2.7 makes the inner left (left + 4) its last temporary, so it is coloured
# first. Give it a lower number: a named local, or the frame rows in another order.
FR = """    RwRect frame[4] = {
        {left, top, 4, height},
        {left + width - 4, top, 4, height},
        {left + 4, top, width - 8, 4},
        {left + 4, top + height - 4, width - 8, 4},
    };
"""
FRV = {
    "inner_local": "    s32 inner = left + 4;\n" + FR.replace("left + 4", "inner"),
    "inner_local_w": "    s32 innerWidth = width - 8;\n    s32 inner = left + 4;\n" + FR.replace("left + 4", "inner").replace("width - 8", "innerWidth"),
    "w_inner": "    s32 inner = left + 4;\n    s32 innerWidth = width - 8;\n" + FR.replace("left + 4", "inner").replace("width - 8", "innerWidth"),
    "four_left": FR.replace("left + 4", "4 + left"),
    "right_local": "    s32 right = left + width - 4;\n" + FR.replace("left + width - 4", "right"),
    "right_inner": "    s32 right = left + width - 4;\n    s32 inner = left + 4;\n" + FR.replace("left + width - 4", "right").replace("left + 4", "inner"),
    "inner_right": "    s32 inner = left + 4;\n    s32 right = left + width - 4;\n" + FR.replace("left + width - 4", "right").replace("left + 4", "inner"),
}
for k, v in FRV.items():
    REPL["dw_" + k] = REPL["all"] + [(FR, v)]
    REPL["dw_" + k + "_prop"] = REPL["all"] + [(FR, v), ("void UnkSaveMessage_802E5B74::DrawWindow() const {\n", "#pragma opt_propagation off\nvoid UnkSaveMessage_802E5B74::DrawWindow() const {\n"), ("    lbl_805F15B4->im2DRenderPrimitive(2, &vertices[2], 3);\n}\n", "    lbl_805F15B4->im2DRenderPrimitive(2, &vertices[2], 3);\n}\n#pragma opt_propagation reset\n")]
# inner left numbered between the inner width (v52) and the constants: an inline's local or result
DWH = "void UnkSaveMessage_802E5B74::DrawWindow() const {\n"
INL = {
    "inl_ret": "inline s32 Inset(s32 x) {\n    return x + 4;\n}\n",
    "inl_loc": "inline s32 Inset(s32 x) {\n    s32 r = x + 4;\n    return r;\n}\n",
}
for ik, inl in INL.items():
    REPL["dw_%s_expr" % ik] = [(DWH, inl + DWH), (FR, FR.replace("left + 4", "Inset(left)"))]
    REPL["dw_%s_local" % ik] = [(DWH, inl + DWH), (FR, "    s32 inner = Inset(left);\n" + FR.replace("left + 4", "inner"))]
    REPL["dw_%s_localw" % ik] = [(DWH, inl + DWH), (FR, "    s32 innerWidth = width - 8;\n    s32 inner = Inset(left);\n" + FR.replace("left + 4", "inner").replace("width - 8", "innerWidth"))]
REPL["dw_inner_cse_off"] = [(FR, "    s32 inner = left + 4;\n" + FR.replace("left + 4", "inner")), (DWH, "#pragma opt_common_subs off\n" + DWH), ("    lbl_805F15B4->im2DRenderPrimitive(2, &vertices[2], 3);\n}\n", "    lbl_805F15B4->im2DRenderPrimitive(2, &vertices[2], 3);\n}\n#pragma opt_common_subs reset\n")]
REPL["dw_inner_late"] = [(FR, FR.replace("left + 4", "inner")), ("    s32 top = 0x46;\n", "    s32 inner;\n    s32 top = 0x46;\n"), ("    fn_800396D0(&window, &s_windowColor, 0);\n", "    fn_800396D0(&window, &s_windowColor, 0);\n    inner = left + 4;\n")]
# the inner left assigned inside the initializer (after the template copy, as retail schedules it)
FR_IN = FR.replace("        {left + 4, top, width - 8, 4},\n        {left + 4,", "        {inner = %s, top, width - 8, 4},\n        {inner,")
for ik, inl in INL.items():
    REPL["dw_%s_init" % ik] = [(DWH, inl + DWH), (FR, "    s32 inner;\n" + FR_IN % "Inset(left)")]
    REPL["dw_%s_init_top" % ik] = [(DWH, inl + DWH), (FR, FR_IN % "Inset(left)"), ("    s32 top = 0x46;\n", "    s32 inner;\n    s32 top = 0x46;\n")]
REPL["dw_plain_init"] = [(FR, "    s32 inner;\n" + FR_IN % "left + 4")]
