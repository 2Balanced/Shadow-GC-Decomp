"""sfd_adx file-wide pragma probes (wave 50, C4)."""
SCORE = ["fn_803ED5D8","fn_803ED6A8","fn_803ED748","fn_803ED894","fn_803ED8C0","fn_803ED928","fn_803EDA0C","fn_803EDB08","fn_803EDD18","fn_803EDED0","fn_803EE000","fn_803EE174","fn_803EE3F4","fn_803EE504","fn_803EEA04"]
I = "#include <CRI/c6.h>\n"
E = "const u8 lbl_80518598[0x14] = {0};"
REPL = {"base": []}
for p in ["opt_lifetimes off", "opt_propagation off", "opt_common_subs off", "opt_loop_invariants off", "opt_dead_assignments off", "opt_strength_reduction off", "opt_pointer_analysis on", "scheduling once"]:
    REPL["top_" + p.split()[0]] = [(I, I + "#pragma " + p + "\n")]
    REPL["end_" + p.split()[0]] = [(E, E + "\n#pragma " + p + "\n")]
