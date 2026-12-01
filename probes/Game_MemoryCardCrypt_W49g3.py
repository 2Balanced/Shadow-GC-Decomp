"""Wave 49 (g3): CardDes::Crypt's S-box step. schedtrace: the block reaches the scheduler with the row
built after the column's second half (row, used once, is forwarded to its use), so the loads come
1, 2, 3, 4, 0, 5; retail's 1, 2, 0, 5, 3, 4 is the source order."""
SCORE = ["Crypt__7CardDesFPCcPci"]
NL = chr(10)
ROW = "    int row = (x[0] << 1) | x[5];" + NL
COL2 = "    col |= (x[3] << 1) | x[4];" + NL
F = "static inline void SBox(int n, const char *x, char *out) {"
REPL = {
    "base": [],
    "row2": [(ROW, "    int row = x[0] << 1;" + NL + "    row |= x[5];" + NL)],
    "rowsplit": [(ROW, "    int row;" + NL + "    row = (x[0] << 1) | x[5];" + NL)],
}
for pr in ("opt_propagation off", "opt_dead_assignments off", "opt_lifetimes off", "opt_common_subs off"):
    k = pr.split()[0]
    REPL["pr_" + k] = [("void CardDes::Crypt(", "#pragma " + pr + NL + "void CardDes::Crypt(")]
    REPL["row2_" + k] = REPL["row2"] + REPL["pr_" + k]
C2a = [(COL2, "    col |= x[3] << 1;" + NL + "    col |= x[4];" + NL)]
C2b = [(COL2, "    col = col | (x[3] << 1) | x[4];" + NL)]
ROWs = {"row": [], "row2": REPL["row2"], "rowsplit": REPL["rowsplit"]}
for rk, rv in ROWs.items():
    REPL[rk + "_c2a"] = rv + C2a
    REPL[rk + "_c2b"] = rv + C2b
