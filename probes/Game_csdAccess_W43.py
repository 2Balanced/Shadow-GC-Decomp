"""Wave 43: InitCast. With the statics in one struct and '#pragma pool_data off' (wave 41, 19 rows)
only the defaults' own base is missing: retail adds 4 to the struct's base and stores defaults 1 to
14 off that (default 0 off the struct's base)."""
SCORE = ["InitCast__Q24Chao3CSDFPv"]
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
S1 = """static struct {
    s32 m_defaultsSet;
    CValue m_defaults[15];
    s32 m_cachedIndex;
    s32 m_cachedAttribute;
    u32 m_cachedMask;
    u32 m_allAttributes;
} s_attributes;
#define s_defaultsSet s_attributes.m_defaultsSet
#define s_defaults s_attributes.m_defaults
#define s_cachedIndex s_attributes.m_cachedIndex
#define s_cachedAttribute s_attributes.m_cachedAttribute
#define s_cachedMask s_attributes.m_cachedMask
#define s_allAttributes s_attributes.m_allAttributes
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
D_ALL = "        CValue *d = s_defaults;\n" + SD.replace("s_defaults[", "d[")
D_1 = "        s_defaults[0].m_int = 0;\n        CValue *d = s_defaults;\n" + SD.replace("        s_defaults[0].m_int = 0;\n", "").replace("s_defaults[", "d[")
D_1b = "        CValue *d = s_defaults;\n        s_defaults[0].m_int = 0;\n" + SD.replace("        s_defaults[0].m_int = 0;\n", "").replace("s_defaults[", "d[")
REPL = {
    "spo": [(S0, S1)] + PO,
    "spo_dall": [(S0, S1), (SD, D_ALL)] + PO,
    "spo_d1": [(S0, S1), (SD, D_1)] + PO,
    "spo_d1b": [(S0, S1), (SD, D_1b)] + PO,
    "on_dall": [(SD, D_ALL)],
    "on_d1": [(SD, D_1)],
    "po_dall": [(SD, D_ALL)] + PO,
}

PP = [(H, "#pragma pool_data off\n#pragma opt_propagation off\n" + H), (E, E + "#pragma opt_propagation reset\n#pragma pool_data reset\n")]
D0 = "inline void SetDefaults() {\n"
DEFS = "inline CValue *Defaults() { return s_defaults; }\n"
REPL.update({
    "spp_dall": [(S0, S1), (SD, D_ALL)] + PP,
    "spp_d1": [(S0, S1), (SD, D_1)] + PP,
    "spp": [(S0, S1)] + PP,
    "spo_cdall": [(S0, S1), (SD, D_ALL.replace("CValue *d", "CValue *const d"))] + PO,
    "spo_cd1": [(S0, S1), (SD, D_1.replace("CValue *d", "CValue *const d"))] + PO,
    "spo_inl": [(S0, S1), (D0, DEFS + D0), (SD, D_ALL.replace("= s_defaults;", "= Defaults();"))] + PO,
    "spo_inl1": [(S0, S1), (D0, DEFS + D0), (SD, D_1.replace("= s_defaults;", "= Defaults();"))] + PO,
    "pp_dall": [(SD, D_ALL)] + PP,
    "pp_d1": [(SD, D_1)] + PP,
})

def pr(p):
    return [(H, "#pragma %s\n" % p + H), (E, E + "#pragma %s reset\n" % p.split()[0])]
REPL.update({
    "fc_off": pr("float_constants off"),
    "fc_on": pr("float_constants on"),
    "pa_off": pr("opt_pointer_analysis off"),
    "pa_on": pr("opt_pointer_analysis on"),
    "ps_off": pr("pool_strings off"),
    "ro_off": pr("readonly_strings off"),
    "bclr": pr("ppc_opt_bclr_bcctr off"),
})
