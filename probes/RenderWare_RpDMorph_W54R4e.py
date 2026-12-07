"""Wave 54 (R4): fn_804443A0: retail loads the weights pointer into r0 and copies it into the data
pointer's r31 (a kept copy); optimizer pragmas that keep copies, and the copy's place."""
SCORE = ["fn_804443A0", "fn_80444088"]
import re as _re
_s = open("src/RenderWare/RpDMorph.c").read()
OLD = _re.search(r"R1Atomic \*fn_804443A0\(R1Atomic \*atomic, R1DMorphAnimation \*animation\) \{\n.*?\n}\n", _s, _re.S).group(0)
V0 = "        values = data->m_values;\n        state = data->m_animation;\n"
VARS = {
 "plain": OLD,
 "late": OLD.replace(V0, "        state = data->m_animation;\n").replace("        state->m_time = 0.0f;\n", "        state->m_time = 0.0f;\n        values = data->m_values;\n"),
 "tmp": OLD.replace("        float *values;\n", "        float *values;\n        float *v;\n").replace(V0, "        v = data->m_values;\n        state = data->m_animation;\n").replace("        state->m_time = 0.0f;\n", "        state->m_time = 0.0f;\n        values = v;\n"),
 "tmp2": OLD.replace("        float *values;\n", "        float *values;\n        float *v;\n").replace(V0, "        v = data->m_values;\n        values = v;\n        state = data->m_animation;\n"),
}
PR = {"pp": ["opt_propagation"], "pl": ["opt_lifetimes"], "plp": ["opt_lifetimes", "opt_propagation"], "none": []}
REPL = {}
for vn, v in VARS.items():
    for pn, ps in PR.items():
        pre = "".join("#pragma %s off\n" % p for p in ps)
        post = "".join("#pragma %s reset\n" % p for p in ps)
        REPL[vn + "_" + pn] = [(OLD, pre + v + post)]
