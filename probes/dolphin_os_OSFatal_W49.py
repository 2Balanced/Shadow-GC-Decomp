"""Wave 49 (agent s1): ScreenReport's clear loop. Retail colours the clear loop's 24 * (i / 8)
induction value r5 (volatile) and two of its temporaries r17/r18; this source gives the induction
value r18 and one temporary r19. The temporaries are numbered in creation order, so the
expression and store orders of the clear loop are crossed here."""
SCORE = ["ScreenReport"]
ALTS = {
    "jexpr": ("            j = 24 * (i / 8) + (i % 8);\n", [
        "            j = (i % 8) + 24 * (i / 8);\n",
        "            j = (i / 8) * 24 + (i % 8);\n",
        "            j = (i % 8) + (i / 8) * 24;\n",
        "            j = 24 * (i >> 3) + (i & 7);\n",
        "            j = (i & 7) + 24 * (i >> 3);\n",
        "            j = 8 * (3 * (i / 8)) + (i % 8);\n",
    ]),
    "stores": ("            image[j + 0] = 0;\n            image[j + 8] = 0;\n            image[j + 16] = 0;\n", [
        "            image[j + 0] = 0;\n            image[j + 16] = 0;\n            image[j + 8] = 0;\n",
        "            image[j + 8] = 0;\n            image[j + 0] = 0;\n            image[j + 16] = 0;\n",
        "            image[j + 16] = 0;\n            image[j + 8] = 0;\n            image[j + 0] = 0;\n",
        "            image[j] = image[j + 8] = image[j + 16] = 0;\n",
        "            image[j + 16] = image[j + 8] = image[j] = 0;\n",
        "            image[j] = 0;\n            image[j + 8] = 0;\n            image[j + 16] = 0;\n",
    ]),
}
ALTS_MODE = "cross"
