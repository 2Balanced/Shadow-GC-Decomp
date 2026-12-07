"""Wave 53 (agent G4): G4j's by-value shape: frame order of EvaluateTrack's case 6 and EvaluateCast's track value."""
exec(open("probes/Game_csdLoader_W53G4j.py", encoding="utf-8").read().replace('REPL = {"base": []}', 'REPL = {"base": []}\nBASE_AA = None\n', 1))
AA = REPL["aa"]
C6 = "        CValue v;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        v.m_int = tmp.m_int;"
R6 = "        CValueR r;\n        r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n        return r;\n    }"
EC = "                CValueR v = EvaluateTrack(frame, speed, &motion->m_tracks[track], i, &playing);\n                values[i] = *(CValue *)&v;"
PL = "                s32 playing = 1;\n"
def fix(l, edits):
    out = []
    for o, n in l:
        for a, b in edits:
            if a in n:
                n = n.replace(a, b)
        out.append((o, n))
    return out
V6 = {
    "rfirst": [(C6, "        CValueR r;\n        CValue v;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        v.m_int = tmp.m_int;"), (R6, R6.replace("        CValueR r;\n", ""))],
    "rv": [(C6, "        CValue v;\n        CValueR r;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        v.m_int = tmp.m_int;"), (R6, R6.replace("        CValueR r;\n", ""))],
    "same": [],
    "tmpfirst": [(C6, "        CValueR tmp = Interpolate(frame, k0, k1);\n        CValue v;\n        v.m_int = tmp.m_int;")],
    "rtmpv": [(C6, "        CValueR r;\n        CValueR tmp = Interpolate(frame, k0, k1);\n        CValue v;\n        v.m_int = tmp.m_int;"), (R6, R6.replace("        CValueR r;\n", ""))],
}
VC = {
    "same": [],
    "vfirst": [(PL + EC, "                CValueR v;\n" + PL + "                v = EvaluateTrack(frame, speed, &motion->m_tracks[track], i, &playing);\n                values[i] = *(CValue *)&v;")],
    "tmp": [(EC, "                values[i] = *(CValue *)&EvaluateTrack(frame, speed, &motion->m_tracks[track], i, &playing);")],
    "assign": [(EC, "                *(CValueR *)&values[i] = EvaluateTrack(frame, speed, &motion->m_tracks[track], i, &playing);")],
}
REPL = {"base": []}
for a, e6 in V6.items():
    for b, ec in VC.items():
        REPL[a + "_" + b] = fix(AA, e6 + ec)
