# wave 59 C2: fn_803F770C, call results assigned to locals while code is live: each assignment
# leaves a result temporary coalesced into r3 (a permanent interference neighbour of code); colsim
# wants three more of them for retail's hn/code/len/sj colours.
SCORE = ["fn_803F770C"]
S7 = "    if (fn_803F7368(&si, code, q) != 0) {"
SW = "    switch (fn_803D7224(q)) {\n    case 8:"
E1 = [(S7, "    if ((err = fn_803F7368(&si, code, q)) != 0) {")]
E2 = [(SW, "    switch (c = fn_803D7224(q)) {\n    case 8:")]
E3 = [(SW, "    switch (t = fn_803D7224(q)) {\n    case 8:")]
E6 = [(SW, "    c = fn_803D7224(q);\n    switch (c) {\n    case 8:")]
E9 = [(S7, "    err = fn_803F7368(&si, code, q);\n    if (err != 0) {")]
REPL = {"base": [], "e1": E1, "e2": E2, "e3": E3, "e6": E6, "e9": E9,
        "e1e2": E1 + E2, "e1e3": E1 + E3, "e1e6": E1 + E6, "e9e2": E9 + E2, "e9e3": E9 + E3}
