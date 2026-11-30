"""Wave 43, round 2: SaveCycleMessage's data. GC/2.7 makes MessageDrawTask's RTTI (and its base's
"Task") as soon as the file is parsed, because its key function is the last one defined in the
file; retail has "Task" after the constants in .sdata2 and the class's name after the task name in
.rodata. A never-called class whose key function is defined at the end of the file takes that
early slot (Game/NowLoading.cpp's finding); a short name keeps its RTTI name in .sdata2, which the
link does not keep whole."""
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
REPL = {
    "dummy_end": [(END, END + DUMMY)],
}
