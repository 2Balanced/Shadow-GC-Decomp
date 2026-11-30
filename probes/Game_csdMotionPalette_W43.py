"""Wave 43: InitScene reaches the matrix pool through one base register (0, 4 and 8 off
s_matrixPool) while its constants and the file name each get their own lis/addi, and AllocMatrix's
user (0x80360BCC) reaches s_matrixPool and s_matrixPoolUsed through two lis/addi pairs: what
pool_data off gives for three fields of ONE object. The three statics as one struct, every function
under pool_data off."""
SCORE = ["InitScene__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfoPv",
         "InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv",
         "SetMatrixPool__Q24Chao3CSDFPfl", "ResetMatrixPool__Q24Chao3CSDFv",
         "AllocMatrices__Q24Chao3CSDFPQ34Chao3CSD5SCast"]
OLD_DEF = """#pragma pool_data on
static f32 *s_matrixPool;
static s32 s_matrixPoolSize;
static s32 s_matrixPoolUsed;
#pragma pool_data off
"""
NEW_DEF = """struct MatrixPool {
    f32 *m_next;
    s32 m_size;
    s32 m_used;
};
static MatrixPool s_matrixPool_;
#define s_matrixPool (s_matrixPool_.m_next)
#define s_matrixPoolSize (s_matrixPool_.m_size)
#define s_matrixPoolUsed (s_matrixPool_.m_used)
"""
SET_OLD = """#pragma pool_data on
void SetMatrixPool(f32 *pool, s32 size) {"""
SET_NEW = """void SetMatrixPool(f32 *pool, s32 size) {"""
SETEND_OLD = """    s_matrixPoolUsed = 0;
}
#pragma pool_data off
"""
SETEND_NEW = """    s_matrixPoolUsed = 0;
}
"""
IS_OLD = "#pragma pool_data on\nvoid InitScene("
IS_NEW = "void InitScene("
REPL = {
    "base": [],
    "struct_off": [(OLD_DEF, NEW_DEF), (SET_OLD, SET_NEW), (SETEND_OLD, SETEND_NEW), (IS_OLD, IS_NEW)],
    "struct_keep": [(OLD_DEF, NEW_DEF)],
}
# The constants as named objects defined under pool_data off, InitScene under pool_data on.
KC = """#pragma pool_data off
static const f32 s_startFrame = -1.0f;
static const f32 s_startSpeed = 1.0f;
"""
REPL.update({
    "named_consts": [(IS_OLD, KC + IS_OLD), ("    state->m_frame = -1.0f;\n    state->m_speed = 1.0f;\n", "    state->m_frame = s_startFrame;\n    state->m_speed = s_startSpeed;\n")],
    "named_consts_str": [(IS_OLD, KC + "static const char s_fileName[] = \"csdMotionPalette.cpp\";\n" + IS_OLD),
                         ("    state->m_frame = -1.0f;\n    state->m_speed = 1.0f;\n", "    state->m_frame = s_startFrame;\n    state->m_speed = s_startSpeed;\n"),
                         ('fn_80360564(n * 0x18, "csdMotionPalette.cpp", 0xEA)', 'fn_80360564(n * 0x18, s_fileName, 0xEA)')],
})
