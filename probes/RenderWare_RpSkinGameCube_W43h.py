"""Wave 43, RenderWare/RpSkinGameCube: fn_8044F740, the first run's offset types."""
SCORE = ["fn_8044F740"]
M = "        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;\n"
V = {t.replace(" ", "_"): "        %s first = (meshes[meshIndex * 2] & 0x7F) * 2;\n" % t for t in ["u16", "s16", "s32", "u8", "int"]}
REPL = {k: [(M, v)] for k, v in V.items()}
REPL["k_u32"] = [("        s32 k;\n\n        for (k = 0; k < numRuns; k++) {\n            R2SkinRLE *run", "        u32 k;\n\n        for (k = 0; k < numRuns; k++) {\n            R2SkinRLE *run")]
