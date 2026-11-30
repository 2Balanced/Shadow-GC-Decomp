"""Wave 43: CardDes::Crypt's S-box step (retail: bits loaded 1, 2, 0, 5, 3, 4; the row in r20; the
column or'd with x3 << 1 and then with x4 one at a time)."""
SCORE = ["Crypt__7CardDesFPCcPci"]
OLD = """    int col = (x[1] << 3) | (x[2] << 2);
    int row = (x[0] << 1) | x[5];
    col |= (x[3] << 1) | x[4];
"""
V = {
 "two_or": "    int col = (x[1] << 3) | (x[2] << 2);\n    int row = (x[0] << 1) | x[5];\n    col |= x[3] << 1;\n    col |= x[4];\n",
 "leftassoc": "    int col = (x[1] << 3) | (x[2] << 2);\n    int row = (x[0] << 1) | x[5];\n    col = col | (x[3] << 1) | x[4];\n",
 "one_expr": "    int row = (x[0] << 1) | x[5];\n    int col = (x[1] << 3) | (x[2] << 2) | (x[3] << 1) | x[4];\n",
 "one_expr_cf": "    int col = (x[1] << 3) | (x[2] << 2) | (x[3] << 1) | x[4];\n    int row = (x[0] << 1) | x[5];\n",
 "two_or_rowfirst": "    int row = (x[0] << 1) | x[5];\n    int col = (x[1] << 3) | (x[2] << 2);\n    col |= x[3] << 1;\n    col |= x[4];\n",
 "locals": "    int b1 = x[1];\n    int b2 = x[2];\n    int b0 = x[0];\n    int b5 = x[5];\n    int b3 = x[3];\n    int b4 = x[4];\n    int col = (b1 << 3) | (b2 << 2);\n    int row = (b0 << 1) | b5;\n    col |= b3 << 1;\n    col |= b4;\n",
 "two_or_b": "    int col = (x[1] << 3) | (x[2] << 2);\n    int row = (x[0] << 1) | x[5];\n    col |= x[3] << 1;\n    col = col | x[4];\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
