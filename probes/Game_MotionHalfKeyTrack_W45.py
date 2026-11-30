"""Wave 45 (t1): fn_80415530 (Hermite value and slope): s as the time parameter itself
(time -= prev->m_time), so that it is numbered below every local; with the locals as they are."""
ALTS = {
    "s": ("    float s = time - prev->m_time;\n", ["    time -= prev->m_time;\n#define s time\n",
                                                  "    time = time - prev->m_time;\n#define s time\n"]),
    "undef": ("    *slope = prev->m_value * dh00 + next->m_value * dh01 + prev->m_out * dh10 + next->m_in * dh11;\n}\n",
              ["    *slope = prev->m_value * dh00 + next->m_value * dh01 + prev->m_out * dh10 + next->m_in * dh11;\n}\n#undef s\n"]),
}
ALTS_MODE = "cross"
