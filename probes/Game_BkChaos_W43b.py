"""Wave 43, round 2: StretchCallback (retail: the parameter r31, the node index r27 tested unsigned;
GC/2.7 swaps them). The index and the chaos read through inline functions (compiler temporaries,
the lever of GadgetModelInfo's update), with u32, bool and int results."""
SCORE = ["StretchCallback__7BkChaosFP19_stMtnCallbackParam"]
SIG = [("param", r"^mr\s+(r\d+),r3$"), ("index", r"^subfe\s+(r\d+),r0,r4$")]
F = "static void StretchCallback(_stMtnCallbackParam *param) {\n"
I = "    int index = param->m_id == 0x1774 ? 0 : 1;\n"
C = "    BkChaos *chaos = static_cast<BkChaos *>(param->m_data);\n"
HELP = ("static inline u32 NodeIndex(const _stMtnCallbackParam *param) {\n    return param->m_id != 0x1774;\n}\n"
        "static inline u32 NodeIndexT(const _stMtnCallbackParam *param) {\n    return param->m_id == 0x1774 ? 0 : 1;\n}\n"
        "static inline int NodeIndexI(const _stMtnCallbackParam *param) {\n    return param->m_id == 0x1774 ? 0 : 1;\n}\n"
        "static inline bool NodeIndexB(const _stMtnCallbackParam *param) {\n    return param->m_id != 0x1774;\n}\n"
        "static inline BkChaos *ChaosOf(const _stMtnCallbackParam *param) {\n    return static_cast<BkChaos *>(param->m_data);\n}\n")
REPL = {
    "idx_u32": [(F, HELP + F), (I, "    u32 index = NodeIndex(param);\n")],
    "idx_u32t": [(F, HELP + F), (I, "    u32 index = NodeIndexT(param);\n")],
    "idx_int": [(F, HELP + F), (I, "    int index = NodeIndexI(param);\n")],
    "idx_bool": [(F, HELP + F), (I, "    bool index = NodeIndexB(param);\n")],
    "idx_u32_chaos": [(F, HELP + F), (I, "    u32 index = NodeIndex(param);\n"), (C, "    BkChaos *chaos = ChaosOf(param);\n")],
    "idx_u32t_chaos": [(F, HELP + F), (I, "    u32 index = NodeIndexT(param);\n"), (C, "    BkChaos *chaos = ChaosOf(param);\n")],
    "chaos": [(F, HELP + F), (C, "    BkChaos *chaos = ChaosOf(param);\n")],
    "u32_ternary": [(I, "    u32 index = param->m_id == 0x1774 ? 0 : 1;\n")],
}
