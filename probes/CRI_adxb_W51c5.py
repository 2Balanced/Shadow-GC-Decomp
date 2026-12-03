"""Wave 51 (C5): adxb fn_803BA638 head: blk - 1 kept and copied, inner (total - pos) - 1."""
SCORE = ["fn_803BA638"]
NL = chr(10)
H = ("    t = adxb->f70 + (blk - 1);" + NL + "    nfill = t / blk;" + NL + "    pad = (blk - 1) - t % blk;" + NL +
     "    nrest = (total - pos - 1 + blk) / blk;" + NL)
V = {
 "a": "    pad = blk - 1;" + NL + "    t = adxb->f70 + pad;" + NL + "    nfill = t / blk;" + NL + "    pad = pad - t % blk;" + NL + "    nrest = (blk + (total - pos - 1)) / blk;" + NL,
 "b": "    pad = blk - 1;" + NL + "    t = adxb->f70 + pad;" + NL + "    nfill = t / blk;" + NL + "    pad -= t % blk;" + NL + "    nrest = (total - pos - 1 + blk) / blk;" + NL,
 "c": "    t = blk - 1;" + NL + "    pad = t;" + NL + "    t += adxb->f70;" + NL + "    nfill = t / blk;" + NL + "    pad -= t % blk;" + NL + "    nrest = (blk + (total - pos - 1)) / blk;" + NL,
 "d": "    t = adxb->f70 + (blk - 1);" + NL + "    nfill = t / blk;" + NL + "    pad = (blk - 1) - t % blk;" + NL + "    nrest = (blk + (total - pos - 1)) / blk;" + NL,
 "e": "    pad = blk - 1;" + NL + "    t = pad + adxb->f70;" + NL + "    nfill = t / blk;" + NL + "    pad = pad - t % blk;" + NL + "    nrest = (blk + (total - pos - 1)) / blk;" + NL,
 "f": "    t = blk - 1;" + NL + "    pad = t;" + NL + "    t = adxb->f70 + t;" + NL + "    nfill = t / blk;" + NL + "    pad = pad - t % blk;" + NL + "    nrest = ((total - pos - 1) + blk) / blk;" + NL,
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(H, v)]
F = "void fn_803BA638(ADXB adxb) {"
G = "s32 fn_803BA7C4(ADXB adxb) {"
for k in ["a", "c", "base"]:
    for prag in ["opt_common_subs off", "opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off"]:
        n = prag.split()[0]
        REPL[k + "_" + n] = (REPL[k] if k != "base" else []) + [(F, "#pragma " + prag + NL + F), (G, "#pragma " + n + " reset" + NL + G)]
