"""Wave 51 (R1): fn_80450938: positions of the list and data steps in the mesh loop body."""
import itertools
SCORE = ["fn_80450938"]
BODY = """        mesh = &((R2Mesh *)(geometry->mesh + 1))[i];
        listSize = fn_8046B094(desc, 1, mesh->numIndices);
        fn_8046B0E0((u8 *)lists, i, listSize, data);
        slots = fn_8045066C(skin, mesh, i);
        SkinMeshIndexLists(geometry, indices, slots, mesh->indices);
        fn_8046E594(desc, (u8 *)lists, (u32 *)indices,
                    ((R2Mesh *)(geometry->mesh + 1))[i].numIndices, 0,
                    fn_8046ACBC(desc), 1, primitive, 0);
        lbl_805F15B4->memFree(slots);
        data += listSize;
        lists++;
"""
S = ["        mesh = &((R2Mesh *)(geometry->mesh + 1))[i];\n",
     "        listSize = fn_8046B094(desc, 1, mesh->numIndices);\n",
     "        fn_8046B0E0((u8 *)lists, i, listSize, data);\n",
     "        slots = fn_8045066C(skin, mesh, i);\n",
     "        SkinMeshIndexLists(geometry, indices, slots, mesh->indices);\n",
     "        fn_8046E594(desc, (u8 *)lists, (u32 *)indices,\n                    ((R2Mesh *)(geometry->mesh + 1))[i].numIndices, 0,\n                    fn_8046ACBC(desc), 1, primitive, 0);\n",
     "        lbl_805F15B4->memFree(slots);\n"]
D = "        data += listSize;\n"
L = "        lists++;\n"
REPL = {}
for dp in range(3, 8):
    for lp in range(6, 8):
        body = S[:]
        ins = sorted([(dp, D, 0), (lp, L, 1)], key=lambda t: (t[0], t[2]))
        off = 0
        for p, txt, _ in ins:
            body.insert(p + off, txt); off += 1
        REPL["d%d_l%d" % (dp, lp)] = [(BODY, "".join(body))]
        ins = sorted([(dp, D, 1), (lp, L, 0)], key=lambda t: (t[0], t[2]))
        body = S[:]; off = 0
        for p, txt, _ in ins:
            body.insert(p + off, txt); off += 1
        REPL["l%d_d%d" % (lp, dp)] = [(BODY, "".join(body))]
