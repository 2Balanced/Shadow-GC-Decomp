"""Wave 42: ReverbSTDCreate - the pre-delay set-up and the low-pass reset as inline helpers taking the work."""
SCORE = ["fn_80387898"]
SRC = open("src/dolphin/axfx/reverb_std.c", encoding="utf-8").read()
G0 = SRC[SRC.index("    if (preDelay != 0.0f) {\n"):SRC.index("    return TRUE;\n}\n\nstatic const f32 value0_3")]
SIG = "int ReverbSTDCreate(AXFX_REVSTD_WORK *rv, f32 coloration,"
HELP = "static inline BOOL PreDelayCreate(AXFX_REVSTD_WORK *rv, f32 preDelay) {\n    u8 i;\n\n" + G0 + "    return TRUE;\n}\n\n"
HELPS = HELP.replace("static inline BOOL", "static BOOL")
CALL = "    if (!PreDelayCreate(rv, preDelay)) {\n        return FALSE;\n    }\n"
E0 = "        rv->lpLastout[i] = 0.0f;\n"
REPL = {
  "g_inline": [(SIG, HELP + SIG), (G0, CALL)],
  "g_static": [(SIG, HELPS + SIG), (G0, CALL)],
  "g_inline_ret": [(SIG, HELP + SIG), (G0 + "    return TRUE;\n}\n", "    return PreDelayCreate(rv, preDelay);\n}\n")],
  "g_static_ret": [(SIG, HELPS + SIG), (G0 + "    return TRUE;\n}\n", "    return PreDelayCreate(rv, preDelay);\n}\n")],
}
