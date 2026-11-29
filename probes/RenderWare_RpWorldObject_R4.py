"""RenderWare/RpWorldObject.c round 4 (wave 42): fn_804612A8 typed, the light's sync callback (ties a
positioned light again to every world sector the box around its radius overlaps)."""
import os

_src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src",
                         "RenderWare", "RpWorldObject.c"), encoding="utf-8").read()
_a = _src.index("void *fn_804612A8(u8 *object) {\n")
_b = _src.index("\n}}}}}}\n", _a) + 8
OLD = _src[_a:_b]

TYPES = """/* The world extension of atomics and lights: the world they are in and the object's own sync
 * callback, which the module's callback calls first. */
typedef struct rpWorldObjExt {
    RpWorld *world;                                   /* 0x00 */
    RwObjectHasFrame *(*sync)(RwObjectHasFrame *object); /* 0x04 */
} rpWorldObjExt;

"""

BODY = """/* The sync callback of lights: after the light's own one, a positioned light in a world is tied
 * again to every world sector the box around its radius overlaps. */
RpLight *fn_804612A8(RpLight *light) {
    RpSector *stack[64];
    RwV3d inf;
    RwV3d sup;
    rpWorldObjExt *ext = (rpWorldObjExt *)((u8 *)light + lbl_805F1514);
    if (ext->sync(&light->object) != NULL) {
        RpWorld *world;
        void *frame;
        if (light->object.object.subType < 0x80) {
            return light;
        }
        world = ext->world;
        frame = light->object.object.parent;
        if (world != NULL && frame != NULL) {
            RpSector *sector;
            s32 depth = 0;
            f32 radius = light->radius;
            RwLLLink *end = &light->WorldSectorsInLight.link;
            RwLLLink *cur = light->WorldSectorsInLight.link.next;
            while (cur != end) {
                RpLightTie *tie = (RpLightTie *)((u8 *)cur - 12);
                cur = cur->next;
                rwLinkListRemoveLLLink(&tie->WorldSectorInLight);
                rwLinkListRemoveLLLink(&tie->lightInWorldSector);
                RwFreeListFree(RPWORLDOBJGLOBAL(lightTieFreeList), tie);
            }
            inf = ((RwMatrix *)RwFrameGetLTM(frame))->pos;
            sup = ((RwMatrix *)RwFrameGetLTM(frame))->pos;
%s
            sector = world->rootSector;
            do {
                if (sector->type < 0) {
                    RpLightTie *tie =
                        (RpLightTie *)RwFreeListAlloc(RPWORLDOBJGLOBAL(lightTieFreeList), 0x30507);
                    tie->sect = (RpWorldSector *)sector;
                    tie->light = light;
                    rwLinkListAddLLLink(&((RpWorldSector *)sector)->lightsInWorldSector,
                                        &tie->lightInWorldSector);
                    rwLinkListAddLLLink(&light->WorldSectorsInLight, &tie->WorldSectorInLight);
                    sector = stack[depth--];
                } else {
                    RpPlaneSector *plane = (RpPlaneSector *)sector;
                    if (*(f32 *)((u8 *)&inf + plane->type) < plane->leftValue) {
                        sector = plane->leftSubTree;
                        if (plane->rightValue < *(f32 *)((u8 *)&sup + plane->type)) {
                            depth++;
                            stack[depth] = plane->rightSubTree;
                        }
                    } else if (plane->rightValue < *(f32 *)((u8 *)&sup + plane->type)) {
                        sector = plane->rightSubTree;
                    } else {
                        sector = stack[depth--];
                    }
                }
            } while (depth >= 0);
        }
        return light;
    }
    RWERROR((0x80000016));
    return light;
}
"""
ADJ = """            inf.x -= radius;
            inf.y -= radius;
            inf.z -= radius;
            sup.x += radius;
            sup.y += radius;
            sup.z += radius;"""
DECLS = [("void *fn_804612A8(u8 *object);\n", "RpLight *fn_804612A8(RpLight *light);\n"),
         ("void *RwFrameGetLTM(void *);\n", "void *RwFrameGetLTM(void *);\n" + TYPES)]
B1 = BODY % ADJ
REPL = {
    "ltm_twice": DECLS + [(OLD, B1)],
    "ltm_ptr": DECLS + [(OLD, B1.replace("""            inf = ((RwMatrix *)RwFrameGetLTM(frame))->pos;
            sup = ((RwMatrix *)RwFrameGetLTM(frame))->pos;
""", """            {
                const RwV3d *pos = &((RwMatrix *)RwFrameGetLTM(frame))->pos;
                inf = *pos;
                sup = *pos;
            }
"""))],
    "ltm_chain": DECLS + [(OLD, B1.replace("""            inf = ((RwMatrix *)RwFrameGetLTM(frame))->pos;
            sup = ((RwMatrix *)RwFrameGetLTM(frame))->pos;
""", """            sup = inf = ((RwMatrix *)RwFrameGetLTM(frame))->pos;
"""))],
}
SCORE = ["fn_804612A8", "fn_80461548"]

# Round 4b: the type test signed, the box order, and the light as a local made from the object.
LTMP = """            {
                const RwV3d *pos = &((RwMatrix *)RwFrameGetLTM(frame))->pos;
                inf = *pos;
                sup = *pos;
            }
"""
B2 = BODY.replace("""            inf = ((RwMatrix *)RwFrameGetLTM(frame))->pos;
            sup = ((RwMatrix *)RwFrameGetLTM(frame))->pos;
""", LTMP).replace("        if (light->object.object.subType < 0x80) {",
                   "        if ((s32)light->object.object.subType < 0x80) {")
ADJS = {
    "a1": ADJ,
    "a2": """            sup.x += radius;
            sup.y += radius;
            sup.z += radius;
            inf.x -= radius;
            inf.y -= radius;
            inf.z -= radius;""",
    "a3": """            inf.x -= radius;
            sup.x += radius;
            inf.y -= radius;
            sup.y += radius;
            inf.z -= radius;
            sup.z += radius;""",
    "a4": """            sup.x += radius;
            inf.x -= radius;
            sup.y += radius;
            inf.y -= radius;
            sup.z += radius;
            inf.z -= radius;""",
}
for an, at in ADJS.items():
    REPL["s_" + an] = DECLS + [(OLD, B2 % at)]
    # light as a local made from the callback's object
    b3 = (B2 % at).replace("RpLight *fn_804612A8(RpLight *light) {\n    RpSector *stack[64];\n",
                            "RwObjectHasFrame *fn_804612A8(RwObjectHasFrame *object) {\n    RpSector *stack[64];\n").replace(
        "    rpWorldObjExt *ext = (rpWorldObjExt *)((u8 *)light + lbl_805F1514);\n    if (ext->sync(&light->object) != NULL) {\n",
        "    RpLight *light = (RpLight *)object;\n    rpWorldObjExt *ext = (rpWorldObjExt *)((u8 *)light + lbl_805F1514);\n    if (ext->sync(object) != NULL) {\n").replace(
        "        return light;\n    }\n    RWERROR((0x80000016));\n    return light;\n}\n",
        "        return object;\n    }\n    RWERROR((0x80000016));\n    return object;\n}\n").replace(
        "            return light;\n        }\n        world = ext->world;", "            return object;\n        }\n        world = ext->world;")
    REPL["o_" + an] = [("void *fn_804612A8(u8 *object);\n", "RwObjectHasFrame *fn_804612A8(RwObjectHasFrame *object);\n"),
                       DECLS[1], (OLD, b3)]

# Round 4c: all locals declared at the top, in retail's saved-register order.
def top(order, objparam=True):
    decl = {
        "world": "    RpWorld *world;\n",
        "frame": "    void *frame;\n",
        "sector": "    RpSector *sector;\n",
        "depth": "    s32 depth;\n",
        "light": "    RpLight *light;\n",
        "end": "    RwLLLink *end;\n",
        "cur": "    RwLLLink *cur;\n",
        "ext": "    rpWorldObjExt *ext;\n",
        "radius": "    f32 radius;\n",
    }
    head = ("RwObjectHasFrame *fn_804612A8(RwObjectHasFrame *object) {\n" if objparam else
            "RpLight *fn_804612A8(RpLight *light) {\n")
    body = head + "    RpSector *stack[64];\n    RwV3d inf;\n    RwV3d sup;\n"
    for o in order:
        if o == "light" and not objparam:
            continue
        body += decl[o]
    ret = "object" if objparam else "light"
    if objparam:
        body += "    light = (RpLight *)object;\n"
    body += """    ext = (rpWorldObjExt *)((u8 *)light + lbl_805F1514);
    if (ext->sync(&light->object) != NULL) {
        if ((s32)light->object.object.subType < 0x80) {
            return %s;
        }
        world = ext->world;
        frame = light->object.object.parent;
        if (world != NULL && frame != NULL) {
            depth = 0;
            radius = light->radius;
            end = &light->WorldSectorsInLight.link;
            cur = light->WorldSectorsInLight.link.next;
            while (cur != end) {
                RpLightTie *tie = (RpLightTie *)((u8 *)cur - 12);
                cur = cur->next;
                rwLinkListRemoveLLLink(&tie->WorldSectorInLight);
                rwLinkListRemoveLLLink(&tie->lightInWorldSector);
                RwFreeListFree(RPWORLDOBJGLOBAL(lightTieFreeList), tie);
            }
""" % ret
    rest = (B2 % ADJS["a2"])
    i = rest.index(LTMP)
    j = rest.index("        return light;\n    }\n    RWERROR")
    body += rest[i:j] + "        return %s;\n    }\n    RWERROR((0x80000016));\n    return %s;\n}\n" % (ret, ret)
    return body

ORDERS = {
    "t1": ["world", "frame", "depth", "light", "end", "cur", "ext", "sector", "radius"],
    "t2": ["world", "sector", "depth", "light", "end", "ext", "frame", "cur", "radius"],
    "t3": ["world", "frame", "sector", "depth", "light", "end", "ext", "cur", "radius"],
    "t4": ["ext", "world", "frame", "sector", "depth", "light", "end", "cur", "radius"],
    "t5": ["light", "ext", "world", "frame", "sector", "depth", "end", "cur", "radius"],
}
for on, ol in ORDERS.items():
    REPL["o_" + on] = [("void *fn_804612A8(u8 *object);\n", "RwObjectHasFrame *fn_804612A8(RwObjectHasFrame *object);\n"),
                       DECLS[1], (OLD, top(ol))]
    REPL["p_" + on] = DECLS + [(OLD, top(ol, False))]

# Round 4d: the re-tie as a static helper that retail expands.
HELPER = """/* Ties a light again to every world sector that the box around its radius overlaps. */
static void LightTieToSectors(RpWorld *world, RpLight *light, void *frame) {
    RpSector *stack[64];
    RwV3d inf;
    RwV3d sup;
    RpSector *sector;
    s32 depth = 0;
    f32 radius = light->radius;
    RwLLLink *end = &light->WorldSectorsInLight.link;
    RwLLLink *cur = light->WorldSectorsInLight.link.next;
    while (cur != end) {
        RpLightTie *tie = (RpLightTie *)((u8 *)cur - 12);
        cur = cur->next;
        rwLinkListRemoveLLLink(&tie->WorldSectorInLight);
        rwLinkListRemoveLLLink(&tie->lightInWorldSector);
        RwFreeListFree(RPWORLDOBJGLOBAL(lightTieFreeList), tie);
    }
"""
_r = B2 % ADJS["a2"]
_i = _r.index(LTMP)
_j = _r.index("            } while (depth >= 0);\n") + len("            } while (depth >= 0);\n")
WALKTXT = _r[_i:_j]
# dedent by 4
WALKTXT = "\n".join(l[4:] if l.startswith("    ") else l for l in WALKTXT.split("\n"))
HELPER += WALKTXT + "}\n\n"
CALLER = {
    "h_param": """/* The sync callback of lights. */
RpLight *fn_804612A8(RpLight *light) {
    rpWorldObjExt *ext = (rpWorldObjExt *)((u8 *)light + lbl_805F1514);
    if (ext->sync(&light->object) != NULL) {
        RpWorld *world;
        void *frame;
        if ((s32)light->object.object.subType < 0x80) {
            return light;
        }
        world = ext->world;
        frame = light->object.object.parent;
        if (world != NULL && frame != NULL) {
            LightTieToSectors(world, light, frame);
        }
        return light;
    }
    RWERROR((0x80000016));
    return light;
}
""",
}
for cn, ct in CALLER.items():
    REPL[cn] = DECLS + [(OLD, HELPER + ct)]
    REPL[cn + "_inl"] = DECLS + [(OLD, HELPER.replace("static void LightTieToSectors", "static inline void LightTieToSectors") + ct)]

# Round 4e: one return at the end, the error in an else branch.
_S = B2 % ADJS["a2"]
_E = _S.replace("""            } while (depth >= 0);
        }
        return light;
    }
    RWERROR((0x80000016));
    return light;
}
""", """            } while (depth >= 0);
        }
    } else {
        RWERROR((0x80000016));
    }
    return light;
}
""")
REPL["e_a2"] = DECLS + [(OLD, _E)]
REPL["e_a2_obj"] = [("void *fn_804612A8(u8 *object);\n", "RwObjectHasFrame *fn_804612A8(RwObjectHasFrame *object);\n"), DECLS[1],
                    (OLD, _E.replace("RpLight *fn_804612A8(RpLight *light) {\n    RpSector *stack[64];\n    RwV3d inf;\n    RwV3d sup;\n",
                                     "RwObjectHasFrame *fn_804612A8(RwObjectHasFrame *object) {\n    RpSector *stack[64];\n    RwV3d inf;\n    RwV3d sup;\n    RpLight *light = (RpLight *)object;\n").replace(
                        "            return light;\n        }\n        world", "            return object;\n        }\n        world").replace(
                        "    }\n    return light;\n}\n", "    }\n    return object;\n}\n"))]

# Round 4f: the extension through a macro (a compiler temporary) instead of a named local.
_M = _E.replace("    rpWorldObjExt *ext = (rpWorldObjExt *)((u8 *)light + lbl_805F1514);\n", "").replace(
    "ext->sync(", "LIGHTEXT(light)->sync(").replace("world = ext->world;", "world = LIGHTEXT(light)->world;")
_MD = ("void *RwFrameGetLTM(void *);\n", "void *RwFrameGetLTM(void *);\n" + TYPES +
       "#define LIGHTEXT(light) ((rpWorldObjExt *)((u8 *)(light) + lbl_805F1514))\n\n")
REPL["m_a2"] = [DECLS[0], _MD, (OLD, _M)]
# and with the locals world/frame declared at the top of the function
_M2 = _M.replace("""    if (LIGHTEXT(light)->sync(&light->object) != NULL) {
        RpWorld *world;
        void *frame;
""", """    RpWorld *world;
    void *frame;
    if (LIGHTEXT(light)->sync(&light->object) != NULL) {
""")
REPL["m_a2_top"] = [DECLS[0], _MD, (OLD, _M2)]

# Round 4g: a const local copy of the callback's object (not merged back into the parameter).
def cvar(order):
    d = {
        "world": "    RpWorld *world;\n",
        "frame": "    void *frame;\n",
        "sector": "    RpSector *sector;\n",
        "depth": "    s32 depth;\n",
        "light": "    RpLight *const light = (RpLight *)object;\n",
        "end": "    RwLLLink *end;\n",
        "cur": "    RwLLLink *cur;\n",
        "ext": "    rpWorldObjExt *ext;\n",
        "radius": "    f32 radius;\n",
    }
    b = "RwObjectHasFrame *fn_804612A8(RwObjectHasFrame *object) {\n    RpSector *stack[64];\n    RwV3d inf;\n    RwV3d sup;\n"
    for o in order:
        b += d[o]
    b += """    ext = (rpWorldObjExt *)((u8 *)light + lbl_805F1514);
    if (ext->sync(object) != NULL) {
        if ((s32)light->object.object.subType < 0x80) {
            return object;
        }
        world = ext->world;
        frame = light->object.object.parent;
        if (world != NULL && frame != NULL) {
            depth = 0;
            radius = light->radius;
            end = &light->WorldSectorsInLight.link;
            cur = light->WorldSectorsInLight.link.next;
            while (cur != end) {
                RpLightTie *tie = (RpLightTie *)((u8 *)cur - 12);
                cur = cur->next;
                rwLinkListRemoveLLLink(&tie->WorldSectorInLight);
                rwLinkListRemoveLLLink(&tie->lightInWorldSector);
                RwFreeListFree(RPWORLDOBJGLOBAL(lightTieFreeList), tie);
            }
"""
    i = _E.index(LTMP)
    j = _E.index("            } while (depth >= 0);\n") + len("            } while (depth >= 0);\n")
    b += _E[i:j] + """        }
    } else {
        RWERROR((0x80000016));
    }
    return object;
}
"""
    return b
CORD = {
    "c1": ["world", "frame", "sector", "depth", "light", "end", "cur", "ext", "radius"],
    "c2": ["world", "frame", "depth", "light", "end", "ext", "cur", "sector", "radius"],
    "c3": ["world", "sector", "frame", "depth", "light", "end", "ext", "cur", "radius"],
    "c4": ["light", "world", "frame", "sector", "depth", "end", "ext", "cur", "radius"],
}
for cn, co in CORD.items():
    REPL["k_" + cn] = [("void *fn_804612A8(u8 *object);\n", "RwObjectHasFrame *fn_804612A8(RwObjectHasFrame *object);\n"),
                       DECLS[1], (OLD, cvar(co))]
