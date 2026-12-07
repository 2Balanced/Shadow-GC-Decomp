SCORE = ["fn_80404038"]
src = open("src/CRI/mwsfcre.c", encoding="utf-8").read().replace("\r\n", "\n")
i0 = src.index("Sint32 fn_80404038(MwPly *ply) {\n")
i1 = src.index("\n}\n", i0) + 3
F = src[i0:i1]
body = F[len("Sint32 fn_80404038(MwPly *ply) {\n"):]
REPL = {"base": []}
W = {"w": "    ply = (MwPly *)ply;\n", "n": ""}
for k, w in W.items():
    for mx in (0, 1):
        decl_end = body.index("    if (p == NULL)")
        b2 = body[:decl_end] + w + body[decl_end:]
        inl = ("#pragma inline_max_size(4096)\n" if mx else "") + "static inline Sint32 mwsfcre_SfxWkBody(MwPly *ply) {\n" + b2 + "\n"
        REPL[k + str(mx)] = [(F, inl + "Sint32 fn_80404038(MwPly *ply) {\n    return mwsfcre_SfxWkBody(ply);\n}\n")]
        REPL[k + str(mx) + "c"] = [(F, inl + "Sint32 fn_80404038(MwPly *ply) {\n    return mwsfcre_SfxWkBody((MwPly *)ply);\n}\n")]
