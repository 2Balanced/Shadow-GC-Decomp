"""Wave 42: Coaster::Behave, the running-back call (the stage record in r5, its flag loaded before
m_backward): the field's and the parameter's types together, and the arguments' spellings."""
SCORE = ["Behave__7CoasterFf"]
FLD = "    /* 0x11 */ u8 returnLoops;   /* passed when the car runs back */"
DECL = "bool fn_8001C91C(UnkPathManager_8001B494 *manager, PathCtrl *path, int backward,\n                 GadgetCharInfo *charInfo, Vec3f *rotation, int arg5, float distance);"
CALL = """            bool end = fn_8001C91C(fn_8001B494(), m_path.get(), m_backward, m_chara.get(), &m_rotation,
                                   lbl_805EEEC0->returnLoops, m_params.moveSpeed * dt);
"""
def fld(t):
    return (FLD, FLD.replace("u8 returnLoops", t + " returnLoops"))
def prm(t):
    return (DECL, DECL.replace("int arg5", t + " arg5"))
REPL = {
  "base": [],
  "f_bool": [fld("bool")],
  "f_bool_p_bool": [fld("bool"), prm("bool")],
  "f_bool_p_u8": [fld("bool"), prm("u8")],
  "f_uchar_p_uchar": [fld("unsigned char"), prm("unsigned char")],
  "f_bool_p_long": [fld("bool"), prm("long")],
  "p_long": [prm("long")],
  "p_ulong": [prm("unsigned long")],
  "call_dt_first": [(CALL, CALL.replace("m_params.moveSpeed * dt", "dt * m_params.moveSpeed"))],
  "call_neq": [(CALL, CALL.replace("lbl_805EEEC0->returnLoops", "lbl_805EEEC0->returnLoops != 0"))],
}
FB = "void Coaster::Behave(float dt) {"
EB = "void Coaster::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {"
REPL["sched_off"] = [(FB, "#pragma scheduling off\n" + FB), (EB, "#pragma scheduling reset\n" + EB)]
HB = "inline const CoasterStageConfig *Config_() { return lbl_805EEEC0; }\ninline u8 ReturnLoops_() { return lbl_805EEEC0->returnLoops; }\ninline int ReturnLoopsI_() { return lbl_805EEEC0->returnLoops; }\n"
REPL.update({
  "inl_loops": [(FB, HB + FB), (CALL, CALL.replace("lbl_805EEEC0->returnLoops", "ReturnLoops_()"))],
  "inl_loopsi": [(FB, HB + FB), (CALL, CALL.replace("lbl_805EEEC0->returnLoops", "ReturnLoopsI_()"))],
  "inl_cfg": [(FB, HB + FB), (CALL, CALL.replace("lbl_805EEEC0->returnLoops", "Config_()->returnLoops"))],
})
REPL.update({
  "mgr_local": [(CALL, "            UnkPathManager_8001B494 *manager = fn_8001B494();\n" + CALL.replace("fn_8001B494()", "manager"))],
  "end_assign": [(CALL, CALL.replace("            bool end = fn_8001C91C", "            bool end;\n            end = fn_8001C91C"))],
  "loops_after_mgr": [(CALL, "            UnkPathManager_8001B494 *manager = fn_8001B494();\n            u8 loops = lbl_805EEEC0->returnLoops;\n" + CALL.replace("fn_8001B494()", "manager").replace("lbl_805EEEC0->returnLoops", "loops"))],
})
REPL.update({
  "p_u8": [prm("u8")],
  "p_s8": [prm("s8")],
  "p_u16": [prm("u16")],
  "p_s16": [prm("s16")],
  "p_char": [prm("char")],
  "f_s8_p_int": [fld("s8")],
  "f_bool_p_char": [fld("bool"), prm("char")],
})
SO = [(FB, "#pragma scheduling off\n" + FB), (EB, "#pragma scheduling reset\n" + EB)]
REPL["so_u8"] = SO + [prm("u8")]
