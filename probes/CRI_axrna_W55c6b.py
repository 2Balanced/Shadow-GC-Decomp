# Wave 55 (C6): fn_803CDC54 on W55c6a's cp form (counter through a pointer, walked pointer an
# inline local): retail walks the handle itself (vc at +8) and steps it ahead of the counter.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_axrna_W55c6a.py")).read())
REPL = {}
W = {
 "h": ("    AxrnaHn *h = hn;\n", "h->vc[0]", "h = (AxrnaHn *)((char *)h + 4)"),
 "ha": ("    AxrnaHn *h;\n    h = hn;\n", "h->vc[0]", "h = (AxrnaHn *)((char *)h + 4)"),
 "c": ("    char *h = (char *)hn;\n", "*(void **)(h + 8)", "h += 4"),
 "v": ("    void **h = (void **)hn;\n", "h[2]", "h++"),
}
for wk, (d, acc, inc) in W.items():
    for ok, incs in {"pc": inc + ", (*pi)++", "cp": "(*pi)++, " + inc}.items():
        loop = "    for (*pi = 0; *pi < hn->nch; %s) {\n        fn_803CDB50();\n        if (%s != 0) {\n            fn_8038A358(%s, vol);\n        }\n        fn_803CDB30();\n    }\n}\n" % (incs, acc, acc)
        fn = "static void axrna_vol_all(AxrnaHn *hn, int vol, int *pi) {\n" + d + loop
        c = OLDC.replace("void fn_803CDC54(AxrnaHn *hn, int vol) {\n", "void fn_803CDC54(AxrnaHn *hn, int vol) {\n    int i;\n").replace("    axrna_vol_all(hn, vol);\n", "    axrna_vol_all(hn, vol, &i);\n")
        REPL[wk + ok] = [(OLDF, fn), (OLDC, c)]
SCORE = ["fn_803CDC54"]
