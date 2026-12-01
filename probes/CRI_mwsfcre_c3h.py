import itertools, os
NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
i = src.index("void *fn_8040543C(")
B = {}
B[3] = ["        mwsfcre_wk60 = 0;", "        mwsfcre_wk4C = 0xC1C0;", "        mwsfcre_wk58 = 0x5DCC;", "        mwsfcre_wk48 = 0x5F0C;", "        mwsfcre_wk64 = n * (rate / 8 / 2048 * 2048);", "        mwsfcre_wk5C = rate / 8 / 2048 * 2048 / 2 + 0x800;"]
B[2] = ["        mwsfcre_wk60 = 0;", "        mwsfcre_wk58 = 0;", "        mwsfcre_wk48 = 0;", "        mwsfcre_wk4C = 0;", "        mwsfcre_wk64 = n * (rate / 8 / 2048 * 2048);", "        mwsfcre_wk5C = rate / 8 / 2048 * 2048 / 2 + 0x800;"]
B[1] = ["        mwsfcre_wk60 = 0;", "        mwsfcre_wk5C = 0;", "        mwsfcre_wk58 = 0;", "        mwsfcre_wk48 = 0;", "        mwsfcre_wk4C = 0;", "        mwsfcre_wk64 = n * (rate / 8 / 2048 * 2048);"]
WHICH = int(os.environ.get("BR", "3"))
old = NL.join(B[WHICH]) + NL
assert src.index(old, i) > 0
REPL = {}
for k, p in enumerate(itertools.permutations(B[WHICH])):
    REPL["o%d_%03d" % (WHICH, k)] = [(old, NL.join(p) + NL)]
SCORE = ["fn_8040543C"]
