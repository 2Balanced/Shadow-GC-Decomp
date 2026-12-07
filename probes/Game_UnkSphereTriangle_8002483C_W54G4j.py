"""Wave 54 (agent G4): fn_80024AC8 under CSE on: undo the shapes CSE off needed."""
SCORE = ["fn_80024AC8"]
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "Game_UnkSphereTriangle_8002483C_W54G4h.py"))
_h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
NL = [("""    float ny = normal.y;
    float nx = normal.x;
    float nz = normal.z;
    float dn = dx * nx + dy * ny + dz * nz;""", "    float dn = dx * normal.x + dy * normal.y + dz * normal.z;"),
      ("    float nn = nx * nx + ny * ny + nz * nz;", "    float nn = normal.x * normal.x + normal.y * normal.y + normal.z * normal.z;"),
      ("        py = ny * f;\n        px = nx * f;\n        pz = nz * f;", "        py = normal.y * f;\n        px = normal.x * f;\n        pz = normal.z * f;")]
NLX = [(NL[0][0], """    float nx = normal.x;
    float ny = normal.y;
    float nz = normal.z;
    float dn = dx * nx + dy * ny + dz * nz;""")]
PL = [(_h.DECL + _h.EMB, _h.OLD)]
REPL = {"cur": [], "nl": NL, "nlx": NLX, "pl": PL, "nl_pl": NL + PL}
