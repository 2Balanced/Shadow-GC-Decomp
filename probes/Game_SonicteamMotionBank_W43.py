"""Wave 43: fn_80413318: retail gives entry (declared first) r31, GC/2.7 gives it the last saved
register. The search loop's variable as entry itself (one variable, two live ranges: the loop's
in a scratch register, the allocation's in r31)."""
SCORE = ["fn_80413318"]
LOOP = """            for (other = bank->m_entries; other != 0; other = other->m_next) {
                if (other->m_id == id) {
                    other->m_refs++;
                    return;
                }
                prev = other;
            }
"""
LOOP_E = LOOP.replace("other", "entry")
OD = "    MotionBankEntry *other;\n"
REPL = {
    "base": [],
    "entry_loop": [(LOOP, LOOP_E), (OD, "")],
    "entry_loop_keepdecl": [(LOOP, LOOP_E)],
}
