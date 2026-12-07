"""Wave 56 (C3): fn_803BF188: the second loop's preheader (retail folds the hoisted constant's addi,
which needs the pointer copy scheduled after the lfd)."""
SCORE = ["fn_803BF188"]
P = """    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);
    for (i = 0; i < enc->f44; i++) {
        s = src[0];
"""
V = {
 "a": """    i = 0;
    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);
    for (; i < enc->f44; i++) {
        s = src[0];
""",
 "b": """    pred->next->f08 = enc->f88[ch];
    pred->next->f0a = enc->f8c[ch];
    for (i = 0; i < enc->f44; i++) {
        s = src[0];
""",
 "c": """    pred->next->f0a = enc->f8c[ch];
    pred->next->f08 = enc->f88[ch];
    for (i = 0; i < enc->f44; i++) {
        s = src[0];
""",
 "d": """    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);
    i = 0;
    while (i < enc->f44) {
        s = src[0];
""",
 "e": """    for (adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]), i = 0; i < enc->f44; i++) {
        s = src[0];
""",
 "f": """    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);
    for (i = 0; i < enc->f44; src++, i++) {
        s = *src;
""",
}
END = "        adxenc_Decode(pred->next, d);\n        src++;\n    }\n"
REPL = {}
for k, v in V.items():
    REPL[k] = [(P, v)]
    if k == "d":
        REPL[k] = [(P, v), (END, "        adxenc_Decode(pred->next, d);\n        src++;\n        i++;\n    }\n")]
    if k == "f":
        REPL[k] = [(P, v), (END, "        adxenc_Decode(pred->next, d);\n    }\n")]
