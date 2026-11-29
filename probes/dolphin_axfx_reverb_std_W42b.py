"""Wave 42: ReverbSTDCreate - the work pointer passed untyped and cast at each use."""
SCORE = ["fn_80387898"]
SIG = """int ReverbSTDCreate(AXFX_REVSTD_WORK *rv, f32 coloration, f32 time, f32 mix, f32 damping,
                    f32 preDelay) {
"""
END = "    return TRUE;\n}\n\nstatic const f32 value0_3"
REPL = {
  "void_cast": [(SIG, SIG.replace("AXFX_REVSTD_WORK *rv,", "void *work,") + "#define rv ((AXFX_REVSTD_WORK *)work)\n"), (END, "    return TRUE;\n#undef rv\n}\n\nstatic const f32 value0_3")],
  "u8p_cast": [(SIG, SIG.replace("AXFX_REVSTD_WORK *rv,", "u8 *work,") + "#define rv ((AXFX_REVSTD_WORK *)work)\n"), (END, "    return TRUE;\n#undef rv\n}\n\nstatic const f32 value0_3")],
}
REPL.update({
  "same_cast": [(SIG, SIG.replace("AXFX_REVSTD_WORK *rv,", "AXFX_REVSTD_WORK *work,") + "#define rv ((AXFX_REVSTD_WORK *)work)\n"), (END, "    return TRUE;\n#undef rv\n}\n\nstatic const f32 value0_3")],
  "reverb_param": [(SIG, SIG.replace("AXFX_REVSTD_WORK *rv,", "AXFX_REVERBSTD *work,") + "#define rv (&work->rv)\n"), (END, "    return TRUE;\n#undef rv\n}\n\nstatic const f32 value0_3"),
                   ("    result = ReverbSTDCreate(&reverb->rv,", "    result = ReverbSTDCreate(reverb,")],
  "int_param": [(SIG, SIG.replace("AXFX_REVSTD_WORK *rv,", "u32 work,") + "#define rv ((AXFX_REVSTD_WORK *)work)\n"), (END, "    return TRUE;\n#undef rv\n}\n\nstatic const f32 value0_3")],
})
