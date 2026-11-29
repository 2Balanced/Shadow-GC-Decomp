"""Wave 42: DevilDoomModeCtrlUnit_BELOW_HALF's constructor - register storage class and scopes."""
SCORE = ["__ct__32DevilDoomModeCtrlUnit_BELOW_HALFFP17DevilDoomVarParam"]
A = "    DevilDoomModeCtrlUnit_BELOW_HALF(DevilDoomVarParam *owner) : BossCtrlUnit(owner), DevilDoomCtrlUnit(owner) {\n        bool moveCamera = false;\n"
REPL = {
  "register": [(A, A.replace("bool moveCamera", "register bool moveCamera"))],
  "volatile_no": [(A, A.replace("bool moveCamera = false;", "bool moveCamera;\n        moveCamera = false;"))],
}
