"""Wave 43: InitCast - the statics in one struct whose defaults are a nested table with an inline
member that sets them (its 'this' gives the defaults their own base), with pool_data off."""
SCORE = ["InitCast__Q24Chao3CSDFPv", "GetAttribute__Q24Chao3CSDFPQ34Chao3CSD6CValuelUlPCQ34Chao3CSD6CValue"]
H = "void InitCast(void *cast) {\n"
E = """    *(f32 *)(p + 0x70) = -1000000.0f;
}
"""
S0 = """static s32 s_defaultsSet;
static CValue s_defaults[15];
static s32 s_cachedIndex;
static s32 s_cachedAttribute;
static u32 s_cachedMask;
static u32 s_allAttributes;
"""
TAB = """struct CDefaultTable {
    CValue m_values[15];
    void Set() {
        m_values[0].m_int = 0;
        m_values[1].m_float = 0.0f;
        m_values[2].m_float = 0.0f;
        m_values[3].m_float = 0.0f;
        m_values[4].m_float = 1.0f;
        m_values[5].m_float = 1.0f;
        m_values[6].m_float = 0.0f;
        m_values[7].m_int = -1;
        m_values[8].m_int = -1;
        m_values[9].m_int = -1;
        m_values[10].m_int = -1;
        m_values[11].m_int = -1;
        m_values[12].m_int = 0;
        m_values[13].m_int = 0;
        m_values[14].m_int = 0;
    }
};
"""
S1 = TAB + """static struct {
    s32 m_defaultsSet;
    CDefaultTable m_defaults;
    s32 m_cachedIndex;
    s32 m_cachedAttribute;
    u32 m_cachedMask;
    u32 m_allAttributes;
} s_attributes;
#define s_defaultsSet s_attributes.m_defaultsSet
#define s_defaults s_attributes.m_defaults.m_values
#define s_cachedIndex s_attributes.m_cachedIndex
#define s_cachedAttribute s_attributes.m_cachedAttribute
#define s_cachedMask s_attributes.m_cachedMask
#define s_allAttributes s_attributes.m_allAttributes
"""
S2 = TAB + """static s32 s_defaultsSet;
static CDefaultTable s_table;
#define s_defaults s_table.m_values
static s32 s_cachedIndex;
static s32 s_cachedAttribute;
static u32 s_cachedMask;
static u32 s_allAttributes;
"""
SD = """        s_defaults[0].m_int = 0;
        s_defaults[1].m_float = 0.0f;
        s_defaults[2].m_float = 0.0f;
        s_defaults[3].m_float = 0.0f;
        s_defaults[4].m_float = 1.0f;
        s_defaults[5].m_float = 1.0f;
        s_defaults[6].m_float = 0.0f;
        s_defaults[7].m_int = -1;
        s_defaults[8].m_int = -1;
        s_defaults[9].m_int = -1;
        s_defaults[10].m_int = -1;
        s_defaults[11].m_int = -1;
        s_defaults[12].m_int = 0;
        s_defaults[13].m_int = 0;
        s_defaults[14].m_int = 0;
"""
PO = [(H, "#pragma pool_data off\n" + H), (E, E + "#pragma pool_data reset\n")]
REPL = {
    "base": [],
    "nest_po": [(S0, S1), (SD, "        s_attributes.m_defaults.Set();\n")] + PO,
    "nest_on": [(S0, S1), (SD, "        s_attributes.m_defaults.Set();\n")],
    "tab_po": [(S0, S2), (SD, "        s_table.Set();\n")] + PO,
    "tab_on": [(S0, S2), (SD, "        s_table.Set();\n")],
}
