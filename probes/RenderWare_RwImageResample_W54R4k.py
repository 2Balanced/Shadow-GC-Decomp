"""Wave 54 (R4): fn_8048A96C copy 2 (depth-32 source) has the wrong saved registers; colsim wants
copy 1's first expansion locals numbered earlier. The two calls' statement forms and nesting."""
SCORE = ["fn_8048A790", "fn_8048A96C"]
C1 = "        if (!fn_8048A790(dstImage, tmpImage)) {\n"
C2 = """    } else if (!fn_8048A790(dstImage, srcImage)) {
        fn_80487F50(dstImage);
        fn_80487DB0(dstImage);
        return NULL;
    }
"""
C2B = """    } else {
        if (!fn_8048A790(dstImage, srcImage)) {
            fn_80487F50(dstImage);
            fn_80487DB0(dstImage);
            return NULL;
        }
    }
"""
D = "    RwImage *dstImage = fn_80487D08(width, height, 32);\n"
REPL = {
 "c2block": [(C2, C2B)],
 "c1var": [(D, D + "    RwImage *result;\n"), (C1, "        result = fn_8048A790(dstImage, tmpImage);\n        if (!result) {\n")],
 "c2var": [(D, D + "    RwImage *result;\n"), (C2, C2B.replace("        if (!fn_8048A790(dstImage, srcImage)) {\n", "        result = fn_8048A790(dstImage, srcImage);\n        if (!result) {\n"))],
 "bothvar": [(D, D + "    RwImage *result;\n"), (C1, "        result = fn_8048A790(dstImage, tmpImage);\n        if (!result) {\n"), (C2, C2B.replace("        if (!fn_8048A790(dstImage, srcImage)) {\n", "        result = fn_8048A790(dstImage, srcImage);\n        if (!result) {\n"))],
 "c1eq": [(C1, "        if (fn_8048A790(dstImage, tmpImage) == NULL) {\n")],
 "c2eq": [(C2, C2.replace("!fn_8048A790(dstImage, srcImage)", "fn_8048A790(dstImage, srcImage) == NULL"))],
}
