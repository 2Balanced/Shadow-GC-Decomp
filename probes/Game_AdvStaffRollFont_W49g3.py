"""Wave 49 (g3): ParseEscape. Index spellings that the front end might not treat as invariant."""
SCORE = ["ParseEscape__Q37AdvReal9StaffRoll4FontFPCc"]
def r(x):
    return [("text[1]", x)]
REPL = {
    "base": [],
    "and0": r("text[(i & 0) + 1]"),
    "mul0": r("text[i * 0 + 1]"),
    "sub": r("text[i - i + 1]"),
    "ptr_i": r("(text + i)[1 - i]"),
}
