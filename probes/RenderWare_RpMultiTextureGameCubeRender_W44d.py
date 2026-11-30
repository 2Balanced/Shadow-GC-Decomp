"""Wave 44 (w5): fn_804A62E4 under opt_dead_assignments off: the colour channel count (retail r28,
ahead of the later loops' counters) and the later loops' locals."""
ALTS = {
    "cc": ("    colorChannel = 1;\n    if (body->unk00 & 0x10) colorChannel = 2;\n",
           ["    colorChannel = (body->unk00 & 0x10) ? 2 : 1;\n",
            "    if (body->unk00 & 0x10) {\n        colorChannel = 2;\n    } else {\n        colorChannel = 1;\n    }\n",
            "    colorChannel = 1;\n    if (body->unk00 & 0x10) {\n        colorChannel++;\n    }\n",
            "    colorChannel = ((body->unk00 & 0x10) != 0) + 1;\n"]),
    "ccdecl": ("    s32 colorChannel;\n    s32 i;\n", ["    s32 i;\n    s32 colorChannel;\n", "    u32 colorChannel;\n    s32 i;\n", "    s32 colorChannel;\n    s32 i;\n    s32 j;\n"]),
    "ccuse": ("                if (color <= 5 && colorChannel == 2) color = 4;\n",
              ["                if (colorChannel == 2 && color <= 5) color = 4;\n",
               "                if (color <= 5) {\n                    if (colorChannel == 2) color = 4;\n                }\n"]),
    "cmap": ("    for (i = 0; i < body->numTexGens; i++) {\n        coordMap[i] = -1;\n    }\n",
             ["    memset(coordMap, -1, body->numTexGens);\n", "    i = 0;\n    while (i < body->numTexGens) {\n        coordMap[i] = -1;\n        i++;\n    }\n"]),
}
ALTS_MODE = "cross"
