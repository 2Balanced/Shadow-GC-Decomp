"""Wave 54 (R3): fn_8047ECD4 (RwMatrixRotateOneMinusCosineSine): axis reads and statement orders."""
SCORE = ["fn_8047ECD4"]
D = "    f32 x = axis->x;\n    f32 y = axis->y;\n    f32 z = axis->z;\n"
REPL = {}
REPL["direct"] = [(D, "#define x axis->x\n#define y axis->y\n#define z axis->z\n"), ("    return matrix;\n}\n\n\n/* RwMatrixRotate:", "    return matrix;\n#undef x\n#undef y\n#undef z\n}\n\n\n/* RwMatrixRotate:")]
REPL["zyx"] = [(D, "    f32 z = axis->z;\n    f32 y = axis->y;\n    f32 x = axis->x;\n")]
REPL["late"] = [(D, "    f32 x;\n    f32 y;\n    f32 z;\n\n    x = axis->x;\n    y = axis->y;\n    z = axis->z;\n")]
REPL["xyz_top"] = [("    RwMatrix rotation;\n    RwMatrix result;\n    RwV3d leading;\n    RwV3d crossed;\n    RwV3d sine;\n" + D,
                    D + "    RwMatrix rotation;\n    RwMatrix result;\n    RwV3d leading;\n    RwV3d crossed;\n    RwV3d sine;\n")]
REPL["zfirst"] = [(D, "    f32 z = axis->z;\n    f32 x = axis->x;\n    f32 y = axis->y;\n")]
