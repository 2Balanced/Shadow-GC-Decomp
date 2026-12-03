"""Wave 50: TVehicleCarMove::UpdateModel. tools/colsim.py (build/t search): retail's registers need the
third loop's spin offset (the strength-reduced i*4) numbered with the front end's values, as a
named local would be; forms of that loop."""
SCORE = ["UpdateModel__Q27Vehicle15TVehicleCarMoveFv"]
def _function(unit, anchor):
    import os
    s = open(os.path.join(os.path.dirname(__file__), "..", "src", unit), newline="").read()
    s = s.replace("\r\n", "\n")
    a = s.index(anchor)
    return s[a:s.index("\n}\n", a) + 3]
F = _function("Game/TVehicleCarMove.cpp", "void TVehicleCarMove::UpdateModel() {")
L3 = "    for (i = 0; i < 4; i++) {\n        void *node;\n        switch (i) {\n"
SP = "ToDegrees(state.m_model.m_spin[i])"
assert L3 in F and SP in F
REPL = {"base": []}
OFF = "ToDegrees(*reinterpret_cast<float *>(reinterpret_cast<u8 *>(state.m_model.m_spin) + offset))"
L3o = "    for (i = 0, offset = 0; i < 4; i++, offset += 4) {\n        void *node;\n        switch (i) {\n"
TOPS = {
    "first": ("void TVehicleCarMove::UpdateModel() {\n", "void TVehicleCarMove::UpdateModel() {\n    int offset;\n"),
    "afterFrame": ("    void *frame;\n", "    void *frame;\n    int offset;\n"),
    "afterModel": ("    RwFrame *model;\n", "    RwFrame *model;\n    int offset;\n"),
    "beforeLoop": (L3, "    int offset;\n" + L3),
    "afterI": ("    int i;\n", "    int i;\n    int offset;\n"),
}
for k, (o, n) in TOPS.items():
    G = F.replace(o, n, 1).replace(L3, L3o).replace(SP, OFF)
    REPL["off_" + k] = [(F, G)]
    G2 = F.replace(o, n.replace("int offset", "u32 offset"), 1).replace(L3, L3o).replace(SP, OFF)
    REPL["offu_" + k] = [(F, G2)]
for nm, expr in {"paren": "ToDegrees(*reinterpret_cast<float *>(reinterpret_cast<u8 *>(&state) + (offset + 0x8C)))",
                 "idx": "ToDegrees(reinterpret_cast<float *>(&state)[(offset + 0x8C) / 4])"}.items():
    o, n = TOPS["first"]
    REPL["x_" + nm] = [(F, F.replace(o, n, 1).replace(L3, L3o).replace(SP, expr))]
