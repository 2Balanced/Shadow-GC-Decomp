"""Wave 58 (agent G3): fn_8043C89C with the list step through the NextNode inline (kept: 5 rows,
77 instructions, node and regions swapped; colsim: node needs one more neighbour).  Variants are
written against the kept source; the row counts below are pprobe's (python tools/pprobe.py -u
Game/gcaxSndVoice -p Game_gcaxSndVoice_W58G3).  @N: the unit's constants measured with objdump
(retail @689..692, 730..734, 813..826+829, 945..951, 1005, 1037, 1038).

    kept            5   while loops: first constant @689 as retail (@688 before), retail's gap
                        @829..@945 (116) is 100 (99 before)
    for_loops       5   the same graph; first constant @691, that gap 102
    no_inline      49   wave 57's no-layer shape (first constant @688 with for loops)
    c10c_inline     5   fn_8043C10C declared inline and called: the same graph, but fn_8043C10C
                        is then not emitted (retail has it), so it is not kept
    inl_local      42   the inline copies list into a local before the call
    inl_wlist      42   the inline writes its list parameter (`list = (GcaxListNode **)list;`)
    inl_wnode      42   the inline writes its node parameter
    inl_next       43   the inline returns a local of its own
    inl_guard      53   a null test of list in the inline: 81 instructions
    layer_local    43   the layer local restored (`layer = &layers[i];`)
"""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"


def v(s):
    return s.replace("\n", NL)


INL = v("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
        "    return fn_8043B3DC(list, node);\n}\n")
STEP = v("                    next = NextNode(list, node);\n")
WI = v("        i = 0;\n        while (i < layerCount) {\n")
WJ = v("            j = 0;\n            while (j < regionCount) {\n")
END = v("                }\n                j++;\n            }\n            i++;\n        }\n    }\n}\n"
        "#pragma opt_propagation reset\n")
C10C = v("GcaxListNode *fn_8043C10C(GcaxListNode **list, GcaxListNode *node) {\n")
DECL = v("    GcaxListNode *node;\n    GcaxLayer *layers;\n")
REGREF = v("            regionRef = layers[i].m_regions;\n"
           "            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));\n"
           "            regionCount = ")
CALLL = v("(GcaxVoice *)next->m_item, &layers[i], table,")
for s in (INL, STEP, WI, WJ, END, C10C, DECL, REGREF, CALLL):
    assert SRC.count(s) == 1, s


def body(b):
    return [(INL, v("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
                    + b + "}\n"))]


FOR = [(WI, v("        for (i = 0; i < layerCount; i++) {\n")),
       (WJ, v("            for (j = 0; j < regionCount; j++) {\n")),
       (END, v("                }\n            }\n        }\n    }\n}\n#pragma opt_propagation reset\n"))]
REPL = {
    "kept": [],
    "for_loops": FOR,
    "no_inline": [(STEP, v("                    next = fn_8043B3DC(list, node);\n"))] + FOR,
    "inl_local": body("    GcaxListNode **l = list;\n    return fn_8043B3DC(l, node);\n"),
    "inl_wlist": body("    list = (GcaxListNode **)list;\n    return fn_8043B3DC(list, node);\n"),
    "inl_wnode": body("    node = (GcaxListNode *)node;\n    return fn_8043B3DC(list, node);\n"),
    "inl_next": body("    GcaxListNode *next;\n    next = fn_8043B3DC(list, node);\n    return next;\n"),
    "inl_guard": body("    if (list == NULL) {\n        return NULL;\n    }\n    return fn_8043B3DC(list, node);\n"),
    "layer_local": [(DECL, v("    GcaxListNode *node;\n    GcaxLayer *layers;\n    GcaxLayer *layer;\n")),
                    (REGREF, v("            layer = &layers[i];\n            regionRef = layer->m_regions;\n"
                               "            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));\n"
                               "            regionCount = ")),
                    (CALLL, v("(GcaxVoice *)next->m_item, layer, table,"))],
    # fn_8043C10C itself as the inline (it is then not emitted: not comparable as a whole unit)
    "c10c_inline": [(INL, v("GcaxListNode *fn_8043C10C(GcaxListNode **list, GcaxListNode *node);\n")),
                    (STEP, v("                    next = fn_8043C10C(list, node);\n")),
                    (C10C, v("inline GcaxListNode *fn_8043C10C(GcaxListNode **list, GcaxListNode *node) {\n"))],
}
