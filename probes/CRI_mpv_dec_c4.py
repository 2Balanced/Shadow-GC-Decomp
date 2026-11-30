T = """    h->sliceFunc = lbl_80518398[type];\r
    h->unk2C4 = lbl_805C8E28[sel][type];\r
    h->unk2D0 = lbl_805C8DD8[h->params[4]][sel][type];\r
    h->unk2D8 = lbl_805C8D88[sel][type];\r
    h->unk2DC = lbl_805C8DB0[sel][type];\r
    h->unk2E0 = lbl_805C8D60[sel][type];\r
"""
alts = [T.replace("[type]", "[h->picInfo.unk0C[3]]"),
        T.replace("[sel][type]", "[sel][h->picInfo.unk0C[3]]"),
        T.replace("[sel]", "[h->params[6] != 3]").replace("[type]", "[h->picInfo.unk0C[3]]"),
        ]
S = "    sel = h->params[6] != 3;\r\n"
ALTS = {"t": (T, alts)}
