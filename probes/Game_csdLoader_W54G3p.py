"""Wave 54 (agent G3): EvaluateCast with CValue given a constructor (CSD_CVALUE_CTOR): the attribute's local in the inline."""
SCORE = ["EvaluateCast__Q24Chao3CSDFffPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD11SCastMotionPCQ34Chao3CSD10SSceneInfo"]
OLD = "    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    dst->m_int = v.m_int;\n"
REPL = {"base": []}
REPL["s32"] = [(OLD, "    s32 v;\n    GetAttribute((CValue *)&v, attr, mask, present);\n    dst->m_int = v;\n")]
REPL["s32b"] = [(OLD, "    s32 v;\n    GetAttribute((CValue *)&v, attr, mask, present);\n    *(s32 *)dst = v;\n")]
REPL["f32"] = [(OLD, "    f32 v;\n    GetAttribute((CValue *)&v, attr, mask, present);\n    dst->m_float = v;\n")]
REPL["arr"] = [(OLD, "    CValue v[1];\n    GetAttribute(v, attr, mask, present);\n    dst->m_int = v[0].m_int;\n")]
REPL["copy"] = [(OLD, "    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    *dst = v;\n")]
REPL["named"] = [(OLD, "    CValue v;\n    GetAttribute(&v, attr, mask, present);\n    dst->m_int = v.m_int;\n"),
                 ("                GetAttributeTo(&values[i], i, info->m_attributes, info->m_values);", "                CValue v;\n                GetAttribute(&v, i, info->m_attributes, info->m_values);\n                values[i] = v;")]
