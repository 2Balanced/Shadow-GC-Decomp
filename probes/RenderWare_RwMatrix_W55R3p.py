"""Wave 55 (R3): fn_8047E990: the identity error's sum kept out of the compare."""
SCORE = ["fn_8047E990"]
R = "    return rightError + upError + atError + posError;\n}\n"
D = "    f32 posError;\n\n    x = right->x;"
REPL = {
 "w1": [(D, "    f32 posError;\n    f32 error;\n\n    x = right->x;"), (R, "    error = rightError + upError + atError + posError;\n    return error;\n}\n")],
 "w2": [(D, "    f32 posError;\n    f32 error;\n\n    x = right->x;"), (R, "    error = rightError;\n    error += upError;\n    error += atError;\n    error += posError;\n    return error;\n}\n")],
 "w3": [(D, "    f32 error;\n    f32 posError;\n\n    x = right->x;"), (R, "    error = rightError + upError + atError + posError;\n    return error;\n}\n")],
 "w4": [(R, "    rightError = rightError + upError + atError + posError;\n    return rightError;\n}\n")],
 "w5": [(R, "    posError = rightError + upError + atError + posError;\n    return posError;\n}\n")],
}
