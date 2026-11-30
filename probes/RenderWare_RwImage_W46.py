"""Wave 46 (r1): RwImageMakeMask (fn_80487FA8): red loaded ahead of green, row/pixel registers."""
SCORE = ["fn_80487FA8"]
P = """            s32 max = color[i].red;

            if (color[i].green > max) {
                max = color[i].green;
            }
            if (color[i].blue > max) {
                max = color[i].blue;
            }
            color[i].alpha = max;
"""
Q = """                s32 max = pixel[0];

                if (pixel[1] > max) {
                    max = pixel[1];
                }
                if (pixel[2] > max) {
                    max = pixel[2];
                }
                pixel[3] = max;
"""
PV = {
 "lt": P.replace("color[i].green > max", "max < color[i].green").replace("color[i].blue > max", "max < color[i].blue"),
 "tern": "            s32 max = color[i].red;\n            max = (color[i].green > max) ? color[i].green : max;\n            max = (color[i].blue > max) ? color[i].blue : max;\n            color[i].alpha = max;\n",
 "tern2": "            s32 max = (color[i].green > color[i].red) ? color[i].green : color[i].red;\n            max = (color[i].blue > max) ? color[i].blue : max;\n            color[i].alpha = max;\n",
 "rg": "            s32 red = color[i].red;\n            s32 green = color[i].green;\n            s32 max = red;\n\n            if (green > max) {\n                max = green;\n            }\n            if (color[i].blue > max) {\n                max = color[i].blue;\n            }\n            color[i].alpha = max;\n",
 "u8max": P.replace("s32 max", "u8 max"),
 "imax": P.replace("s32 max", "int max"),
 "u32max": P.replace("s32 max", "u32 max"),
}
QV = {
 "lt": Q.replace("pixel[1] > max", "max < pixel[1]").replace("pixel[2] > max", "max < pixel[2]"),
 "tern": "                s32 max = pixel[0];\n                max = (pixel[1] > max) ? pixel[1] : max;\n                max = (pixel[2] > max) ? pixel[2] : max;\n                pixel[3] = max;\n",
 "u8max": Q.replace("s32 max", "u8 max"),
 "u32max": Q.replace("s32 max", "u32 max"),
}
REPL = {}
for k, v in PV.items():
    REPL["p_" + k] = [(P, v)]
for k, v in QV.items():
    REPL["q_" + k] = [(Q, v)]
RD = "        u8 *row = image->cpPixels;\n        s32 y;\n\n        for (y = 0; y < image->height; y++) {\n            u8 *pixel = row;\n            s32 x;\n"
REPL["q_hoist"] = [(RD, "        u8 *pixel;\n        u8 *row = image->cpPixels;\n        s32 y;\n\n        for (y = 0; y < image->height; y++) {\n            s32 x;\n            pixel = row;\n")]
REPL["q_hoist2"] = [(RD, "        u8 *pixel;\n        s32 x;\n        u8 *row = image->cpPixels;\n        s32 y;\n\n        for (y = 0; y < image->height; y++) {\n            pixel = row;\n")]
REPL["q_idx"] = [(RD, "        u8 *row = image->cpPixels;\n        s32 y;\n\n        for (y = 0; y < image->height; y++) {\n            u8 *pixel = row;\n            s32 x;\n"), (Q, Q)]
PI = [(P, P.replace("s32 max", "int max"))]
QI = (Q, Q.replace("s32 max", "int max"))
REPL = {"pi": PI, "pi_qi": PI + [QI]}
REPL["pi_qi_hoist"] = PI + [QI, (RD, "        u8 *pixel;\n        u8 *row = image->cpPixels;\n        s32 y;\n\n        for (y = 0; y < image->height; y++) {\n            s32 x;\n            pixel = row;\n")]
for nm, a, b in (("x", "            s32 x;\n", "            int x;\n"), ("y", "        s32 y;\n", "        int y;\n"), ("i", "        s32 i;\n", "        int i;\n"), ("cnt", "        s32 count = 1", "        int count = 1")):
    REPL["pi_qi_" + nm] = PI + [QI, (a, b)]
REPL["pi_qi_all"] = PI + [QI, ("            s32 x;\n", "            int x;\n"), ("        s32 y;\n", "        int y;\n"), ("        s32 i;\n", "        int i;\n"), ("        s32 count = 1", "        int count = 1")]
REPL = {}
REPL["h_pyr"] = PI + [QI, (RD, "        u8 *pixel;\n        s32 y;\n        u8 *row = image->cpPixels;\n\n        for (y = 0; y < image->height; y++) {\n            s32 x;\n            pixel = row;\n")]
REPL["h_pyr2"] = PI + [QI, (RD, "        u8 *pixel;\n        s32 y;\n        u8 *row;\n\n        row = image->cpPixels;\n        for (y = 0; y < image->height; y++) {\n            s32 x;\n            pixel = row;\n")]
REPL["h_ypr"] = PI + [QI, (RD, "        s32 y;\n        u8 *pixel;\n        u8 *row = image->cpPixels;\n\n        for (y = 0; y < image->height; y++) {\n            s32 x;\n            pixel = row;\n")]
REPL["h_yrp"] = PI + [QI, (RD, "        s32 y;\n        u8 *row = image->cpPixels;\n        u8 *pixel;\n\n        for (y = 0; y < image->height; y++) {\n            s32 x;\n            pixel = row;\n")]
