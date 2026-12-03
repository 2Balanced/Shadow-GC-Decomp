"""Wave 51 (R3): fn_80488B94 grid: image/mask reads wrapped 0-2 times (two wrapper forms) x the
read helper's declaration orders (registers vs the two read structs' stack slots)."""
import os, itertools
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwImage_W51R3b.py")).read())
WRL = ("static inline RwImage *ImageReadFileW(const char *name) {\n    RwImage *r = ImageReadFile(name);\n\n    return r;\n}\n\n"
       "static inline RwImage *ImageReadFileWW(const char *name) {\n    RwImage *r = ImageReadFileW(name);\n\n    return r;\n}\n\n")
G = {}
for wf, W in (("r", WRS), ("l", WRL)):
    for k1 in range(3):
        for k2 in range(3):
            body = _a.replace("RwImage *image = ImageReadFile(imageName);", "RwImage *image = %s(imageName);" % NM[k1]).replace(
                "RwImage *mask = ImageReadFile(maskName);", "RwImage *mask = %s(maskName);" % NM[k2])
            for perm in itertools.permutations(range(4)):
                G["g%s%d%d_%s" % (wf, k1, k2, "".join(map(str, perm)))] = [(_a, W + body), ("".join(DL), "".join(DL[i] for i in perm))]
REPL = G
