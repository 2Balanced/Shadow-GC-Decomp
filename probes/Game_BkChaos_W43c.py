"""Wave 43, round 3: StretchCallback - wave 41's best (copy propagation off, `u32 index =
param->m_id != 0x1774`, 6 rows) combined with the index and the chaos through inline functions."""
import itertools

SCORE = ["StretchCallback__7BkChaosFP19_stMtnCallbackParam"]
SIG = [("param", r"^mr\s+(r\d+),r3$"), ("index", r"^subfe\s+(r\d+),r0,r4$")]
F = "static void StretchCallback(_stMtnCallbackParam *param) {\n"
I = "    int index = param->m_id == 0x1774 ? 0 : 1;\n"
C = "    BkChaos *chaos = static_cast<BkChaos *>(param->m_data);\n"
P0 = "#pragma opt_propagation off\n"
P1 = "#pragma opt_propagation reset\n"
HELP = ("static inline u32 NodeIndex(const _stMtnCallbackParam *param) {\n    return param->m_id != 0x1774;\n}\n"
        "static inline u32 NodeIndexT(const _stMtnCallbackParam *param) {\n    return param->m_id == 0x1774 ? 0 : 1;\n}\n"
        "static inline BkChaos *ChaosOf(const _stMtnCallbackParam *param) {\n    return static_cast<BkChaos *>(param->m_data);\n}\n")
IDX = {
    "ne": "    u32 index = param->m_id != 0x1774;\n",
    "tern": "    u32 index = param->m_id == 0x1774 ? 0 : 1;\n",
    "inl": "    u32 index = NodeIndex(param);\n",
    "inlt": "    u32 index = NodeIndexT(param);\n",
}
CH = {"plain": C, "inl": "    BkChaos *chaos = ChaosOf(param);\n"}
REPL = {}
for (ik, iv), (ck, cv), prag in itertools.product(IDX.items(), CH.items(), (True, False)):
    if not prag and ik in ("ne", "tern") and ck == "plain":
        continue
    name = f"{'p_' if prag else ''}{ik}_{ck}"
    rep = [(F, (P0 if prag else "") + HELP + F), (I, iv)]
    if cv != C:
        rep.append((C, cv))
    REPL[name] = rep
