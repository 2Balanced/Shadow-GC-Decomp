"""Wave 49 (r2): fn_8044DD1C under opt_strength_reduction off (21 rows): the run address
(meshRLE + i) + start kept whole."""
SCORE = ["fn_8044DD1C"]
SIG = "void fn_8044DD1C(R2Skin *skin, u32 meshIndex, s32 normals) {"
END = "            id += 3;\n            bone++;\n        }\n    }\n}\n"
R = "        const R2SkinRLE *run = (const R2SkinRLE *)skin->split.meshRLE + i + start;\n"
F = {
 "base": R,
 "paren": "        const R2SkinRLE *run = ((const R2SkinRLE *)skin->split.meshRLE + i) + start;\n",
 "two": "        const R2SkinRLE *run = (const R2SkinRLE *)skin->split.meshRLE + i;\n",
 "sf": "        const R2SkinRLE *run = start + ((const R2SkinRLE *)skin->split.meshRLE + i);\n",
 "idx": "        const R2SkinRLE *run = &((const R2SkinRLE *)skin->split.meshRLE)[i] + start;\n",
}
REPL = {}
for fn, f in F.items():
    for pn, ps in {"sr": ["opt_strength_reduction"], "sr+prop": ["opt_strength_reduction", "opt_propagation"], "sr+cse": ["opt_strength_reduction", "opt_common_subs"], "sr+li": ["opt_strength_reduction", "opt_loop_invariants"], "sr+lt": ["opt_strength_reduction", "opt_lifetimes"]}.items():
        r = [(R, f)]
        if fn == "two":
            r.append(("        u32 bone = run->start;\n", "        u32 bone;\n        run += start;\n        bone = run->start;\n"))
        r += [(SIG, "".join("#pragma %s off\n" % p for p in ps) + SIG), (END, END + "".join("#pragma %s reset\n" % p for p in ps))]
        REPL[fn + "_" + pn] = r
