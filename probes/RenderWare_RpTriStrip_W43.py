r'''RenderWare/RpTriStrip.c (wave 43): fn_8045EF64 (the triangle-list builder): the header size and
the register of the mesh count.'''
OLD = "        size = numMeshes * sizeof(RpMesh) + buildMesh->numTriangles * 3 * sizeof(u16) + sizeof(RpMeshHeader);\n"
V = {
    "a": "        size = sizeof(RpMeshHeader) + numMeshes * sizeof(RpMesh) + buildMesh->numTriangles * 3 * sizeof(u16);\n",
    "b": "        size = (numMeshes * sizeof(RpMesh) + buildMesh->numTriangles * 3 * sizeof(u16)) + sizeof(RpMeshHeader);\n",
    "c": "        size = numMeshes * sizeof(RpMesh);\n        size += buildMesh->numTriangles * 3 * sizeof(u16);\n        size += sizeof(RpMeshHeader);\n",
    "d": "        size = sizeof(RpMeshHeader) + (numMeshes * sizeof(RpMesh)) + (buildMesh->numTriangles * 3 * sizeof(u16));\n",
    "e": "        size = sizeof(RpMeshHeader) + sizeof(RpMesh) * numMeshes + sizeof(u16) * 3 * buildMesh->numTriangles;\n",
    "f": "        size = numMeshes * 12 + buildMesh->numTriangles * 6 + 16;\n",
    "g": "        size = 16 + numMeshes * 12 + buildMesh->numTriangles * 6;\n",
    "h": "        size = sizeof(RpMeshHeader) + numMeshes * sizeof(RpMesh) + buildMesh->numTriangles * sizeof(u16) * 3;\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["fn_8045EF64"]
