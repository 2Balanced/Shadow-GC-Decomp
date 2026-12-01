"""Wave 49 (r2): fn_8046C0D4 under opt_dead_assignments off with the end variable: the mesh offset's
zero as a copy of the counter's (retail mr r27,r25)."""
SCORE = ["fn_8046C0D4"]
SIG = "RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {"
END = "    fn_80394F2C();\n    return entry;\n}\n"
D = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    for (k = 0, offset = 0;"
DECL = "    u32 listSize;\n\n    desc = fn_8046BEC4(geom);"
E = "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n"
REPL = {}
loops = {
  "ch1": "    for (offset = k = 0;",
  "ch2": "    for (k = offset = 0;",
  "pre1": "    offset = k = 0;\n    for (;",
  "pre2": "    k = 0;\n    offset = 0;\n    for (;",
  "preE": "    k = 0;\n    offset = k;\n    for (;",
  "kfirst": "    for (k = 0, offset = 0;",
}
order = {"Ek": E, "kE": None}
for ln, l in loops.items():
    for on in ("Ek", "kE"):
        if on == "Ek":
            body = E + l
        else:
            # zero the counter ahead of the end sum
            if l.startswith("    for"):
                continue
            pre, rest = l.rsplit("    for (;", 1)
            body = pre + E + "    for (;" + rest
        for pr2 in ("", "opt_lifetimes", "opt_propagation", "opt_common_subs", "opt_loop_invariants"):
            r = [(D, body), (DECL, "    u32 listSize;\n    u32 end;\n\n    desc = fn_8046BEC4(geom);"),
                 (SIG, "#pragma opt_dead_assignments off\n" + ("#pragma %s off\n" % pr2 if pr2 else "") + SIG),
                 (END, END + "#pragma opt_dead_assignments reset\n" + ("#pragma %s reset\n" % pr2 if pr2 else ""))]
            REPL["%s_%s_%s" % (ln, on, pr2 or "x")] = r
