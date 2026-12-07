SCORE = ["fn_803EE000"]
REPL = {"base": []}
S = {
 "a": ("fn_803C0E40(buf, len, &pos) != 0", "SfdAdxR(fn_803C0E40(buf, len, &pos)) != 0"),
 "b": ("fn_803F0924(hn) >= 108) {\n        n = 0;", "SfdAdxR(fn_803F0924(hn)) >= 108) {\n        n = 0;"),
 "c": ("fn_803C0E10(q, 18, &pos2) != 0 && best < q", "SfdAdxR(fn_803C0E10(q, 18, &pos2)) != 0 && best < q"),
 "e": ("n = SfdAdxFindHdr(hn, buf, len) - buf;", "n = SfdAdxR(SfdAdxFindHdr(hn, buf, len) - buf);"),
 "g": ("        n = pos;\n    } else if (fn_803F0924", "        n = SfdAdxR(pos);\n    } else if (fn_803F0924"),
 "h": ("fn_803C0E10(q, 18, &pos2) != 0 && best < q", "SfdAdxR(fn_803C0E10(q, 18, &pos2) != 0) && best < q"),
}
import itertools
for k, v in S.items():
    REPL[k] = [v]
for a, b in itertools.combinations(sorted(S), 2):
    REPL[a + b] = [S[a], S[b]]
