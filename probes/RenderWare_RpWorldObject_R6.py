r'''RenderWare/RpWorldObject.c round 6 (wave 42): fn_804612A8 with the removal of the light's ties
as an inline helper (its list end and cursor would be created after the callback's locals).'''
LOOP = r'''            RwLLLink *end = &light->WorldSectorsInLight.link;
            RwLLLink *cur = light->WorldSectorsInLight.link.next;
            while (cur != end) {
                RpLightTie *tie = (RpLightTie *)((u8 *)cur - 12);
                cur = cur->next;
                rwLinkListRemoveLLLink(&tie->WorldSectorInLight);
                rwLinkListRemoveLLLink(&tie->lightInWorldSector);
                RwFreeListFree(RPWORLDOBJGLOBAL(lightTieFreeList), tie);
            }
'''
ANCH = "/* The sync callback of lights: after the light's own one"
HELP = r'''/* Frees the ties of a light to the world sectors it lights. */
static inline void LightRemoveTies(RpLight *light) {
    RwLLLink *end = &light->WorldSectorsInLight.link;
    RwLLLink *cur = light->WorldSectorsInLight.link.next;
    while (cur != end) {
        RpLightTie *tie = (RpLightTie *)((u8 *)cur - 12);
        cur = cur->next;
        rwLinkListRemoveLLLink(&tie->WorldSectorInLight);
        rwLinkListRemoveLLLink(&tie->lightInWorldSector);
        RwFreeListFree(RPWORLDOBJGLOBAL(lightTieFreeList), tie);
    }
}

'''
REPL = {
    "helper": [(ANCH, HELP + ANCH), (LOOP, "            LightRemoveTies(light);\n")],
    "helper_noinl": [(ANCH, HELP.replace("static inline void", "static void") + ANCH), (LOOP, "            LightRemoveTies(light);\n")],
}
SCORE = ["fn_804612A8"]
H2 = HELP.replace(r'''    RwLLLink *end = &light->WorldSectorsInLight.link;
    RwLLLink *cur = light->WorldSectorsInLight.link.next;
''', r'''    RwLLLink *cur = light->WorldSectorsInLight.link.next;
    RwLLLink *end = &light->WorldSectorsInLight.link;
''')
REPL["helper_cur_first"] = [(ANCH, H2 + ANCH), (LOOP, "            LightRemoveTies(light);\n")]
H3 = HELP.replace(r'''    RwLLLink *end = &light->WorldSectorsInLight.link;
    RwLLLink *cur = light->WorldSectorsInLight.link.next;
    while (cur != end) {
''', r'''    RwLLLink *cur;
    RwLLLink *end;
    end = &light->WorldSectorsInLight.link;
    cur = light->WorldSectorsInLight.link.next;
    while (cur != end) {
''')
REPL["helper_decl_cur_end"] = [(ANCH, H3 + ANCH), (LOOP, "            LightRemoveTies(light);\n")]
H4 = HELP.replace(r'''    RwLLLink *end = &light->WorldSectorsInLight.link;
    RwLLLink *cur = light->WorldSectorsInLight.link.next;
    while (cur != end) {
''', r'''    RwLLLink *cur = light->WorldSectorsInLight.link.next;
    while (cur != &light->WorldSectorsInLight.link) {
''')
REPL["helper_noend"] = [(ANCH, H4 + ANCH), (LOOP, "            LightRemoveTies(light);\n")]
H5 = HELP.replace(r'''    RwLLLink *end = &light->WorldSectorsInLight.link;
    RwLLLink *cur = light->WorldSectorsInLight.link.next;
    while (cur != end) {
''', r'''    RwLinkList *list = &light->WorldSectorsInLight;
    RwLLLink *cur = list->link.next;
    while (cur != &list->link) {
''')
REPL["helper_list"] = [(ANCH, H5 + ANCH), (LOOP, "            LightRemoveTies(light);\n")]
import os
_src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src",
                         "RenderWare", "RpWorldObject.c"), encoding="utf-8").read()
_a = _src.index("void *fn_80462618(void *stream, void *object_) {\n")
_b = _src.index("\n}}}\n", _a) + 5
RL_OLD = _src[_a:_b]
RL_NEW = r'''/* RpWorldRemoveLight. */
RpWorld *fn_80462618(RpWorld *world, RpLight *light) {
    LIGHTWORLD(light) = NULL;
    LightRemoveTies(light);
    rwLinkListRemoveLLLink(&light->inWorld);
    return world;
}
'''
RD = [("void *fn_80462618(void *stream, void *object_);\n", "RpWorld *fn_80462618(RpWorld *world, RpLight *light);\n"),
      ("        fn_80462618(entry, object);", "        fn_80462618(entry, (RpLight *)object);")]
REPL["both_helper"] = RD + [(ANCH, H2 + ANCH), (LOOP, "            LightRemoveTies(light);\n"), (RL_OLD, RL_NEW)]
SCORE = ["fn_804612A8", "fn_80462618", "fn_80461A88"]
