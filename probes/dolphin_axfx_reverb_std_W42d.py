"""Wave 42: ReverbSTDCreate - register on the work pointer; the inline delay-line helpers as
macros or with different parameter types."""
SCORE = ["fn_80387898"]
SIG = "int ReverbSTDCreate(AXFX_REVSTD_WORK *rv, f32 coloration,"
REPL = {
  "reg_param": [(SIG, "int ReverbSTDCreate(register AXFX_REVSTD_WORK *rv, f32 coloration,")],
  "reg_ik": [("    u8 i;\n    u8 k;\n\n    if (coloration", "    register u8 i;\n    register u8 k;\n\n    if (coloration")],
}
