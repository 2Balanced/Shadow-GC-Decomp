"""Wave 46 (a1): fn_804A6CDC (8-bit strip lookup) spellings of the restart test."""
ALTS = {
    "decl": ("    u8 v2;\n    u8 v1;\n", ["    u8 v1;\n    u8 v2;\n", "    u32 v2;\n    u32 v1;\n", "    u32 v1;\n    u32 v2;\n"]),
    "next": ("            u8 next = INDEX(i + 1);\n            if (v0 == next) {\n",
             ["            if (v0 == INDEX(i + 1)) {\n", "            u32 next = INDEX(i + 1);\n            if (v0 == next) {\n",
              "            u8 next = INDEX(i + 1);\n            if (next == v0) {\n"]),
    "els": ("                v1 = v2;\n                v2 = next;\n",
            ["                v1 = v2;\n                v2 = INDEX(i + 1);\n", "                u8 t = v2;\n                v2 = next;\n                v1 = t;\n"]),
    "inner": ("                if (v0 == v1) {\n", ["                if (v1 == v0) {\n"]),
    "v0": ("    u32 v0 = INDEX(i);\n", ["    u8 v0 = INDEX(i);\n", "    s32 v0 = INDEX(i);\n"]),
}
