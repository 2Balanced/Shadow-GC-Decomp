"""Wave 43: UpdateWindow (retail keeps next's car icon in r26 for the test against 16): inline
getters written out, scoped optimizer pragmas."""
SCORE = ["UpdateWindow__20TGiCommandWindowImplFPQ34Chao3CSD8CProjectP22UnkPlayerInfo_80178B5CP15TGiCommandState"]
_src = open("src/Game/TGiCommandWindow.cpp", encoding="utf-8").read()
F = "void TGiCommandWindowImpl::UpdateWindow("
_s = _src.index(F)
_e = _src.index("\n}\n", _s) + 3
FN = _src[_s:_e]
REPL = {"base": []}
for p, st in (("opt_common_subs", "off"), ("opt_loop_invariants", "off"), ("opt_lifetimes", "off"),
              ("opt_pointer_analysis", "on"), ("opt_propagation", "off"), ("opt_dead_assignments", "off"),
              ("opt_strength_reduction", "off")):
    REPL[p + "_" + st] = [(FN, "#pragma " + p + " " + st + "\n" + FN + "#pragma " + p + " reset\n")]
SG = "(scene.m_object != 0 ? scene.m_object->m_object : 0)"
NG = "(node.m_object != 0 ? node.m_object->m_object : 0)"
REPL["sget_all"] = [(FN, FN.replace("scene.Get()", SG))]
REPL["nget_all"] = [(FN, FN.replace("node.Get()", NG))]
REPL["both_all"] = [(FN, FN.replace("scene.Get()", SG).replace("node.Get()", NG))]
# car block only
CB_S = FN.index("    next.m_car = GetCarCommand(player);")
CB_E = FN.index("    scene = fn_8036D660(project, \"CarMeter\");")
CB = FN[CB_S:CB_E]
REPL["car_sget"] = [(CB, CB.replace("scene.Get()", SG))]
REPL["car_nget"] = [(CB, CB.replace("node.Get()", NG))]
REPL["car_both"] = [(CB, CB.replace("scene.Get()", SG).replace("node.Get()", NG))]
C1 = """        if (next.m_car.m_icon != (icon = state->m_car.m_icon) ||
            next.m_car.m_button != state->m_car.m_button) {
            if (next.m_car.m_icon != 16 && icon == 16) {"""
assert C1 in FN
GETI = "inline s32 IconOf_(const TGiCommand &command) {\n    return command.m_icon;\n}\n\n"
REPL["geti_inner"] = [(FN, GETI + FN.replace(C1, C1.replace("if (next.m_car.m_icon != 16 && icon == 16) {", "if (IconOf_(next.m_car) != 16 && icon == 16) {")))]
REPL["geti_both"] = [(FN, GETI + FN.replace(C1, C1.replace("if (next.m_car.m_icon != (icon", "if (IconOf_(next.m_car) != (icon").replace("if (next.m_car.m_icon != 16 && icon == 16) {", "if (IconOf_(next.m_car) != 16 && icon == 16) {")))]
REPL["geti_first"] = [(FN, GETI + FN.replace(C1, C1.replace("if (next.m_car.m_icon != (icon", "if (IconOf_(next.m_car) != (icon")))]
A2 = """        s32 icon;
        s32 carIcon;
        if ((carIcon = next.m_car.m_icon) != (icon = state->m_car.m_icon) ||
            next.m_car.m_button != state->m_car.m_button) {
            if (carIcon != 16 && icon == 16) {"""
OLD = """        s32 icon;
        if (next.m_car.m_icon != (icon = state->m_car.m_icon) ||
            next.m_car.m_button != state->m_car.m_button) {
            if (next.m_car.m_icon != 16 && icon == 16) {"""
assert OLD in FN
FA2 = FN.replace(OLD, A2)
REPL["a2"] = [(FN, FA2)]
REPL["a2_call"] = [(FN, FA2.replace("                fn_8036AD14(node.Get(), next.m_car.m_icon);", "                fn_8036AD14(node.Get(), carIcon);"))]
for p, st in (("opt_common_subs", "off"), ("opt_loop_invariants", "off"), ("opt_lifetimes", "off"), ("opt_pointer_analysis", "on"), ("opt_propagation", "off")):
    REPL["a2_" + p] = [(FN, "#pragma " + p + " " + st + "\n" + FA2 + "#pragma " + p + " reset\n")]
    REPL["a2call_" + p] = [(FN, "#pragma " + p + " " + st + "\n" + FA2.replace("                fn_8036AD14(node.Get(), next.m_car.m_icon);", "                fn_8036AD14(node.Get(), carIcon);") + "#pragma " + p + " reset\n")]
GC = "    next.m_car = GetCarCommand(player);\n"
assert GC in FN
REPL["car_tmp"] = [(FN, FN.replace(GC, "    TGiCommand car = GetCarCommand(player);\n    next.m_car = car;\n"))]
REPL["car_tmp_ref"] = [(FN, FN.replace(GC, "    const TGiCommand &car = GetCarCommand(player);\n    next.m_car = car;\n"))]
GW = "    next.m_weapon = GetWeaponCommand(player);\n"
REPL["both_tmp"] = [(FN, FN.replace(GC, "    TGiCommand car = GetCarCommand(player);\n    next.m_car = car;\n").replace(GW, "    TGiCommand weapon = GetWeaponCommand(player);\n    next.m_weapon = weapon;\n"))]
PL_C = """        if (next.m_car.m_icon != state->m_car.m_icon ||
            next.m_car.m_button != state->m_car.m_button) {
            if (next.m_car.m_icon != 16 && state->m_car.m_icon == 16) {"""
PL_W_OLD = """        s32 icon;
        if (next.m_weapon.m_icon != (icon = state->m_weapon.m_icon)) {
            if (icon == 16) {"""
PL_W = """        if (next.m_weapon.m_icon != state->m_weapon.m_icon) {
            if (state->m_weapon.m_icon == 16) {"""
assert PL_W_OLD in FN
PLAIN = FN.replace(OLD, PL_C).replace(PL_W_OLD, PL_W)
PLAIN_C = FN.replace(OLD, PL_C)
REPL["plain"] = [(FN, PLAIN)]
REPL["plain_c"] = [(FN, PLAIN_C)]
for p, st in (("opt_common_subs", "off"), ("opt_loop_invariants", "off"), ("opt_lifetimes", "off"), ("opt_pointer_analysis", "on"),
              ("opt_propagation", "off"), ("opt_dead_assignments", "off")):
    REPL["plain_" + p] = [(FN, "#pragma " + p + " " + st + "\n" + PLAIN + "#pragma " + p + " reset\n")]
    REPL["plainc_" + p] = [(FN, "#pragma " + p + " " + st + "\n" + PLAIN_C + "#pragma " + p + " reset\n")]
    REPL["cur_" + p] = [(FN, "#pragma " + p + " " + st + "\n" + FN + "#pragma " + p + " reset\n")]
TOPD = "    RCPtr<CScene> scene;\n    RCPtr<CNode> node;\n    TGiCommandState next;\n"
assert TOPD in FN
CARD = "        s32 icon;\n        if (next.m_car.m_icon != (icon = state->m_car.m_icon) ||"
WD = "        s32 icon;\n        if (next.m_weapon.m_icon != (icon = state->m_weapon.m_icon)) {"
assert CARD in FN and WD in FN
REPL["icon_top"] = [(FN, FN.replace(TOPD, TOPD + "    s32 icon;\n").replace(CARD, "        if (next.m_car.m_icon != (icon = state->m_car.m_icon) ||").replace(WD, "        if (next.m_weapon.m_icon != (icon = state->m_weapon.m_icon)) {"))]
REPL["icon_top_first"] = [(FN, FN.replace(TOPD, "    s32 icon;\n" + TOPD).replace(CARD, "        if (next.m_car.m_icon != (icon = state->m_car.m_icon) ||").replace(WD, "        if (next.m_weapon.m_icon != (icon = state->m_weapon.m_icon)) {"))]
REPL["icon_int"] = [(FN, FN.replace(CARD, "        int icon;\n        if (next.m_car.m_icon != (icon = state->m_car.m_icon) ||"))]
REPL["carblock_icon_outer"] = [(FN, FN.replace("    bool meter = false;\n", "    bool meter = false;\n    s32 carIconState;\n").replace(CARD, "        s32 &icon = carIconState;\n        if (next.m_car.m_icon != (icon = state->m_car.m_icon) ||"))]
SD = "struct TGiCommand {\n    /* 0x0 */ s32 m_icon;\n    /* 0x4 */ s32 m_button;\n};\n"
assert SD in _src
def withstruct(fn, icon_t, button_t):
    return [("struct TGiCommand {\n    /* 0x0 */ s32 m_icon;\n    /* 0x4 */ s32 m_button;\n};\n", "struct TGiCommand {\n    /* 0x0 */ %s m_icon;\n    /* 0x4 */ %s m_button;\n};\n" % (icon_t, button_t)), (FN, fn)]
FN_INT = FN.replace(CARD, "        int icon;\n        if (next.m_car.m_icon != (icon = state->m_car.m_icon) ||")
FN_WINT = FN_INT.replace(WD, "        int icon;\n        if (next.m_weapon.m_icon != (icon = state->m_weapon.m_icon)) {")
for it in ("s32", "int"):
    for bt in ("s32", "int"):
        REPL["st_%s_%s_cur" % (it, bt)] = withstruct(FN, it, bt)
        REPL["st_%s_%s_ci" % (it, bt)] = withstruct(FN_INT, it, bt)
        REPL["st_%s_%s_wci" % (it, bt)] = withstruct(FN_WINT, it, bt)
REPL["wint"] = [(FN, FN.replace(WD, "        int icon;\n        if (next.m_weapon.m_icon != (icon = state->m_weapon.m_icon)) {"))]
