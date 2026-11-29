# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# fn_804A3DB0 (bump map): retail reloads the material data into r29 and then r26 (the registers
# of the state and the mesh, dead by then); GC/2.7 puts both reloads in r24.
SYMBOLS = {"fn_804A3DB0": "void fn_804A3DB0(RwGameCubeMesh *mesh, RwGameCubeDisplayList *list, RwMatrix *objectMatrix,\n                 RwGameCubeLightState *state, s32 envMap) {"}
_src = open(__file__.replace("probes", "src").replace("RenderWare_RpMatFXGameCube.py", "RenderWare/RpMatFXGameCube.c"), encoding="utf-8").read().replace("\r\n", "\n")
def _body(sym):
    a = _src.index(SYMBOLS[sym])
    i = _src.index("{", a + len(SYMBOLS[sym]) - 1)
    d = 0
    for k in range(i, len(_src)):
        if _src[k] == "{": d += 1
        elif _src[k] == "}":
            d -= 1
            if d == 0: return _src[i + 1:k]
_B = _body("fn_804A3DB0")
_e = "        MatFXMaterialData *envData = MATFXMATERIALGETDATA(mesh->material);\n"
if not (_B.count(_e) == 2):
    pass
BODIES = {"fn_804A3DB0": {
    "topOne": _B.replace(_e, "        envData = MATFXMATERIALGETDATA(mesh->material);\n").replace("    s32 lastStage;\n", "    s32 lastStage;\n    MatFXMaterialData *envData;\n"),
    "topOneFirst": _B.replace(_e, "        envData = MATFXMATERIALGETDATA(mesh->material);\n").replace("    MatFXMaterialData *data = MATFXMATERIALGETDATA(mesh->material);\n", "    MatFXMaterialData *envData;\n    MatFXMaterialData *data = MATFXMATERIALGETDATA(mesh->material);\n"),
    "topTwo": _B.replace(_e, "        env1 = MATFXMATERIALGETDATA(mesh->material);\n", 1).replace(_e, "        env2 = MATFXMATERIALGETDATA(mesh->material);\n", 1).replace("envData->data[1].u.env.texture", "env1->data[1].u.env.texture").replace("envData->data[1].u.env.frame", "env1->data[1].u.env.frame").replace("envData->", "env2->").replace("    s32 lastStage;\n", "    s32 lastStage;\n    MatFXMaterialData *env1;\n    MatFXMaterialData *env2;\n"),
    "topTwoRev": _B.replace(_e, "        env1 = MATFXMATERIALGETDATA(mesh->material);\n", 1).replace(_e, "        env2 = MATFXMATERIALGETDATA(mesh->material);\n", 1).replace("envData->data[1].u.env.texture", "env1->data[1].u.env.texture").replace("envData->data[1].u.env.frame", "env1->data[1].u.env.frame").replace("envData->", "env2->").replace("    s32 lastStage;\n", "    s32 lastStage;\n    MatFXMaterialData *env2;\n    MatFXMaterialData *env1;\n"),
}}

for _k in list(BODIES["fn_804A3DB0"]):
    _v = BODIES["fn_804A3DB0"][_k]
    for _nm in ("envData", "env2"):
        _v = _v.replace("        %s = MATFXMATERIALGETDATA(mesh->material);\n        GXColor color;\n" % _nm,
                        "        GXColor color;\n        %s = MATFXMATERIALGETDATA(mesh->material);\n" % _nm)
    BODIES["fn_804A3DB0"][_k] = _v
