"""Wave 55 (agent G1): fn_80025E2C with ca named (float m): the order of ca's assignments, t0
before or after them, ca declared late or at the top (colsim: ca.x wants a later node): all 27
rows. The table below replaces them: W54G4r's inline Apart with ca named (48 rows, 92 without the
propagation pragma)."""
import itertools
SCORE = ["fn_80025E2C"]
T0 = "    float t0 = -(a->x * mx + a->y * my + a->z * mz);\n"
T1 = "    float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;\n"
T1CA = "    float t1 = ca.x * mx + ca.y * my + ca.z * mz;\n"
CAL = ["    ca.x = c->x - a->x;\n", "    ca.y = c->y - a->y;\n", "    ca.z = c->z - a->z;\n"]
MDECL = "    Vec3f n;\n    float mz;\n    float my;\n    float mx;\n"
REPL = {"cur": []}
for p in itertools.permutations(range(3)):
    for t0first, top in itertools.product(range(2), range(2)):
        ca = "".join(CAL[i] for i in p)
        body = (T0 + ca if t0first else ca + T0) + T1CA
        r = []
        if top:
            r.append((MDECL, MDECL + "    Vec3f ca;\n"))
        else:
            body = "    Vec3f ca;\n" + body
        r.append((T0 + T1, body))
        REPL["%s_t%d_top%d" % ("".join("xyz"[i] for i in p), t0first, top)] = r

# the first m test as W54G4r's inline Apart, with ca named
import importlib.util as _iu, os as _os
_sp = _iu.spec_from_file_location("w54r", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "Game_UnkSphereTriangle_8002483C_W54G4r.py"))
_w = _iu.module_from_spec(_sp)
_sp.loader.exec_module(_w)
_CA = [(T0 + T1, T0 + "    Vec3f ca;\n" + "".join(CAL) + T1CA)]
REPL = {"cur": [], "apart_ca": _w.REPL["apart"] + _CA, "apartb_ca": _w.REPL["apartb"] + _CA}
_P = "#pragma opt_propagation off\nextern \"C\" bool fn_80025E2C"
for k in list(REPL):
    if k != "cur":
        REPL[k + "_np"] = REPL[k] + [(_P, "extern \"C\" bool fn_80025E2C"), ("#pragma opt_propagation reset\n", "")]
