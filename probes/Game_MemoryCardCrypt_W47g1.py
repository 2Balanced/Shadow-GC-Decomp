"""Wave 47 (g1): CardDes::Crypt's S-box step written in the loop instead of through SBox."""
SCORE = ["Crypt__7CardDesFPCcPci"]
N = chr(10)
OLD = "            SBox(j, &mixed[j * 6], &sboxOut[j * 4]);" + N
TAIL = ("            out2[0] = (v >> 3) & 1;" + N + "            out2[1] = (v >> 2) & 1;" + N +
        "            out2[2] = (v >> 1) & 1;" + N + "            out2[3] = v & 1;" + N)
def body(pre, expr):
    return pre + "            char v = " + expr + ";" + N
X = "            const char *x = &mixed[j * 6];" + N + "            char *out2 = &sboxOut[j * 4];" + N
V = {
 "inl_onex": X + "            char v = s_sbox[j][(x[0] << 1) | x[5]][(x[1] << 3) | (x[2] << 2) | (x[3] << 1) | x[4]];" + N + TAIL,
 "inl_vars": X + "            int col = (x[1] << 3) | (x[2] << 2);" + N + "            int row = (x[0] << 1) | x[5];" + N + "            col |= (x[3] << 1) | x[4];" + N + "            char v = s_sbox[j][row][col];" + N + TAIL,
 "idx_onex": "            char *out2 = &sboxOut[j * 4];" + N + "            char v = s_sbox[j][(mixed[j * 6] << 1) | mixed[j * 6 + 5]][(mixed[j * 6 + 1] << 3) | (mixed[j * 6 + 2] << 2) | (mixed[j * 6 + 3] << 1) | mixed[j * 6 + 4]];" + N + TAIL,
 "idx_vars": "            char *out2 = &sboxOut[j * 4];" + N + "            int col = (mixed[j * 6 + 1] << 3) | (mixed[j * 6 + 2] << 2);" + N + "            int row = (mixed[j * 6] << 1) | mixed[j * 6 + 5];" + N + "            col |= (mixed[j * 6 + 3] << 1) | mixed[j * 6 + 4];" + N + "            char v = s_sbox[j][row][col];" + N + TAIL,
 "idx_rc": "            char *out2 = &sboxOut[j * 4];" + N + "            int row = (mixed[j * 6] << 1) | mixed[j * 6 + 5];" + N + "            int col = (mixed[j * 6 + 1] << 3) | (mixed[j * 6 + 2] << 2) | (mixed[j * 6 + 3] << 1) | mixed[j * 6 + 4];" + N + "            char v = s_sbox[j][row][col];" + N + TAIL,
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
