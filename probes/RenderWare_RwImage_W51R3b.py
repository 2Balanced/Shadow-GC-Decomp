"""Wave 51 (R3): RwImageReadMaskedImage (fn_80488B94): retail colours the mask ahead of the image
(colsim: the image's node below the declared locals, or the mask's above the image's)."""
SCORE = ["fn_80488B94"]
I0 = "    RwImage *image = ImageReadFile(imageName);\n\n    if (image) {\n"
I1 = "    RwImage *image;\n\n    image = ImageReadFile(imageName);\n    if (image) {\n"
M0 = "            RwImage *mask = ImageReadFile(maskName);\n\n"
M1 = "            RwImage *mask;\n\n            mask = ImageReadFile(maskName);\n"
I2 = "    RwImage *image;\n    RwImage *mask;\n\n    image = ImageReadFile(imageName);\n    if (image) {\n"
M2 = "            mask = ImageReadFile(maskName);\n"
I3 = "    RwImage *mask;\n    RwImage *image;\n\n    image = ImageReadFile(imageName);\n    if (image) {\n"
REPL = {"base": [], "img": [(I0, I1)], "msk": [(M0, M1)], "both": [(I0, I1), (M0, M1)],
        "top_im": [(I0, I2), (M0, M2)], "top_mi": [(I0, I3), (M0, M2)],
        "top_im_init": [(I0, I2.replace("    image = ImageReadFile(imageName);\n", "") .replace("    RwImage *image;\n", "    RwImage *image = ImageReadFile(imageName);\n")), (M0, M2)],
        "top_mi_init": [(I0, "    RwImage *mask;\n    RwImage *image = ImageReadFile(imageName);\n\n    if (image) {\n"), (M0, M2)]}
_a = """RwImage *fn_80488B94(const char *imageName, const char *maskName) {
    RwImage *image = ImageReadFile(imageName);

    if (image) {
        if (maskName && *maskName) {
            RwImage *mask = ImageReadFile(maskName);

            if (!mask) {
                fn_80487DB0(image);
                return NULL;
            }
            if (!fn_80487FA8(mask)) {
                fn_80487DB0(image);
                fn_80487DB0(mask);
                return NULL;
            }
            if (!fn_80488088(image, mask)) {
                fn_80487DB0(image);
                fn_80487DB0(mask);
                return NULL;
            }
            fn_80487DB0(mask);
        }
        return image;
    }
    return NULL;
}
"""
HELP = """static inline RwImage *ImageMaskFile(RwImage *image, const char *maskName) {
    RwImage *mask = ImageReadFile(maskName);

    if (!mask) {
        fn_80487DB0(image);
        return NULL;
    }
    if (!fn_80487FA8(mask)) {
        fn_80487DB0(image);
        fn_80487DB0(mask);
        return NULL;
    }
    if (!fn_80488088(image, mask)) {
        fn_80487DB0(image);
        fn_80487DB0(mask);
        return NULL;
    }
    fn_80487DB0(mask);
    return image;
}

"""
V1 = HELP + """RwImage *fn_80488B94(const char *imageName, const char *maskName) {
    RwImage *image = ImageReadFile(imageName);

    if (image) {
        if (maskName && *maskName) {
            return ImageMaskFile(image, maskName);
        }
        return image;
    }
    return NULL;
}
"""
V1b = V1.replace("            return ImageMaskFile(image, maskName);\n", "            image = ImageMaskFile(image, maskName);\n")
V2 = _a.replace("    RwImage *image = ImageReadFile(imageName);\n\n    if (image) {\n", "    RwImage *image;\n\n    if ((image = ImageReadFile(imageName)) != NULL) {\n")
V3 = _a.replace("            RwImage *mask = ImageReadFile(maskName);\n\n            if (!mask) {\n", "            RwImage *mask;\n\n            if (!(mask = ImageReadFile(maskName))) {\n")
REPL.update({"help": [(_a, V1)], "helpb": [(_a, V1b)], "asg": [(_a, V2)], "asgm": [(_a, V3)]})
for k in ("help", "helpb"):
    for n in (1000, 3000):
        for d in (2, 3, 4):
            v = REPL[k][0][1].replace("RwImage *fn_80488B94(", "#pragma push\n#pragma inline_max_size(%d)\n#pragma inline_depth(%d)\nRwImage *fn_80488B94(" % (n, d))
            v = v[:-1] + "\n#pragma pop\n"
            REPL["%s_%d_%d" % (k, n, d)] = [(_a, v)]
WR = "static inline RwImage *ImageReadFileW(const char *name) {\n    return ImageReadFile(name);\n}\n\n"
WR2 = "static inline RwImage *ImageReadFileW(const char *name) {\n    RwImage *image = ImageReadFile(name);\n\n    return image;\n}\n\n"
for wn, w in (("w1", WR), ("w2", WR2)):
    REPL[wn + "_img"] = [(_a, w + _a.replace("RwImage *image = ImageReadFile(imageName);", "RwImage *image = ImageReadFileW(imageName);"))]
    REPL[wn + "_msk"] = [(_a, w + _a.replace("RwImage *mask = ImageReadFile(maskName);", "RwImage *mask = ImageReadFileW(maskName);"))]
    REPL[wn + "_both"] = [(_a, w + _a.replace("RwImage *image = ImageReadFile(imageName);", "RwImage *image = ImageReadFileW(imageName);").replace("RwImage *mask = ImageReadFile(maskName);", "RwImage *mask = ImageReadFileW(maskName);"))]
import itertools as _it
DL = ["    const char *start;\n", "    const char *found;\n", "    const char *extension;\n", "    rwImageFormat *format;\n"]
for perm in _it.permutations(range(4)):
    new = "".join(DL[i] for i in perm)
    for wn in ("w1_img", "w1_both", "base"):
        REPL["%s_d%s" % (wn, "".join(map(str, perm)))] = list(REPL[wn]) + [("".join(DL), new)]
_D = "".join(DL[i] for i in (0, 1, 3, 2))
_IN = "                    rwImageReadData data;\n\n"
for wn in ("w1_img", "w2_img"):
    b = list(REPL[wn]) + [("".join(DL), _D)]
    REPL[wn + "_dfirst"] = b + [(_IN, ""), (_D, "    rwImageReadData data;\n" + _D)]
    REPL[wn + "_dlast"] = b + [(_IN, ""), (_D, _D + "    rwImageReadData data;\n")]
    REPL[wn + "_dmid"] = b + [(_IN, ""), (_D, "".join(DL[i] for i in (0, 1)) + "    rwImageReadData data;\n" + "".join(DL[i] for i in (3, 2)))]
    REPL[wn + "_d0132"] = b
for wn in ("w1_msk", "w2_msk", "w2_both", "w1_both", "base"):
    REPL[wn + "_x0132"] = list(REPL[wn]) + [("".join(DL), _D)]
# the wrapper's result as a local of the wrapper declared before the call (w2) and a data struct in the wrapper
WR3 = "static inline RwImage *ImageReadFileW(const char *name) {\n    RwImage *image;\n\n    image = ImageReadFile(name);\n    return image;\n}\n\n"
REPL["w3_img_x0132"] = [(_a, WR3 + _a.replace("RwImage *image = ImageReadFile(imageName);", "RwImage *image = ImageReadFileW(imageName);")), ("".join(DL), _D)]
WRS = ("static inline RwImage *ImageReadFileW(const char *name) {\n    return ImageReadFile(name);\n}\n\n"
       "static inline RwImage *ImageReadFileWW(const char *name) {\n    return ImageReadFileW(name);\n}\n\n")
NM = {0: "ImageReadFile", 1: "ImageReadFileW", 2: "ImageReadFileWW"}
for k1 in range(3):
    for k2 in range(3):
        body = _a.replace("RwImage *image = ImageReadFile(imageName);", "RwImage *image = %s(imageName);" % NM[k1]).replace(
            "RwImage *mask = ImageReadFile(maskName);", "RwImage *mask = %s(maskName);" % NM[k2])
        REPL["k%d%d" % (k1, k2)] = [(_a, WRS + body), ("".join(DL), _D)]
_s = open(_os2 if False else __import__("os").path.join(__import__("os").path.dirname(__file__), "..", "src", "RenderWare", "RwImage.c"), encoding="utf-8").read().replace("\r\n", "\n")
_i = _s.index("static inline RwImage *ImageReadFile(const char *name) {")
_j = _s.index("\n}\n", _i) + 3
IRF = _s[_i:_j]
R = IRF.replace("                    fn_804886CC(name, 5, (const char *(*)(char *, void *))fn_80488A04, &data);\n                    return data.image;\n                }\n                return NULL;\n            }\n        }\n        return NULL;\n    }\n    return NULL;\n}\n",
                "                    fn_804886CC(name, 5, (const char *(*)(char *, void *))fn_80488A04, &data);\n                    result = data.image;\n                }\n                break;\n            }\n        }\n    }\n    return result;\n}\n")
assert R != IRF
for pos in range(5):
    d = list(DL[i] for i in (0, 1, 3, 2))
    d.insert(pos, "    RwImage *result = NULL;\n")
    REPL["res%d" % pos] = [(IRF, R.replace("".join(DL), "".join(d)))]
    REPL["res%d_k10" % pos] = REPL["res%d" % pos] + REPL["k10"]
SIGI = "static inline RwImage *ImageReadFile(const char *name) {"
REPL["glob"] = [(SIGI, "RwImage *ImageReadFile(const char *name) {")]
REPL["globi"] = [(SIGI, "inline RwImage *ImageReadFile(const char *name) {")]
REPL["stat"] = [(SIGI, "static RwImage *ImageReadFile(const char *name) {")]
for k in ("glob", "globi", "stat"):
    REPL[k + "_x"] = REPL[k] + [("".join(DL), _D)]
    REPL[k + "_k10"] = REPL[k] + REPL["k10"]
