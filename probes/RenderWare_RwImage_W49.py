"""Wave 49 (r1): fn_80488B94, the image and mask results' indices (colsim: mask above image)."""
SCORE = ["fn_80488B94"]
I0 = "    RwImage *image = ImageReadFile(imageName);\n\n    if (image) {\n"
M0 = "            RwImage *mask = ImageReadFile(maskName);\n\n"
REPL = {
 "a": [(I0, "    RwImage *mask;\n    RwImage *image = ImageReadFile(imageName);\n\n    if (image) {\n"), (M0, "            mask = ImageReadFile(maskName);\n")],
 "a2": [(I0, "    RwImage *image = ImageReadFile(imageName);\n    RwImage *mask;\n\n    if (image) {\n"), (M0, "            mask = ImageReadFile(maskName);\n")],
 "b": [(I0, "    RwImage *image;\n    RwImage *mask;\n\n    image = ImageReadFile(imageName);\n    if (image) {\n"), (M0, "            mask = ImageReadFile(maskName);\n")],
 "b2": [(I0, "    RwImage *mask;\n    RwImage *image;\n\n    image = ImageReadFile(imageName);\n    if (image) {\n"), (M0, "            mask = ImageReadFile(maskName);\n")],
 "c": [(I0, "    RwImage *image;\n\n    image = ImageReadFile(imageName);\n    if (image) {\n")],
 "d": [(M0, "            RwImage *mask;\n\n            mask = ImageReadFile(maskName);\n")],
}
REPL["base"] = [("RwImage *fn_80488B94(", "RwImage *fn_80488B94(")]
