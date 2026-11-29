"""Wave 42: fn_8043C2A4 under copy propagation off."""
SCORE = ["fn_8043C2A4"]
F = "void fn_8043C2A4(GcaxVoice *voice, GcaxPlayer *player) {\n"
NXT = "/* Counts the regions of a program that cover the key."
REPL = {
    "prop_off": [(F, "#pragma opt_propagation off\n" + F), (NXT, "#pragma opt_propagation reset\n" + NXT)],
}
OLDV = """    {
        int reduced = product - 1;
        int clamped = reduced / 128;
        if (clamped < 0) {
            clamped = 0;
        }
        if (clamped > 0x7F) {
            clamped = 0x7F;
        }
        volume = clamped + 1;
    }
    scaled = volume * voice->m_velocity * (0x100 - voice->field_0x28);
    index = (int)(255.0f * player->m_volume) + (((scaled - 1) >> 14) & 0xFF);
    if (index < 0) {
        index = 0;
    }
    if (index > 0xFF) {
        index = 0xFF;
    }
    steps = s_volumeSteps[index] - 3;
"""
A = """    index = product - 1;
    index /= 128;
    if (index < 0) {
        index = 0;
    }
    if (index > 0x7F) {
        index = 0x7F;
    }
    volume = index + 1;
    scaled = volume * voice->m_velocity * (0x100 - voice->field_0x28);
    index = (int)(255.0f * player->m_volume) + (((scaled - 1) >> 14) & 0xFF);
    if (index < 0) {
        index = 0;
    }
    if (index > 0xFF) {
        index = 0xFF;
    }
    steps = s_volumeSteps[index] - 3;
"""
Bv = A.replace("    volume = index + 1;\n    scaled = volume * voice", "    index = index + 1;\n    scaled = index * voice")
Cv = Bv.replace("    steps = s_volumeSteps[index] - 3;\n", "    index = s_volumeSteps[index] - 3;\n    steps = index;\n")
A2 = A.replace("    index = product - 1;\n    index /= 128;\n", "    index = (int)(product - 1) / 128;\n")
B2 = Bv.replace("    index = product - 1;\n    index /= 128;\n", "    index = (int)(product - 1) / 128;\n")
VOL2 = OLDV.replace("        int reduced = product - 1;\n        int clamped = reduced / 128;\n", "        int clamped = (int)(product - 1) / 128;\n")
REPL.update({
    "one_a": [(OLDV, A)],
    "one_b": [(OLDV, Bv)],
    "one_c": [(OLDV, Cv)],
    "one_a2": [(OLDV, A2)],
    "one_b2": [(OLDV, B2)],
    "vol2": [(OLDV, VOL2)],
})
