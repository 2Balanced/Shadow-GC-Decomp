"""Wave 57 (R2): fn_804A6F8C - which variable the two stream loops count with (the first strip
loop's counter as a later web: retail's li/mr zero)."""
SCORE = ["fn_804A6F8C"]
L1 = "    for (k = 2; ((u8 *)&instance->streams[k].info)[0] != 0xD; k++) {\n    }\n    uv = (u8 *)instance->streams[k].data;\n"
L2 = "    for (k = 0; k < instance->numStreams; k++) {\n        stride = ((u8 *)&instance->streams[k].info)[2] == 3 ? stride + 2 : stride + 1;\n"
K = "    u32 i;\n    u32 k;\n"
def sub(t, v):
    return t.replace("k = ", v + " = ").replace("[k]", "[%s]" % v).replace("k <", v + " <").replace("k++", v + "++")
REPL = {"base": []}
for a in ("k", "i", "count", "offset"):
    for b in ("k", "i", "count", "offset"):
        if a == b == "k":
            continue
        r = [(L1, sub(L1, a)), (L2, sub(L2, b))]
        if "k" not in (a, b):
            r.append((K, "    u32 i;\n"))
        REPL["%s_%s" % (a, b)] = r
