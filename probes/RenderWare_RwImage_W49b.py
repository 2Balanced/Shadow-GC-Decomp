"""Wave 49 (r1): fn_80488B94 with the mask name numbered above the image (colsim: v33 -> 57.5+)."""
SCORE = ["fn_80488B94"]
HEAD = "RwImage *fn_80488B94(const char *imageName, const char *maskName) {\n"
BODY_OLD = """    RwImage *image = ImageReadFile(imageName);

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
WHOLE = "static inline RwImage *ReadMasked(const char *imageName, const char *maskName) {\n" + BODY_OLD + "\n" + HEAD + "    return ReadMasked(imageName, maskName);\n}\n"
MASKFN = """static inline RwImage *MaskWith(RwImage *image, const char *maskName) {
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
MBODY = """    RwImage *image = ImageReadFile(imageName);

    if (image) {
        if (maskName && *maskName) {
            return MaskWith(image, maskName);
        }
        return image;
    }
    return NULL;
}
"""
REPL = {
 "whole": [(HEAD + BODY_OLD, WHOLE)],
 "mask": [(HEAD + BODY_OLD, MASKFN + HEAD + MBODY)],
 "copy": [(HEAD + "    RwImage *image = ImageReadFile(imageName);\n", HEAD + "    const char *mname = maskName;\n    RwImage *image = ImageReadFile(imageName);\n"),
          ("        if (maskName && *maskName) {\n            RwImage *mask = ImageReadFile(maskName);\n", "        if (mname && *mname) {\n            RwImage *mask = ImageReadFile(mname);\n")],
}
