SCORE = ["fn_803FBE08"]
F0 = """void fn_803FBE08(SfdHn *hn) {
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);
}
"""
def F(decl, body):
    return "void fn_803FBE08(SfdHn *hn) {\n" + decl + "\n    if (hn->tinfo == NULL) {\n        return;\n    }\n    fn_803FBB88(hn);\n" + body + "}\n"
V = {
 "off": F("    s32 off;\n    s32 *cfg;\n", "    off = 0x3554;\n    cfg = (s32 *)((u8 *)hn + off);\n    TimeInfoUpdate(hn, hn->tinfo, cfg);\n"),
 "merge": F("    s32 *cfg;\n", "    cfg = &hn->f_3554;\n    if (hn == NULL) {\n        cfg = NULL;\n    }\n    TimeInfoUpdate(hn, hn->tinfo, cfg);\n"),
 "same": F("    s32 *cfg;\n", "    if (hn->tinfo != NULL) {\n        cfg = &hn->f_3554;\n    } else {\n        cfg = &hn->f_3554;\n    }\n    TimeInfoUpdate(hn, hn->tinfo, cfg);\n"),
 "cfgv": F("    s32 *cfg;\n", "    cfg = &hn->f_3554;\n    TimeInfoUpdate(hn, hn->tinfo, cfg);\n"),
}
PR = {"": [], "pl": ["opt_propagation off", "opt_lifetimes off"], "p": ["opt_propagation off"]}
REPL = {"base": []}
for n, f in V.items():
    for k, ps in PR.items():
        pre = "".join("#pragma %s\n" % p for p in ps)
        post = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
        REPL["%s_%s" % (n, k)] = [(F0, pre + f + post)]
