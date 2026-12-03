G = "    for (i = 4; i > 3; i--) {\n"
REPL = {
    "base": [],
    "A": [(G, "    for (i = 4; i >= 4; i--) {\n")],
    "B": [(G, "    for (i = 4; i != 3; i--) {\n")],
    "D": [(G, "    for (i = 4; 3 < i; i--) {\n")],
    "F": [(G, "    for (i = 4; i > 3; i -= 1) {\n")],
    "H": [(G, "    for (i = 4; i > 3; i = i - 1) {\n")],
    "I": [(G, "    for (i = 4; i >= 4; --i) {\n")],
    "J": [(G, "    for (i = 4; i > 3; i--) {\n#pragma dummy\n")],
}
SCORE = ["fn_803DD014"]
