"""Wave 42: ReverbHICreate (fn_80386990), register colouring: DLcreate without a size local (the
size written out, as a compiler temporary), and the line's length through other shapes."""
SCORE = ["fn_80386990"]
DL = """static inline BOOL DLcreate(AXFX_REVHI_DELAYLINE *dl, s32 length) {
    s32 size = length * sizeof(f32);

    dl->length = size;
    dl->inputs = __AXFXAlloc(size);
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, size);
    dl->lastOutput = 0.0f;
    DLsetdelay(dl, length >> 1);
    dl->inPoint = 0;
    dl->outPoint = 0;
    return TRUE;
}
"""
DL_NOSIZE = """static inline BOOL DLcreate(AXFX_REVHI_DELAYLINE *dl, s32 length) {
    dl->length = length * sizeof(f32);
    dl->inputs = __AXFXAlloc(length * sizeof(f32));
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, length * sizeof(f32));
    dl->lastOutput = 0.0f;
    DLsetdelay(dl, length >> 1);
    dl->inPoint = 0;
    dl->outPoint = 0;
    return TRUE;
}
"""
DL_LEN = """static inline BOOL DLcreate(AXFX_REVHI_DELAYLINE *dl, s32 length) {
    dl->length = length * sizeof(f32);
    dl->inputs = __AXFXAlloc(dl->length);
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, dl->length);
    dl->lastOutput = 0.0f;
    DLsetdelay(dl, length >> 1);
    dl->inPoint = 0;
    dl->outPoint = 0;
    return TRUE;
}
"""
REPL = {
  "base": [],
  "nosize": [(DL, DL_NOSIZE)],
  "lenfield": [(DL, DL_LEN)],
}
DLH = "static inline BOOL DLcreate(AXFX_REVHI_DELAYLINE *dl, s32 length) {"
DSH = "static inline void DLsetdelay(AXFX_REVHI_DELAYLINE *dl, s32 lag) {"
import re as _re
def swap_create(t):
    t = t.replace(DLH, "static inline BOOL DLcreate(s32 length, AXFX_REVHI_DELAYLINE *dl) {")
    t = _re.sub(r"DLcreate\((&rv->(?:C|AP)\[[^\]]*\]), ([^)]*\+ 2)\)", r"DLcreate(\2, \1)", t)
    return t
def swap_set(t):
    t = t.replace(DSH, "static inline void DLsetdelay(s32 lag, AXFX_REVHI_DELAYLINE *dl) {")
    t = _re.sub(r"DLsetdelay\((&rv->(?:C|AP)\[[^\]]*\]), (lens\[[^\]]*\])\)", r"DLsetdelay(\2, \1)", t)
    t = t.replace("DLsetdelay(dl, length >> 1);", "DLsetdelay(length >> 1, dl);")
    return t
DECL = "    u8 i;\n    u8 k;\n"
import os as _os
_SRC = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "src", "dolphin", "axfx", "reverb_hi.c"), encoding="utf-8").read()
def whole(fn):
    return [(_SRC, fn(_SRC))]
REPL.update({
  "swap_create": whole(swap_create),
  "swap_set": whole(swap_set),
  "swap_both": whole(lambda t: swap_set(swap_create(t))),
  "ptrarith": whole(lambda t: _re.sub(r"&rv->(C|AP)\[([^\]]*)\]", r"(rv->\1 + \2)", t)),
  "decl_ki": whole(lambda t: t.replace(DECL, "    u8 k;\n    u8 i;\n")),
  "int_ik": whole(lambda t: t.replace(DECL, "    int i;\n    int k;\n")),
})
