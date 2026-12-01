"""Wave 49 (r2): fn_8044DD1C (SR off): start read inside the loop / as a byte offset."""
SCORE = ["fn_8044DD1C"]
SIG = "void fn_8044DD1C(R2Skin *skin, u32 meshIndex, s32 normals) {"
END = "            id += 3;\n            bone++;\n        }\n    }\n}\n"
R = "        const R2SkinRLE *run = (const R2SkinRLE *)skin->split.meshRLE + i + start;\n"
S = "    u32 start = counts[meshIndex * 2] & 0x7F;\n"
V = {
 "inloop": [(S, ""), (R, "        const R2SkinRLE *run = (const R2SkinRLE *)skin->split.meshRLE + i + (counts[meshIndex * 2] & 0x7F);\n")],
 "bytes": [(S, "    u32 first = (counts[meshIndex * 2] & 0x7F) * 2;\n"), (R, "        const R2SkinRLE *run = (const R2SkinRLE *)((const u8 *)((const R2SkinRLE *)skin->split.meshRLE + i) + first);\n")],
 "bytes2": [(S, "    u32 first = (counts[meshIndex * 2] & 0x7F) * 2;\n"), (R, "        const R2SkinRLE *run = (const R2SkinRLE *)(first + (const u8 *)((const R2SkinRLE *)skin->split.meshRLE + i));\n")],
 "u8start": [(S, "    u8 start = counts[meshIndex * 2] & 0x7F;\n")],
 "s32start": [(S, "    s32 start = counts[meshIndex * 2] & 0x7F;\n")],
 "ii": [(R, "        const R2SkinRLE *run = (const R2SkinRLE *)skin->split.meshRLE + (u32)i + start;\n")],
}
REPL = {}
for n, v in V.items():
    for pn, ps in {"sr": ["opt_strength_reduction"], "srprop": ["opt_strength_reduction", "opt_propagation"], "none": []}.items():
        REPL[n + "_" + pn] = v + [(SIG, "".join("#pragma %s off\n" % p for p in ps) + SIG), (END, END + "".join("#pragma %s reset\n" % p for p in ps))]
