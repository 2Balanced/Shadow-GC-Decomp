"""Wave 51 (R3): fn_80488B94 with the read structs owned by the caller (stack order by declaration)
and the image read wrapped once (registers)."""
import os, itertools
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwImage_W51R3b.py")).read())
IRF2 = IRF.replace("static inline RwImage *ImageReadFile(const char *name) {", "static inline RwImage *ImageReadFile(const char *name, rwImageReadData *data) {")
IRF2 = IRF2.replace("                    rwImageReadData data;\n\n", "").replace("data.imageRead", "data->imageRead").replace(
    "data.image = NULL", "data->image = NULL").replace("&data);", "data);").replace("return data.image;", "return data->image;")
W1 = "static inline RwImage *ImageReadFileW(const char *name, rwImageReadData *data) {\n    return ImageReadFile(name, data);\n}\n\n"
G = {}
for k1 in range(2):
    for k2 in range(2):
        for order in ("im", "mi"):
            for scope in ("fn", "blk"):
                body = _a.replace("RwImage *image = ImageReadFile(imageName);", "RwImage *image = %s(imageName, &imageData);" % NM[k1]).replace(
                    "RwImage *mask = ImageReadFile(maskName);", "RwImage *mask = %s(maskName, &maskData);" % NM[k2])
                if scope == "fn":
                    dd = "    rwImageReadData imageData;\n    rwImageReadData maskData;\n" if order == "im" else "    rwImageReadData maskData;\n    rwImageReadData imageData;\n"
                    body = body.replace("    RwImage *image =", dd + "    RwImage *image =")
                else:
                    if order == "mi":
                        continue
                    body = body.replace("    RwImage *image =", "    rwImageReadData imageData;\n    RwImage *image =").replace(
                        "            RwImage *mask =", "            rwImageReadData maskData;\n            RwImage *mask =")
                for perm in ((0, 1, 2, 3), (0, 1, 3, 2), (0, 3, 1, 2)):
                    G["p%d%d_%s_%s_%s" % (k1, k2, order, scope, "".join(map(str, perm)))] = [
                        (IRF, IRF2.replace("".join(DL), "".join(DL[i] for i in perm))), (_a, W1 + body)]
REPL = G
