"""Wave 54 (agent G3): fn_8043CA7C: colsim's greedy (case 0's doubled bank address numbered just above start, case 25's
loop start above the offset)."""
exec(open("probes/Game_gcaxSndVoice_W54G3.py", encoding="utf-8").read().split("REPL = {")[0])
C0 = """        u32 start = ((GcaxSample *)sample)->m_offset * 2 + (lbl_805F1404->m_aramBanks[bank].m_address * 2 + ((GcaxSample *)sample)->m_loopStart);
        u32 end = ((GcaxSample *)sample)->m_offset * 2 + (lbl_805F1404->m_aramBanks[bank].m_address * 2 + ((GcaxSample *)sample)->m_end);
        u32 current = ((GcaxSample *)sample)->m_offset * 2 + (lbl_805F1404->m_aramBanks[bank].m_address * 2 + ((GcaxSample *)sample)->m_current);"""
REPL = {"base": []}
C0V = {
 "a2": "        u32 addr = lbl_805F1404->m_aramBanks[bank].m_address * 2;\n" + C0.replace("lbl_805F1404->m_aramBanks[bank].m_address * 2", "addr"),
 "a1": "        u32 addr = lbl_805F1404->m_aramBanks[bank].m_address;\n" + C0.replace("lbl_805F1404->m_aramBanks[bank].m_address * 2", "addr * 2"),
 "a2s": "        u32 addr;\n        addr = lbl_805F1404->m_aramBanks[bank].m_address * 2;\n" + C0.replace("lbl_805F1404->m_aramBanks[bank].m_address * 2", "addr"),
}
C25 = {"same": OLD, "swap": OLD.replace("m_loopStart + ((GcaxSample *)sample)->m_offset", "m_offset + ((GcaxSample *)sample)->m_loopStart")}
for a, c0 in C0V.items():
    for b, c25 in C25.items():
        for pr in ("", "prop"):
            r = [(C0, c0), (OLD, c25)]
            if pr:
                r.append(("        u32 start = ((GcaxSample *)sample)->m_offset * 2 + (addr", "        u32 start = ((GcaxSample *)sample)->m_offset * 2 + (addr"))
            REPL[a + "_" + b] = r
