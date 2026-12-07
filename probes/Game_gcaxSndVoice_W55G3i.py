"""Wave 55 (agent G3): fn_8043CA7C on W55G3d's ofaL; the low velocity bound r[6] as a named local
(retail colours byte 5's load before byte 6's)."""
SCORE = ["fn_8043CA7C"]
exec(open("probes/Game_gcaxSndVoice_W55G3d.py", encoding="utf-8").read().split("REPL = {}")[0])
BASE = [(OLD, SPLIT), (OLDC0, NL.join(line(v, f, "ofaL") for v, f in FIELDS.items()))]
V6 = "    if (velocity < r[6]) {" + NL + "        velocity = r[6];"
V7 = "    if (velocity > r[7]) {" + NL + "        velocity = r[7];"
DECL_TOP = "    u8 *r = (u8 *)region;" + NL
REPL = {"ofaL": BASE}
for ty in ("int", "u8", "u32", "s32"):
    for where in ("top", "end", "blk"):
        rep = list(BASE)
        if where == "top":
            rep.append((DECL_TOP, DECL_TOP + "    %s lo;" % ty + NL))
            rep.append((V6, "    lo = r[6];" + NL + "    if (velocity < lo) {" + NL + "        velocity = lo;"))
        elif where == "end":
            rep.append(("    int curveIndex;" + NL, "    int curveIndex;" + NL + "    %s lo;" % ty + NL))
            rep.append((V6, "    lo = r[6];" + NL + "    if (velocity < lo) {" + NL + "        velocity = lo;"))
        else:
            rep.append((V6, "    {" + NL + "    %s lo = r[6];" % ty + NL + "    if (velocity < lo) {" + NL + "        velocity = lo;" + NL + "    }" + NL + "    }" + NL + "    if (0) {"))
        REPL["%s_%s" % (ty, where)] = rep
