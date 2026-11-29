"""Wave 42: fn_80412BFC's bare name (retail r31, above the parameters)."""
SCORE = ["fn_80413318"]
H = """u16 fn_80412BFC(void *data, const char *path, void (*release)(void *data), int autoId) {
    const char *separator = "/";
"""
N = """    const char *name = path;
    char *found = fn_803AC6C0(path, separator);
    while (found != 0) {
        name = found + strlen(separator);
        found = fn_803AC6C0(name, separator);
    }
"""
H2 = """u16 fn_80412BFC(void *data, const char *path, void (*release)(void *data), int autoId) {
"""
REPL = {
    "lit": [(H, H2), (N, N.replace("separator", '"/"'))],
    "lit_name_top": [(H, H2 + "    const char *name;\n"), (N, N.replace("separator", '"/"').replace("    const char *name = path;\n", "    name = path;\n"))],
    "name_top_sep": [(H, H2 + "    const char *name;\n    const char *separator = \"/\";\n"), (N, N.replace("    const char *name = path;\n", "    name = path;\n"))],
    "name_top_sep_static": [(H, H2 + "    const char *name;\n    static const char *separator = \"/\";\n"), (N, N.replace("    const char *name = path;\n", "    name = path;\n"))],
    "sep_array": [(H, H2 + "    const char *name;\n"), (N, N.replace("    const char *name = path;\n", "    name = path;\n").replace("separator", 'SEP_'))],
}
REPL["sep_array"].insert(0, (H, "#define SEP_ \"/\"\n" + H))
REPL["sep_array"] = [REPL["sep_array"][0]] + [(H2 + "    const char *name;\n" if False else H, H2 + "    const char *name;\n")] + REPL["sep_array"][3:]
EV = """            if (desc->m_eventAddr != 0) {
                eventOffset = desc->m_eventAddr & 0x1F;
            } else {
                eventOffset = 0;
            }
"""
EVS = {
    "ev_two": """            if (desc->m_eventAddr != 0) {
                eventOffset = desc->m_eventAddr;
                eventOffset &= 0x1F;
            } else {
                eventOffset = 0;
            }
""",
    "ev_inv": """            if (desc->m_eventAddr == 0) {
                eventOffset = 0;
            } else {
                eventOffset = desc->m_eventAddr & 0x1F;
            }
""",
    "ev_mod": """            if (desc->m_eventAddr != 0) {
                eventOffset = desc->m_eventAddr % 32;
            } else {
                eventOffset = 0;
            }
""",
    "ev_cast": """            if (desc->m_eventAddr != 0) {
                eventOffset = (s32)(desc->m_eventAddr & 0x1F);
            } else {
                eventOffset = 0;
            }
""",
    "ev_ptr": """            if (desc->m_eventAddr != 0) {
                eventOffset = (u32)desc->m_eventAddr & 0x1F;
            } else {
                eventOffset = 0;
            }
""",
}
for k, v in EVS.items():
    REPL[k] = [(EV, v)]
    REPL[k + "_u32"] = [(EV, v), ("    s32 eventOffset;\n", "    u32 eventOffset;\n")]
DH = """void fn_80413318(u16 id) {
    MotionBankEntry *entry;
    s32 eventOffset;
"""
TWO = EVS["ev_two"]
REPL["two_dummy"] = [(EV, TWO), (DH, "void fn_80413318(u16 id) {\n    s32 unused;\n    MotionBankEntry *entry;\n    s32 eventOffset;\n")]
REPL["two_entry2"] = [(EV, TWO), (DH, "void fn_80413318(u16 id) {\n    s32 eventOffset;\n    MotionBankEntry *entry;\n")]
REPL["two_entrylast"] = [(EV, TWO), (DH, "void fn_80413318(u16 id) {\n    s32 eventOffset;\n"), ("    MotionBankEntry *other;\n", "    MotionBankEntry *other;\n    MotionBankEntry *entry;\n")]
REPL["two_prag"] = [(EV, TWO), (DH, "#pragma opt_propagation off\n" + DH), ("/* Drops a reference to a motion. */", "#pragma opt_propagation reset\n/* Drops a reference to a motion. */")]
