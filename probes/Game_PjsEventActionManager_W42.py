"""Wave 42: FindScenes - register storage class on the counter."""
SCORE = ["FindScenes__22TPjsEventActionManagerFv"]
A = "    for (int i = 0; i < 12; i++) {\n        sprintf(fileName,"
REPL = {
  "register": [(A, A.replace("for (int i", "for (register int i"))],
}
