"""Wave 49 (r1): fn_804842C8, the right axis' z in a local declared last (colsim: v81 -> lowest index)."""
SCORE = ["fn_804842C8"]
D = "    RwV3d *corner;\n\n"
A = "    rightZ = ltm->right.z * camera->viewWindow.x;\n"
B = "    offsetZ = ltm->right.z * -camera->viewOffset.x;\n"
REPL = {
 "rz": [(D, "    RwV3d *corner;\n    f32 rz;\n\n"), (A, "    rz = ltm->right.z;\n    rightZ = rz * camera->viewWindow.x;\n"), (B, "    offsetZ = rz * -camera->viewOffset.x;\n")],
 "rz_init": [(D, "    RwV3d *corner;\n    f32 rz = ltm->right.z;\n\n"), (A, "    rightZ = rz * camera->viewWindow.x;\n"), (B, "    offsetZ = rz * -camera->viewOffset.x;\n")],
 "rz_first": [(D, "    RwV3d *corner;\n    f32 rz;\n\n"), ("    rightX = ltm->right.x", "    rz = ltm->right.z;\n    rightX = ltm->right.x"), (A, "    rightZ = rz * camera->viewWindow.x;\n"), (B, "    offsetZ = rz * -camera->viewOffset.x;\n")],
}
