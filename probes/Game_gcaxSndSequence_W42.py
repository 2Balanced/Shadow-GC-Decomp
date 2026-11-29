"""Wave 42: fn_8043FDF8 (retail stores the format through the sequence pointer, so the player is
dead and the file takes its r30): copy propagation off and other optimiser pragmas for it."""
SCORE = ["fn_8043FDF8"]
F = "int fn_8043FDF8(GcaxPlayer *player, int bank, u32 id, u32 flags) {"
E = "/* Stops the player's sequence. */"
def pr(p):
    return [(F, "#pragma " + p + "\n" + F), (E, "#pragma " + p.split()[0] + " reset\n" + E)]
REPL = {"base": []}
for p in ["opt_propagation off", "opt_common_subs off", "opt_dead_assignments off", "opt_lifetimes off", "opt_strength_reduction off", "opt_loop_invariants off"]:
    REPL["p_" + p.split()[0]] = pr(p)
S = """    sequence = &player->m_sequence;
    file = (u8 *)table + (*entry & 0xFFFFFF);
    sequence->m_format = *(u16 *)(file + 0x10);
    memset(sequence, 0, sizeof(GcaxSequence));
"""
REPL.update({
  "cast_addr": [(S, S.replace("    sequence = &player->m_sequence;\n", "    sequence = (GcaxSequence *)((u8 *)player + 0x48);\n"))],
  "fmt_ptr": [(S, S.replace("    sequence->m_format = *(u16 *)(file + 0x10);\n", "    {\n        u16 *format = &sequence->m_format;\n        *format = *(u16 *)(file + 0x10);\n    }\n"))],
  "void_dst": [(S, "    sequence = &player->m_sequence;\n    file = (u8 *)table + (*entry & 0xFFFFFF);\n    {\n        void *dst = sequence;\n        *(u16 *)dst = *(u16 *)(file + 0x10);\n        memset(dst, 0, sizeof(GcaxSequence));\n    }\n")],
  "fmt_arr": [(S, S.replace("    sequence->m_format = *(u16 *)(file + 0x10);\n", "    *(u16 *)sequence = *(u16 *)(file + 0x10);\n"))],
  "prag_fmt_ptr": pr("opt_propagation off") + [(S, S.replace("    sequence->m_format = *(u16 *)(file + 0x10);\n", "    {\n        u16 *format = &sequence->m_format;\n        *format = *(u16 *)(file + 0x10);\n    }\n"))],
  "prag_void_dst": pr("opt_propagation off") + [(S, "    sequence = &player->m_sequence;\n    file = (u8 *)table + (*entry & 0xFFFFFF);\n    {\n        void *dst = sequence;\n        *(u16 *)dst = *(u16 *)(file + 0x10);\n        memset(dst, 0, sizeof(GcaxSequence));\n    }\n")],
  "prag_cast_addr": pr("opt_propagation off") + [(S, S.replace("    sequence = &player->m_sequence;\n", "    sequence = (GcaxSequence *)((u8 *)player + 0x48);\n"))],
})
REPL["p_peephole"] = pr("peephole off")
REPL["p_sched"] = pr("scheduling off")
REPL["p_peep_prop"] = [(F, "#pragma peephole off\n#pragma opt_propagation off\n" + F), (E, "#pragma peephole reset\n#pragma opt_propagation reset\n" + E)]
