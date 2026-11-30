"""Wave 44, fn_80461658: where the world is taken from the callback's data. The schedule of the
render-order test follows the number of integer instructions the block after RwFrameGetLTM can
issue beside its loads: with `world = data` read after the call the copy is in that block until
it is coalesced away."""
SCORE = ["fn_80461658"]
W = "    world = (RpWorld *)data;\n"
REPL = {
    "cur": [],
    "w_before_ltm": [(W, ""), ("    ltm = (RwMatrix *)RwFrameGetLTM", W + "    ltm = (RwMatrix *)RwFrameGetLTM")],
    "w_first": [(W, ""), ("    ext = CAMERAWORLDEXT(camera);\n", W + "    ext = CAMERAWORLDEXT(camera);\n")],
    "w_after_ext": [(W, ""), ("    ext = CAMERAWORLDEXT(camera);\n", "    ext = CAMERAWORLDEXT(camera);\n" + W)],
    "w_after_depth": [(W, ""), ("    depth = 0;\n", "    depth = 0;\n" + W)],
    "w_after_count": [(W, ""), ("    count = 0;\n", "    count = 0;\n" + W)],
}
SIG = "RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {"
PROTO = "RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera);"
REPL["param_world"] = [(PROTO, "RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera);"), (SIG, "RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {"), ("    RpWorld *world;\n    s32 offset;\n", "    s32 offset;\n"), (W, "")]
REPL["param_void_world"] = [(PROTO, "RpWorld *fn_80461658(void *world, rpWorldObjCamera *camera);"), (SIG, "RpWorld *fn_80461658(void *world, rpWorldObjCamera *camera) {"), ("    RpWorld *world;\n    s32 offset;\n", "    s32 offset;\n"), (W, ""), ("world->renderOrder", "((RpWorld *)world)->renderOrder")]
PW = REPL["param_world"]
ST = ("                *(RpWorldSector **)((u8 *)ext->frustumSectors + offset) = (RpWorldSector *)sector;\n                offset += sizeof(RpWorldSector *);\n                count++;\n")
NOOFF = [("    s32 offset;\n", ""), ("    offset = 0;\n", "")]
REPL["pw_index"] = PW[:2] + [("    RpWorld *world;\n    s32 offset;\n", ""), (W, ""), ("    offset = 0;\n", ""), (ST, "                ext->frustumSectors[count] = (RpWorldSector *)sector;\n                count++;\n")]
REPL["pw_index_pp"] = PW[:2] + [("    RpWorld *world;\n    s32 offset;\n", ""), (W, ""), ("    offset = 0;\n", ""), (ST, "                ext->frustumSectors[count++] = (RpWorldSector *)sector;\n")]
for pos, anchor in (("first", "    RpSector *stack[64];\n"), ("b_size", "    u32 size;\n"), ("b_sector", "    RpSector *sector;\n"), ("b_planes", "    rpWorldObjFrustumPlane *planes;\n"), ("b_ext", "    rpCameraWorldExt *ext;\n"), ("b_btf", "    s32 backToFront;\n"), ("b_depth", "    s32 depth;\n"), ("b_count", "    s32 count;\n"), ("b_ltm", "    RwMatrix *ltm;\n")):
    REPL["pw_off_" + pos] = PW[:2] + [("    RpWorld *world;\n    s32 offset;\n", ""), (W, ""), (anchor, "    s32 offset;\n" + anchor)]
