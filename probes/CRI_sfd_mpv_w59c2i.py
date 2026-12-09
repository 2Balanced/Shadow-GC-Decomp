# wave 59 C2: fn_803F3CF4: the wk[0]/wk[1] checks (retail keeps &lbl_805CB638 in r3 for both loads).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from CRI_sfd_mpv_w59c2h import BASE, CK0, IF0, IFS
SCORE = ["fn_803F3CF4"]
B = BASE + [(IF0, IFS["fr"])]
W0 = """        if (lbl_805CB638[0] == NULL) {
            return -1;
        }
        if (lbl_805CB638[1] == NULL) {
            return -1;
        }
"""
V = {
 "loop_s32": "        for (i = 0; i < 2; i++) {\n            if (lbl_805CB638[i] == NULL) {\n                return -1;\n            }\n        }\n",
 "loop_int": "        for (k = 0; k < 2; k++) {\n            if (lbl_805CB638[k] == NULL) {\n                return -1;\n            }\n        }\n",
 "walk": "        wk = lbl_805CB638;\n        if (*wk++ == NULL) {\n            return -1;\n        }\n        if (*wk == NULL) {\n            return -1;\n        }\n",
 "walk2": "        wk = lbl_805CB638;\n        if (*wk == NULL) {\n            return -1;\n        }\n        wk++;\n        if (*wk == NULL) {\n            return -1;\n        }\n",
 "or": "        wk = lbl_805CB638;\n        if (wk[0] == NULL || wk[1] == NULL) {\n            return -1;\n        }\n",
 "asg": "        if (*(wk = lbl_805CB638) == NULL) {\n            return -1;\n        }\n        if (wk[1] == NULL) {\n            return -1;\n        }\n",
}
D = "    s32 i;\n    if (prm->nbuf <= 0"
REPL = {"base": B}
for k, v in V.items():
    REPL[k] = B + [(W0, v), (D, "    s32 i;\n    int k;\n    void **wk;\n    if (prm->nbuf <= 0")]
