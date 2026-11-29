# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# The PowerPipe dependency chase (src/RenderWare/RxDependencyChase.c).
SYMBOLS = {
    "fn_8049D4FC": "void fn_8049D4FC(RxPipeline *pipeline, RxPipelineNode *node, RxClusterDefinition *clusterDef) {",
}

_LOOP = r"""
        fn_8049D43C(node->topSortData->req, entry);
        for (i = 0; i < node->numOutputs; i++) {
            if (node->outputs[i] != (u32)-1) {
                RxOutputSpec *out = &node->nodeDef->io.outputs[i];
                u32 index = fn_8049D4B8(io, clusterDef);
                s32 valid = (index == (u32)-1) ? out->allOtherClusters : out->outputClusters[index];
                if (valid == 0) {
                    fn_8049D4FC(pipeline, &pipeline->nodes[node->outputs[i]], clusterDef);
                }
            }
        }
"""

BODIES = {"fn_8049D4FC": {
    # level 3 of the expansion: retail has the io spec in r18 and the counter in r17
    "iFirst": r"""
    u32 i;
    RxIoSpec *io = &node->nodeDef->io;
    RxDepEntry *entry = fn_8049D408(node->topSortData->req, clusterDef);

    if (entry != NULL && --entry->refCount == 0) {""" + _LOOP + "    }\n",
    "iSecond": r"""
    RxIoSpec *io = &node->nodeDef->io;
    u32 i;
    RxDepEntry *entry = fn_8049D408(node->topSortData->req, clusterDef);

    if (entry != NULL && --entry->refCount == 0) {""" + _LOOP + "    }\n",
    "iLast": r"""
    RxIoSpec *io = &node->nodeDef->io;
    RxDepEntry *entry = fn_8049D408(node->topSortData->req, clusterDef);
    u32 i;

    if (entry != NULL && --entry->refCount == 0) {""" + _LOOP + "    }\n",
    "entryFirst": r"""
    RxDepEntry *entry;
    RxIoSpec *io = &node->nodeDef->io;
    entry = fn_8049D408(node->topSortData->req, clusterDef);

    if (entry != NULL && --entry->refCount == 0) {
        u32 i;""" + _LOOP + "    }\n",
    "nested": r"""
    RxIoSpec *io = &node->nodeDef->io;
    RxDepEntry *entry = fn_8049D408(node->topSortData->req, clusterDef);

    if (entry != NULL) {
        if (--entry->refCount == 0) {
            u32 i;""" + _LOOP + "        }\n    }\n",
}}

SYMBOLS["fn_8049E1A4"] = "u32 fn_8049E1A4(RxPipeline *pipeline, RxDepGroup **list) {"

XTRA = {"fn_8049E1A4": r"""
/* Puts an entry into a set. */
static void DepGroupAddEntry(RxDepGroup *group, RxDepEntry *entry) {
    entry->next = group->entries;
    group->entries = entry;
}

/* Merges the sets of two entries: the second set's root hangs off the first one's chain and
 * leaves the pipeline's list of roots. */
static void DepGroupMerge(RxDepGroup **list, RxDepGroup *a, RxDepGroup *b) {
    while (a->parent != NULL) a = a->parent;
    while (b->parent != NULL) b = b->parent;
    if (a != b) {
        RxDepGroup *last;
        for (last = a; last->chain != NULL; last = last->chain) {
        }
        last->chain = b;
        b->parent = a;
        while (*list != b) list = &(*list)->next;
        *list = b->next;
    }
}

"""}

_E1A4_LOOP2 = r"""
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];
                u32 mask = 1 << out;
                u32 j;
                for (j = 0; j < dest->topSortData->req->numEntries; j++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, j);
                    if (entry->required != 0) {
                        RxDepEntry *source = fn_8049D408(node->topSortData->req, entry->clusterDef);
                        if (source != NULL && (source->outputMask & mask)) {
                            if (entry->group == NULL) {
                                DepGroupAddEntry(source->group, entry);
                                entry->group = source->group;
                            } else {
                                DepGroupMerge(list, entry->group, source->group);
                            }
                        }
                    }
                }
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
"""

_E1A4_LOOP1 = r"""
        for (i = 0; i < node->topSortData->req->numEntries; i++) {
            RxDepEntry *entry = DepReqEntry(node->topSortData->req, i);
            if (entry->group == NULL) {
                if ((entry->group = DepGroupCreate(list)) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
                DepGroupAddEntry(entry->group, entry);
            }
        }
"""

BODIES["fn_8049E1A4"] = {
    "helpers": r"""
    u32 numNodes = pipeline->numNodes;
    RxPipelineNode *node = pipeline->nodes;

    do {
        u32 i;
        u32 out;""" + _E1A4_LOOP1 + _E1A4_LOOP2,
    "helpersITop": r"""
    u32 numNodes = pipeline->numNodes;
    u32 i;
    RxPipelineNode *node = pipeline->nodes;

    do {
        u32 out;""" + _E1A4_LOOP1 + _E1A4_LOOP2,
    "helpersITopOutTop": r"""
    u32 numNodes = pipeline->numNodes;
    u32 i;
    RxPipelineNode *node = pipeline->nodes;
    u32 out;

    do {""" + _E1A4_LOOP1 + _E1A4_LOOP2,
    "helpersAllTop": r"""
    u32 numNodes;
    u32 i;
    RxPipelineNode *node;
    u32 out;

    numNodes = pipeline->numNodes;
    node = pipeline->nodes;
    do {""" + _E1A4_LOOP1 + _E1A4_LOOP2,
}

_MERGE_LISTNEXT = XTRA["fn_8049E1A4"].replace("*list = b->next;", "*list = (*list)->next;")

_LINK = r"""
/* Joins the entries a node's output passes on to the sets of the same clusters at the node it
 * leads to. */
static void DepLinkOutput(RxDepGroup **list, RxPipelineNode *node, RxPipelineNode *dest, u32 mask) {
    u32 j;
    for (j = 0; j < dest->topSortData->req->numEntries; j++) {
        RxDepEntry *entry = DepReqEntry(dest->topSortData->req, j);
        if (entry->required != 0) {
            RxDepEntry *source = fn_8049D408(node->topSortData->req, entry->clusterDef);
            if (source != NULL && (source->outputMask & mask)) {
                if (entry->group == NULL) {
                    DepGroupAddEntry(source->group, entry);
                    entry->group = source->group;
                } else {
                    DepGroupMerge(list, entry->group, source->group);
                }
            }
        }
    }
}

"""

_E1A4_LOOP2_INL = r"""
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
                DepLinkOutput(list, node, &pipeline->nodes[node->outputs[out]], 1 << out);
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
"""

_HEAD_ITOP = r"""
    u32 numNodes = pipeline->numNodes;
    u32 i;
    RxPipelineNode *node = pipeline->nodes;

    do {
        u32 out;"""

BODIES["fn_8049E1A4"].update({
    "listNext": _HEAD_ITOP + _E1A4_LOOP1 + _E1A4_LOOP2,
    "linkInline": _HEAD_ITOP + _E1A4_LOOP1 + _E1A4_LOOP2_INL,
    "linkInlineListNext": _HEAD_ITOP + _E1A4_LOOP1 + _E1A4_LOOP2_INL,
})
XTRA["fn_8049E1A4"] = (XTRA["fn_8049E1A4"]
    + _MERGE_LISTNEXT.replace("DepGroupMerge(", "DepGroupMerge2(").replace("static void DepGroupAddEntry", "static void DepGroupAddEntryUnused")
    + _LINK + _LINK.replace("DepLinkOutput(", "DepLinkOutput2(").replace("DepGroupMerge(", "DepGroupMerge2("))
BODIES["fn_8049E1A4"]["listNext"] = BODIES["fn_8049E1A4"]["listNext"].replace("DepGroupMerge(", "DepGroupMerge2(")
BODIES["fn_8049E1A4"]["linkInlineListNext"] = BODIES["fn_8049E1A4"]["linkInlineListNext"].replace("DepLinkOutput(", "DepLinkOutput2(")

def _loop2(decl_out_top, decl_dest_first=False, j_top=False):
    return r"""
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];
                u32 mask = 1 << out;""" + ("" if j_top else "\n                u32 j;") + r"""
                for (j = 0; j < dest->topSortData->req->numEntries; j++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, j);
                    if (entry->required != 0) {
                        RxDepEntry *source = fn_8049D408(node->topSortData->req, entry->clusterDef);
                        if (source != NULL && (source->outputMask & mask)) {
                            if (entry->group == NULL) {
                                DepGroupAddEntry(source->group, entry);
                                entry->group = source->group;
                            } else {
                                DepGroupMerge2(list, entry->group, source->group);
                            }
                        }
                    }
                }
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
"""

BODIES["fn_8049E1A4"].update({
    "jTopDo": r"""
    u32 numNodes = pipeline->numNodes;
    u32 i;
    RxPipelineNode *node = pipeline->nodes;

    do {
        u32 j;
        u32 out;""" + _E1A4_LOOP1 + _loop2(False, j_top=True),
    "jTopFn": r"""
    u32 numNodes = pipeline->numNodes;
    u32 i;
    RxPipelineNode *node = pipeline->nodes;
    u32 j;

    do {
        u32 out;""" + _E1A4_LOOP1 + _loop2(False, j_top=True),
    "jTopFnOutTop": r"""
    u32 numNodes = pipeline->numNodes;
    u32 i;
    RxPipelineNode *node = pipeline->nodes;
    u32 j;
    u32 out;

    do {""" + _E1A4_LOOP1 + _loop2(False, j_top=True),
    "outTopJTop": r"""
    u32 numNodes = pipeline->numNodes;
    u32 i;
    RxPipelineNode *node = pipeline->nodes;
    u32 out;
    u32 j;

    do {""" + _E1A4_LOOP1 + _loop2(False, j_top=True),
})

_M2 = r"""static void DepGroupMerge2(RxDepGroup **list, RxDepGroup *a, RxDepGroup *b) {"""
for _name, _sig, _call in [
        ("mergeABL", "static void DepGroupMerge3(RxDepGroup *a, RxDepGroup *b, RxDepGroup **list) {",
         "DepGroupMerge3(entry->group, source->group, list);"),
        ("mergeBAL", "static void DepGroupMerge4(RxDepGroup *b, RxDepGroup *a, RxDepGroup **list) {",
         "DepGroupMerge4(source->group, entry->group, list);"),
        ("mergeLBA", "static void DepGroupMerge5(RxDepGroup **list, RxDepGroup *b, RxDepGroup *a) {",
         "DepGroupMerge5(list, source->group, entry->group);"),
        ("mergeALB", "static void DepGroupMerge6(RxDepGroup *a, RxDepGroup **list, RxDepGroup *b) {",
         "DepGroupMerge6(entry->group, list, source->group);"),
]:
    _src = _MERGE_LISTNEXT.replace("static void DepGroupAddEntry", "static void DepGroupAddEntryX%s" % _name)
    _src = _src.replace("static void DepGroupMerge(RxDepGroup **list, RxDepGroup *a, RxDepGroup *b) {", _sig)
    XTRA["fn_8049E1A4"] += _src
    BODIES["fn_8049E1A4"][_name] = BODIES["fn_8049E1A4"]["jTopDo"].replace(
        "DepGroupMerge2(list, entry->group, source->group);", _call)

import itertools as _it
_LINK_BODY = r"""{
    u32 j;
    for (j = 0; j < dest->topSortData->req->numEntries; j++) {
        RxDepEntry *entry = DepReqEntry(dest->topSortData->req, j);
        if (entry->required != 0) {
            RxDepEntry *source = fn_8049D408(node->topSortData->req, entry->clusterDef);
            if (source != NULL && (source->outputMask & mask)) {
                if (entry->group == NULL) {
                    DepGroupAddEntry(source->group, entry);
                    entry->group = source->group;
                } else {
                    DepGroupMerge3(entry->group, source->group, list);
                }
            }
        }
    }
}
"""
_PARAMS = {"list": "RxDepGroup **list", "node": "RxPipelineNode *node", "dest": "RxPipelineNode *dest",
           "mask": "u32 mask"}
_ARGS = {"list": "list", "node": "node", "dest": "&pipeline->nodes[node->outputs[out]]", "mask": "1 << out"}
for _k, _perm in enumerate(_it.permutations(["list", "node", "dest", "mask"])):
    _fn = "DepLinkOutputP%d" % _k
    XTRA["fn_8049E1A4"] += "static void %s(%s) %s\n" % (_fn, ", ".join(_PARAMS[p] for p in _perm), _LINK_BODY)
    BODIES["fn_8049E1A4"]["link_" + "_".join(_perm)] = _HEAD_ITOP + _E1A4_LOOP1 + r"""
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
                %s(%s);
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
""" % (_fn, ", ".join(_ARGS[p] for p in _perm))

XTRA["fn_8049E1A4"] += r"""
static RxDepEntry *DepReqEntryF(RxDepReq *req, u32 i) {
    return i < req->numEntries ? &req->entries[i] : NULL;
}

static RxDepEntry *DepReqEntryG(RxDepReq *req, u32 i) {
    if (i < req->numEntries) return &req->entries[i];
    return NULL;
}
"""
_mabl = BODIES["fn_8049E1A4"]["mergeABL"]
BODIES["fn_8049E1A4"]["entryFnBoth"] = _mabl.replace("DepReqEntry(", "DepReqEntryF(")
BODIES["fn_8049E1A4"]["entryFnInner"] = _mabl.replace("DepReqEntry(dest", "DepReqEntryF(dest")
BODIES["fn_8049E1A4"]["entryFnGBoth"] = _mabl.replace("DepReqEntry(", "DepReqEntryG(")
BODIES["fn_8049E1A4"]["entryFnGInner"] = _mabl.replace("DepReqEntry(dest", "DepReqEntryG(dest")

_m = BODIES["fn_8049E1A4"]["mergeABL"]
_for = "for (j = 0; j < dest->topSortData->req->numEntries; j++) {"
if not (_for in _m):
    pass
BODIES["fn_8049E1A4"]["jPreAssign"] = _m.replace(_for, "j = 0;\n                for (; j < dest->topSortData->req->numEntries; j++) {")
BODIES["fn_8049E1A4"]["jMaskAfter"] = _m.replace("                u32 mask = 1 << out;\n", "                u32 mask;\n").replace(
    _for, "j = 0;\n                mask = 1 << out;\n                for (; j < dest->topSortData->req->numEntries; j++) {")
BODIES["fn_8049E1A4"]["jWhile"] = _m.replace(_for, "j = 0;\n                while (j < dest->topSortData->req->numEntries) {").replace(
    "                    }\n                }\n            }\n        }\n        node++;", "                    }\n                    j++;\n                }\n            }\n        }\n        node++;")
BODIES["fn_8049E1A4"]["destAfterMask"] = _m.replace(
    "                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                u32 mask = 1 << out;\n",
    "                u32 mask = 1 << out;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n")
BODIES["fn_8049E1A4"]["destPlus"] = _m.replace(
    "RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];",
    "RxPipelineNode *dest = pipeline->nodes + node->outputs[out];")

_d0 = "                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                u32 mask = 1 << out;\n"
if not (_d0 in _m):
    pass
BODIES["fn_8049E1A4"]["maskDeclFirst1"] = _m.replace(_d0,
    "                u32 mask;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                mask = 1 << out;\n")
BODIES["fn_8049E1A4"]["maskDeclFirst2"] = _m.replace(_d0,
    "                u32 mask;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n").replace(
    _for, "for (j = 0, mask = 1 << out; j < dest->topSortData->req->numEntries; j++) {")
BODIES["fn_8049E1A4"]["maskDeclFirst3"] = _m.replace(_d0,
    "                u32 mask;\n                RxPipelineNode *dest;\n                dest = &pipeline->nodes[node->outputs[out]];\n").replace(
    _for, "j = 0;\n                mask = 1 << out;\n                for (; j < dest->topSortData->req->numEntries; j++) {")
BODIES["fn_8049E1A4"]["maskDeclFirst4"] = _m.replace(_d0,
    "                u32 mask;\n                RxPipelineNode *dest;\n                mask = 1 << out;\n                dest = &pipeline->nodes[node->outputs[out]];\n")
BODIES["fn_8049E1A4"]["maskDeclFirst5"] = _m.replace(_d0,
    "                u32 mask;\n                RxPipelineNode *dest;\n                dest = &pipeline->nodes[node->outputs[out]];\n                mask = 1 << out;\n")

_nm = _m.replace("                u32 mask = 1 << out;\n", "").replace("(source->outputMask & mask)", "(source->outputMask & (1 << out))")
BODIES["fn_8049E1A4"]["noMask"] = _nm
BODIES["fn_8049E1A4"]["noMaskDestVar"] = _nm.replace(
    "                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n",
    "                RxPipelineNode *dest;\n                dest = &pipeline->nodes[node->outputs[out]];\n")

XTRA["fn_8049E1A4"] += r"""
static RxDepEntry *FindA(RxDepReq *req, RxClusterDefinition *clusterDef) {
    RxDepEntry *entry;
    u32 count = req->numEntries;
    if (count != 0) {
        u32 i;
        entry = req->entries;
        for (i = 0; i < count; i++) {
            if (entry->clusterDef == clusterDef) return entry;
            entry++;
        }
    }
    return NULL;
}

static RxDepEntry *FindB(RxClusterDefinition *clusterDef, RxDepReq *req) {
    u32 count = req->numEntries;
    if (count != 0) {
        RxDepEntry *entry = req->entries;
        u32 i;
        for (i = 0; i < count; i++) {
            if (entry->clusterDef == clusterDef) return entry;
            entry++;
        }
    }
    return NULL;
}

static RxDepEntry *FindC(RxDepReq *req, RxClusterDefinition *clusterDef) {
    u32 i;
    u32 count = req->numEntries;
    if (count != 0) {
        RxDepEntry *entry = req->entries;
        for (i = 0; i < count; i++) {
            if (entry->clusterDef == clusterDef) return entry;
            entry++;
        }
    }
    return NULL;
}

static RxDepEntry *FindD(RxDepReq *req, RxClusterDefinition *clusterDef) {
    if (req->numEntries != 0) {
        RxDepEntry *entry = req->entries;
        u32 i;
        for (i = 0; i < req->numEntries; i++) {
            if (entry->clusterDef == clusterDef) return entry;
            entry++;
        }
    }
    return NULL;
}
"""
_b = BODIES["fn_8049E1A4"]["destAfterMask"]
_call = "fn_8049D408(node->topSortData->req, entry->clusterDef)"
if not (_call in _b):
    pass
BODIES["fn_8049E1A4"]["findA"] = _b.replace(_call, "FindA(node->topSortData->req, entry->clusterDef)")
BODIES["fn_8049E1A4"]["findB"] = _b.replace(_call, "FindB(entry->clusterDef, node->topSortData->req)")
BODIES["fn_8049E1A4"]["findC"] = _b.replace(_call, "FindC(node->topSortData->req, entry->clusterDef)")
BODIES["fn_8049E1A4"]["findD"] = _b.replace(_call, "FindD(node->topSortData->req, entry->clusterDef)")
BODIES["fn_8049E1A4"]["findReqLocal"] = _b.replace(
    "                        RxDepEntry *source = " + _call + ";",
    "                        RxDepReq *req = node->topSortData->req;\n                        RxDepEntry *source = fn_8049D408(req, entry->clusterDef);")
BODIES["fn_8049E1A4"]["findCdLocal"] = _b.replace(
    "                        RxDepEntry *source = " + _call + ";",
    "                        RxClusterDefinition *clusterDef = entry->clusterDef;\n                        RxDepEntry *source = fn_8049D408(node->topSortData->req, clusterDef);")

REPL = {
    "d408D": [(r"""    u32 count = req->numEntries;
    if (count != 0) {
        RxDepEntry *entry = req->entries;
        u32 i;
        for (i = 0; i < count; i++) {
            if (entry->clusterDef == clusterDef) return entry;
            entry++;
        }
    }
    return NULL;""", r"""    if (req->numEntries != 0) {
        RxDepEntry *entry = req->entries;
        u32 i;
        for (i = 0; i < req->numEntries; i++) {
            if (entry->clusterDef == clusterDef) return entry;
            entry++;
        }
    }
    return NULL;""")],
}
SCORE = ["fn_8049D408", "fn_8049D43C", "fn_8049D4B8", "fn_8049D4FC", "fn_8049E1A4", "fn_8049E438", "fn_8049E4F4", "fn_8049E9AC"]

REPL["e1a4_findD"] = REPL["d408D"] + [(r"""/* Puts every entry in a set: a cluster that leaves a node by an output joins the set of the
 * same cluster at the node that output leads to; sets that meet are merged. */
u32 fn_8049E1A4(RxPipeline *pipeline, RxDepGroup **list) {""", XTRA["fn_8049E1A4"].split("static RxDepEntry *DepReqEntryF")[0].split("static void DepGroupMerge2(")[0] + r"""
/* Merges the sets of two entries: the second set's root hangs off the first one's chain and
 * leaves the pipeline's list of roots. */
static void DepGroupMerge(RxDepGroup *a, RxDepGroup *b, RxDepGroup **list) {
    while (a->parent != NULL) a = a->parent;
    while (b->parent != NULL) b = b->parent;
    if (a != b) {
        RxDepGroup *last;
        for (last = a; last->chain != NULL; last = last->chain) {
        }
        last->chain = b;
        b->parent = a;
        while (*list != b) list = &(*list)->next;
        *list = (*list)->next;
    }
}

/* Puts every entry in a set: a cluster that leaves a node by an output joins the set of the
 * same cluster at the node that output leads to; sets that meet are merged. */
u32 fn_8049E1A4(RxPipeline *pipeline, RxDepGroup **list) {""")]

# round 2 on the current source: the preheader of the inner loop
SYMBOLS["fn_8049E1A4"] = "u32 fn_8049E1A4(RxPipeline *pipeline, RxDepGroup **list) {"
_R2_HEAD = r"""
    u32 numNodes = pipeline->numNodes;
    u32 i;
    RxPipelineNode *node = pipeline->nodes;

    do {
        u32 j;
        u32 out;
        for (i = 0; i < node->topSortData->req->numEntries; i++) {
            RxDepEntry *entry = DepReqEntry(node->topSortData->req, i);
            if (entry->group == NULL) {
                if ((entry->group = DepGroupCreate(list)) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
                DepGroupAddEntry(entry->group, entry);
            }
        }
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
"""
_R2_TAIL = r"""
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, j);
                    if (entry->required != 0) {
                        RxDepEntry *source = fn_8049D408(node->topSortData->req, entry->clusterDef);
                        if (source != NULL && (source->outputMask & mask)) {
                            if (entry->group == NULL) {
                                DepGroupAddEntry(source->group, entry);
                                entry->group = source->group;
                            } else {
                                DepGroupMerge(entry->group, source->group, list);
                            }
                        }
                    }
                }
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
"""
_R2_MID = {
    "r2_jmd": "                u32 mask;\n                RxPipelineNode *dest;\n                j = 0;\n                mask = 1 << out;\n                dest = &pipeline->nodes[node->outputs[out]];\n                for (; j < dest->topSortData->req->numEntries; j++) {",
    "r2_mjd": "                u32 mask;\n                RxPipelineNode *dest;\n                mask = 1 << out;\n                j = 0;\n                dest = &pipeline->nodes[node->outputs[out]];\n                for (; j < dest->topSortData->req->numEntries; j++) {",
    "r2_md_jfor": "                u32 mask;\n                RxPipelineNode *dest;\n                mask = 1 << out;\n                dest = &pipeline->nodes[node->outputs[out]];\n                for (j = 0; j < dest->topSortData->req->numEntries; j++) {",
    "r2_jdm": "                u32 mask;\n                RxPipelineNode *dest;\n                j = 0;\n                dest = &pipeline->nodes[node->outputs[out]];\n                mask = 1 << out;\n                for (; j < dest->topSortData->req->numEntries; j++) {",
    "r2_maskInFor": "                u32 mask;\n                RxPipelineNode *dest;\n                dest = &pipeline->nodes[node->outputs[out]];\n                for (j = 0, mask = 1 << out; j < dest->topSortData->req->numEntries; j++) {",
    "r2_maskInFor2": "                u32 mask;\n                RxPipelineNode *dest;\n                dest = &pipeline->nodes[node->outputs[out]];\n                for (mask = 1 << out, j = 0; j < dest->topSortData->req->numEntries; j++) {",
    "r2_destInFor": "                u32 mask = 1 << out;\n                RxPipelineNode *dest;\n                for (j = 0, dest = &pipeline->nodes[node->outputs[out]]; j < dest->topSortData->req->numEntries; j++) {",
    "r2_destInFor2": "                u32 mask = 1 << out;\n                RxPipelineNode *dest;\n                for (dest = &pipeline->nodes[node->outputs[out]], j = 0; j < dest->topSortData->req->numEntries; j++) {",
}
for _k, _v in _R2_MID.items():
    BODIES["fn_8049E1A4"][_k] = _R2_HEAD + _v + _R2_TAIL

_R2_HEAD_NOJ = _R2_HEAD.replace("        u32 j;\n", "")
_R2_TAIL_WHILE = _R2_TAIL.replace("""                    }
                }
            }
        }
        node++;""", """                    }
                    j++;
                }
            }
        }
        node++;""")
BODIES["fn_8049E1A4"].update({
    "r3_jInit": _R2_HEAD_NOJ + "                u32 mask = 1 << out;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                u32 j = 0;\n                for (; j < dest->topSortData->req->numEntries; j++) {" + _R2_TAIL,
    "r3_jInitFirst": _R2_HEAD_NOJ + "                u32 j = 0;\n                u32 mask = 1 << out;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                for (; j < dest->topSortData->req->numEntries; j++) {" + _R2_TAIL,
    "r3_while": _R2_HEAD + "                u32 mask = 1 << out;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                j = 0;\n                while (j < dest->topSortData->req->numEntries) {" + _R2_TAIL_WHILE,
    "r3_jInitWhile": _R2_HEAD_NOJ + "                u32 j = 0;\n                u32 mask = 1 << out;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                while (j < dest->topSortData->req->numEntries) {" + _R2_TAIL_WHILE,
    "r3_outJ": _R2_HEAD.replace("        u32 j;\n        u32 out;\n", "        u32 out;\n        u32 j;\n") + "                u32 mask = 1 << out;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                for (j = 0; j < dest->topSortData->req->numEntries; j++) {" + _R2_TAIL,
})

XTRA["fn_8049E1A4"] = r"""
static inline RxDepEntry *DepReqEntryF(RxDepReq *req, u32 i) {
    return i < req->numEntries ? &req->entries[i] : NULL;
}

static inline u32 DepReqCount(RxPipelineNode *node) {
    return node->topSortData->req->numEntries;
}

static inline RxDepReq *DepNodeReq(RxPipelineNode *node) {
    return node->topSortData->req;
}

"""
_cur = _R2_HEAD + "                u32 mask = 1 << out;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                for (j = 0; j < dest->topSortData->req->numEntries; j++) {" + _R2_TAIL
BODIES["fn_8049E1A4"].update({
    "r4_entryF": _cur.replace("DepReqEntry(dest->topSortData->req, j)", "DepReqEntryF(dest->topSortData->req, j)"),
    "r4_count": _cur.replace("j < dest->topSortData->req->numEntries", "j < DepReqCount(dest)"),
    "r4_nodeReq": _cur.replace("j < dest->topSortData->req->numEntries", "j < DepNodeReq(dest)->numEntries").replace(
        "DepReqEntry(dest->topSortData->req, j)", "DepReqEntry(DepNodeReq(dest), j)"),
    "r4_nodeReqAll": _cur.replace("dest->topSortData->req", "DepNodeReq(dest)").replace("node->topSortData->req", "DepNodeReq(node)"),
    "r4_entryFAll": _cur.replace("DepReqEntry(", "DepReqEntryF("),
})

# fn_8049DE44
SYMBOLS["fn_8049DE44"] = "u32 fn_8049DE44(RxPipeline *pipeline) {"
XTRA["fn_8049DE44"] = r"""
static inline RxDepEntry *FindCount(RxDepReq *req, RxClusterDefinition *clusterDef) {
    u32 count = req->numEntries;
    if (count != 0) {
        RxDepEntry *entry = req->entries;
        u32 i;
        for (i = 0; i < count; i++) {
            if (entry->clusterDef == clusterDef) return entry;
            entry++;
        }
    }
    return NULL;
}

static inline RxDepEntry *AddA(RxDepReq *req, RxClusterDefinition *clusterDef, s32 required,
                                    u32 refCount, RxPipelineNode *consumer) {
    RxDepEntry *entry = FindCount(req, clusterDef);
    if (entry != NULL) {
        if (required == 1) {
            entry->required = 1;
            entry->consumer = consumer;
        }
    } else {
        entry = &req->entries[req->numEntries++];
        entry->clusterDef = clusterDef;
        entry->required = required;
        entry->refCount = refCount;
        entry->next = NULL;
        entry->req = req;
        entry->group = NULL;
        entry->outputMask = 0;
        entry->slot = (u32)-1;
        entry->consumer = consumer;
    }
    return entry;
}

static inline RxDepEntry *AddB(RxDepReq *req, RxClusterDefinition *clusterDef, s32 required,
                                    u32 refCount, RxPipelineNode *consumer) {
    u32 count = req->numEntries;
    RxDepEntry *entry = NULL;
    if (count != 0) {
        RxDepEntry *e = req->entries;
        u32 i;
        for (i = 0; i < count; i++) {
            if (e->clusterDef == clusterDef) { entry = e; break; }
            e++;
        }
    }
    if (entry != NULL) {
        if (required == 1) {
            entry->required = 1;
            entry->consumer = consumer;
        }
    } else {
        entry = &req->entries[count];
        req->numEntries++;
        entry->clusterDef = clusterDef;
        entry->required = required;
        entry->refCount = refCount;
        entry->next = NULL;
        entry->req = req;
        entry->group = NULL;
        entry->outputMask = 0;
        entry->slot = (u32)-1;
        entry->consumer = consumer;
    }
    return entry;
}
"""

_DE44 = r"""
    u32 numNodes = pipeline->numNodes;
    RxPipelineNode *node = pipeline->nodes;

    do {
        RxIoSpec *io = &node->nodeDef->io;
        u32 j;
        u32 out;
        for (j = 0; j < io->numClustersOfInterest; j++) {
            RxClusterRef *ref = &io->clustersOfInterest[j];
            if (ref->forcePresent != 0) {
                if (ADD(node->topSortData->req, ref->clusterDef, 0, 1, node) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
            }
        }
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
                u32 mask = 1 << out;
                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];
                RxOutputSpec *spec = &node->nodeDef->io.outputs[out];
                u32 k;
                for (k = 0; k < dest->topSortData->req->numEntries; k++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
                    u32 index = fn_8049D4B8(io, entry->clusterDef);
                    s32 valid = (index == (u32)-1) ? spec->allOtherClusters : spec->outputClusters[index];
                    if (valid != 2) {
                        RxDepEntry *mine;
                        if (valid != 0) {
                            mine = ADD(node->topSortData->req, entry->clusterDef, 0, 1, node);
                            if (mine == NULL) {
                                RWERROR(1, (0x20));
                                return 0x20;
                            }
                        } else {
                            mine = FIND(node->topSortData->req, entry->clusterDef);
                        }
                        if (mine != NULL) mine->outputMask |= mask;
                    }
                }
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
"""
BODIES["fn_8049DE44"] = {
    "de_base": _DE44.replace("ADD(", "DepReqAdd(").replace("FIND(", "fn_8049D408("),
    "de_addA": _DE44.replace("ADD(", "AddA(").replace("FIND(", "fn_8049D408("),
    "de_addAfc": _DE44.replace("ADD(", "AddA(").replace("FIND(", "FindCount("),
    "de_addB": _DE44.replace("ADD(", "AddB(").replace("FIND(", "fn_8049D408("),
    "de_addBfc": _DE44.replace("ADD(", "AddB(").replace("FIND(", "FindCount("),
}

# DE44 round 2: what leaves "beq add; b check" in the found path of the forced clusters
_DE44_2 = r"""
    u32 numNodes = pipeline->numNodes;
    RxPipelineNode *node = pipeline->nodes;

    do {
        RxIoSpec *io = &node->nodeDef->io;
        u32 j;
        u32 out;
        for (j = 0; j < io->numClustersOfInterest; j++) {
            RxClusterRef *ref = &io->clustersOfInterest[j];
            if (ref->forcePresent != 0) {
                if (ADD(node->topSortData->req, ref->clusterDef, 0, 1, node) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
            }
        }
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
                u32 mask = 1 << out;
                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];
                RxOutputSpec *spec = &node->nodeDef->io.outputs[out];
                u32 k;
                for (k = 0; k < dest->topSortData->req->numEntries; k++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
                    u32 index = fn_8049D4B8(io, entry->clusterDef);
                    s32 valid = (index == (u32)-1) ? spec->allOtherClusters : spec->outputClusters[index];
                    if (valid != 2) {
                        RxDepEntry *mine;
                        if (valid != 0) {
                            mine = ADD(node->topSortData->req, entry->clusterDef, 0, 1, node);
                            if (mine == NULL) {
                                RWERROR(1, (0x20));
                                return 0x20;
                            }
                        } else {
                            mine = fn_8049D408(node->topSortData->req, entry->clusterDef);
                        }
                        if (mine != NULL) mine->outputMask |= mask;
                    }
                }
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
"""
_ADDTPL = r"""
static inline RxDepEntry *NAME(RxDepReq *req, RxClusterDefinition *clusterDef, s32 required,
                                    u32 refCount, RxPipelineNode *consumer) {
    RxDepEntry *entry = fn_8049D408(req, clusterDef);
    FOUND
    {
        entry = &req->entries[req->numEntries];
        req->numEntries++;
        entry->clusterDef = clusterDef;
        entry->required = required;
        entry->refCount = refCount;
        entry->next = NULL;
        entry->req = req;
        entry->group = NULL;
        entry->outputMask = 0;
        entry->slot = (u32)-1;
        entry->consumer = consumer;
    }
    return entry;
}
"""
_FOUNDS = {
    "Empty": "if (entry != NULL) {\n    } else",
    "ReqSelf": "if (entry != NULL) {\n        if (required == 1) {\n            entry->required = required;\n            entry->consumer = consumer;\n        }\n    } else",
    "ReqGe": "if (entry != NULL) {\n        if (required >= 1) {\n            entry->required = 1;\n            entry->consumer = consumer;\n        }\n    } else",
    "ReqNe0": "if (entry != NULL) {\n        if (required != 0) {\n            entry->required = 1;\n            entry->consumer = consumer;\n        }\n    } else",
}
XTRA["fn_8049DE44"] = ""
BODIES["fn_8049DE44"] = {}
for _k, _f in _FOUNDS.items():
    XTRA["fn_8049DE44"] += _ADDTPL.replace("NAME", "Add" + _k).replace("FOUND", _f)
    BODIES["fn_8049DE44"]["de2_" + _k] = _DE44_2.replace("ADD(", "Add%s(" % _k)

XTRA["fn_8049DE44"] += r"""
static inline RxDepEntry *AddRes(RxDepReq *req, RxClusterDefinition *clusterDef, s32 required,
                                    u32 refCount, RxPipelineNode *consumer) {
    RxDepEntry *result;
    RxDepEntry *entry = fn_8049D408(req, clusterDef);
    if (entry != NULL) {
        if (required == 1) {
            entry->required = 1;
            entry->consumer = consumer;
        }
        result = entry;
    } else {
        result = &req->entries[req->numEntries];
        req->numEntries++;
        result->clusterDef = clusterDef;
        result->required = required;
        result->refCount = refCount;
        result->next = NULL;
        result->req = req;
        result->group = NULL;
        result->outputMask = 0;
        result->slot = (u32)-1;
        result->consumer = consumer;
    }
    return result;
}

static inline RxDepEntry *AddRes2(RxDepReq *req, RxClusterDefinition *clusterDef, s32 required,
                                    u32 refCount, RxPipelineNode *consumer) {
    RxDepEntry *entry = fn_8049D408(req, clusterDef);
    if (entry != NULL) {
        if (required == 1) {
            entry->required = 1;
            entry->consumer = consumer;
        }
        return entry;
    } else {
        entry = &req->entries[req->numEntries];
        req->numEntries++;
        entry->clusterDef = clusterDef;
        entry->required = required;
        entry->refCount = refCount;
        entry->next = NULL;
        entry->req = req;
        entry->group = NULL;
        entry->outputMask = 0;
        entry->slot = (u32)-1;
        entry->consumer = consumer;
        return entry;
    }
}
"""
BODIES["fn_8049DE44"]["de2_Res"] = _DE44_2.replace("ADD(", "AddRes(")
BODIES["fn_8049DE44"]["de2_Res2"] = _DE44_2.replace("ADD(", "AddRes2(")

def _de44(top=("numNodes", "node"), mid=("io", "j", "out"), inner=("mask", "dest", "spec", "k"), add="AddRes2",
          cdLocal=False):
    T = {"numNodes": "    u32 numNodes = pipeline->numNodes;\n", "node": "    RxPipelineNode *node = pipeline->nodes;\n"}
    M = {"io": "        RxIoSpec *io = &node->nodeDef->io;\n", "j": "        u32 j;\n", "out": "        u32 out;\n"}
    I = {"mask": "                u32 mask = 1 << out;\n",
         "dest": "                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n",
         "spec": "                RxOutputSpec *spec = &node->nodeDef->io.outputs[out];\n",
         "k": "                u32 k;\n"}
    inner_loop = r"""                for (k = 0; k < dest->topSortData->req->numEntries; k++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
                    u32 index = fn_8049D4B8(io, entry->clusterDef);
                    s32 valid = (index == (u32)-1) ? spec->allOtherClusters : spec->outputClusters[index];
                    if (valid != 2) {
                        RxDepEntry *mine;
                        if (valid != 0) {
                            mine = ADD(node->topSortData->req, entry->clusterDef, 0, 1, node);
                            if (mine == NULL) {
                                RWERROR(1, (0x20));
                                return 0x20;
                            }
                        } else {
                            mine = fn_8049D408(node->topSortData->req, entry->clusterDef);
                        }
                        if (mine != NULL) mine->outputMask |= mask;
                    }
                }
"""
    if cdLocal:
        inner_loop = inner_loop.replace("""                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
""", """                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
                    RxClusterDefinition *clusterDef = entry->clusterDef;
""").replace("entry->clusterDef)", "clusterDef)").replace("entry->clusterDef, 0", "clusterDef, 0")
    body = "\n" + "".join(T[x] for x in top) + "\n    do {\n" + "".join(M[x] for x in mid) + r"""        for (j = 0; j < io->numClustersOfInterest; j++) {
            RxClusterRef *ref = &io->clustersOfInterest[j];
            if (ref->forcePresent != 0) {
                if (ADD(node->topSortData->req, ref->clusterDef, 0, 1, node) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
            }
        }
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
""" + "".join(I[x] for x in inner) + inner_loop + r"""            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
"""
    return body.replace("ADD(", add + "(")

BODIES["fn_8049DE44"]["de3_top_rev"] = _de44(top=("node", "numNodes"))
for _p in _it.permutations(["io", "j", "out"]):
    BODIES["fn_8049DE44"]["de3_mid_" + "_".join(_p)] = _de44(mid=_p)
for _p in _it.permutations(["mask", "dest", "spec", "k"]):
    BODIES["fn_8049DE44"]["de3_in_" + "_".join(_p)] = _de44(inner=_p)
BODIES["fn_8049DE44"]["de3_cd"] = _de44(cdLocal=True)

XTRA["fn_8049DE44"] += r"""
static inline u32 DepNodeOutputsA(RxPipeline *pipeline, RxPipelineNode *node, RxIoSpec *io) {
    u32 out;
    for (out = 0; out < node->numOutputs; out++) {
        if (node->outputs[out] != (u32)-1) {
            u32 mask = 1 << out;
            RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];
            RxOutputSpec *spec = &node->nodeDef->io.outputs[out];
            u32 k;
            for (k = 0; k < dest->topSortData->req->numEntries; k++) {
                RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
                u32 index = fn_8049D4B8(io, entry->clusterDef);
                s32 valid = (index == (u32)-1) ? spec->allOtherClusters : spec->outputClusters[index];
                if (valid != 2) {
                    RxDepEntry *mine;
                    if (valid != 0) {
                        mine = AddRes2(node->topSortData->req, entry->clusterDef, 0, 1, node);
                        if (mine == NULL) {
                            RWERROR(1, (0x20));
                            return 0x20;
                        }
                    } else {
                        mine = fn_8049D408(node->topSortData->req, entry->clusterDef);
                    }
                    if (mine != NULL) mine->outputMask |= mask;
                }
            }
        }
    }
    return 0;
}
"""
_DE44_OUTFN = r"""
    u32 numNodes = pipeline->numNodes;
    RxPipelineNode *node = pipeline->nodes;

    do {
        RxIoSpec *io = &node->nodeDef->io;
        u32 j;
        u32 result;
        for (j = 0; j < io->numClustersOfInterest; j++) {
            RxClusterRef *ref = &io->clustersOfInterest[j];
            if (ref->forcePresent != 0) {
                if (AddRes2(node->topSortData->req, ref->clusterDef, 0, 1, node) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
            }
        }
        CALL
        node++;
    } while (--numNodes != 0);
    return 0;
"""
BODIES["fn_8049DE44"]["de4_outfnA"] = _DE44_OUTFN.replace("CALL", "if ((result = DepNodeOutputsA(pipeline, node, io)) != 0) return result;")
BODIES["fn_8049DE44"]["de4_outfnA2"] = _DE44_OUTFN.replace("CALL", "result = DepNodeOutputsA(pipeline, node, io);\n        if (result != 0) return result;")
BODIES["fn_8049DE44"]["de4_outfnA3"] = _DE44_OUTFN.replace("CALL", "if (DepNodeOutputsA(pipeline, node, io) != 0) return 0x20;")

BODIES["fn_8049DE44"]["de5_base"] = _de44(add="DepReqAdd")
BODIES["fn_8049DE44"]["de5_outUint"] = _de44(add="DepReqAdd").replace("        u32 out;\n", "        unsigned int out;\n")
BODIES["fn_8049DE44"]["de5_allUint"] = _de44(add="DepReqAdd").replace("u32 out;", "unsigned int out;").replace("u32 j;", "unsigned int j;").replace("u32 k;", "unsigned int k;").replace("u32 numNodes", "unsigned int numNodes")
BODIES["fn_8049DE44"]["de5_kUint"] = _de44(add="DepReqAdd").replace("u32 k;", "unsigned int k;")
BODIES["fn_8049DE44"]["de5_jUint"] = _de44(add="DepReqAdd").replace("u32 j;", "unsigned int j;")
BODIES["fn_8049DE44"]["de5_nUint"] = _de44(add="DepReqAdd").replace("u32 numNodes", "unsigned int numNodes")
BODIES["fn_8049DE44"]["de5_outInt"] = _de44(add="DepReqAdd").replace("        u32 out;\n", "        int out;\n")

_b5 = _de44(add="DepReqAdd")
BODIES["fn_8049DE44"]["de6_noMask"] = _b5.replace("                u32 mask = 1 << out;\n", "").replace("mine->outputMask |= mask;", "mine->outputMask |= 1 << out;")
BODIES["fn_8049DE44"]["de6_noMaskNoSpec"] = _b5.replace("                u32 mask = 1 << out;\n", "").replace("mine->outputMask |= mask;", "mine->outputMask |= 1 << out;").replace(
    "                RxOutputSpec *spec = &node->nodeDef->io.outputs[out];\n", "").replace("spec->", "node->nodeDef->io.outputs[out].")
BODIES["fn_8049DE44"]["de6_noSpec"] = _b5.replace(
    "                RxOutputSpec *spec = &node->nodeDef->io.outputs[out];\n", "").replace("spec->", "node->nodeDef->io.outputs[out].")

def _de44top(order):
    D = {"numNodes": "    u32 numNodes;\n", "node": "    RxPipelineNode *node;\n", "io": "    RxIoSpec *io;\n",
         "j": "    u32 j;\n", "out": "    u32 out;\n", "dest": "    RxPipelineNode *dest;\n",
         "spec": "    RxOutputSpec *spec;\n", "k": "    u32 k;\n"}
    return "\n" + "".join(D[x] for x in order) + r"""
    numNodes = pipeline->numNodes;
    node = pipeline->nodes;
    do {
        io = &node->nodeDef->io;
        for (j = 0; j < io->numClustersOfInterest; j++) {
            RxClusterRef *ref = &io->clustersOfInterest[j];
            if (ref->forcePresent != 0) {
                if (DepReqAdd(node->topSortData->req, ref->clusterDef, 0, 1, node) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
            }
        }
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
                dest = &pipeline->nodes[node->outputs[out]];
                spec = &node->nodeDef->io.outputs[out];
                for (k = 0; k < dest->topSortData->req->numEntries; k++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
                    u32 index = fn_8049D4B8(io, entry->clusterDef);
                    s32 valid = (index == (u32)-1) ? spec->allOtherClusters : spec->outputClusters[index];
                    if (valid != 2) {
                        RxDepEntry *mine;
                        if (valid != 0) {
                            mine = DepReqAdd(node->topSortData->req, entry->clusterDef, 0, 1, node);
                            if (mine == NULL) {
                                RWERROR(1, (0x20));
                                return 0x20;
                            }
                        } else {
                            mine = fn_8049D408(node->topSortData->req, entry->clusterDef);
                        }
                        if (mine != NULL) mine->outputMask |= 1 << out;
                    }
                }
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
"""

_orders = {
    "de7_a": ("io", "out", "numNodes", "k", "node", "dest", "spec", "j"),
    "de7_b": ("out", "numNodes", "k", "node", "io", "dest", "spec", "j"),
    "de7_c": ("numNodes", "node", "io", "j", "out", "dest", "spec", "k"),
    "de7_d": ("j", "io", "out", "numNodes", "k", "node", "dest", "spec"),
    "de7_e": ("out", "numNodes", "k", "node", "dest", "spec", "io", "j"),
    "de7_f": ("io", "j", "out", "numNodes", "k", "node", "dest", "spec"),
    "de7_g": ("dest", "spec", "io", "j", "out", "numNodes", "k", "node"),
    "de7_h": ("k", "out", "numNodes", "node", "io", "j", "dest", "spec"),
}
for _k, _o in _orders.items():
    BODIES["fn_8049DE44"][_k] = _de44top(_o)

_f = _de44top(("io", "j", "out", "numNodes", "k", "node", "dest", "spec"))
BODIES["fn_8049DE44"]["de8_register"] = _f.replace("    u32 out;\n", "    register u32 out;\n")
BODIES["fn_8049DE44"]["de8_whileOut"] = _f.replace("        for (out = 0; out < node->numOutputs; out++) {", "        out = 0;\n        while (out < node->numOutputs) {").replace(
    """                }
            }
        }
        node++;""", """                }
            }
            out++;
        }
        node++;""")
BODIES["fn_8049DE44"]["de8_outPre"] = _f.replace("        for (out = 0; out < node->numOutputs; out++) {", "        out = 0;\n        for (; out < node->numOutputs; out++) {")
BODIES["fn_8049DE44"]["de8_outEarly"] = _f.replace("        io = &node->nodeDef->io;\n", "        io = &node->nodeDef->io;\n        out = 0;\n").replace("        for (out = 0; out < node->numOutputs; out++) {", "        for (; out < node->numOutputs; out++) {")
BODIES["fn_8049DE44"]["de8_outEarly2"] = _f.replace("        io = &node->nodeDef->io;\n", "        out = 0;\n        io = &node->nodeDef->io;\n").replace("        for (out = 0; out < node->numOutputs; out++) {", "        for (; out < node->numOutputs; out++) {")
BODIES["fn_8049DE44"]["de8_jout"] = _f.replace("        for (j = 0; j < io->numClustersOfInterest; j++) {", "        for (out = j = 0; j < io->numClustersOfInterest; j++) {").replace("        for (out = 0; out < node->numOutputs; out++) {", "        for (; out < node->numOutputs; out++) {")


# The REPL rounds above changed fn_8049D408 to re-read numEntries (adopted in the source); they
# no longer apply to the current text.
REPL = {}

# fn_8049D934
SYMBOLS["fn_8049D934"] = "u32 fn_8049D934(RxPipeline *pipeline) {"

def _d934(order, other=False):
    D = {"nodeDef": "    RxNodeDefinition *nodeDef;\n", "numNodes": "    u32 numNodes;\n",
         "node": "    RxPipelineNode *node;\n", "j": "    u32 j;\n", "out": "    u32 out;\n", "k": "    u32 k;\n",
         "dest": "    RxPipelineNode *dest;\n", "spec": "    RxOutputSpec *spec;\n",
         "num": "    u32 numClusters;\n"}
    dup = (r"""            for (k = j + 1; k < numClusters; k++) {
                RxClusterDefinition *other = nodeDef->io.clustersOfInterest[k].clusterDef;
                if (clusterDef == other) {
                    RWERROR(1, (0x1E, node->nodeDef->name, other->name));
                    return 0x1E;
                }
            }
""" if other else r"""            for (k = j + 1; k < numClusters; k++) {
                if (clusterDef == nodeDef->io.clustersOfInterest[k].clusterDef) {
                    RWERROR(1, (0x1E, node->nodeDef->name, nodeDef->io.clustersOfInterest[k].clusterDef->name));
                    return 0x1E;
                }
            }
""")
    return "\n" + "".join(D[x] for x in order) + r"""
    numNodes = pipeline->numNodes;
    node = &pipeline->nodes[numNodes - 1];
    do {
        nodeDef = node->nodeDef;
        numClusters = nodeDef->io.numClustersOfInterest;
        for (j = 0; j < numClusters; j++) {
            RxClusterDefinition *clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;
            if (clusterDef == NULL) {
                RWERROR(1, (0x1F, node->nodeDef->name));
                return 0x1F;
            }
""" + dup + r"""        }
        if ((node->topSortData->req = DepReqCreate(fn_8049B9A4(pipeline), node)) == NULL) {
            RWERROR(1, (0x20));
            return 0x20;
        }
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
                dest = &pipeline->nodes[node->outputs[out]];
                spec = &node->nodeDef->io.outputs[out];
                for (k = 0; k < dest->topSortData->req->numEntries; k++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
                    u32 index = fn_8049D4B8(&nodeDef->io, entry->clusterDef);
                    s32 valid = (index == (u32)-1) ? spec->allOtherClusters : spec->outputClusters[index];
                    if (valid == 0) {
                        if (DepReqAdd(node->topSortData->req, entry->clusterDef, entry->required,
                                      node->topSortData->numIns, entry->consumer) == NULL) {
                            RWERROR(1, (0x20));
                            return 0x20;
                        }
                    } else if (entry->required == 1) {
                        if (valid != 1) {
                            RWERROR(1, (0x1D, entry->clusterDef->name, entry->consumer->nodeDef->name,
                                        node->nodeDef->name, out, spec->name));
                            return 0x1D;
                        }
                    } else if (valid == 2) {
                        fn_8049D4FC(pipeline, dest, entry->clusterDef);
                    }
                }
            }
        }
        for (j = 0; j < nodeDef->io.numClustersOfInterest; j++) {
            s32 required = nodeDef->io.inputRequirements[j];
            if (required != 0) {
                if (DepReqAdd(node->topSortData->req, nodeDef->io.clustersOfInterest[j].clusterDef,
                              required, node->topSortData->numIns, node) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
            }
        }
        node--;
    } while (--numNodes != 0);
    return 0;
"""

BODIES["fn_8049D934"] = {
    "d9_a": _d934(("nodeDef", "numNodes", "node", "j", "out", "k", "dest", "spec", "num")),
    "d9_a_other": _d934(("nodeDef", "numNodes", "node", "j", "out", "k", "dest", "spec", "num"), other=True),
    "d9_b": _d934(("nodeDef", "numNodes", "node", "num", "j", "out", "k", "dest", "spec")),
    "d9_c": _d934(("nodeDef", "numNodes", "node", "out", "k", "dest", "spec", "j", "num")),
    "d9_d": _d934(("nodeDef", "numNodes", "node", "j", "num", "out", "k", "spec", "dest")),
}

def _d934b(order):
    D = {"nodeDef": "    RxNodeDefinition *nodeDef;\n", "numNodes": "    u32 numNodes;\n",
         "node": "    RxPipelineNode *node;\n", "j": "    u32 j;\n", "out": "    u32 out;\n", "k": "    u32 k;\n",
         "dest": "    RxPipelineNode *dest;\n", "spec": "    RxOutputSpec *spec;\n",
         "num": "    u32 numClusters;\n", "i": "    u32 i;\n", "m": "    u32 m;\n"}
    b = _d934(("nodeDef",), other=True).replace("    RxNodeDefinition *nodeDef;\n", "".join(D[x] for x in order))
    if "i" in order:
        b = b.replace("""        for (j = 0; j < nodeDef->io.numClustersOfInterest; j++) {
            s32 required = nodeDef->io.inputRequirements[j];""", """        for (i = 0; i < nodeDef->io.numClustersOfInterest; i++) {
            s32 required = nodeDef->io.inputRequirements[i];""").replace("clustersOfInterest[j].clusterDef,\n", "clustersOfInterest[i].clusterDef,\n")
    if "m" in order:
        b = b.replace("""            for (k = j + 1; k < numClusters; k++) {
                RxClusterDefinition *other = nodeDef->io.clustersOfInterest[k].clusterDef;""", """            for (m = j + 1; m < numClusters; m++) {
                RxClusterDefinition *other = nodeDef->io.clustersOfInterest[m].clusterDef;""")
    return b

_base9 = ["nodeDef", "numNodes", "node"]
for _p in _it.permutations(["j", "num", "m"]):
    BODIES["fn_8049D934"]["d9v_" + "_".join(_p)] = _d934b(_base9 + list(_p) + ["out", "k", "dest", "spec", "i"])
for _pos in range(0, 8):
    _rest = ["j", "num", "m", "out", "k", "dest", "spec"]
    _rest.insert(_pos, "i")
    BODIES["fn_8049D934"]["d9i_%d" % _pos] = _d934b(_base9 + _rest)

# E1A4 round 5: one counter for several loops (a variable with several definitions)
XTRA["fn_8049E1A4"] = ""
_e5 = _R2_HEAD + "                u32 mask = 1 << out;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                for (j = 0; j < dest->topSortData->req->numEntries; j++) {" + _R2_TAIL
BODIES["fn_8049E1A4"]["r5_base"] = _e5
BODIES["fn_8049E1A4"]["r5_iInner"] = _e5.replace("for (j = 0; j < dest->topSortData->req->numEntries; j++) {", "for (i = 0; i < dest->topSortData->req->numEntries; i++) {").replace("DepReqEntry(dest->topSortData->req, j)", "DepReqEntry(dest->topSortData->req, i)")
BODIES["fn_8049E1A4"]["r5_jFirst"] = _e5.replace("for (i = 0; i < node->topSortData->req->numEntries; i++) {", "for (j = 0; j < node->topSortData->req->numEntries; j++) {").replace("DepReqEntry(node->topSortData->req, i)", "DepReqEntry(node->topSortData->req, j)")
BODIES["fn_8049E1A4"]["r5_outInner"] = _e5.replace("for (j = 0; j < dest->topSortData->req->numEntries; j++) {", "for (i = 0; i < dest->topSortData->req->numEntries; i++) {").replace("DepReqEntry(dest->topSortData->req, j)", "DepReqEntry(dest->topSortData->req, i)")

_e6 = BODIES["fn_8049E1A4"]["r5_iInner"]
_md = "                u32 mask = 1 << out;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n"
if not (_md in _e6):
    pass
BODIES["fn_8049E1A4"]["r6_destFirst"] = _e6.replace(_md, "                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n                u32 mask = 1 << out;\n")
BODIES["fn_8049E1A4"]["r6_noMask"] = _e6.replace(_md, "                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n").replace("(source->outputMask & mask)", "(source->outputMask & (1 << out))")
BODIES["fn_8049E1A4"]["r6_maskAfterI"] = _e6.replace(_md, "                u32 mask;\n                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];\n").replace(
    "for (i = 0; i < dest->topSortData->req->numEntries; i++) {", "for (i = 0, mask = 1 << out; i < dest->topSortData->req->numEntries; i++) {")
BODIES["fn_8049E1A4"]["r6_noMaskJ"] = BODIES["fn_8049E1A4"]["r6_noMask"].replace("        u32 j;\n", "")

# DE44 round 9: the output loop counts with the first loop's counter (a variable with two loops)
def _de44j(order):
    b = _de44top(order)
    b = b.replace("for (out = 0; out < node->numOutputs; out++) {", "for (j = 0; j < node->numOutputs; j++) {")
    b = b.replace("node->outputs[out]", "node->outputs[j]").replace("io.outputs[out]", "io.outputs[j]").replace("1 << out", "1 << j")
    return b.replace("    u32 out;\n", "")

for _k, _o in {
    "de9_a": ("io", "j", "numNodes", "k", "node", "dest", "spec"),
    "de9_b": ("io", "numNodes", "j", "k", "node", "dest", "spec"),
    "de9_c": ("j", "io", "numNodes", "k", "node", "dest", "spec"),
    "de9_d": ("io", "j", "numNodes", "node", "k", "dest", "spec"),
    "de9_e": ("io", "numNodes", "j", "node", "k", "dest", "spec"),
}.items():
    BODIES["fn_8049DE44"][_k] = _de44j(_o + ("out",))

# D934 round 10: the output loop counts with j, the inner loop with k, the input loop with IN
def _d934c(order, inner="k", inp="j"):
    b = _d934(order, other=True)
    b = b.replace("for (out = 0; out < node->numOutputs; out++) {", "for (j = 0; j < node->numOutputs; j++) {")
    b = b.replace("node->outputs[out]", "node->outputs[j]").replace("io.outputs[out]", "io.outputs[j]")
    b = b.replace("node->nodeDef->name, out, spec->name", "node->nodeDef->name, j, spec->name")
    b = b.replace("    u32 out;\n", "")
    if inner != "k":
        b = b.replace("for (k = 0; k < dest->topSortData->req->numEntries; k++) {", "for (%s = 0; %s < dest->topSortData->req->numEntries; %s++) {" % (inner, inner, inner))
        b = b.replace("DepReqEntry(dest->topSortData->req, k)", "DepReqEntry(dest->topSortData->req, %s)" % inner)
    if inp != "j":
        b = b.replace("""        for (j = 0; j < nodeDef->io.numClustersOfInterest; j++) {
            s32 required = nodeDef->io.inputRequirements[j];""", """        for (%s = 0; %s < nodeDef->io.numClustersOfInterest; %s++) {
            s32 required = nodeDef->io.inputRequirements[%s];""" % (inp, inp, inp, inp)).replace("clustersOfInterest[j].clusterDef,\n", "clustersOfInterest[%s].clusterDef,\n" % inp)
    return b

_o10 = ("nodeDef", "numNodes", "node", "j", "out", "k", "dest", "spec", "num")
BODIES["fn_8049D934"]["d10_a"] = _d934c(_o10)
BODIES["fn_8049D934"]["d10_inpK"] = _d934c(_o10, inp="k")
BODIES["fn_8049D934"]["d10_b"] = _d934c(("nodeDef", "numNodes", "node", "j", "num", "k", "dest", "spec"))
BODIES["fn_8049D934"]["d10_c"] = _d934c(("nodeDef", "numNodes", "node", "j", "k", "num", "dest", "spec"))
BODIES["fn_8049D934"]["d10_d"] = _d934c(("nodeDef", "numNodes", "node", "num", "j", "k", "dest", "spec"))
BODIES["fn_8049D934"]["d10_bK"] = _d934c(("nodeDef", "numNodes", "node", "j", "num", "k", "dest", "spec"), inp="k")

def _d934d(order, inp="j"):
    b = _d934c(order, inp=inp)
    old = """            s32 required = nodeDef->io.inputRequirements[%s];
            if (required != 0) {
                if (DepReqAdd(node->topSortData->req, nodeDef->io.clustersOfInterest[%s].clusterDef,
                              required, node->topSortData->numIns, node) == NULL) {""" % (inp, inp)
    if not (old in b):
        pass
    return b.replace(old, """            if (nodeDef->io.inputRequirements[%s] != 0) {
                if (DepReqAdd(node->topSortData->req, nodeDef->io.clustersOfInterest[%s].clusterDef,
                              nodeDef->io.inputRequirements[%s], node->topSortData->numIns, node) == NULL) {""" % (inp, inp, inp))

for _p in _it.permutations(["j", "num", "k"]):
    _o = ("nodeDef", "numNodes", "node") + _p + ("dest", "spec")
    BODIES["fn_8049D934"]["d11_" + "_".join(_p)] = _d934d(_o)
    BODIES["fn_8049D934"]["d11k_" + "_".join(_p)] = _d934d(_o, inp="k")

def _d934e(order, C="j", D="k", E="j"):
    D_ = {"nodeDef": "    RxNodeDefinition *nodeDef;\n", "numNodes": "    u32 numNodes;\n",
          "node": "    RxPipelineNode *node;\n", "j": "    u32 j;\n", "k": "    u32 k;\n",
          "dest": "    RxPipelineNode *dest;\n", "spec": "    RxOutputSpec *spec;\n",
          "num": "    u32 numClusters;\n"}
    return "\n" + "".join(D_[x] for x in order) + r"""
    numNodes = pipeline->numNodes;
    node = &pipeline->nodes[numNodes - 1];
    do {
        nodeDef = node->nodeDef;
        numClusters = nodeDef->io.numClustersOfInterest;
        for (j = 0; j < numClusters; j++) {
            RxClusterDefinition *clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;
            if (clusterDef == NULL) {
                RWERROR(1, (0x1F, node->nodeDef->name));
                return 0x1F;
            }
            for (k = j + 1; k < numClusters; k++) {
                RxClusterDefinition *other = nodeDef->io.clustersOfInterest[k].clusterDef;
                if (clusterDef == other) {
                    RWERROR(1, (0x1E, node->nodeDef->name, other->name));
                    return 0x1E;
                }
            }
        }
        if ((node->topSortData->req = DepReqCreate(fn_8049B9A4(pipeline), node)) == NULL) {
            RWERROR(1, (0x20));
            return 0x20;
        }
        for (C = 0; C < node->numOutputs; C++) {
            if (node->outputs[C] != (u32)-1) {
                dest = &pipeline->nodes[node->outputs[C]];
                spec = &node->nodeDef->io.outputs[C];
                for (D = 0; D < dest->topSortData->req->numEntries; D++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, D);
                    u32 index = fn_8049D4B8(&nodeDef->io, entry->clusterDef);
                    s32 valid = (index == (u32)-1) ? spec->allOtherClusters : spec->outputClusters[index];
                    if (valid == 0) {
                        if (DepReqAdd(node->topSortData->req, entry->clusterDef, entry->required,
                                      node->topSortData->numIns, entry->consumer) == NULL) {
                            RWERROR(1, (0x20));
                            return 0x20;
                        }
                    } else if (entry->required == 1) {
                        if (valid != 1) {
                            RWERROR(1, (0x1D, entry->clusterDef->name, entry->consumer->nodeDef->name,
                                        node->nodeDef->name, C, spec->name));
                            return 0x1D;
                        }
                    } else if (valid == 2) {
                        fn_8049D4FC(pipeline, dest, entry->clusterDef);
                    }
                }
            }
        }
        for (E = 0; E < nodeDef->io.numClustersOfInterest; E++) {
            if (nodeDef->io.inputRequirements[E] != 0) {
                if (DepReqAdd(node->topSortData->req, nodeDef->io.clustersOfInterest[E].clusterDef,
                              nodeDef->io.inputRequirements[E], node->topSortData->numIns, node) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
            }
        }
        node--;
    } while (--numNodes != 0);
    return 0;
""".replace("C = 0; C <", "%s = 0; %s <" % (C, C)).replace("; C++)", "; %s++)" % C).replace("[C]", "[%s]" % C).replace(", C, spec", ", %s, spec" % C).replace(
        "D = 0; D <", "%s = 0; %s <" % (D, D)).replace("; D++)", "; %s++)" % D).replace("req, D)", "req, %s)" % D).replace(
        "E = 0; E <", "%s = 0; %s <" % (E, E)).replace("; E++)", "; %s++)" % E).replace("[E]", "[%s]" % E)

for _p in _it.permutations(["j", "num", "k"]):
    _o = ("nodeDef", "numNodes", "node") + _p + ("dest", "spec")
    for _C in "jk":
        for _D in "jk":
            for _E in "jk":
                BODIES["fn_8049D934"]["d12_%s_%s%s%s" % ("".join(x[0] for x in _p), _C, _D, _E)] = _d934e(_o, _C, _D, _E)

for _p in _it.permutations(["j", "k", "dest", "spec"]):
    _o = ("nodeDef", "numNodes", "node") + _p
    _b = _d934e(_o + ("num",), "j", "k", "j").replace("        numClusters = nodeDef->io.numClustersOfInterest;\n", "").replace(
        "j < numClusters;", "j < nodeDef->io.numClustersOfInterest;").replace("k < numClusters;", "k < nodeDef->io.numClustersOfInterest;").replace("    u32 numClusters;\n", "")
    BODIES["fn_8049D934"]["d13_" + "_".join(x[:2] for x in _p)] = _b

_b12 = BODIES["fn_8049D934"]["d12_jnk_jkj"]
_cdl = "            RxClusterDefinition *clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;\n"
_otl = "                RxClusterDefinition *other = nodeDef->io.clustersOfInterest[k].clusterDef;\n"
if not (_cdl in _b12 and _otl in _b12):
    pass
_lines = ["    RxNodeDefinition *nodeDef;\n", "    u32 numNodes;\n", "    RxPipelineNode *node;\n", "    u32 j;\n",
          "    u32 numClusters;\n", "    u32 k;\n", "    RxPipelineNode *dest;\n", "    RxOutputSpec *spec;\n"]
for _pos in range(0, 9):
    _l = list(_lines)
    _l.insert(_pos, "    RxClusterDefinition *clusterDef;\n")
    _b = _b12.replace("".join(_lines), "".join(_l)).replace(_cdl, "            clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;\n")
    BODIES["fn_8049D934"]["d14_cd%d" % _pos] = _b
    _l2 = list(_lines)
    _l2.insert(_pos, "    RxClusterDefinition *other;\n")
    _b2 = _b12.replace("".join(_lines), "".join(_l2)).replace(_otl, "                other = nodeDef->io.clustersOfInterest[k].clusterDef;\n")
    BODIES["fn_8049D934"]["d14_ot%d" % _pos] = _b2

# fn_8049E54C
SYMBOLS["fn_8049E54C"] = "u32 fn_8049E54C(RxPipeline *pipeline, RxDepGroup *list) {"
XTRA["fn_8049E54C"] = r"""
static inline u32 DepReqCountRequired(RxDepReq *req) {
    u32 count = 0;
    u32 i;
    for (i = 0; i < req->numEntries; i++) {
        RxDepEntry *entry = DepReqEntry(req, i);
        if (entry->required == 1 || entry->required == 2) count++;
    }
    return count;
}
"""

def _e54c(order, countFn=False):
    D = {"numRequired": "    u32 numRequired;\n", "numClusters": "    u32 numClusters;\n",
         "clusters": "    RxPipelineCluster *clusters;\n", "n": "    u32 n;\n", "i": "    u32 i;\n",
         "node": "    RxPipelineNode *node;\n", "top": "    u8 *top;\n", "bottom": "    u8 *bottom;\n",
         "req": "    RxDepReq *req;\n"}
    head = "\n" + "".join(D[x] for x in order) + "\n"
    if countFn:
        first = "    numRequired = DepReqCountRequired(pipeline->nodes->topSortData->req);\n"
    else:
        first = r"""    numRequired = 0;
    req = pipeline->nodes->topSortData->req;
    for (i = 0; i < req->numEntries; i++) {
        RxDepEntry *entry = DepReqEntry(req, i);
        if (entry->required == 1 || entry->required == 2) numRequired++;
    }
"""
    return head + first + r"""    numClusters = DepForEachCluster(list, NULL, NULL);
    top = (u8 *)fn_8049B8BC(0);
    bottom = (u8 *)fn_8049B92C(0);
    memset(bottom, 0, top - bottom);
    pipeline->embeddedPacket = (RxPacket *)fn_8049B92C(
        (pipeline->packetNumClusterSlots - 1) * sizeof(RxCluster) + sizeof(RxPacket));
    pipeline->embeddedPacket->numClusters = pipeline->packetNumClusterSlots;
    pipeline->embeddedPacket->pipeline = pipeline;
    pipeline->embeddedPacketState = 0;
    clusters = NULL;
    DepForEachCluster(list, fn_8049E4F4, &clusters);
    for (n = 0; n < pipeline->numNodes; n++) {
        u32 mask;
        node = &pipeline->nodes[n];
        if (pipeline->packetNumClusterSlots != 0) {
            node->slotClusterRefs = (RxPipelineCluster **)fn_8049B92C(pipeline->packetNumClusterSlots * sizeof(RxPipelineCluster *));
        }
        node->slotsContinue = (u32 *)fn_8049B92C((pipeline->packetNumClusterSlots + 1) * sizeof(u32));
        if (node->nodeDef->io.numClustersOfInterest != 0) {
            node->inputToClusterSlot = (u32 *)fn_8049B92C(node->nodeDef->io.numClustersOfInterest * sizeof(u32));
        }
        if (node->nodeDef->pipelineNodePrivateDataSize != 0) {
            node->privateData = fn_8049B92C((node->nodeDef->pipelineNodePrivateDataSize + 3) & ~3);
        }
        mask = (u32)-1;
        for (i = 0; i < node->topSortData->req->numEntries; i++) {
            RxDepEntry *entry = DepReqEntry(node->topSortData->req, i);
            RxPipelineCluster *cluster = NULL;
            u32 c;
            for (c = 0; c < numClusters; c++) {
                if (clusters[c].clusterRef == entry->clusterDef) {
                    cluster = &clusters[c];
                    break;
                }
            }
            node->slotClusterRefs[entry->slot] = cluster;
            node->slotsContinue[entry->slot + 1] = entry->outputMask;
            mask &= entry->outputMask;
        }
        node->slotsContinue[0] = mask;
        for (i = 0; i < node->nodeDef->io.numClustersOfInterest; i++) {
            u32 slot;
            node->inputToClusterSlot[i] = (u32)-1;
            for (slot = 0; slot < pipeline->packetNumClusterSlots; slot++) {
                if (node->slotClusterRefs[slot] != NULL &&
                    node->slotClusterRefs[slot]->clusterRef == node->nodeDef->io.clustersOfInterest[i].clusterDef) {
                    node->inputToClusterSlot[i] = slot;
                    break;
                }
            }
        }
    }
    if (numRequired != 0) {
        pipeline->inputRequirements =
            (RxPipelineRequiresCluster *)fn_8049B92C(numRequired * sizeof(RxPipelineRequiresCluster));
    }
    {
        RxPipelineNode *first = pipeline->nodes;
        u32 count = 0;
        for (i = 0; i < first->topSortData->req->numEntries; i++) {
            RxDepEntry *entry = DepReqEntry(first->topSortData->req, i);
            if (entry->required == 1 || entry->required == 2) {
                RxPipelineRequiresCluster *required = &pipeline->inputRequirements[count++];
                required->clusterDef = entry->clusterDef;
                required->rqdOrOpt = entry->required;
                required->slotIndex = entry->slot;
            }
        }
        pipeline->numInputRequirements = count;
    }
    fn_8049F5B4(pipeline->inputRequirements, pipeline->numInputRequirements,
                sizeof(RxPipelineRequiresCluster), 0, 0, (u32)-1);
    return 0;
"""

BODIES["fn_8049E54C"] = {}
for _p in _it.permutations(["clusters", "n", "node", "top"]):
    _o = ["numRequired", "numClusters"] + list(_p) + ["i", "bottom", "req"]
    BODIES["fn_8049E54C"]["e5_" + "_".join(x[:2] for x in _p)] = _e54c(_o)
    BODIES["fn_8049E54C"]["e5f_" + "_".join(x[:2] for x in _p)] = _e54c(_o, countFn=True)

XTRA["fn_8049E54C"] += r"""
static inline u32 DepCollectRequired(RxPipeline *pipeline) {
    RxPipelineNode *first = pipeline->nodes;
    u32 count = 0;
    u32 i;
    for (i = 0; i < first->topSortData->req->numEntries; i++) {
        RxDepEntry *entry = DepReqEntry(first->topSortData->req, i);
        if (entry->required == 1 || entry->required == 2) {
            RxPipelineRequiresCluster *required = &pipeline->inputRequirements[count++];
            required->clusterDef = entry->clusterDef;
            required->rqdOrOpt = entry->required;
            required->slotIndex = entry->slot;
        }
    }
    return count;
}

static inline RxPipelineCluster *DepFindClusterE(RxPipelineCluster *clusters, u32 numClusters, RxDepEntry *entry) {
    RxPipelineCluster *cluster = NULL;
    u32 i;
    for (i = 0; i < numClusters; i++) {
        if (clusters[i].clusterRef == entry->clusterDef) {
            cluster = &clusters[i];
            break;
        }
    }
    return cluster;
}
"""
_e6 = _e54c(["numRequired", "numClusters", "clusters", "node", "n", "top", "i", "bottom", "req"], countFn=True)
_last = _e6[_e6.index("    {\n        RxPipelineNode *first = pipeline->nodes;"):_e6.index("    fn_8049F5B4(")]
_e6a = _e6.replace(_last, "    pipeline->numInputRequirements = DepCollectRequired(pipeline);\n")
BODIES["fn_8049E54C"]["e6_A"] = _e6a
_sl_old = """        for (i = 0; i < node->nodeDef->io.numClustersOfInterest; i++) {
            u32 slot;
            node->inputToClusterSlot[i] = (u32)-1;
            for (slot = 0; slot < pipeline->packetNumClusterSlots; slot++) {
                if (node->slotClusterRefs[slot] != NULL &&
                    node->slotClusterRefs[slot]->clusterRef == node->nodeDef->io.clustersOfInterest[i].clusterDef) {
                    node->inputToClusterSlot[i] = slot;
                    break;
                }
            }
        }
"""
if not (_sl_old in _e6a):
    pass
_sl_new = _sl_old.replace("            u32 slot;\n", "").replace("slot", "c")
_e6b = _e6a.replace(_sl_old, _sl_new).replace("            u32 c;\n", "").replace("        u32 mask;\n", "        u32 mask;\n        u32 c;\n")
BODIES["fn_8049E54C"]["e6_B"] = _e6b
_cs_old = """            RxPipelineCluster *cluster = NULL;
            u32 c;
            for (c = 0; c < numClusters; c++) {
                if (clusters[c].clusterRef == entry->clusterDef) {
                    cluster = &clusters[c];
                    break;
                }
            }
            node->slotClusterRefs[entry->slot] = cluster;
"""
if not (_cs_old in _e6a):
    pass
BODIES["fn_8049E54C"]["e6_C"] = _e6a.replace(_cs_old, "            node->slotClusterRefs[entry->slot] = DepFindClusterE(clusters, numClusters, entry);\n")
_e6d = _e6a.replace(_cs_old, "            node->slotClusterRefs[entry->slot] = DepFindClusterE(clusters, numClusters, entry);\n").replace(_sl_old, _sl_new.replace("for (c = 0", "for (c = 0")).replace("        u32 mask;\n", "        u32 mask;\n        u32 c;\n")
BODIES["fn_8049E54C"]["e6_D"] = _e6d

_sl_new = _sl_old.replace("            u32 slot;\n", "").replace("slot = 0", "c = 0").replace("slot < ", "c < ").replace("slot++", "c++").replace("[slot]", "[c]").replace("= slot;", "= c;")
_e6b = _e6a.replace(_sl_old, _sl_new).replace("            u32 c;\n", "").replace("        u32 mask;\n", "        u32 mask;\n        u32 c;\n")
BODIES["fn_8049E54C"]["e6_B"] = _e6b
BODIES["fn_8049E54C"]["e6_B2"] = _e6a.replace(_sl_old, _sl_new).replace("            u32 c;\n", "").replace("    u32 i;\n", "    u32 i;\n    u32 c;\n")
_e6d = _e6a.replace(_cs_old, "            node->slotClusterRefs[entry->slot] = DepFindClusterE(clusters, numClusters, entry);\n").replace(_sl_old, _sl_new).replace("        u32 mask;\n", "        u32 mask;\n        u32 c;\n")
BODIES["fn_8049E54C"]["e6_D"] = _e6d

XTRA["fn_8049E54C"] += r"""
static inline u32 DepReqCountRequired2(RxDepReq *req) {
    u32 i;
    u32 count = 0;
    for (i = 0; i < req->numEntries; i++) {
        RxDepEntry *entry = DepReqEntry(req, i);
        if (entry->required == 1 || entry->required == 2) count++;
    }
    return count;
}

static inline u32 DepNodeCountRequired(RxPipelineNode *node) {
    RxDepReq *req = node->topSortData->req;
    u32 count = 0;
    u32 i;
    for (i = 0; i < req->numEntries; i++) {
        RxDepEntry *entry = DepReqEntry(req, i);
        if (entry->required == 1 || entry->required == 2) count++;
    }
    return count;
}

static inline u32 DepNodeCountRequired2(RxPipelineNode *node) {
    u32 count = 0;
    u32 i;
    for (i = 0; i < node->topSortData->req->numEntries; i++) {
        RxDepEntry *entry = DepReqEntry(node->topSortData->req, i);
        if (entry->required == 1 || entry->required == 2) count++;
    }
    return count;
}

static inline u32 DepCollectRequired2(RxPipeline *pipeline) {
    RxPipelineNode *first = pipeline->nodes;
    u32 i;
    u32 count = 0;
    for (i = 0; i < first->topSortData->req->numEntries; i++) {
        RxDepEntry *entry = DepReqEntry(first->topSortData->req, i);
        if (entry->required == 1 || entry->required == 2) {
            RxPipelineRequiresCluster *required = &pipeline->inputRequirements[count++];
            required->clusterDef = entry->clusterDef;
            required->rqdOrOpt = entry->required;
            required->slotIndex = entry->slot;
        }
    }
    return count;
}
"""
_b6 = BODIES["fn_8049E54C"]["e6_B"]
_cnt = "    numRequired = DepReqCountRequired(pipeline->nodes->topSortData->req);\n"
if not (_cnt in _b6):
    pass
_cl = """            RxDepEntry *entry = DepReqEntry(node->topSortData->req, i);
            RxPipelineCluster *cluster = NULL;
"""
if not (_cl in _b6):
    pass
_b7 = _b6.replace(_cl, """            RxPipelineCluster *cluster = NULL;
            RxDepEntry *entry = DepReqEntry(node->topSortData->req, i);
""")
BODIES["fn_8049E54C"]["e7_clFirst"] = _b7
for _nm, _call in [("c2", "DepReqCountRequired2(pipeline->nodes->topSortData->req)"), ("n1", "DepNodeCountRequired(pipeline->nodes)"),
                   ("n2", "DepNodeCountRequired2(pipeline->nodes)")]:
    BODIES["fn_8049E54C"]["e7_" + _nm] = _b7.replace(_cnt, "    numRequired = %s;\n" % _call)
    BODIES["fn_8049E54C"]["e7_" + _nm + "_col2"] = _b7.replace(_cnt, "    numRequired = %s;\n" % _call).replace("DepCollectRequired(", "DepCollectRequired2(")
BODIES["fn_8049E54C"]["e7_col2"] = _b7.replace("DepCollectRequired(", "DepCollectRequired2(")

XTRA["fn_8049D934"] = r"""
static inline u32 DepCheckClustersA(RxPipelineNode *node, RxNodeDefinition *nodeDef) {
    u32 numClusters = nodeDef->io.numClustersOfInterest;
    u32 j;
    for (j = 0; j < numClusters; j++) {
        RxClusterDefinition *clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;
        u32 k;
        if (clusterDef == NULL) {
            RWERROR(1, (0x1F, node->nodeDef->name));
            return 0x1F;
        }
        for (k = j + 1; k < numClusters; k++) {
            RxClusterDefinition *other = nodeDef->io.clustersOfInterest[k].clusterDef;
            if (clusterDef == other) {
                RWERROR(1, (0x1E, node->nodeDef->name, other->name));
                return 0x1E;
            }
        }
    }
    return 0;
}

static inline u32 DepCheckClustersB(RxPipelineNode *node, RxNodeDefinition *nodeDef) {
    u32 j;
    u32 numClusters = nodeDef->io.numClustersOfInterest;
    for (j = 0; j < numClusters; j++) {
        RxClusterDefinition *clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;
        u32 k;
        if (clusterDef == NULL) {
            RWERROR(1, (0x1F, node->nodeDef->name));
            return 0x1F;
        }
        for (k = j + 1; k < numClusters; k++) {
            RxClusterDefinition *other = nodeDef->io.clustersOfInterest[k].clusterDef;
            if (clusterDef == other) {
                RWERROR(1, (0x1E, node->nodeDef->name, other->name));
                return 0x1E;
            }
        }
    }
    return 0;
}
"""
_b12 = BODIES["fn_8049D934"]["d12_jnk_jkj"]
_val = _b12[_b12.index("        numClusters = nodeDef->io.numClustersOfInterest;\n"):_b12.index("        if ((node->topSortData->req = DepReqCreate(")]
for _nm in "AB":
    for _f in ("res", "direct"):
        if _f == "res":
            _call = "        {\n            u32 result = DepCheckClusters%s(node, nodeDef);\n            if (result != 0) return result;\n        }\n" % _nm
        else:
            _call = "        if ((k = DepCheckClusters%s(node, nodeDef)) != 0) return k;\n" % _nm
        BODIES["fn_8049D934"]["d15_%s_%s" % (_nm, _f)] = _b12.replace(_val, _call).replace("    u32 numClusters;\n", "")

_hdr12 = "    RxNodeDefinition *nodeDef;\n    u32 numNodes;\n    RxPipelineNode *node;\n    u32 j;\n    u32 numClusters;\n    u32 k;\n    RxPipelineNode *dest;\n    RxOutputSpec *spec;\n"
if not (_hdr12 in _b12):
    pass
_do = "    do {\n        nodeDef = node->nodeDef;\n"
if not (_do in _b12):
    pass
for _nm, _top, _blk in [
        ("blk_jnk", "    RxNodeDefinition *nodeDef;\n    u32 numNodes;\n    RxPipelineNode *node;\n    RxPipelineNode *dest;\n    RxOutputSpec *spec;\n",
         "        u32 j;\n        u32 numClusters;\n        u32 k;\n"),
        ("blk_all", "    RxNodeDefinition *nodeDef;\n    u32 numNodes;\n    RxPipelineNode *node;\n",
         "        u32 j;\n        u32 numClusters;\n        u32 k;\n        RxPipelineNode *dest;\n        RxOutputSpec *spec;\n"),
        ("blk_nd", "    u32 numNodes;\n    RxPipelineNode *node;\n",
         "        RxNodeDefinition *nodeDef;\n        u32 j;\n        u32 numClusters;\n        u32 k;\n        RxPipelineNode *dest;\n        RxOutputSpec *spec;\n"),
        ("blk_nj", "    RxNodeDefinition *nodeDef;\n    u32 numNodes;\n    RxPipelineNode *node;\n    u32 k;\n    RxPipelineNode *dest;\n    RxOutputSpec *spec;\n",
         "        u32 j;\n        u32 numClusters;\n"),
        ("blk_n", "    RxNodeDefinition *nodeDef;\n    u32 numNodes;\n    RxPipelineNode *node;\n    u32 j;\n    u32 k;\n    RxPipelineNode *dest;\n    RxOutputSpec *spec;\n",
         "        u32 numClusters;\n"),
]:
    BODIES["fn_8049D934"]["d16_" + _nm] = _b12.replace(_hdr12, _top).replace(_do, "    do {\n" + _blk + "        nodeDef = node->nodeDef;\n")

# D934 round 17 (after the Im3D lesson): const on the pointers of the validation loop
_d = _body_cur = None
_srcD = open(__file__.replace("probes", "src").replace("RenderWare_RxDependencyChase.py", "RenderWare/RxDependencyChase.c"), encoding="utf-8").read().replace("\r\n", "\n")
_aD = _srcD.index(SYMBOLS["fn_8049D934"])
_iD = _srcD.index("{", _aD + len(SYMBOLS["fn_8049D934"]) - 1)
_dd = 0
for _kD in range(_iD, len(_srcD)):
    if _srcD[_kD] == "{": _dd += 1
    elif _srcD[_kD] == "}":
        _dd -= 1
        if _dd == 0: break
_BD = _srcD[_iD + 1:_kD]
XTRA["fn_8049D934"] = ""
BODIES["fn_8049D934"] = {
    "c17_ndConst": _BD.replace("    RxNodeDefinition *nodeDef;\n", "    const RxNodeDefinition *nodeDef;\n"),
    "c17_cdConst": _BD.replace("            RxClusterDefinition *clusterDef = ", "            const RxClusterDefinition *clusterDef = ").replace("                RxClusterDefinition *other = ", "                const RxClusterDefinition *other = "),
    "c17_both": _BD.replace("    RxNodeDefinition *nodeDef;\n", "    const RxNodeDefinition *nodeDef;\n").replace("            RxClusterDefinition *clusterDef = ", "            const RxClusterDefinition *clusterDef = ").replace("                RxClusterDefinition *other = ", "                const RxClusterDefinition *other = "),
    "c17_refPtr": _BD.replace("            RxClusterDefinition *clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;\n", "            RxClusterRef *ref = &nodeDef->io.clustersOfInterest[j];\n            RxClusterDefinition *clusterDef = ref->clusterDef;\n"),
}
