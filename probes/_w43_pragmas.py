"""Wave 43 helper: wrap one function of a unit's source in each scoped optimizer pragma."""
PRAGMAS = (("opt_common_subs", "off"), ("opt_loop_invariants", "off"), ("opt_lifetimes", "off"),
           ("opt_pointer_analysis", "on"), ("opt_propagation", "off"), ("opt_dead_assignments", "off"),
           ("opt_strength_reduction", "off"), ("opt_dead_code", "off"))


def function_text(src, head):
    s = src.index(head)
    e = src.index("\n}\n", s) + 3
    return src[s:e]


def wrap(fn, pairs):
    pre = "".join("#pragma %s %s\n" % (p, st) for p, st in pairs)
    post = "".join("#pragma %s reset\n" % p for p, st in pairs)
    return pre + fn + post


def variants(src, head, prefix=""):
    fn = function_text(src, head)
    out = {prefix + "base": []}
    for p, st in PRAGMAS:
        out[prefix + p] = [(fn, wrap(fn, [(p, st)]))]
    out[prefix + "pa_cs"] = [(fn, wrap(fn, [("opt_pointer_analysis", "on"), ("opt_common_subs", "off")]))]
    out[prefix + "pa_li"] = [(fn, wrap(fn, [("opt_pointer_analysis", "on"), ("opt_loop_invariants", "off")]))]
    out[prefix + "pa_lt"] = [(fn, wrap(fn, [("opt_pointer_analysis", "on"), ("opt_lifetimes", "off")]))]
    out[prefix + "cs_lt"] = [(fn, wrap(fn, [("opt_common_subs", "off"), ("opt_lifetimes", "off")]))]
    out[prefix + "li_lt"] = [(fn, wrap(fn, [("opt_loop_invariants", "off"), ("opt_lifetimes", "off")]))]
    return out
