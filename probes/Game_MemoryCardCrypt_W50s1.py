"""Wave 50 (S1): CardDes::Crypt's S-box step; retail keeps the row's shift and the row in separate
registers (slwi r21 / or r20), so the row is an expression at its use, with the column's last two
bits or'd in the index too (loads 1, 2 | 0, 5 | 3, 4 by evaluation order)."""
SCORE = ["Crypt__7CardDesFPCcPci"]
NL = chr(10)
OLD = ("    int col = (x[1] << 3) | (x[2] << 2);" + NL + "    int row = x[0] << 1;" + NL + "    row |= x[5];" + NL +
       "    col |= x[3] << 1;" + NL + "    col |= x[4];" + NL + "    char v = s_sbox[n][row][col];" + NL)
V = {
 "a": "    int col = (x[1] << 3) | (x[2] << 2);" + NL + "    char v = s_sbox[n][(x[0] << 1) | x[5]][col | (x[3] << 1) | x[4]];" + NL,
 "b": "    int col = (x[1] << 3) | (x[2] << 2);" + NL + "    int row = (x[0] << 1) | x[5];" + NL + "    char v = s_sbox[n][row][col | (x[3] << 1) | x[4]];" + NL,
 "c": "    int col = (x[1] << 3) | (x[2] << 2);" + NL + "    char v = s_sbox[n][(x[0] << 1) | x[5]][(col | (x[3] << 1)) | x[4]];" + NL,
 "d": "    int col = (x[1] << 3) | (x[2] << 2);" + NL + "    int c2 = col | (x[3] << 1) | x[4];" + NL + "    char v = s_sbox[n][(x[0] << 1) | x[5]][c2];" + NL,
 "e": "    int col = (x[1] << 3) | (x[2] << 2);" + NL + "    int row = (x[0] << 1) | x[5];" + NL + "    col |= x[3] << 1;" + NL + "    col |= x[4];" + NL + "    char v = s_sbox[n][row][col];" + NL,
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
C12 = "    int col = (x[1] << 3) | (x[2] << 2);" + NL
C34 = "    col |= x[3] << 1;" + NL + "    col |= x[4];" + NL
V2 = {
 "reg": C12 + "    register int row = (x[0] << 1) | x[5];" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "comma": C12 + "    int row;" + NL + "    row = x[0] << 1, row |= x[5];" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "rowp": C12 + "    const int *rowp = s_sbox[n][(x[0] << 1) | x[5]];" + NL + C34 + "    char v = rowp[col];" + NL,
 "rowp2": C12 + "    int row = (x[0] << 1) | x[5];" + NL + "    const int *rowp = s_sbox[n][row];" + NL + C34 + "    char v = rowp[col];" + NL,
 "t2": C12 + "    int t = x[0] << 1;" + NL + "    int row = t | x[5];" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "rowx": "    int row;" + NL + C12 + "    row = (x[0] << 1) | x[5];" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "colrow3": C12 + "    int row = (x[0] << 1) | x[5];" + NL + "    col |= (x[3] << 1);" + NL + "    char v = s_sbox[n][row][col | x[4]];" + NL,
}
for k, v in V2.items():
    REPL[k] = [(OLD, v)]
F = "static inline void SBox(int n, const char *x, char *out) {"
HR = "static inline int SBoxRow(const char *x) {" + NL + "    return (x[0] << 1) | x[5];" + NL + "}" + NL + NL
HC = "static inline int SBoxCol(const char *x) {" + NL + "    return (x[1] << 3) | (x[2] << 2);" + NL + "}" + NL + NL
V3 = {
 "irow": (HR, C12 + "    int row = SBoxRow(x);" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL),
 "irow0": (HR, "    int row;" + NL + C12 + "    row = SBoxRow(x);" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL),
 "irowc": (HR + HC, "    int col = SBoxCol(x);" + NL + "    int row = SBoxRow(x);" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL),
 "rinit0": ("", C12 + "    int row = 0;" + NL + "    row = (x[0] << 1) | x[5];" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL),
}
for k, (h, v) in V3.items():
    REPL[k] = [(OLD, v), (F, h + F)]
R1 = "    int row = (x[0] << 1) | x[5];" + NL
V4 = {
 "void": C12 + R1 + "    (void)row;" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "self": C12 + R1 + "    row = row;" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "dummy": C12 + R1 + "    int keep = row;" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "web": C12 + "    int row = x[0];" + NL + "    row = (row << 1) | x[5];" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "twouse": C12 + R1 + C34 + "    char v = s_sbox[n][row][col];" + NL + "    (void)row;" + NL,
 "rowcol": C12 + R1 + C34 + "    char v = s_sbox[n][row][col + 0 * row];" + NL,
}
for k, v in V4.items():
    REPL[k] = [(OLD, v)]
V5 = {
 "p1": C12 + "    const int *p = s_sbox[n][(x[0] << 1) | x[5]];" + NL + C34 + "    p += col;" + NL + "    char v = *p;" + NL,
 "p1b": C12 + "    const int *p = s_sbox[n][(x[0] << 1) | x[5]];" + NL + C34 + "    char v = p[col];" + NL,
 "p2": C12 + "    int idx = ((x[0] << 1) | x[5]) * 16;" + NL + C34 + "    idx += col;" + NL + "    char v = s_sbox[n][0][idx];" + NL,
 "p3": C12 + "    int row = (x[0] << 1) | x[5];" + NL + C34 + "    row = row * 16 + col;" + NL + "    char v = s_sbox[n][0][row];" + NL,
 "p4": C12 + "    int idx = ((x[0] << 1) | x[5]) << 4;" + NL + C34 + "    char v = s_sbox[n][0][idx + col];" + NL + "    idx = 0;" + NL,
}
for k, v in V5.items():
    REPL[k] = [(OLD, v)]
for pr in ("opt_propagation off", "opt_dead_assignments off", "opt_lifetimes off", "opt_common_subs off", "opt_lifetimes on", "opt_loop_invariants off", "opt_strength_reduction off"):
    k = pr.replace(" ", "_")
    for base in ("e", "p3"):
        REPL[base + "_" + k] = REPL[base] + [("void CardDes::Crypt(", "#pragma " + pr + NL + "void CardDes::Crypt(")]
CS = "    int col = x[1] << 3;" + NL + "    col |= x[2] << 2;" + NL
RW = "(x[0] << 1) | x[5]"
V6 = {
 "q1": CS + "    char v = s_sbox[n][" + RW + "][col | (x[3] << 1) | x[4]];" + NL,
 "q2": CS + "    char v = s_sbox[n][" + RW + "][col | ((x[3] << 1) | x[4])];" + NL,
 "q3": CS + "    char v = s_sbox[n][" + RW + "][(x[3] << 1) | x[4] | col];" + NL,
 "q4": CS + "    int row = " + RW + ";" + NL + "    char v = s_sbox[n][row][col | (x[3] << 1) | x[4]];" + NL,
 "q5": CS + "    char v = s_sbox[n][" + RW + "][x[4] | (x[3] << 1) | col];" + NL,
 "q6": CS + "    char v = s_sbox[n][" + RW + "][x[4] | col | (x[3] << 1)];" + NL,
}
for k, v in V6.items():
    REPL[k] = [(OLD, v)]
