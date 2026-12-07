"""Wave 55 (agent G3): fn_8043CA7C on W55G3d's ofaL; the velocity curve formed after the clamps
(retail numbers the load of byte 5 after byte 6's)."""
SCORE = ["fn_8043CA7C"]
exec(open("probes/Game_gcaxSndVoice_W55G3d.py", encoding="utf-8").read().split("REPL = {}")[0])
BASE = [(OLD, SPLIT), (OLDC0, NL.join(line(v, f, "ofaL") for v, f in FIELDS.items()))]
CUR = "    curve = first + r[5] * 0x80;" + NL
VC = "    velocity = curve[velocity];"
REPL = {"ofaL": BASE,
 "late": BASE + [(CUR, ""), (VC, CUR + VC)],
 "inl": BASE + [(CUR, ""), (VC, "    velocity = (first + r[5] * 0x80)[velocity];")],
 "late_f": [(OLD, SPLIT), (CUR, ""), (VC, CUR + VC)],
 "late_0": [(CUR, ""), (VC, CUR + VC)],
}
