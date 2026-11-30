"""Wave 46 (g1): fn_8040D9EC. alloctrace: the state pointer is merged into the address temporary
(v40), which ranks above every declared local; retail colours status, buttons, old, state, changed,
i.e. the state as a declared local between old and changed."""
SCORE = ["fn_8040D9EC"]
NL = chr(10)
TOP = ("            UnkPad_8040DB6C *pad = &manager->m_pads[i];" + NL + "            PadState *state = &states[i];" + NL +
       "            s32 status = pad->m_status;" + NL)
C0 = "                u32 buttons = state->m_buttons;" + NL + "                u32 old = pad->m_state.m_down;" + NL
CH = "                    u32 changed = old ^ buttons;" + NL
F = "void fn_8040D9EC(UnkPadManager_8040DC5C *manager) {"
P1 = "#pragma opt_propagation off" + NL
P2 = "#pragma opt_propagation reset" + NL
def decl(order, prop=True, init_state_top=True):
    names = {"pad": "UnkPad_8040DB6C *pad;", "status": "s32 status;", "buttons": "u32 buttons;", "old": "u32 old;", "state": "PadState *state;", "changed": "u32 changed;"}
    d = "".join("            " + names[n] + NL for n in order)
    r = [(TOP, d + "            pad = &manager->m_pads[i];" + NL + "            state = &states[i];" + NL + "            status = pad->m_status;" + NL),
         (C0, "                buttons = state->m_buttons;" + NL + "                old = pad->m_state.m_down;" + NL),
         (CH, "                    changed = old ^ buttons;" + NL)]
    if not prop:
        r = [(F, P1 + F), ("/* Installs the implementation", P2 + "/* Installs the implementation")] + r
    return r
import itertools
REPL = {}
for o in [("pad", "status", "buttons", "old", "state", "changed"), ("status", "buttons", "old", "state", "changed", "pad"), ("pad", "status", "buttons", "old", "changed", "state")]:
    for prop in (True, False):
        REPL["_".join(x[:2] for x in o) + ("" if prop else "_np")] = decl(o, prop)
O = ("pad", "status", "buttons", "old", "state", "changed")
for prop in (True, False):
    sfx = "" if prop else "_np"
    base = decl(O, prop)
    for k, s in {"pluseq": "state = states;" + NL + "            state += i;", "iplus": "state = i + states;", "plus": "state = states + i;",
                 "bytes": "state = (PadState *)((u8 *)states + i * sizeof(PadState));"}.items():
        REPL[k + sfx] = [(a, b.replace("            state = &states[i];", "            " + s)) for a, b in base]
DEF = "                pad->m_status = states[i].m_state;"
for k in ("bytes", "bytes_np", "pluseq", "pluseq_np"):
    REPL[k + "_def"] = REPL[k] + [(DEF, "                pad->m_status = state->m_state;")]
for k in ("bytes", "bytes_np"):
    REPL[k + "_def2"] = REPL[k] + [(DEF, "                pad->m_status = ((PadState *)((u8 *)states + i * sizeof(PadState)))->m_state;")]
for k in ("pluseq", "pluseq_np"):
    REPL[k + "_def2"] = REPL[k] + [(DEF, "                pad->m_status = (states + i)->m_state;")]
C1 = "#pragma opt_common_subs off" + NL
C2 = "#pragma opt_common_subs reset" + NL
CS = [(F, C1 + F), ("/* Installs the implementation", C2 + "/* Installs the implementation")]
for k in ("bytes", "pluseq", "plus", "iplus"):
    REPL[k + "_cs_def"] = CS + REPL[k] + [(DEF, "                pad->m_status = state->m_state;")]
    REPL[k + "_cs"] = CS + REPL[k]
REPL["base_cs_def"] = CS + decl(O) + [(DEF, "                pad->m_status = state->m_state;")]
REPL["orig_cs_def"] = CS + [(DEF, "                pad->m_status = state->m_state;")]
SW = "            switch (state->m_state) {"
for k in ("bytes", "pluseq", "plus", "bytes_np", "pluseq_np"):
    REPL[k + "_sw"] = REPL[k] + [(SW, "            switch (states[i].m_state) {"), (DEF, "                pad->m_status = state->m_state;")]
    REPL[k + "_sw2"] = REPL[k] + [(SW, "            switch (states[i].m_state) {")]
PA = [(F, "#pragma opt_pointer_analysis on" + NL + F), ("/* Installs the implementation", "#pragma opt_pointer_analysis reset" + NL + "/* Installs the implementation")]
for k in ("bytes", "pluseq", "plus", "iplus"):
    REPL[k + "_pa"] = PA + REPL[k]
    REPL[k + "_pa_def"] = PA + REPL[k] + [(DEF, "                pad->m_status = state->m_state;")]
REPL["orig_pa"] = PA
MS = "                pad->m_status = state->m_state;" + NL
B0 = "                buttons = state->m_buttons;" + NL
O0 = "                old = pad->m_state.m_down;" + NL
for k in ("bytes", "pluseq"):
    REPL[k + "_bfirst"] = [(MS + B0, B0 + MS)] + REPL[k] if False else None
def after(base, pairs):
    return base + pairs
for k in ("bytes", "pluseq"):
    REPL[k + "_bfirst"] = after(REPL[k], [(MS + B0, B0 + MS)])
    REPL[k + "_bofirst"] = after(REPL[k], [(MS + B0 + O0, B0 + O0 + MS)])
    REPL[k + "_ofirst"] = after(REPL[k], [(MS + B0 + O0, O0 + MS + B0)])
