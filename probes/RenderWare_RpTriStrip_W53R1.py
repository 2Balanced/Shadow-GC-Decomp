"""Wave 53 (R1): fn_8045D3A8 with wave 52's levers: opt_lifetimes off (one node per name), and
pragma pairs with it."""
SCORE = ["fn_8045D3A8"]
HEAD = "u32 fn_8045D3A8(TriStripList *strip,"
TAIL = "    return count;\n}\n"
def P(*names):
    pre = "".join("#pragma %s\n" % n for n in names)
    post = "".join("#pragma %s reset\n" % n.split()[0] for n in names)
    return [(HEAD, pre + HEAD), (TAIL, TAIL + post)]
REPL = {
 "lo": P("opt_lifetimes off"),
 "lo_cs": P("opt_lifetimes off", "opt_common_subs off"),
 "lo_li": P("opt_lifetimes off", "opt_loop_invariants off"),
 "lo_pr": P("opt_lifetimes off", "opt_propagation off"),
 "lo_da": P("opt_lifetimes off", "opt_dead_assignments off"),
 "lo_pa": P("opt_lifetimes off", "opt_pointer_analysis on"),
}
