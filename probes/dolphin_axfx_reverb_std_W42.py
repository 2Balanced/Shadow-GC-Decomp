"""Wave 42: ReverbSTDCreate (fn_80387898): retail colours the work pointer first (r31) and DLcreate's
length above its size (r20/r19)."""
SCORE = ["fn_80387898"]
SIG = """int ReverbSTDCreate(AXFX_REVSTD_WORK *rv, f32 coloration, f32 time, f32 mix, f32 damping,
                    f32 preDelay) {
    u8 i;
    u8 k;
"""
VOIDSIG = """int ReverbSTDCreate(void *work, f32 coloration, f32 time, f32 mix, f32 damping,
                    f32 preDelay) {
    AXFX_REVSTD_WORK *rv = work;
    u8 i;
    u8 k;
"""
DLC = """static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {
    s32 size = length * sizeof(f32);

    dl->length = size;
"""
DLC_MACRO_LEN = """static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 len) {
    s32 length = len;
    s32 size = length * sizeof(f32);

    dl->length = size;
"""
DLC_STATIC = DLC.replace("static inline BOOL", "static BOOL")
DLC_NOSIZE = """static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {
    dl->length = length * sizeof(f32);
"""
FREE = "void ReverbSTDFree(AXFX_REVSTD_WORK *rv);\n"
REPL = {
  "void_local": [(SIG, VOIDSIG), (FREE, FREE)],
  "dlc_static": [(DLC, DLC_STATIC)],
  "dlc_lencopy": [(DLC, DLC_MACRO_LEN)],
  "void_local_dlc_static": [(SIG, VOIDSIG), (DLC, DLC_STATIC)],
  "void_local_lencopy": [(SIG, VOIDSIG), (DLC, DLC_MACRO_LEN)],
  "void_local_prop_off": [(SIG, "#pragma opt_propagation off\n" + VOIDSIG), ("    return TRUE;\n}\n\nstatic const f32 value0_3", "    return TRUE;\n}\n#pragma opt_propagation reset\n\nstatic const f32 value0_3")],
  "rv_copy_prop_off": [(SIG, "#pragma opt_propagation off\n" + SIG.replace("AXFX_REVSTD_WORK *rv,", "AXFX_REVSTD_WORK *work,").replace("    u8 i;\n", "    AXFX_REVSTD_WORK *rv = work;\n    u8 i;\n")), ("    return TRUE;\n}\n\nstatic const f32 value0_3", "    return TRUE;\n}\n#pragma opt_propagation reset\n\nstatic const f32 value0_3")],
  "ik_first_void": [(SIG, VOIDSIG.replace("    AXFX_REVSTD_WORK *rv = work;\n    u8 i;\n    u8 k;\n", "    u8 i;\n    u8 k;\n    AXFX_REVSTD_WORK *rv = work;\n"))],
}
