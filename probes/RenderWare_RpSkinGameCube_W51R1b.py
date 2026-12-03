"""Wave 51 (R1): fn_8044DD1C with the run read as fn_8044F740's (byte list indexed i * 2 + start,
start pre-doubled), with and without opt_strength_reduction off."""
SCORE = ["fn_8044DD1C", "fn_8044DE74"]
SIG = "void fn_8044DD1C(R2Skin *skin, u32 meshIndex, s32 normals) {"
END = "            id += 3;\n            bone++;\n        }\n    }\n}\n"
S = "    u32 start = counts[meshIndex * 2] & 0x7F;\n"
R = "        const R2SkinRLE *run = (const R2SkinRLE *)skin->split.meshRLE + i + start;\n        u32 bone = run->start;\n        u32 count = run->length;\n"
S2 = "    u32 start = (counts[meshIndex * 2] & 0x7F) * 2;\n"
RB = {
 "a": "        u32 bone = ((u8 *)skin->split.meshRLE)[i * 2 + start];\n        u32 count = ((u8 *)skin->split.meshRLE)[i * 2 + start + 1];\n",
 "b": "        u32 count = ((u8 *)skin->split.meshRLE)[i * 2 + start + 1];\n        u32 bone = ((u8 *)skin->split.meshRLE)[i * 2 + start];\n",
 "c": "        u8 bone8 = ((u8 *)skin->split.meshRLE)[i * 2 + start];\n        u8 count8 = ((u8 *)skin->split.meshRLE)[i * 2 + start + 1];\n        u32 bone = bone8;\n        u32 count = count8;\n",
}
PR = ["opt_strength_reduction", "opt_loop_invariants", "opt_propagation", "opt_lifetimes", "opt_common_subs"]
REPL = {}
for k, r in RB.items():
    REPL[k] = [(S, S2), (R, r)]
    for p in PR:
        REPL[k + "_" + p] = [(S, S2), (R, r), (SIG, "#pragma %s off\n" % p + SIG), (END, END + "#pragma %s reset\n" % p)]
    REPL[k + "_sr_prop"] = [(S, S2), (R, r), (SIG, "#pragma opt_strength_reduction off\n#pragma opt_propagation off\n" + SIG), (END, END + "#pragma opt_strength_reduction reset\n#pragma opt_propagation reset\n")]
