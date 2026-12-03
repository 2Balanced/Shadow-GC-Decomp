"""Wave 52 (G2): fn_8005A9D0 with the lifetime pass off and values that share a register in retail
written into one variable (kind and the contact list both r20 in retail)."""
SCORE = ["fn_8005A9D0"]
DEF = "#pragma opt_dead_assignments off\nextern \"C\" HitResult fn_8005A9D0("
LT = "#pragma opt_dead_assignments off\n#pragma opt_lifetimes off\nextern \"C\" HitResult fn_8005A9D0("
CL = "    UnkColliContacts_8001EE04 *contacts = fn_80021FE4(world, &line, 3, kind, LineFilter, &filter);\n    if (contacts != 0) {"
REPL = {
    "base": [],
    "lt": [(DEF, LT)],
    "lt_kind": [(DEF, LT), (CL, "    kind = (int)fn_80021FE4(world, &line, 3, kind, LineFilter, &filter);\n    UnkColliContacts_8001EE04 *contacts = (UnkColliContacts_8001EE04 *)kind;\n    if (contacts != 0) {")],
    "lt_kind2": [(DEF, LT), (CL, "    kind = (int)fn_80021FE4(world, &line, 3, kind, LineFilter, &filter);\n#define contacts ((UnkColliContacts_8001EE04 *)kind)\n    if (contacts != 0) {"),
                 ("#pragma opt_dead_assignments reset", "#undef contacts\n#pragma opt_dead_assignments reset")],
}
