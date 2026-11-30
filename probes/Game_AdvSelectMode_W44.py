"""Wave 44: UpdateMap.  Retail ranks keys and this above the pooled bases and the locals; tried
here: the body as an inline member (its parameters become the inliner's temporaries)."""
SCORE = ["UpdateMap__Q37AdvReal10SelectMode6ScreenFb"]
D = "    void UpdateMap(bool keys);\n"
H = "void Screen::UpdateMap(bool keys) {\n    m_text.m_mode = 3;\n"
REPL = {
    "base": [],
    "inl_body": [(D, D + "    void UpdateMapBody(bool keys);\n"), (H, "inline void Screen::UpdateMapBody(bool keys) {\n    m_text.m_mode = 3;\n")],
}
T = "                         s_cursor.m_values.m_bossList && i == s_cursor.m_values.m_boss, keys);\n            }\n        }\n    }\n}\n"
W = "\nvoid Screen::UpdateMap(bool keys) {\n    UpdateMapBody(keys);\n}\n"
REPL["inl_body"].append((T, T + W))
REPL["inl_static"] = [(H, "static inline void UpdateMapBody(Screen *self, bool keys) {\n    self->m_text.m_mode = 3;\n"), (T, T + "\nvoid Screen::UpdateMap(bool keys) {\n    UpdateMapBody(this, keys);\n}\n")]
REPL["keys_first_use"] = [(H, "void Screen::UpdateMap(bool keys) {\n    bool k = keys;\n    Screen *self = this;\n    self->m_text.m_mode = 3;\n")]
