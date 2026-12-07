"""Wave 55 (R3): fn_8047E990: declaration orders of the flags (alloctrace: retail colours the
identity flag first) with the && copy forms."""
import itertools
SCORE = ["fn_8047E990"]
D = "    RwBool isNormal;\n    RwBool isOrthogonal;\n    RwBool isIdentity;\n    RwBool check;\n    u32 flags;\n"
A = "    isIdentity = 0;\n    check = isNormal && isOrthogonal;\n    if (check) {\n"
FORMS = {
 "b": A,
 "c1": "    isIdentity = 0;\n    check = isIdentity;\n    if (isNormal && isOrthogonal) {\n        check = 1;\n    }\n    if (check) {\n",
 "i0": "    check = isNormal && isOrthogonal;\n    if (check) {\n",
}
NAMES = ["RwBool isNormal;", "RwBool isOrthogonal;", "RwBool isIdentity;", "RwBool check;", "u32 flags;"]
REPL = {}
for perm in itertools.permutations(range(5)):
    if perm.index(2) > perm.index(0):   # identity flag declared before isNormal only
        continue
    d = "".join("    " + NAMES[i] + "\n" for i in perm)
    for n, f in FORMS.items():
        r = [(D, d), (A, f)]
        if n == "i0":
            r.append(("    " + NAMES[2] + "\n", "    RwBool isIdentity = 0;\n"))
        REPL["".join(map(str, perm)) + n] = r
