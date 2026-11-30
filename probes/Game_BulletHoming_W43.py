"""Wave 43: the static initializer's restore (retail moves `lwz r31` up to right after the r31
store): opt_pointer_analysis and the other accepted pragmas for the whole file (the initializer
is generated at its end)."""
SCORE = ["__sinit_BulletHoming_cpp"]
TOP = "#include <boost/function.hpp>\n"
REC = "UnkBulletType_80546018 lbl_8051DD14 = {"
REPL = {}
for p, s in (("opt_pointer_analysis", "on"), ("opt_pointer_analysis", "off"), ("float_constants", "on"),
             ("float_constants", "off"), ("pool_strings", "off"), ("readonly_strings", "off"),
             ("ppc_opt_bclr_bcctr", "off"), ("ppc_opt_bclr_bcctr", "on"), ("opt_common_subs", "off"),
             ("opt_lifetimes", "off"), ("opt_dead_assignments", "off"), ("opt_propagation", "off"),
             ("pool_data", "off")):
    REPL["top_%s_%s" % (p, s)] = [(TOP, "#pragma %s %s\n" % (p, s) + TOP)]
    REPL["rec_%s_%s" % (p, s)] = [(REC, "#pragma %s %s\n" % (p, s) + REC)]
