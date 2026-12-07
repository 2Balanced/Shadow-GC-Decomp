# Wave 57 (C6): @N bookkeeping, part 2: do the matched functions' pragmas cost temporaries?
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
REPL = {"base": [],
        "noprop": [("#pragma opt_propagation off\n", ""), ("#pragma opt_propagation reset\n", "")],
        "nodead": [("#pragma opt_dead_assignments off\n", ""), ("#pragma opt_dead_assignments reset\n", "")],
        "both": [("#pragma opt_propagation off\n", ""), ("#pragma opt_propagation reset\n", ""),
                 ("#pragma opt_dead_assignments off\n", ""), ("#pragma opt_dead_assignments reset\n", "")]}
SCORE = ["fn_8040A044", "fn_8040A30C"]
