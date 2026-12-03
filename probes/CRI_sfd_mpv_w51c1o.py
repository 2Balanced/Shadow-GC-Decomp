exec(open("probes/CRI_sfd_mpv_w51c1n.py").read().split("V = {")[0])
P = "    SfdMpvWork *w;\n    s32 r;\n    w = hn->work;\n    r = 0;\n"
V = {
"h": P + "    if (w == NULL) {\n        r = r;\n    }\n    return r;\n",
"j": P + "    if (w == NULL) {\n        r += 0;\n    }\n    return r;\n",
"l": P + "    if (w == NULL) {\n        r = (s32)w;\n    }\n    return r;\n",
"m": P + "    if (w == NULL) {\n        r |= 0;\n    }\n    return r;\n",
"n": P + "    if (w != NULL) {\n        return r;\n    }\n    return r;\n",
"o": P + "    if (w == NULL) {\n        goto end;\n    }\nend:\n    return r;\n",
"p": P + "    if (w == NULL) {\n        r = r * 1;\n    }\n    return r;\n",
}
REPL = {}
for p in ["", "opt_dead_assignments off", "opt_propagation off", "opt_common_subs off"]:
    for k, v in V.items():
        f = "s32 fn_803F3B80(SfdMpvHn *hn) {\n" + v + "}"
        if p:
            f = "#pragma push\n#pragma " + p + "\n" + f + "\n#pragma pop\n"
        REPL[(p.split()[0][4:] if p else "none") + "_" + k] = [(B, f)]
