"""RenderWare/RpWorldObject.c round 2 (wave 42): the world API functions typed, with the link-list
macros: RpWorldRemoveAtomic (fn_8046221C), RpWorldAddClump (fn_804622FC), RpWorldRemoveClump
(fn_804623EC) and RpWorldAddLight (fn_80462578)."""
import os
import re

_src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src",
                         "RenderWare", "RpWorldObject.c"), encoding="utf-8").read()


def func(name):
    """The whole definition of a function of the file (up to the next top-level definition)."""
    m = re.search(r"^[^\n]*\b" + name + r"\([^;{]*\{\n", _src, re.M)
    end = _src.index("\n}\n", m.start())
    # drafts close their extra scopes on the last line ("}}" / "}}}")
    return _src[m.start():end + 3]


REMOVE_ATOMIC = {
    "ra_first_end": """RpWorld *fn_8046221C(RpWorld *world, RpAtomic *atomic) {
    RwLLLink *cur;
    RwLLLink *end;
    if (atomic->repEntry != NULL) {
        fn_8048071C((u32)atomic->repEntry);
    }
    cur = atomic->llWorldSectorsInAtomic.link.next;
    end = &atomic->llWorldSectorsInAtomic.link;
    while (cur != end) {
        RpTie *tie = (RpTie *)((u8 *)cur - 12);
        cur = cur->next;
        if (tie->apAtom != NULL && tie->worldSector != NULL) {
            rwLinkListRemoveLLLink(&tie->lWorldSectorInAtomic);
            rwLinkListRemoveLLLink(&tie->lAtomicInWorldSector);
            RwFreeListFree(RPWORLDOBJGLOBAL(atomicTieFreeList), tie);
        }
    }
    ATOMICWORLD(atomic) = NULL;
    return world;
}
""",
    "ra_end_cond": """RpWorld *fn_8046221C(RpWorld *world, RpAtomic *atomic) {
    RwLLLink *cur;
    if (atomic->repEntry != NULL) {
        fn_8048071C((u32)atomic->repEntry);
    }
    cur = atomic->llWorldSectorsInAtomic.link.next;
    while (cur != &atomic->llWorldSectorsInAtomic.link) {
        RpTie *tie = (RpTie *)((u8 *)cur - 12);
        cur = cur->next;
        if (tie->apAtom != NULL && tie->worldSector != NULL) {
            rwLinkListRemoveLLLink(&tie->lWorldSectorInAtomic);
            rwLinkListRemoveLLLink(&tie->lAtomicInWorldSector);
            RwFreeListFree(RPWORLDOBJGLOBAL(atomicTieFreeList), tie);
        }
    }
    ATOMICWORLD(atomic) = NULL;
    return world;
}
""",
    "ra_decl_init": """RpWorld *fn_8046221C(RpWorld *world, RpAtomic *atomic) {
    if (atomic->repEntry != NULL) {
        fn_8048071C((u32)atomic->repEntry);
    }
    {
        RwLLLink *cur = atomic->llWorldSectorsInAtomic.link.next;
        RwLLLink *end = &atomic->llWorldSectorsInAtomic.link;
        while (cur != end) {
            RpTie *tie = (RpTie *)((u8 *)cur - 12);
            cur = cur->next;
            if (tie->apAtom != NULL && tie->worldSector != NULL) {
                rwLinkListRemoveLLLink(&tie->lWorldSectorInAtomic);
                rwLinkListRemoveLLLink(&tie->lAtomicInWorldSector);
                RwFreeListFree(RPWORLDOBJGLOBAL(atomicTieFreeList), tie);
            }
        }
    }
    ATOMICWORLD(atomic) = NULL;
    return world;
}
""",
    "ra_list_ptr": """RpWorld *fn_8046221C(RpWorld *world, RpAtomic *atomic) {
    RwLinkList *list;
    RwLLLink *cur;
    if (atomic->repEntry != NULL) {
        fn_8048071C((u32)atomic->repEntry);
    }
    list = &atomic->llWorldSectorsInAtomic;
    cur = list->link.next;
    while (cur != &list->link) {
        RpTie *tie = (RpTie *)((u8 *)cur - 12);
        cur = cur->next;
        if (tie->apAtom != NULL && tie->worldSector != NULL) {
            rwLinkListRemoveLLLink(&tie->lWorldSectorInAtomic);
            rwLinkListRemoveLLLink(&tie->lAtomicInWorldSector);
            RwFreeListFree(RPWORLDOBJGLOBAL(atomicTieFreeList), tie);
        }
    }
    ATOMICWORLD(atomic) = NULL;
    return world;
}
""",
}

ADD_LIGHT = """RpWorld *fn_80462578(RpWorld *world, RpLight *light) {
    LIGHTWORLD(light) = world;
    if (light->object.object.subType < 0x80) {
        rwLinkListAddLLLink(&world->directionalLightList, &light->inWorld);
    } else {
        void *frame = light->object.object.parent;
        if (frame != NULL) {
            fn_8048722C((u32)frame);
        }
        rwLinkListAddLLLink(&world->lightList, &light->inWorld);
    }
    return world;
}
"""

REMOVE_CLUMP = """RpWorld *fn_804623EC(RpWorld *world, rpWorldObjClump *clump) {
    if (CLUMPWORLDEXT(clump)->world != NULL) {
        CLUMPWORLDEXT(clump)->world->numClumpsInWorld--;
        if (CLUMPWORLDEXT(clump)->world->currentClumpLink == &clump->inWorldLink) {
            CLUMPWORLDEXT(clump)->world->currentClumpLink = clump->inWorldLink.next;
        }
        rwLinkListRemoveLLLink(&clump->inWorldLink);
        fn_80456C54(clump, (void *)fn_80461A00, world);
        fn_80456D54(clump, (void *)fn_80461A88, world);
        fn_80456CD0(clump, (void *)fn_80461B10, world);
        CLUMPWORLDEXT(clump)->world = NULL;
        return world;
    }
    RWERROR((4));
    return NULL;
}
"""

ADD_CLUMP = """RpWorld *fn_804622FC(RpWorld *world, rpWorldObjClump *clump) {
    rpClumpWorldExt *ext = CLUMPWORLDEXT(clump);
    void *frame = clump->object.parent;
    rwLinkListAddLLLink(&world->clumpList, &clump->inWorldLink);
    world->numClumpsInWorld++;
    ext->world = world;
    fn_80456C54(clump, (void *)fn_804619C8, world);
    fn_80456D54(clump, (void *)fn_80461A50, world);
    fn_80456CD0(clump, (void *)fn_80461AD8, world);
    if (frame != NULL) {
        fn_8047E990((u32)frame + 0x10, 0);
        fn_8048722C((u32)frame);
    }
    ext->frame = RPWORLDOBJGLOBAL(frame);
    return world;
}
"""

LOOP = """        RpTie *tie = (RpTie *)((u8 *)cur - 12);
        cur = cur->next;
        if (tie->apAtom != NULL && tie->worldSector != NULL) {
            rwLinkListRemoveLLLink(&tie->lWorldSectorInAtomic);
            rwLinkListRemoveLLLink(&tie->lAtomicInWorldSector);
            RwFreeListFree(RPWORLDOBJGLOBAL(atomicTieFreeList), tie);
        }
    }
    *atomicWorld = NULL;
    return world;
}
"""
HEADA = """RpWorld *fn_8046221C(RpWorld *world, RpAtomic *atomic) {
    RpWorld **atomicWorld = &ATOMICWORLD(atomic);
"""
REPAIR = """    if (atomic->repEntry != NULL) {
        fn_8048071C((u32)atomic->repEntry);
    }
"""
REMOVE_ATOMIC.update({
    "pa_first_end": HEADA + """    RwLLLink *cur;
    RwLLLink *end;
""" + REPAIR + """    cur = atomic->llWorldSectorsInAtomic.link.next;
    end = &atomic->llWorldSectorsInAtomic.link;
    while (cur != end) {
""" + LOOP,
    "pa_end_first": HEADA + """    RwLLLink *cur;
    RwLLLink *end;
""" + REPAIR + """    end = &atomic->llWorldSectorsInAtomic.link;
    cur = atomic->llWorldSectorsInAtomic.link.next;
    while (cur != end) {
""" + LOOP,
    "pa_cond": HEADA + """    RwLLLink *cur;
""" + REPAIR + """    cur = atomic->llWorldSectorsInAtomic.link.next;
    while (cur != &atomic->llWorldSectorsInAtomic.link) {
""" + LOOP,
    "pa_block": HEADA + REPAIR + """    {
    RwLLLink *cur = atomic->llWorldSectorsInAtomic.link.next;
    RwLLLink *end = &atomic->llWorldSectorsInAtomic.link;
    while (cur != end) {
""" + LOOP.replace("    return world;\n}\n", "    return world;\n}}\n"),
    "pa_block_end_first": HEADA + REPAIR + """    {
    RwLLLink *end = &atomic->llWorldSectorsInAtomic.link;
    RwLLLink *cur = atomic->llWorldSectorsInAtomic.link.next;
    while (cur != end) {
""" + LOOP.replace("    return world;\n}\n", "    return world;\n}}\n"),
    "pa_list": HEADA + """    RwLinkList *list;
    RwLLLink *cur;
""" + REPAIR + """    list = &atomic->llWorldSectorsInAtomic;
    cur = list->link.next;
    while (cur != &list->link) {
""" + LOOP,
})
REMOVE_CLUMP = """RpWorld *fn_804623EC(RpWorld *world, rpWorldObjClump *clump) {
    rpClumpWorldExt *ext = CLUMPWORLDEXT(clump);
    if (ext->world != NULL) {
        ext->world->numClumpsInWorld--;
        if (ext->world->currentClumpLink == &clump->inWorldLink) {
            ext->world->currentClumpLink = clump->inWorldLink.next;
        }
        rwLinkListRemoveLLLink(&clump->inWorldLink);
        fn_80456C54(clump, (void *)fn_80461A00, world);
        fn_80456D54(clump, (void *)fn_80461A88, world);
        fn_80456CD0(clump, (void *)fn_80461B10, world);
        ext->world = NULL;
        return world;
    }
    RWERROR((4));
    return NULL;
}
"""

DECLS = [
    ("void *fn_8046221C(void *stream, void *object_);\n", "RpWorld *fn_8046221C(RpWorld *world, RpAtomic *atomic);\n"),
    ("void *fn_804622FC(void *stream, void *object_);\n", "RpWorld *fn_804622FC(RpWorld *world, rpWorldObjClump *clump);\n"),
    ("void *fn_804623EC(void *stream, void *object_);\n", "RpWorld *fn_804623EC(RpWorld *world, rpWorldObjClump *clump);\n"),
    ("void *fn_80462578(u32 stream, u32 object);\n", "RpWorld *fn_80462578(RpWorld *world, RpLight *light);\n"),
    ("        fn_80462578((u32)resource, (u32)object);", "        fn_80462578(resource, object);"),
    ("        fn_8046221C(entry, object);", "        fn_8046221C(entry, (RpAtomic *)object);"),
    ("    fn_80462578(second, first);", "    fn_80462578((RpWorld *)second, (RpLight *)first);"),
]
REPL = {}
for n, t in REMOVE_ATOMIC.items():
    REPL[n] = DECLS + [(func("fn_8046221C"), t), (func("fn_80462578"), ADD_LIGHT),
                       (func("fn_804623EC"), REMOVE_CLUMP), (func("fn_804622FC"), ADD_CLUMP)]
SCORE = ["fn_8046221C", "fn_804622FC", "fn_804623EC", "fn_80462578", "fn_80461260", "fn_80461570", "fn_80461A00", "fn_80461A50"]

# Round 2b: RpWorldRemoveClump's comparison with the link first, with RemoveAtomic's best shape.
_RC = {
    "rc_linkfirst": REMOVE_CLUMP.replace(
        "        if (ext->world->currentClumpLink == &clump->inWorldLink) {",
        "        if (&clump->inWorldLink == ext->world->currentClumpLink) {"),
    "rc_linkfirst_dec": REMOVE_CLUMP.replace(
        "        if (ext->world->currentClumpLink == &clump->inWorldLink) {",
        "        if (&clump->inWorldLink == ext->world->currentClumpLink) {").replace(
        "        ext->world->numClumpsInWorld--;", "        ext->world->numClumpsInWorld -= 1;"),
    "rc_macro_linkfirst": REMOVE_CLUMP.replace("ext->", "CLUMPWORLDEXT(clump)->").replace(
        "    rpClumpWorldExt *ext = CLUMPWORLDEXT(clump);\n", "").replace(
        "        if (CLUMPWORLDEXT(clump)->world->currentClumpLink == &clump->inWorldLink) {",
        "        if (&clump->inWorldLink == CLUMPWORLDEXT(clump)->world->currentClumpLink) {"),
}
for n, t in _RC.items():
    REPL[n] = DECLS + [(func("fn_8046221C"), REMOVE_ATOMIC["pa_block_end_first"]),
                       (func("fn_80462578"), ADD_LIGHT), (func("fn_804623EC"), t),
                       (func("fn_804622FC"), ADD_CLUMP)]
