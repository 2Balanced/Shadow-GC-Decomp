"""Wave 52 (G4): CardDes::Crypt's S-box step; inline parameters written to (wave 51 lever) so the
row/column become inline variables numbered apart from the named locals."""
SCORE = ["Crypt__7CardDesFPCcPci"]
NL = chr(10)
OLD = ("    int col = (x[1] << 3) | (x[2] << 2);" + NL + "    int row = x[0] << 1;" + NL + "    row |= x[5];" + NL +
       "    col |= x[3] << 1;" + NL + "    col |= x[4];" + NL + "    char v = s_sbox[n][row][col];" + NL)
F = "static inline void SBox(int n, const char *x, char *out) {"
C12 = "    int col = (x[1] << 3) | (x[2] << 2);" + NL
C34 = "    col |= x[3] << 1;" + NL + "    col |= x[4];" + NL
RW = "(x[0] << 1) | x[5]"
AT = "static inline char SBoxAt(int n, int row, int col) {" + NL + "    row = row;" + NL + "    return s_sbox[n][row][col];" + NL + "}" + NL + NL
ATC = "static inline char SBoxAt(int n, int row, int col) {" + NL + "    col = col;" + NL + "    return s_sbox[n][row][col];" + NL + "}" + NL + NL
ATB = "static inline char SBoxAt(int n, int row, int col) {" + NL + "    row = row;" + NL + "    col = col;" + NL + "    return s_sbox[n][row][col];" + NL + "}" + NL + NL
ATN = "static inline char SBoxAt(int n, int row, int col) {" + NL + "    return s_sbox[n][row][col];" + NL + "}" + NL + NL
ROW = "static inline int SBoxRow(const char *x) {" + NL + "    x = x;" + NL + "    return (x[0] << 1) | x[5];" + NL + "}" + NL + NL
ROWV = "static inline int SBoxRow(int a, int b) {" + NL + "    a = a;" + NL + "    return (a << 1) | b;" + NL + "}" + NL + NL
V = {
 "at_r1": (AT, C12 + "    int row = " + RW + ";" + NL + C34 + "    char v = SBoxAt(n, row, col);" + NL),
 "at_r2": (AT, C12 + "    int row = x[0] << 1;" + NL + "    row |= x[5];" + NL + C34 + "    char v = SBoxAt(n, row, col);" + NL),
 "at_e": (AT, C12 + C34 + "    char v = SBoxAt(n, " + RW + ", col);" + NL),
 "atc_r1": (ATC, C12 + "    int row = " + RW + ";" + NL + C34 + "    char v = SBoxAt(n, row, col);" + NL),
 "atb_r1": (ATB, C12 + "    int row = " + RW + ";" + NL + C34 + "    char v = SBoxAt(n, row, col);" + NL),
 "atb_r2": (ATB, C12 + "    int row = x[0] << 1;" + NL + "    row |= x[5];" + NL + C34 + "    char v = SBoxAt(n, row, col);" + NL),
 "atn_r1": (ATN, C12 + "    int row = " + RW + ";" + NL + C34 + "    char v = SBoxAt(n, row, col);" + NL),
 "row_x": (ROW, C12 + "    int row = SBoxRow(x);" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL),
 "row_ab": (ROWV, C12 + "    int row = SBoxRow(x[0], x[5]);" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL),
 "row_ab2": (ROWV, C12 + "    int row = SBoxRow(x[0], x[5]);" + NL + C34 + "    char v = SBoxAt(n, row, col);" + NL),
}
REPL = {k: [(OLD, v), (F, h + F)] for k, (h, v) in V.items()}
for k in list(V):
    if k.startswith("at"):
        REPL[k + "_ATP"] = [(OLD, V[k][1]), (F, V[k][0].replace("const ", "") + F)]
for k in list(V):
    REPL[k + "_d8"] = [(OLD, V[k][1]), (F, V[k][0] + F), ("#pragma auto_inline on", "#pragma auto_inline on" + NL + "#pragma inline_depth(8)")]
    REPL[k + "_ai"] = [(OLD, V[k][1]), (F, V[k][0] + F), ("#pragma auto_inline on", "#pragma auto_inline on" + NL + "#pragma always_inline on")]
for k in ("at_r1", "at_r2", "row_x"):
    for nm, pr in (("ms", "#pragma inline_max_size(1000)"), ("mt", "#pragma inline_max_total_size(100000)"), ("both", "#pragma inline_max_size(1000)" + NL + "#pragma inline_max_total_size(100000)")):
        REPL[k + "_" + nm] = [(OLD, V[k][1]), (F, V[k][0] + F), ("#pragma auto_inline on", "#pragma auto_inline on" + NL + pr)]
CALL = "            SBox(j, &mixed[j * 6], &sboxOut[j * 4]);" + NL
OUTS = "    out[0] = (v >> 3) & 1;" + NL + "    out[1] = (v >> 2) & 1;" + NL + "    out[2] = (v >> 1) & 1;" + NL + "    out[3] = v & 1;" + NL
def inloop(body):
    b = "".join("        " + ln + NL for ln in body.replace("    ", "", 1).split(NL) if ln.strip())
    return "            const char *x = &mixed[j * 6];" + NL + "            char *out = &sboxOut[j * 4];" + NL + "".join("        " + l.strip() + NL for l in (body + OUTS).replace("SBoxAt(n,", "SBoxAt(j,").split(NL) if l.strip())
for k in ("at_r1", "at_r2", "at_e", "atb_r1", "atn_r1"):
    REPL[k + "_loop"] = [(CALL, inloop(V[k][1])), (F, V[k][0] + F)]
# nesting experiments: non-static inline helper, helper defined after SBox (prototype first)
AT2 = AT.replace("static inline", "inline")
REPL["ns_at_r1"] = [(OLD, V["at_r1"][1]), (F, AT2 + F)]
PROTO = "static inline char SBoxAt(int n, int row, int col);" + NL
REPL["late_at_r1"] = [(OLD, V["at_r1"][1]), (F, PROTO + F), ("void CardDes::Crypt(", AT + "void CardDes::Crypt(")]
REPL["auto_at_r1"] = [(OLD, V["at_r1"][1]), (F, AT.replace("static inline ", "static ") + F)]
R0 = "    int row = x[0] << 1;" + NL
V7 = {
 "ix1": C12 + R0 + C34 + "    char v = s_sbox[n][row | x[5]][col];" + NL,
 "ix2": C12 + R0 + "    int lo = x[5];" + NL + C34 + "    char v = s_sbox[n][row | lo][col];" + NL,
 "ix3": R0 + C12 + C34 + "    char v = s_sbox[n][row | x[5]][col];" + NL,
 "ix4": C12 + R0 + "    int lo = x[5];" + NL + C34 + "    char v = s_sbox[n][lo | row][col];" + NL,
 "ix5": C12 + R0 + C34 + "    char v = s_sbox[n][x[5] | row][col];" + NL,
 "ix6": C12 + "    int lo = x[5];" + NL + "    int row = x[0] << 1;" + NL + C34 + "    char v = s_sbox[n][row | lo][col];" + NL,
 "ix7": "    int col = x[1] << 3;" + NL + "    col |= x[2] << 2;" + NL + R0 + C34 + "    char v = s_sbox[n][row | x[5]][col];" + NL,
 "ix8": C12 + R0 + "    row |= x[5];" + NL + "    col |= x[3] << 1;" + NL + "    char v = s_sbox[n][row][col | x[4]];" + NL,
}
for k, v in V7.items():
    REPL[k] = [(OLD, v)]
CR = "void CardDes::Crypt("
for nm, pr in (("once", "#pragma scheduling once"), ("off", "#pragma scheduling off")):
    REPL["s" + nm] = [(CR, pr + NL + CR)]
    for k, v in V7.items():
        REPL["s" + nm + "_" + k] = [(OLD, v), (CR, pr + NL + CR)]
V8 = {
 "re1": "    int col = x[0] << 1;" + NL + "    int row = col | x[5];" + NL + "    col = (x[1] << 3) | (x[2] << 2);" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "re2": "    int col = (x[1] << 3) | (x[2] << 2);" + NL + "    int row = x[0] << 1;" + NL + "    row |= x[5];" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "re3": "    int row;" + NL + "    int col = x[0] << 1;" + NL + "    row = col | x[5];" + NL + "    col = x[1] << 3;" + NL + "    col |= x[2] << 2;" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "re4": "    int row;" + NL + "    int col;" + NL + "    col = x[0] << 1;" + NL + "    row = col | x[5];" + NL + "    col = (x[1] << 3) | (x[2] << 2);" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "re5": "    int col;" + NL + "    int row;" + NL + "    col = x[0] << 1;" + NL + "    row = col | x[5];" + NL + "    col = (x[1] << 3) | (x[2] << 2);" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "re6": "    int col = x[0];" + NL + "    int row = (col << 1) | x[5];" + NL + "    col = (x[1] << 3) | (x[2] << 2);" + NL + C34 + "    char v = s_sbox[n][row][col];" + NL,
 "re7": "    int t = x[0] << 1;" + NL + "    int row = t | x[5];" + NL + "    t = (x[1] << 3) | (x[2] << 2);" + NL + "    t |= x[3] << 1;" + NL + "    t |= x[4];" + NL + "    char v = s_sbox[n][row][t];" + NL,
}
for k, v in V8.items():
    REPL[k] = [(OLD, v)]
CN = "    col = (x[1] << 3) | (x[2] << 2);" + NL + C34
V9 = {
 "w1": "    int row = x[0] << 1;" + NL + "    int col = row;" + NL + "    row = col | x[5];" + NL + CN + "    char v = s_sbox[n][row][col];" + NL,
 "w2": "    const int (*box)[16] = s_sbox[n];" + NL + "    int col = x[0] << 1;" + NL + "    n = col | x[5];" + NL + CN + "    char v = box[n][col];" + NL,
 "w3": "    int col = x[0] << 1;" + NL + "    int row = col | x[5];" + NL + CN + "    row = s_sbox[n][row][col];" + NL + "    char v = row;" + NL,
 "w4": "    int col;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL + "    row = col | x[5];" + NL + CN + "    char v = s_sbox[n][row][col];" + NL,
 "w5": "    int row;" + NL + "    int col = x[0] << 1;" + NL + "    row = col | x[5];" + NL + CN + "    char v = s_sbox[n][row][col];" + NL,
 "w6": "    int col = x[0] << 1;" + NL + "    int row;" + NL + "    row = col | x[5];" + NL + CN + "    char v = s_sbox[n][row][col];" + NL,
}
for k, v in V9.items():
    REPL[k] = [(OLD, v)]
T4 = "    col = row;" + NL + "    row = col | x[5];" + NL + CN + "    char v = s_sbox[n][row][col];" + NL
V10 = {
 "w4b": "    int row = x[0] << 1;" + NL + "    int col;" + NL + T4,
 "w4c": "    int row;" + NL + "    int col;" + NL + "    row = x[0] << 1;" + NL + T4,
 "w4d": "    int col;" + NL + "    int row;" + NL + "    row = x[0] << 1;" + NL + T4,
 "w4e": "    int col;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL + "    row = col | x[5];" + NL + CN + "    char v = s_sbox[n][row][col];" + NL,
 "w4f": "    int col, row = x[0] << 1;" + NL + T4,
 "w4g": "    int col;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL + "    row = x[5] | col;" + NL + CN + "    char v = s_sbox[n][row][col];" + NL,
}
for k, v in V10.items():
    REPL[k] = [(OLD, v)]
H = "    int col;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL
T = CN + "    char v = s_sbox[n][row][col];" + NL
V11 = {
 "g1": H + "    row = col;" + NL + "    row |= x[5];" + NL + T,
 "g2": H + "    int b = x[5];" + NL + "    row = col | b;" + NL + T,
 "g3": "    int col;" + NL + "    int b;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL + "    b = x[5];" + NL + "    row = col | b;" + NL + T,
 "g4": H + "    row = col | (int)x[5];" + NL + T,
 "g5": H + "    row = (col | x[5]);" + NL + T,
 "g6": "    int col;" + NL + "    int row = x[0] << 1;" + NL + "    int b = x[5];" + NL + "    col = row;" + NL + "    row = col | b;" + NL + T,
 "g7": H + "    row = col ^ x[5];" + NL + T,
 "g8": "    int b = x[5];" + NL + "    int col;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL + "    row = col | b;" + NL + T,
 "g9": H + "    row = col | x[5] | 0;" + NL + T,
 "g10": H + "    row = x[5];" + NL + "    row = col | row;" + NL + T,
 "g11": H + "    row = x[5];" + NL + "    row |= col;" + NL + T,
}
for k, v in V11.items():
    REPL[k] = [(OLD, v)]
V12 = {
 "h1": "    int col = x[0] << 1;" + NL + "    int row = col;" + NL + "    row = col | x[5];" + NL + T,
 "h2": "    int col;" + NL + "    int row;" + NL + "    col = x[0] << 1;" + NL + "    row = col;" + NL + "    row = col | x[5];" + NL + T,
 "h3": "    int row;" + NL + "    int col = x[0] << 1;" + NL + "    row = col;" + NL + "    row = col | x[5];" + NL + T,
 "h4": "    int row = x[0] << 1;" + NL + "    int col = row;" + NL + "    row = x[5] | col;" + NL + T,
 "h5": "    int col;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL + "    row = x[5];" + NL + "    row = col | row;" + NL + T,
 "h6": "    int col;" + NL + "    int row = x[0];" + NL + "    col = row << 1;" + NL + "    row = col | x[5];" + NL + T,
 "h7": "    int col;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL + "    row = x[5];" + NL + "    row = col | row;" + NL + T,
 "h8": "    int col = 0;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL + "    row = col | x[5];" + NL + T,
 "h9": "    int col;" + NL + "    int row = x[0] << 1;" + NL + "    col = row;" + NL + "    row = col | *(x + 5);" + NL + T,
 "h10": "    int col;" + NL + "    int row = x[0];" + NL + "    row <<= 1;" + NL + "    col = row;" + NL + "    row = col | x[5];" + NL + T,
}
for k, v in V12.items():
    REPL[k] = [(OLD, v)]
# row as a Crypt local passed by reference (a caller variable updated by the inline stays the caller's node)
SIGR = "static inline void SBox(int n, const char *x, char *out, int &row) {"
BODYR = "    int col = x[0] << 1;" + NL + "    row = col | x[5];" + NL + CN + "    char v = s_sbox[n][row][col];" + NL
DECLS = ["    char mixed[48];", "    char lr[64];", "    char *left = lr;", "    char *right = lr + 32;", "    char expanded[48];",
         "    char sboxOut[32];", "    char f[32];", "    int i;", "    int j;"]
CALLR = "            SBox(j, &mixed[j * 6], &sboxOut[j * 4], row);" + NL
for pos in range(len(DECLS) + 1):
    if pos < len(DECLS):
        d = (DECLS[pos], "    int row;" + NL + DECLS[pos])
    else:
        d = ("    int j;" + NL, "    int j;" + NL + "    int row;" + NL)
    REPL["rr%d" % pos] = [(OLD, BODYR), (F, SIGR), (CALL, CALLR), d]
REPL["rr_iblk"] = [(OLD, BODYR), (F, SIGR), (CALL, CALLR), ("        const char *key = m_keys[encrypt ? i : 15 - i];", "        int row;" + NL + "        const char *key = m_keys[encrypt ? i : 15 - i];")]
REPL["rr_iblk2"] = [(OLD, BODYR), (F, SIGR), (CALL, CALLR), ("        const char *key = m_keys[encrypt ? i : 15 - i];" + NL, "        const char *key = m_keys[encrypt ? i : 15 - i];" + NL + "        int row;" + NL)]
REPL["rr_jblk"] = [(OLD, BODYR), (F, SIGR), (CALL, "            int row;" + NL + CALLR)]
SIGRC = "static inline void SBox(int n, const char *x, char *out, int &row, int &col) {"
BODYRC = "    col = x[0] << 1;" + NL + "    row = col | x[5];" + NL + CN + "    char v = s_sbox[n][row][col];" + NL
CALLRC = "            SBox(j, &mixed[j * 6], &sboxOut[j * 4], row, col);" + NL
import itertools
for a in range(7):
    for b in range(7):
        da, db = DECLS[a], DECLS[b]
        if a == b:
            rep = [(da, "    int row;" + NL + "    int col;" + NL + da)]
            REPL["rc%d%d" % (a, b)] = [(OLD, BODYRC), (F, SIGRC), (CALL, CALLRC)] + rep
            REPL["cr%d%d" % (a, b)] = [(OLD, BODYRC), (F, SIGRC), (CALL, CALLRC), (da, "    int col;" + NL + "    int row;" + NL + da)]
        else:
            REPL["rc%d%d" % (a, b)] = [(OLD, BODYRC), (F, SIGRC), (CALL, CALLRC), (da, "    int row;" + NL + da), (db, "    int col;" + NL + db)]
# row as a second web of a Crypt variable used as another loop's counter
BASE_R = [(OLD, BODYR), (F, SIGR), (CALL, CALLR), ("    int j;" + NL + NL, "    int j;" + NL + "    int row;" + NL + NL)]
L1 = ("    for (j = 0; j < 32; j++) {" + NL + "        left[j] = GETBIT(in, s_initialPermL[j]);" + NL + "        right[j] = GETBIT(in, s_initialPermR[j]);",
      "    for (row = 0; row < 32; row++) {" + NL + "        left[row] = GETBIT(in, s_initialPermL[row]);" + NL + "        right[row] = GETBIT(in, s_initialPermR[row]);")
L2 = ("        for (j = 0; j < 48; j++) {" + NL + "            expanded[j] = right[s_expansion[j]];",
      "        for (row = 0; row < 48; row++) {" + NL + "            expanded[row] = right[s_expansion[row]];")
L3 = ("        for (j = 0; j < 48; j++) {" + NL + "            mixed[j] = expanded[j] ^ key[j];",
      "        for (row = 0; row < 48; row++) {" + NL + "            mixed[row] = expanded[row] ^ key[row];")
L4 = ("        for (j = 0; j < 32; j++) {" + NL + "            f[j] = sboxOut[s_perm[j]];",
      "        for (row = 0; row < 32; row++) {" + NL + "            f[row] = sboxOut[s_perm[row]];")
for nm, l in (("L1", L1), ("L2", L2), ("L3", L3), ("L4", L4)):
    REPL["rs_" + nm] = BASE_R + [l]
REPL["rs_base"] = BASE_R
BASE_R = [(OLD, BODYR), (F, SIGR), (CALL, CALLR), ("    char f[32];", "    char f[32];" + NL + "    int row;")]
for nm, l in (("L1", L1), ("L2", L2), ("L3", L3), ("L4", L4)):
    REPL["rs_" + nm] = BASE_R + [l]
REPL["rs_base"] = BASE_R
for nm, l in (("L1", L1), ("L2", L2), ("L3", L3), ("L4", L4)):
    REPL["rt_" + nm] = [(OLD, BODYR), (F, SIGR), (CALL, CALLR), ("    char mixed[48];", "    int row;" + NL + "    char mixed[48];"), l]
