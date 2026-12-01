"""Wave 49 (r2): fn_80451BCC's bone shift (retail r3, ours r0): the shift must be defined while the
flags load is live (alloctrace/colsim: one more neighbour)."""
SCORE = ["fn_80451BCC"]
C = "            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id,\n                        (node->flags >> 4) & 1);\n"
SIG = "R2Atomic *fn_80451BCC(R2Atomic *atomic, R2GxNodeData *node) {"
H1 = "static inline R2Matrix *SkinBoneMatrix(R2Skin *skin, u32 i) {\n    return (R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i];\n}\n\n"
H2 = "static inline s32 SkinNormalsFlag(R2GxNodeData *node) {\n    return (node->flags >> 4) & 1;\n}\n\n"
H3 = "static inline u32 SkinBoneOffset(R2Skin *skin, u32 i) {\n    return skin->usedBones[i] << 6;\n}\n\n"
REPL = {
  "inl_m": [(SIG, H1 + SIG), (C, "            fn_8044DC4C(SkinBoneMatrix(skin, i), id, (node->flags >> 4) & 1);\n")],
  "inl_f": [(SIG, H2 + SIG), (C, "            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id, SkinNormalsFlag(node));\n")],
  "inl_mf": [(SIG, H1 + H2 + SIG), (C, "            fn_8044DC4C(SkinBoneMatrix(skin, i), id, SkinNormalsFlag(node));\n")],
  "inl_off": [(SIG, H3 + SIG), (C, "            fn_8044DC4C((R2Matrix *)((u8 *)SKIN_GLOBALS->matrixCache + SkinBoneOffset(skin, i)), id, (node->flags >> 4) & 1);\n")],
  "flagsfirst_local": [(C, "            s32 normals = (node->flags >> 4) & 1;\n            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id, normals);\n")],
  "bone_local": [(C, "            u32 bone = skin->usedBones[i];\n            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + bone, id, (node->flags >> 4) & 1);\n")],
  "u8flags": [(C, "            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id,\n                        (u8)(node->flags >> 4) & 1);\n")],
  "flagsbit": [(C, "            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id,\n                        (node->flags & 0x10) >> 4);\n")],
}
