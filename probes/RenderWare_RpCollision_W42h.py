"""Wave 42, RenderWare/RpCollision.c: fn_80440670, the create helper's failure return."""
SCORE = ["fn_80440670"]
NL = chr(10)
D = "    R1CollTree *tree;" + NL + "    u8 *next;" + NL + "    s32 size = sizeof(R1CollTree);" + NL
M = "    tree = (R1CollTree *)R1Malloc(size, 0x3002C);" + NL + "    if (tree == NULL) {" + NL
R = "        return NULL;" + NL + "    }" + NL + "    tree->flags = flags;" + NL
REPL = {
    "base": [],
    "rettree": [(R, "        return tree;" + NL + "    }" + NL + "    tree->flags = flags;" + NL)],
    "rettree_nn": [(M, "    tree = (R1CollTree *)R1Malloc(size, 0x3002C);" + NL + "    if (!tree) {" + NL), (R, "        return tree;" + NL + "    }" + NL + "    tree->flags = flags;" + NL)],
    "memret": [(D, "    void *memory;" + NL + D), (M, "    memory = R1Malloc(size, 0x3002C);" + NL + "    if (memory == NULL) {" + NL),
               (R, "        return (R1CollTree *)memory;" + NL + "    }" + NL + "    tree = (R1CollTree *)memory;" + NL + "    tree->flags = flags;" + NL)],
    "elseret": [(R, "        tree = NULL;" + NL + "    } else {" + NL + "    tree->flags = flags;" + NL),
                ("        tree->map = NULL;" + NL + "    }" + NL + "    return tree;" + NL, "        tree->map = NULL;" + NL + "    }" + NL + "    }" + NL + "    return tree;" + NL)],
    "elseret2": [(R, "    } else {" + NL + "    tree->flags = flags;" + NL),
                 ("        tree->map = NULL;" + NL + "    }" + NL + "    return tree;" + NL, "        tree->map = NULL;" + NL + "    }" + NL + "    }" + NL + "    return tree;" + NL)],
}
