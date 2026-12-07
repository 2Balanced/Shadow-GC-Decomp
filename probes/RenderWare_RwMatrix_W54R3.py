"""Wave 54 (R3): fn_8047F0B0 (RwMatrixInvert), retail's fnmsubs cofactors as negated differences."""
SCORE = ["fn_8047F0B0"]
R = [
 ("        dst->right.y = src->right.z * src->at.y - src->right.y * src->at.z;\n",
  "        dst->right.y = -(src->right.y * src->at.z - src->right.z * src->at.y);\n"),
 ("        dst->up.x = recip * (src->up.z * src->at.x - src->up.x * src->at.z);\n",
  "        dst->up.x = recip * -(src->up.x * src->at.z - src->up.z * src->at.x);\n"),
 ("        dst->up.z = recip * (src->right.z * src->up.x - src->right.x * src->up.z);\n",
  "        dst->up.z = recip * -(src->right.x * src->up.z - src->right.z * src->up.x);\n"),
 ("        dst->at.y = recip * (src->right.y * src->at.x - src->right.x * src->at.y);\n",
  "        dst->at.y = recip * -(src->right.x * src->at.y - src->right.y * src->at.x);\n"),
]
REPL = {"neg": R, "neg_norighty": R[1:]}
T = "    if (src->flags & R5MATRIXGLOBAL->optimizations & 0x20000) {\n"
REPL["neg_p"] = R + [(T, "    if (src->flags & (R5MATRIXGLOBAL->optimizations & 0x20000)) {\n")]
REPL["neg_q"] = R + [(T, "    if ((R5MATRIXGLOBAL->optimizations & 0x20000) & src->flags) {\n")]
