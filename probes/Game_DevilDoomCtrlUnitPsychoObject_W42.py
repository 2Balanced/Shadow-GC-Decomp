"""Wave 42: PsychoObjectControl::Tick (retail: the object total r31, this r30): a const copy of this
(the wave-40 lever: a const local pointer is not merged back), after the total."""
import os
_old = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "Game_DevilDoomCtrlUnitPsychoObject_W41.py"), encoding="utf-8").read(), _old)
FN = _old["FN"]
HEAD = _old["HEAD"]
selfify = _old["selfify"]
P0 = _old["P0"]
P1 = _old["P1"]
SCORE = _old["SCORE"]
CSELF = "    DevilDoomCtrlUnit_PsychoObjectControl *const self = this;\n"
A = selfify(FN).replace(HEAD, HEAD + CSELF, 1)
B = selfify(FN).replace(HEAD, HEAD + "    int total;\n" + CSELF, 1).replace("        int total = 0;\n", "        total = 0;\n", 1)
Bl = selfify(FN).replace(HEAD, HEAD + "    PsychoObjectNode *list;\n    int total;\n" + CSELF, 1).replace("        int total = 0;\n", "        total = 0;\n", 1).replace("        PsychoObjectNode *list = 0;\n", "        list = 0;\n", 1)
REPL = {
    "cself": [(FN, A)],
    "cself_prag": [(FN, P0 + A + P1)],
    "total_cself": [(FN, B)],
    "total_cself_prag": [(FN, P0 + B + P1)],
    "list_total_cself": [(FN, Bl)],
    "list_total_cself_prag": [(FN, P0 + Bl + P1)],
}
