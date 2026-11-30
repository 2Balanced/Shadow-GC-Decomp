r'''RenderWare/RpTriStrip.c (wave 43): fn_8045E904 (the strip builder) written with every local at
the top, in several orders.'''
import itertools, os
_here = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_here, "..", "src", "RenderWare", "RpTriStrip.c"), encoding="utf-8").read()
CUR = _src[_src.index("RpMeshHeader *fn_8045E904("):_src.index("void fn_8045EF3C")]
BODY = r'''RpMeshHeader *fn_8045E904(RpBuildMesh *buildMesh, s32 mode, s32 keepWinding) {
%(decls)s    sorted = RwMalloc(buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *), 0x00010502);
    if (sorted == NULL) {
        return NULL;
    }
    for (i = 0; i < buildMesh->numTriangles; i++) {
        sorted[i] = &buildMesh->meshTriangles[i];
    }
    fn_803AB44C(sorted, buildMesh->numTriangles, sizeof(RpBuildMeshTriangle *),
                (s32 (*)(const void *, const void *))fn_8045CA38);
    numMaterials = 1;
    if (buildMesh->numTriangles >= 2) {
        material = sorted[0]->material;
        for (i = 1; i < buildMesh->numTriangles; i++) {
            if (sorted[i]->material != material) {
                material = sorted[i]->material;
                numMaterials++;
            }
        }
    }
    meshes = RwMalloc(numMaterials * sizeof(RpMesh *), 0x01010502);
    groups = RwMalloc(numMaterials * sizeof(TriStripGroup), 0x00010502);
    groups[0].material = sorted[0]->material;
    groups[0].numTriangles = 0;
    groups[0].unused = 0;
    numGroups = 1;
    if (buildMesh->numTriangles >= 2) {
        for (i = 0; i < buildMesh->numTriangles - 1; i++) {
            if (sorted[i]->material != sorted[i + 1]->material) {
                groups[numGroups].material = sorted[i + 1]->material;
                groups[numGroups].numTriangles = i + 1;
                groups[numGroups].unused = 0;
                groups[numGroups - 1].numTriangles = i + 1 - groups[numGroups - 1].numTriangles;
                numGroups++;
            }
        }
    }
    groups[numGroups - 1].numTriangles = buildMesh->numTriangles - groups[numGroups - 1].numTriangles;
    TRISTRIPFREELIST = fn_8047FBD8(sizeof(TriStripList), buildMesh->numTriangles / 10 + 5, 4, 0x00010502);
    next = sorted;
    stripHead = NULL;
    for (g = 0; g < numGroups; g++) {
        copy = RwMalloc(groups[g].numTriangles * sizeof(RpBuildMeshTriangle), 0x00010502);
        for (i = 0; i < groups[g].numTriangles; i++) {
            copy[i] = **next++;
        }
        fn_8045D898(copy, groups[g].numTriangles, &stripHead, mode);
        fn_8045E51C(&stripHead, keepWinding);
        for (strip = stripHead; strip != NULL; strip = strip->next) {
            mesh = RwMalloc(strip->numIndices * sizeof(u16) + sizeof(RpMesh), 0x00010502);
            mesh->material = groups[g].material;
            mesh->numIndices = strip->numIndices;
            mesh->indices = (u16 *)(mesh + 1);
            for (i = 0; i < mesh->numIndices; i++) {
                mesh->indices[i] = strip->indices[i];
            }
            meshes[numMeshes++] = mesh;
        }
        while (stripHead != NULL) {
            strip = stripHead;
            stripHead = strip->next;
            RwFree(strip->indices);
            strip->indices = NULL;
            RwFreeListFree(TRISTRIPFREELIST, strip);
        }
        RwFree(copy);
    }
    fn_8047FCDC(TRISTRIPFREELIST);
    TRISTRIPFREELIST = NULL;
    size = sizeof(RpMeshHeader);
    totalIndices = 0;
    for (i = 0; i < numMeshes; i++) {
        size += meshes[i]->numIndices * sizeof(u16) + sizeof(RpMesh);
        totalIndices += meshes[i]->numIndices;
    }
    header = (RpMeshHeader *)fn_8045BF30(size);
    header->flags = 1;
    header->numMeshes = numMeshes;
    mesh = (RpMesh *)(header + 1);
    indices = (u16 *)(mesh + numMeshes);
    header->serialNum = RWPLUGINGLOBAL(rpMeshGlobals, lbl_805F14F0).nextSerialNum;
    header->firstMeshOffset = 0;
    header->totalIndicesInMesh = totalIndices;
    RWPLUGINGLOBAL(rpMeshGlobals, lbl_805F14F0).nextSerialNum++;
    for (i = 0; i < numMeshes; i++) {
        mesh->indices = indices;
        mesh->numIndices = meshes[i]->numIndices;
        mesh->material = meshes[i]->material;
        memcpy(indices, meshes[i]->indices, meshes[i]->numIndices * sizeof(u16));
        indices += mesh->numIndices;
        RwFree(meshes[i]);
        mesh++;
        meshes[i] = NULL;
    }
    RwFree(sorted);
    RwFree(meshes);
    RwFree(groups);
    return header;
}

'''
DECL = {
    "s": "    RpBuildMeshTriangle **sorted;\n",
    "c": "    u16 numMeshes = 0;\n",
    "m": "    RpMesh **meshes;\n",
    "g": "    TriStripGroup *groups;\n",
    "G": "    u32 g;\n",
    "n": "    u32 numGroups;\n",
    "x": "    RpBuildMeshTriangle **next;\n",
    "y": "    RpBuildMeshTriangle *copy;\n",
    "a": "    u32 numMaterials;\n",
    "h": "    TriStripList *stripHead;\n",
    "t": "    TriStripList *strip;\n",
    "M": "    RpMesh *mesh;\n",
    "H": "    RpMeshHeader *header;\n",
    "T": "    u32 totalIndices;\n",
    "I": "    u16 *indices;\n",
    "z": "    u32 size;\n",
    "i": "    u32 i;\n",
    "r": "    RpMaterial *material;\n",
}
REPL = {}
def add(order):
    assert sorted(order) == sorted(DECL), order
    REPL["t_" + order] = [(CUR, BODY % {"decls": "".join(DECL[k] for k in order)})]
add("scmgGnxyahtMHTIzir")
add("scmgnGxyahtMHTIzir")
add("scmgGnxyahtHMTIzir")
add("scmgGnxyahtHMzTIir")
add("scmgGnxyahtHMrTIzi")
add("scmgGnxyahtHMTIzri")
SCORE = ["fn_8045E904"]
for perm in itertools.permutations("HMTIz"):
    add("scmgGnxyaht" + "".join(perm) + "ir")
FL0 = '''    for (i = 0; i < numMeshes; i++) {
        mesh->indices = indices;
        mesh->numIndices = meshes[i]->numIndices;
        mesh->material = meshes[i]->material;
        memcpy(indices, meshes[i]->indices, meshes[i]->numIndices * sizeof(u16));
        indices += mesh->numIndices;
        RwFree(meshes[i]);
        mesh++;
        meshes[i] = NULL;
    }
'''
FL1 = '''    for (i = 0; i < numMeshes; i++) {
        mesh[i].indices = indices;
        mesh[i].numIndices = meshes[i]->numIndices;
        mesh[i].material = meshes[i]->material;
        memcpy(indices, meshes[i]->indices, meshes[i]->numIndices * sizeof(u16));
        indices += mesh[i].numIndices;
        RwFree(meshes[i]);
        meshes[i] = NULL;
    }
'''
def add2(order, extra, tag):
    REPL["u_" + tag + "_" + order] = [(CUR, (BODY % {"decls": "".join(DECL[k] for k in order)}).replace(FL0, extra))]
for o in ["scmgGnxyahtIMTHzir", "scmgGnxyahtHMTIzir", "scmgGnxyahtMHTIzir", "scmgGnxyahtITHMzir"]:
    add2(o, FL1, "idx")
FS0 = '''    size = sizeof(RpMeshHeader);
    totalIndices = 0;
'''
END0 = '''    RwFree(groups);
    return header;
}
'''
TOPKEYS = "scmgGnxyahtir"
for perm in itertools.permutations("HMTIz"):
    blk = "".join(DECL[k].replace("    ", "        ", 1) for k in perm)
    text = BODY % {"decls": "".join(DECL[k] for k in TOPKEYS)}
    text = text.replace(FS0, "    {\n" + blk + FS0.replace("    ", "        "))
    # indent is not important for the compiler; close the block at the end
    text = text.replace(END0, "    RwFree(groups);\n    return header;\n    }\n}\n")
    REPL["b_" + "".join(perm)] = [(CUR, text)]
SL0 = "            mesh = RwMalloc(strip->numIndices * sizeof(u16) + sizeof(RpMesh), 0x00010502);\n"
SL1 = "            RpMesh *mesh = RwMalloc(strip->numIndices * sizeof(u16) + sizeof(RpMesh), 0x00010502);\n"
for k in list(REPL):
    if k.startswith("b_"):
        REPL[k] = [(CUR, REPL[k][0][1].replace(SL0, SL1))]
def addmix(top, blkkeys, tag):
    blk = "".join(DECL[k].replace("    ", "        ", 1) for k in blkkeys)
    text = BODY % {"decls": "".join(DECL[k] for k in top)}
    text = text.replace(FS0, "    {\n" + blk + FS0.replace("    ", "        "))
    text = text.replace(END0, "    RwFree(groups);\n    return header;\n    }\n}\n")
    text = text.replace(SL0, SL1)
    REPL["m_" + tag] = [(CUR, text)]
base = "scmgGnxyahtir"
for pos in range(len(base) + 1):
    top = base[:pos] + "H" + base[pos:]
    for blk in ("ITMz", "TIMz", "IMTz", "MITz"):
        addmix(top, blk, top + "_" + blk)
DECL["j"] = "    u32 j;\n"
FIN0 = BODY[BODY.index("    size = sizeof(RpMeshHeader);"):]
FIN1 = FIN0.replace("for (i = 0; i < numMeshes; i++)", "for (j = 0; j < numMeshes; j++)").replace("meshes[i]", "meshes[j]")
def addmix2(top, blkkeys, tag, fin=FIN1):
    blk = "".join(DECL[k].replace("    ", "        ", 1) for k in blkkeys)
    text = BODY % {"decls": "".join(DECL[k] for k in top)}
    text = text.replace(FIN0, fin)
    text = text.replace(FS0, "    {\n" + blk + FS0.replace("    ", "        "))
    text = text.replace(END0, "    RwFree(groups);\n    return header;\n    }\n}\n")
    text = text.replace(SL0, SL1)
    REPL["k_" + tag] = [(CUR, text)]
for blk in ("ITjM", "ITMj", "jITM", "IjTM", "ITjMH", "ITjHM", "ITHjM"):
    top = "scmgGHnxyahtir" if "H" not in blk else "scmgGnxyahtir"
    addmix2(top, blk + "z", top + "_" + blk)
GL0 = BODY[BODY.index("    next = sorted;\n    stripHead = NULL;"):BODY.index("    fn_8047FCDC(TRISTRIPFREELIST);")]
GL1 = GL0.replace("for (g = 0; g < numGroups; g++)", "for (i = 0; i < numGroups; i++)").replace("groups[g]", "groups[i]") \
         .replace("for (i = 0; i < groups[i].numTriangles; i++)", "for (j = 0; j < groups[i].numTriangles; j++)") \
         .replace("copy[i] = **next++;", "copy[j] = **next++;") \
         .replace("for (i = 0; i < mesh->numIndices; i++)", "for (j = 0; j < mesh->numIndices; j++)") \
         .replace("mesh->indices[i] = strip->indices[i];", "mesh->indices[j] = strip->indices[j];")
def addmix3(top, blkkeys, tag, gl=GL1):
    blk = "".join(DECL[k].replace("    ", "        ", 1) for k in blkkeys)
    text = BODY % {"decls": "".join(DECL[k] for k in top)}
    text = text.replace(GL0, gl)
    text = text.replace(FS0, "    {\n" + blk + FS0.replace("    ", "        "))
    text = text.replace(END0, "    RwFree(groups);\n    return header;\n    }\n}\n")
    text = text.replace(SL0, SL1)
    REPL["q_" + tag] = [(CUR, text)]
for top in ("scmgiHnxyahtjr", "scmgHinxyahtjr", "scmgiHnxyahtrj", "scmgijHnxyahtr", "scmgHnxyahtijr", "scmgiHjnxyahtr"):
    addmix3(top, "ITMz", top)
def addmix4(top, blkkeys, tag, gl=GL1):
    blk = "".join(DECL[k].replace("    ", "        ", 1) for k in blkkeys)
    text = BODY % {"decls": "".join(DECL[k] for k in top)}
    text = text.replace(GL0, gl)
    text = text.replace(FS0, "    {\n" + blk + FS0.replace("    ", "        "))
    text = text.replace(END0, "    RwFree(groups);\n    return header;\n    }\n}\n")
    REPL["w_" + tag] = [(CUR, text)]
base = "scmgiHnxyahtjr"
for pos in range(len(base) + 1):
    top = base[:pos] + "M" + base[pos:]
    addmix4(top, "ITz", top)
DECL["X"] = "    u32 unusedCount;\n"
for blk in ("ITXM", "IXTM", "XITM", "ITMX"):
    addmix3("scmgiHnxyahtjr", blk + "z", "X_" + blk)
# mesh declared in the strip loop and in the final block as separate variables, plus final order variants
for blk in ("TIM", "MIT", "IMT", "TMI", "MTI"):
    addmix3("scmgiHnxyahtjr", blk + "z", "o_" + blk)
def addmix5(top, blkkeys, tag, gl=GL1):
    text = BODY % {"decls": "".join(DECL[k] for k in top)}
    text = text.replace(GL0, gl)
    if blkkeys:
        blk = "".join(DECL[k].replace("    ", "        ", 1) for k in blkkeys)
        text = text.replace(FS0, "    {\n" + blk + FS0.replace("    ", "        "))
        text = text.replace(END0, "    RwFree(groups);\n    return header;\n    }\n}\n")
    REPL["v_" + tag] = [(CUR, text)]
base = "scmgiHnxyahtjrz"
anchors = ["H", "n", "x", "y", "r"]
seen = set()
for subset in ("T", "I", "M", "TI", "IT"):
    rest = [k for k in "ITM" if k not in subset]
    for a in anchors:
        top = base.replace(a, a + subset, 1)
        for blk in itertools.permutations(rest):
            b = "".join(blk)
            tag = top + "_" + b
            if tag in seen:
                continue
            seen.add(tag)
            topk = top.replace("z", "")
            addmix5(topk, b + "z" if b else "", tag)
for k in list(REPL):
    if k.startswith("v_") and "M" not in k.split("_")[1]:
        REPL[k] = [(CUR, REPL[k][0][1].replace(SL0, SL1))]
CL0 = '''        for (j = 0; j < groups[i].numTriangles; j++) {
            copy[j] = **next++;
        }
'''
CLV = {
    "a": '''        for (j = 0; j < groups[i].numTriangles; j++) {
            copy[j] = **next;
            next++;
        }
''',
    "b": '''        for (j = 0; j < groups[i].numTriangles; next++, j++) {
            copy[j] = **next;
        }
''',
    "c": '''        for (j = 0; j < groups[i].numTriangles; j++, next++) {
            copy[j] = **next;
        }
''',
    "d": '''        for (j = 0; j < groups[i].numTriangles; j++) {
            RpBuildMeshTriangle *source = *next++;
            copy[j] = *source;
        }
''',
    "e": '''        for (j = 0; j < groups[i].numTriangles; j++) {
            RpBuildMeshTriangle *source = *next;
            next++;
            copy[j] = *source;
        }
''',
}
for k, v in CLV.items():
    gl = GL1.replace(CL0, v)
    assert gl != GL1
    addmix3("scmgiHnxyahtjr", "ITMz", "cl_" + k, gl)
