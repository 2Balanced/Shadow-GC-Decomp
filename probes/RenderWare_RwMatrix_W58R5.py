"""Wave 58 (R5): fn_8047E990 (RwMatrixOptimize) at 0 rows; each REPL undoes one part of the
identity-error shape (rows of fn_8047E990 / message @N name, measured on the matched source):
  final        0  @274
  one_sum     33  @273  the sum returned as one expression: put into the caller's comparison,
                        the tolerance is loaded before it
  plus_eq     39  @273  `error += upError + atError + posError` adds the other errors up first
  dz_first    12        the at axis' z - 1 taken first too: scheduled early
  rz_var       6        the right axis' z read into z: z is first assigned before x and the
                        position's z web is numbered above its x
  xyz_decl     0        x, y, z declared in that order (also matches: the order is free)
  err_decl     4        the errors declared right axis first
  e7a8_decl   20        fn_8047E7A8's errors declared right axis first
Earlier steps (wave 57 base H at 38 rows, H_RUAp2 at 53) used
whole-file variants; their shapes are in the RwMatrix.c header and R5IdentityError's comment."""
SCORE = ["fn_8047E750", "fn_8047E7A8", "fn_8047E990"]
REPL = {
 "final": [("    return error;\n}\n", "    return error;\n}\n")],
 "one_sum": [("    error = error + upError + atError + posError;\n    return error;\n",
              "    return error + upError + atError + posError;\n")],
 "plus_eq": [("    error = error + upError + atError + posError;\n", "    error += upError + atError + posError;\n")],
 "dz_first": [("    f32 dy = matrix->up.y - 1.0f;\n", "    f32 dy = matrix->up.y - 1.0f;\n    f32 dz = matrix->at.z - 1.0f;\n"),
              ("    z = matrix->at.z;\n    {\n        f32 sqx = x * x;\n        f32 sqy = y * y;\n\n        atError = sqx + sqy + (z - 1.0f) * (z - 1.0f);\n",
               "    {\n        f32 sqx = x * x;\n        f32 sqy = y * y;\n\n        atError = sqx + sqy + dz * dz;\n")],
 "rz_var": [("    y = right->y;\n    {\n        f32 sqy = y * y;\n        f32 sqz = right->z * right->z;\n",
             "    y = right->y;\n    z = right->z;\n    {\n        f32 sqy = y * y;\n        f32 sqz = z * z;\n")],
 "xyz_decl": [("    f32 z;\n    f32 y;\n    f32 x;\n    f32 dx =", "    f32 x;\n    f32 y;\n    f32 z;\n    f32 dx =")],
 "err_decl": [("    f32 posError;\n    f32 atError;\n    f32 upError;\n    f32 error;\n",
               "    f32 error;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n")],
 "e7a8_decl": [("    f32 atError;\n    f32 upError;\n    f32 rightError;\n\n    rightError = R5Dot",
                "    f32 rightError;\n    f32 upError;\n    f32 atError;\n\n    rightError = R5Dot")],
}
