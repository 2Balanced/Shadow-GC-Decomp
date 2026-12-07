"""Wave 55 (agent G4): EffectShimmerRW3::Draw case 0, the order of the point's statements (retail
loads 1.0 before screen[0], m_waveY after m_points, divides fx, then px, then fy)."""
import itertools

SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
I = " " * 20
ST = {
    "fx": I + "float fx = m_points[offset].x / (0.5f * field_0x110.x);\n",
    "wy": I + "float waveY = m_waveY[row + i];\n",
    "ix": I + "int index = row * (count * 2) + i + col * 2 - row;\n",
    "px": I + "float px = scale * m_points[offset].x + screen[0];\n",
    "fy": I + "float fy = m_points[offset].y / (0.5f * field_0x110.y);\n",
}
FO = I + "float falloff = (1.0f - fx * fx) * (1.0f - fy * fy);\n"
OLD = ST["fx"] + ST["wy"] + ST["ix"] + ST["px"] + ST["fy"] + FO

REPL = {"base": []}
for perm in itertools.permutations(["fx", "wy", "ix", "px", "fy"]):
    for mode in (0, 1):
        out = ""
        seen = set()
        for k in perm:
            out += ST[k]
            seen.add(k)
            if mode == 0 and k in ("fx", "fy") and {"fx", "fy"} <= seen:
                out += FO
        if mode == 1:
            out += FO
        name = "_".join(perm) + ("_f" if mode else "")
        if mode == 0 and perm[-1] in ("fx", "fy"):
            continue  # same as mode 1
        REPL[name] = [(OLD, out)]
