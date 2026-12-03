SCORE = ["fn_803F42F4", "fn_803F6DB8", "fn_803F7368", "fn_803F5F78", "fn_803F770C"]
REPL = {}
M = "lim = n1 + (n2 - 3);  "
REPL["base"] = [(M, M)]
REPL["mac"] = [(M, "lim = n1 + n2 - 3;    ")]
REPL["mac42"] = REPL["mac"] + [("        lim = n1 + (n2 - 3);", "        lim = n1 + n2 - 3;")]
