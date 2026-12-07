"""Wave 53 (R1): fn_8045D3A8: the strip reached through a converted parameter (an integer or a
byte pointer), so that its pointer is a hoisted back-end value after the /3 constant."""
SCORE = ["fn_8045D3A8"]
SIG = "u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge,"
def V(ptype, expr):
    return [(SIG, "#define strip (%s)\nu32 fn_8045D3A8(%s stripArg, TriStripEdge *edge," % (expr, ptype)),
            ("    return count;\n}\n", "    return count;\n}\n#undef strip\n"),
            ("fn_8045D3A8(forward,", "fn_8045D3A8((%s)forward," % ptype),
            ("fn_8045D3A8(backward,", "fn_8045D3A8((%s)backward," % ptype)]
REPL = {
 "u32": V("u32", "(TriStripList *)stripArg"),
 "s32": V("s32", "(TriStripList *)stripArg"),
 "u8p": V("u8 *", "(TriStripList *)stripArg"),
 "u32arr": V("u32 *", "((TriStripList *)stripArg)"),
}
