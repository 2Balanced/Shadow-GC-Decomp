# Wave 51 (agent M8): fn_8043C2A4's volume block.
OLD = """    {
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
"""
CL = """    if (volume < 0) {
        volume = 0;
    }
    if (volume > 0x7F) {
        volume = 0x7F;
    }
"""
V = {
 "a": "    volume = product - 1;\n    volume /= 128;\n" + CL + "    volume += 1;\n",
 "b": "    volume = (int)(product - 1) / 128;\n" + CL + "    volume++;\n",
 "c": "    volume = (int)(product - 1) / 128;\n" + CL + "    volume += 1;\n",
 "d": "    volume = ((int)product - 1) / 128;\n" + CL + "    volume = volume + 1;\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["fn_8043C2A4"]
REPL["base"] = [(OLD, OLD)]
S0 = "    scaled = volume * voice->m_velocity * (0x100 - voice->field_0x28);\n"
SV = {
 "e1": "    scaled = volume * voice->m_velocity;\n    scaled *= 0x100 - voice->field_0x28;\n",
 "e2": "    scaled = (volume * voice->m_velocity) * (0x100 - voice->field_0x28);\n",
 "e3": "    product = volume * voice->m_velocity;\n    scaled = product * (0x100 - voice->field_0x28);\n",
 "e4": "    scaled = volume * voice->m_velocity * (int)(0x100 - voice->field_0x28);\n",
 "e5": "    scaled = volume * voice->m_velocity * (0x100 - (int)voice->field_0x28);\n",
}
for k, v in SV.items():
    REPL[k] = [(S0, v)]
M0 = """            mainLeft = scaledGain * s_spanGains[0x7F - span];
            mainRight = scaledGain * s_spanGains[span];"""
REPL["m1"] = [(M0, """            mainLeft = s_spanGains[0x7F - span] * scaledGain;
            mainRight = s_spanGains[span] * scaledGain;""")]
for k in list(V):
    REPL["e1" + k] = [(OLD, V[k]), (S0, SV["e1"])]
I0 = "    index = (int)(255.0f * player->m_volume) + (((scaled - 1) >> 14) & 0xFF);\n"
IV = {
 "i1": "    index = (int)(255.0f * player->m_volume);\n    index += ((scaled - 1) >> 14) & 0xFF;\n",
 "i2": "    index = ((scaled - 1) >> 14) & 0xFF;\n    index += (int)(255.0f * player->m_volume);\n",
 "i3": "    scaled = ((scaled - 1) >> 14) & 0xFF;\n    index = (int)(255.0f * player->m_volume) + scaled;\n",
 "i4": "    index = (int)(255.0f * player->m_volume) + (((u32)(scaled - 1) >> 14) & 0xFF);\n",
}
for k, v in IV.items():
    REPL["e1" + k] = [(I0, v), (S0, SV["e1"])]
REPL["e1m1"] = [(M0, REPL["m1"][0][1]), (S0, SV["e1"])]
REPL["e1i1a"] = [(OLD, V["a"]), (I0, IV["i1"]), (S0, SV["e1"])]
G0 = """            float scaledGain = voice->field_0x10 * gain;
            mainLeft = scaledGain * s_spanGains[0x7F - span];
            mainRight = scaledGain * s_spanGains[span];"""
GV = {
 "g1": """            mainLeft = s_spanGains[0x7F - span] * (voice->field_0x10 * gain);
            mainRight = s_spanGains[span] * (voice->field_0x10 * gain);""",
 "g2": """            mainLeft = voice->field_0x10 * gain * s_spanGains[0x7F - span];
            mainRight = voice->field_0x10 * gain * s_spanGains[span];""",
 "g3": """            float scaledGain = voice->field_0x10 * gain;
            float l = s_spanGains[0x7F - span];
            float r = s_spanGains[span];
            mainLeft = l * scaledGain;
            mainRight = r * scaledGain;""",
 "g4": """            float scaledGain = voice->field_0x10 * gain;
            mainLeft = s_spanGains[0x7F - span];
            mainRight = s_spanGains[span];
            mainLeft *= scaledGain;
            mainRight *= scaledGain;""",
}
for k, v in GV.items():
    REPL[k] = [(G0, v)]
import re as _re
_src = open(__file__.replace("probes" + chr(92), "src/").replace("probes/", "src/").replace("Game_gcaxSndVoice_W51M8.py", "Game/gcaxSndVoice.c"), "rb").read().decode().replace(chr(13) + chr(10), chr(10))
_lines = [l for l in _src.split(chr(10)) if "voice->m_mix.v" in l and "(int)" in l]
for tag, rep in (("x_none", ""), ("x_u16", "(u16)"), ("x_s16", "(s16)")):
    REPL[tag] = [(l, l.replace("(int)", rep)) for l in dict.fromkeys(_lines)]
