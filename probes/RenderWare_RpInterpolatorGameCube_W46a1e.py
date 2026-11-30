"""Wave 46 (a1): fn_80464814 (getters + SetGQR6 + opt_propagation off): where gqr = 0 is set."""
B1 = ("    start = &geometry->morphTarget[interpolator->startMorphTarget];\n"
      "    end = &geometry->morphTarget[interpolator->endMorphTarget];\n"
      "    out = header->arrays[0].data;\n"
      "    scale = interpolator->recipTime * interpolator->position;\n"
      "    desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);\n"
      "    gqr = 0;\n")
L = B1.split("\n")[:-1]
alts = []
import itertools
g = "    gqr = 0;"
others = L[:-1]
for pos in range(len(others)):
    l = others[:pos] + [g] + others[pos:]
    alts.append("\n".join(l) + "\n")
# gqr = 0 in the else arm instead
B1E = ("    } else {\n        size = 4;\n    }\n    SetGQR6(gqr);\n")
B2 = ("        out = header->arrays[1].data;\n"
      "        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);\n"
      "        gqr = 0;\n")
B2alts = ["        gqr = 0;\n        out = header->arrays[1].data;\n        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);\n",
          "        out = header->arrays[1].data;\n        gqr = 0;\n        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);\n",
          "        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);\n        out = header->arrays[1].data;\n        gqr = 0;\n"]
ALTS = {"b1": (B1, alts), "b2": (B2, B2alts)}
