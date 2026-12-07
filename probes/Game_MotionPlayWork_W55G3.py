"""Wave 55 (agent G3): fn_804175C8: colsim wants the first layer loop's i*4 offset (v285) numbered as
the last declared local: the offset as a named local stepped beside i."""
SCORE = ["fn_804175C8"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = SRC.index('extern "C" void fn_804175C8(MotionPlayWork *work) {')
LOOP = """    for (i = 0; i < work->m_layerCount; i++) {
        index = work->m_order[i];
        if (index == -1) {
            break;
        }
        layer = &work->m_layers[index];
        if (i != 0 && !(layer->m_flags & 4)) {"""
assert SRC.index(LOOP, a) > a
DECL = "    Vec3f rootMove;" + chr(10) + "    Vec3f position;" + chr(10)
assert SRC.index(DECL, a) > a
REPL = {"base": []}
def variant(ty, cond_style, where):
    head = "    for (i = 0, off = 0; i < work->m_layerCount; i++, off += 4) {\n        index = *(%s *)((u8 *)work->m_order + off);\n" % ty
    new = head + LOOP.split("\n", 2)[2]
    dec = {"last": DECL + "    int off;\n", "first": None}[where]
    return new, dec
for ty in ("int", "s32"):
    new, dec = variant(ty, 0, "last")
    REPL["off_" + ty] = [(LOOP, new), (DECL, dec)]
DECL2 = "    int n;" + chr(10) + "    int idx;" + chr(10)
for ty in ("int", "s32"):
    new, dec = variant(ty, 0, "last")
    REPL["offfirst_" + ty] = [(LOOP, new), (DECL2, "    int off;" + chr(10) + DECL2)]
    REPL["offu_" + ty] = [(LOOP, new.replace("+ off)", "+ (u32)off)")), (DECL, dec)]
