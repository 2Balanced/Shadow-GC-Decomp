"""Wave 49 (t1): Impl::Draw, the alpha argument's conversion (a dead clrlwi deleted between the
scheduler's passes makes the loop body be scheduled again after allocation)."""
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
REPL = {}
FORMS = {
    "u8f": "(u8){p}->m_alpha",
    "u8i": "(u8)(int){p}->m_alpha",
    "u32": "(u32){p}->m_alpha",
    "s8": "(s8){p}->m_alpha",
    "u16": "(u16){p}->m_alpha",
    "s16": "(s16){p}->m_alpha",
    "flt": "{p}->m_alpha",
}
for k, f in FORMS.items():
    REPL[k] = [("(int)newest->m_alpha)", f.format(p="newest") + ")"), ("(int)point->m_alpha)", f.format(p="point") + ")")]
