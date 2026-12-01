"""Wave 49 (r2): fn_8044F740's run address: retail first + (meshRLE + k), ours (k + first) + meshRLE."""
SCORE = ["fn_8044F740"]
R = "            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);\n"
SIG = "u16 *fn_8044F740(R2Skin *skin, const u16 *indices, const u32 *vertexBones, s32 numIndices,"
END = "    return result;\n}\n\nR2ResEntry *fn_8044F9E4("
REPL = {}
forms = {
  "p": "            u8 *p = (u8 *)(skin->split.meshRLE + k);\n            R2SkinRLE *run = (R2SkinRLE *)(p + first);\n",
  "pf": "            u8 *p = (u8 *)(skin->split.meshRLE + k);\n            R2SkinRLE *run = (R2SkinRLE *)(first + p);\n",
  "idx": "            R2SkinRLE *run = (R2SkinRLE *)&((u8 *)(skin->split.meshRLE + k))[first];\n",
  "fp": "            R2SkinRLE *run = (R2SkinRLE *)(first + (u8 *)(skin->split.meshRLE + k));\n",
  "rp": "            R2SkinRLE *run = (R2SkinRLE *)(skin->split.meshRLE + k);\n            run = (R2SkinRLE *)((u8 *)run + first);\n",
}
for n, f in forms.items():
    REPL[n] = [(R, f)]
    for pr in ("opt_propagation", "opt_common_subs", "opt_strength_reduction", "opt_loop_invariants"):
        REPL[n + "_" + pr] = [(R, f), (SIG, "#pragma %s off\n" % pr + SIG), (END, "    return result;\n}\n#pragma %s reset\n\nR2ResEntry *fn_8044F9E4(" % pr)]
