# Wave 42 probes for RenderWare/RwTexture: fn_8048CD8C (RwTextureDestroy). Retail loads the TRUE it
# returns into r3 ahead of the reference count (and again after the free), so the early-out path
# reaches the epilogue with r3 already set.
SYMBOLS = {"fn_8048CD8C": "RwBool fn_8048CD8C(RwTexture *texture) {"}

DESTROY = """        texture->refCount++;
        fn_80482144(&textureTKList, texture);
        if (texture->dict) {
            texture->lInDictionary.prev->next = texture->lInDictionary.next;
            texture->lInDictionary.next->prev = texture->lInDictionary.prev;
        }
        if (texture->raster) {
            fn_80489BDC(texture->raster);
            texture->raster = NULL;
        }
        texture->refCount--;
        RwEngineInstance->memoryFree(TEXTUREGLOBAL(textureFreeList), texture);
"""

BODIES = {"fn_8048CD8C": {
    "res_init": "    RwBool result = TRUE;\n\n    texture->refCount--;\n    if (texture->refCount <= 0) {\n" + DESTROY + "    }\n    return result;\n",
    "res_after": "    RwBool result;\n\n    texture->refCount--;\n    result = TRUE;\n    if (texture->refCount <= 0) {\n" + DESTROY + "    }\n    return result;\n",
    "two_ret": "    texture->refCount--;\n    if (texture->refCount > 0) {\n        return TRUE;\n    }\n" + DESTROY.replace("        ", "    ", -1) + "    return TRUE;\n",
    "two_ret2": "    texture->refCount--;\n    if (texture->refCount <= 0) {\n" + DESTROY + "        return TRUE;\n    }\n    return TRUE;\n",
    "res_init_u": "    RwBool result = TRUE;\n\n    texture->refCount--;\n    if (texture->refCount <= 0) {\n" + DESTROY + "        result = TRUE;\n    }\n    return result;\n",
    "goto": "    texture->refCount--;\n    if (texture->refCount > 0) {\n        goto done;\n    }\n" + DESTROY.replace("        ", "    ", -1) + "done:\n    return TRUE;\n",
}}
