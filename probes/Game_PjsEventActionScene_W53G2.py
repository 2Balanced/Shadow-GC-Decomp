"""Wave 53 (G2): fn_80170C58's registers (retail entry copies r3, r6, r4, r5)."""
SCORE = ["fn_80170C58"]
FH = "extern \"C\" void fn_80170C58(TPjsEventActionScene *scene, const char *name, bool start, int id) {\n"
CALL = "                fn_801D2B74(0, &matrix, id, 0);\n"
REPL = {
    "base": [],
    "idcopy": [(FH, FH + "    int effect = id;\n"), (CALL, CALL.replace("id, 0", "effect, 0"))],
    "idcopy_last": [(FH, FH + "    int effect = id;\n"), (CALL, CALL.replace("id, 0", "effect, 0"))],
}
def sig(s):
    return [(FH, FH.replace("TPjsEventActionScene *scene, const char *name, bool start, int id", s))]
REPL.update({
    "t_int_start": sig("TPjsEventActionScene *scene, const char *name, int start, int id"),
    "t_u8_start": sig("TPjsEventActionScene *scene, const char *name, u8 start, int id"),
    "t_u32_id": sig("TPjsEventActionScene *scene, const char *name, bool start, u32 id"),
    "t_cname": sig("TPjsEventActionScene *scene, const char *const name, bool start, int id"),
    "t_cid": sig("TPjsEventActionScene *scene, const char *name, bool start, const int id"),
    "t_cscene": sig("TPjsEventActionScene *const scene, const char *name, bool start, int id"),
    "t_cstart": sig("TPjsEventActionScene *scene, const char *name, const bool start, int id"),
})
