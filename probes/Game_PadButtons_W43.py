"""Wave 43: fn_80356190 (retail: counter r27, mask r28, pad r29, row r30, offset r31; GC/2.7 trades
the counter and the pad) with the lifetimes and propagation pragmas and declaration orders."""
SCORE = ["fn_80356190"]
FN = """extern "C" bool fn_80356190(int button, int pad) {
    for (int i = 0; i < 3; i++) {
        u32 mask = s_buttons[button][i];
        if (mask != 0 && fn_80356214(fn_80051734(), pad, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}
"""
BOD = {
 "cur": FN,
 "i_top": """extern "C" bool fn_80356190(int button, int pad) {
    int i;
    for (i = 0; i < 3; i++) {
        u32 mask = s_buttons[button][i];
        if (mask != 0 && fn_80356214(fn_80051734(), pad, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}
""",
 "mask_i": """extern "C" bool fn_80356190(int button, int pad) {
    u32 mask;
    int i;
    for (i = 0; i < 3; i++) {
        mask = s_buttons[button][i];
        if (mask != 0 && fn_80356214(fn_80051734(), pad, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}
""",
 "i_mask": """extern "C" bool fn_80356190(int button, int pad) {
    int i;
    u32 mask;
    for (i = 0; i < 3; i++) {
        mask = s_buttons[button][i];
        if (mask != 0 && fn_80356214(fn_80051734(), pad, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}
""",
 "pcopy_i": """extern "C" bool fn_80356190(int button, int pad) {
    int p = pad;
    for (int i = 0; i < 3; i++) {
        u32 mask = s_buttons[button][i];
        if (mask != 0 && fn_80356214(fn_80051734(), p, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}
""",
 "i_pcopy": """extern "C" bool fn_80356190(int button, int pad) {
    int i;
    int p = pad;
    for (i = 0; i < 3; i++) {
        u32 mask = s_buttons[button][i];
        if (mask != 0 && fn_80356214(fn_80051734(), p, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}
""",
 "x_i_mask_p": """extern "C" bool fn_80356190(int button, int pad) {
    int x;
    int i;
    u32 mask;
    for (i = 0; i < 3; i++) {
        mask = s_buttons[button][i];
        x = pad;
        if (mask != 0 && fn_80356214(fn_80051734(), x, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}
""",
}
PR = {"": ("", ""), "lt_": ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n"),
      "pr_": ("#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"),
      "lp_": ("#pragma opt_lifetimes off\n#pragma opt_propagation off\n", "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n")}
REPL = {}
for pn, (a, b) in PR.items():
    for bn, body in BOD.items():
        REPL[pn + bn] = [(FN, a + body + b)]

BOD2 = {
 "cpad": FN.replace("    for (int i = 0;", "    const int p = pad;\n    for (int i = 0;").replace("fn_80051734(), pad,", "fn_80051734(), p,"),
 "inl_row": """static inline bool AnyHeld(const u32 *row, int pad) {
    for (int i = 0; i < 3; i++) {
        u32 mask = row[i];
        if (mask != 0 && fn_80356214(fn_80051734(), pad, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}
extern "C" bool fn_80356190(int button, int pad) {
    return AnyHeld(s_buttons[button], pad);
}
""",
 "inl_bp": """static inline bool AnyHeld(int button, int pad) {
    for (int i = 0; i < 3; i++) {
        u32 mask = s_buttons[button][i];
        if (mask != 0 && fn_80356214(fn_80051734(), pad, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}
extern "C" bool fn_80356190(int button, int pad) {
    return AnyHeld(button, pad);
}
""",
 "dowhile": """extern "C" bool fn_80356190(int button, int pad) {
    int i = 0;
    do {
        u32 mask = s_buttons[button][i];
        if (mask != 0 && fn_80356214(fn_80051734(), pad, mask, 12, 1)) {
            return true;
        }
        i++;
    } while (i < 3);
    return false;
}
""",
 "padfirst_arg": FN.replace("    for (int i = 0;", "    int p;\n    for (int i = 0;").replace("        u32 mask = s_buttons[button][i];\n", "        u32 mask = s_buttons[button][i];\n        p = pad;\n").replace("fn_80051734(), pad,", "fn_80051734(), p,"),
}
for bn, body in BOD2.items():
    REPL[bn] = [(FN, body)]
    REPL["lt_" + bn] = [(FN, "#pragma opt_lifetimes off\n" + body + "#pragma opt_lifetimes reset\n")]
