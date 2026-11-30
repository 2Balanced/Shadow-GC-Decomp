"""Wave 44: InitTextCast, declaration order of the textured branch's floats."""
import itertools
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
X0 = "            float x0 = info->m_corners[0].m_x + x;\n"
PW = "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);\n"
X1 = "            float x1 = pw + x0;\n"
SC = "            float scale = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y) / height;\n"
CUR = X0 + PW + X1 + SC
REPL = {"base": []}
names = {"x0": X0, "pw": PW, "x1": X1, "sc": SC}
for perm in itertools.permutations(["x0", "pw", "x1", "sc"]):
    if perm.index("x0") < perm.index("x1") and perm.index("pw") < perm.index("x1"):
        REPL["_".join(perm)] = [(CUR, "".join(names[k] for k in perm))]
SCN = "            float ph = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);\n            float scale = ph / height;\n"
REPL["ph_split"] = [(SC, SCN)]
REPL["ph_first"] = [(CUR, SCN.split("\n")[0] + "\n" + X0 + PW + X1 + SCN.split("\n")[1] + "\n")]
REPL["pw_ph_first"] = [(CUR, PW + SCN.split("\n")[0] + "\n" + X0 + X1 + SCN.split("\n")[1] + "\n")]
REPL["pw_ph_x0_sc_x1"] = [(CUR, PW + SCN.split("\n")[0] + "\n" + X0 + SCN.split("\n")[1] + "\n" + X1)]
