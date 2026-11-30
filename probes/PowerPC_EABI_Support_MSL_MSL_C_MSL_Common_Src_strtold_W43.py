"""Wave 43: __strtold - retail colours the locals first and read, context and overflow after them
(r16-r18); this source gives the three parameters r29-r31. Probed: const parameters, const copies
declared after the locals (a const copy of a parameter is not merged back into it under GC/2.7),
register parameters, and the reader called through a copy of the macro without the dereference."""
F = "__strtold"
SCORE = [F]
SIG = "long double __strtold(int maxWidth, ReadFn read, void *context, int *charsScanned, int *overflow) {\n"
SIGU = "long double __strtold(int maxWidth, ReadFn read_, void *context_, int *charsScanned, int *overflow_) {\n"
LAST = "    short hexExponent = 0;\n"
FETCH = "#define Fetch() (count++, (*read)(context, 0, READ_GET_CHAR))\n#define Unfetch(c) (*read)(context, c, READ_UNGET_CHAR)\n"
REPL = {
    "base": [],
    "const_params": [(SIG, SIG.replace("ReadFn read", "ReadFn const read").replace("void *context", "void *const context").replace("int *overflow", "int *const overflow"))],
    "reg_params": [(SIG, SIG.replace("ReadFn read", "register ReadFn read").replace("void *context", "register void *context").replace("int *overflow", "register int *overflow"))],
    "cc_rco": [(SIG, SIGU), (LAST, LAST + "    ReadFn const read = read_;\n    void *const context = context_;\n    int *const overflow = overflow_;\n")],
    "cc_ocr": [(SIG, SIGU), (LAST, LAST + "    int *const overflow = overflow_;\n    void *const context = context_;\n    ReadFn const read = read_;\n")],
    "nodot": [(FETCH, FETCH.replace("(*read)", "read"))],
}

# Round 2: every order and subset of the const copies (cc_rco gave 224).
import itertools as _it
_C = {"r": ("ReadFn read,", "ReadFn read_,", "    ReadFn const read = read_;\n"),
      "c": ("void *context,", "void *context_,", "    void *const context = context_;\n"),
      "o": ("int *overflow)", "int *overflow_)", "    int *const overflow = overflow_;\n")}
R2 = {}
for n in (1, 2, 3):
    for combo in _it.permutations("rco", n):
        sig = SIG
        decl = ""
        for c in combo:
            sig = sig.replace(_C[c][0], _C[c][1])
            decl += _C[c][2]
        R2["cc_" + "".join(combo)] = [(SIG, sig), (LAST, LAST + decl)]
REPL = R2

# Round 3: overflow's copy is merged back (cc_o == base); give overflow an untyped parameter and a
# typed local of its own, with the const copies of read and context.
RC = "    ReadFn const read = read_;\n    void *const context = context_;\n"
SIGV = SIG.replace("ReadFn read,", "ReadFn read_,").replace("void *context,", "void *context_,").replace("int *overflow)", "void *overflow_)")
REPL = {
    "v_rc_oc": [(SIG, SIGV), (LAST, LAST + RC + "    int *const overflow = overflow_;\n")],
    "v_rc_o": [(SIG, SIGV), (LAST, LAST + RC + "    int *overflow = overflow_;\n")],
    "v_oc_rc": [(SIG, SIGV), (LAST, LAST + "    int *const overflow = overflow_;\n" + RC)],
    "v_o_rc": [(SIG, SIGV), (LAST, LAST + "    int *overflow = overflow_;\n" + RC)],
    "v_rc_oc_first": [(SIG, SIGV), (LAST, LAST + RC), ("    int state = STATE_START;\n", "    int *const overflow = overflow_;\n    int state = STATE_START;\n")],
}
