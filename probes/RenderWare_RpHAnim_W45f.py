"""Wave 45 (w1), RpHAnim fn_80445E08 / fn_8044621C: every dependency-respecting order of the sine
weight statements."""
import itertools
SCORE = ["fn_80445E08", "fn_8044621C"]
SL = """        beta *= theta;
        alpha *= theta;
        recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
        beta *= recip;
        alpha *= recip;
"""
S = ["        beta *= theta;\n", "        alpha *= theta;\n", "        recip = 1.0f / HAnimSin(theta);\n",
     "        beta = HAnimSin(beta);\n", "        alpha = HAnimSin(alpha);\n", "        beta *= recip;\n", "        alpha *= recip;\n"]
DEP = {3: [0], 4: [1], 5: [2, 3], 6: [2, 4]}
REPL = {}
for perm in itertools.permutations(range(7)):
    pos = {s: i for i, s in enumerate(perm)}
    if all(pos[d] < pos[s] for s, ds in DEP.items() for d in ds):
        if list(perm) == list(range(7)):
            continue
        t = "".join(S[i] for i in perm)
        REPL["o" + "".join(map(str, perm))] = [(SL, t), (SL, t)]
