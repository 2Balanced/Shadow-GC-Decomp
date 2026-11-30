"""Wave 44 (w3): fn_80475260 (close the sub-path), alternative spellings for tools/shapesearch.py.
Retail keeps the start's y in f30 (ours f28) and the inlined lineto's squared length in f28."""
ALTS = {
    "cmp": ("    dy = start.y - last->pos.y;\n    dx = last->pos.x - start.x;\n    if (0.0f != dy || 0.0f != dx) {\n", [
        "    dx = last->pos.x - start.x;\n    dy = start.y - last->pos.y;\n    if (0.0f != dy || 0.0f != dx) {\n",
        "    dy = start.y - last->pos.y;\n    dx = last->pos.x - start.x;\n    if (dy != 0.0f || dx != 0.0f) {\n",
        "    if (0.0f != start.y - last->pos.y || 0.0f != last->pos.x - start.x) {\n",
        "    dy = start.y - last->pos.y;\n    if (0.0f != dy || 0.0f != (dx = last->pos.x - start.x)) {\n",
        "    dy = start.y - last->pos.y;\n    dx = last->pos.x - start.x;\n    if (!(0.0f == dy && 0.0f == dx)) {\n",
    ]),
    "call": ("        fn_80474EA0(path, start.x, start.y);\n", [
        "        {\n            f32 x = start.x;\n            f32 y = start.y;\n\n            fn_80474EA0(path, x, y);\n        }\n",
        "        {\n            f32 y = start.y;\n            f32 x = start.x;\n\n            fn_80474EA0(path, x, y);\n        }\n",
    ]),
    "start": ("    start = first->pos;\n", [
        "    start.x = first->pos.x;\n    start.y = first->pos.y;\n",
        "    start.y = first->pos.y;\n    start.x = first->pos.x;\n",
    ]),
    "decl": ("    RwV2d start;\n    f32 dx;\n    f32 dy;\n", [
        "    RwV2d start;\n    f32 dy;\n    f32 dx;\n",
        "    f32 dx;\n    f32 dy;\n    RwV2d start;\n",
        "    f32 dy;\n    f32 dx;\n    RwV2d start;\n",
    ]),
}
ALTS_MODE = "cross"
