"""Wave 43: fn_80043FB8 (retail copies dst to start fourth, after the flags, the input and the bit
count, and has no blr after the loop): the start and the set-up through copies and pragmas."""
SCORE = ["fn_80043FB8"]
FD = 'extern "C" u32 fn_80043FB8(const u8 *src, u8 *dst) {'
ND = "TExpandNotice::TExpandNotice(void *owner, Task *parent, ExpandCallback callback, u32 size, void *arg)"
SET = "    flags = *src;\n    in = src + 1;\n    bits = 9;\n    start = dst;\n"
V = {
  "start_copy": [(SET, "    u8 *out = dst;\n    flags = *src;\n    in = src + 1;\n    bits = 9;\n    start = out;\n")],
  "in_first": [(SET, "    in = src + 1;\n    flags = *src;\n    bits = 9;\n    start = dst;\n")],
  "flags_in": [(SET, "    flags = *src;\n    in = src;\n    in++;\n    bits = 9;\n    start = dst;\n")],
  "start_const": [(SET, "    flags = *src;\n    in = src + 1;\n    bits = 9;\n    u8 *const begin = dst;\n    start = begin;\n")],
}
REPL = {}
for k, v in V.items():
    REPL["n_" + k] = v
    REPL["p_" + k] = v + [(FD, "#pragma opt_propagation off\n" + FD), (ND, "#pragma opt_propagation reset\n" + ND)]
    REPL["d_" + k] = v + [(FD, "#pragma opt_dead_assignments off\n" + FD), (ND, "#pragma opt_dead_assignments reset\n" + ND)]
