"""Wave 55 (agent G4): EffectShimmerRW3::Draw on the screenWidth-first source: case 0's grid point
read by index (retail reloads m_points for the y after the x stores), and px ahead of fy."""
SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
C0_OLD = """                    RwV3d *point = &m_points[column + count * (row + i)];
                    float fx = point->x / (0.5f * field_0x110.x);
                    float fy = point->y / (0.5f * field_0x110.y);
                    float waveY = m_waveY[row + i];
                    int index = row * (count * 2) + i + col * 2 - row;
                    float px = scale * point->x + screen[0];
                    float falloff = (1.0f - fx * fx) * (1.0f - fy * fy);
"""
C0_NEW = """                    int offset = column + count * (row + i);
                    float fx = m_points[offset].x / (0.5f * field_0x110.x);
                    float fy = m_points[offset].y / (0.5f * field_0x110.y);
                    float waveY = m_waveY[row + i];
                    int index = row * (count * 2) + i + col * 2 - row;
                    float px = scale * m_points[offset].x + screen[0];
                    float falloff = (1.0f - fx * fx) * (1.0f - fy * fy);
"""
C0_NEW2 = """                    int offset = column + count * (row + i);
                    float fx = m_points[offset].x / (0.5f * field_0x110.x);
                    float waveY = m_waveY[row + i];
                    int index = row * (count * 2) + i + col * 2 - row;
                    float px = scale * m_points[offset].x + screen[0];
                    float fy = m_points[offset].y / (0.5f * field_0x110.y);
                    float falloff = (1.0f - fx * fx) * (1.0f - fy * fy);
"""
C0_PY = ("                    float py = scale * point->y + screen[1];\n",
         "                    float py = scale * m_points[offset].y + screen[1];\n")
C1_OLD = """                    float fy = m_points[offset].y / (0.5f * field_0x110.y);
                    float px = scale * m_points[offset].x + screen[0];
"""
C1_NEW = """                    float px = scale * m_points[offset].x + screen[0];
                    float fy = m_points[offset].y / (0.5f * field_0x110.y);
"""
REPL = {
    "base": [],
    "c0idx": [(C0_OLD, C0_NEW), C0_PY],
    "c0idx2": [(C0_OLD, C0_NEW2), C0_PY],
    "c1px": [(C1_OLD, C1_NEW)],
    "c0idx2_c1px": [(C0_OLD, C0_NEW2), C0_PY, (C1_OLD, C1_NEW)],
    "c0idx_c1px": [(C0_OLD, C0_NEW), C0_PY, (C1_OLD, C1_NEW)],
}
