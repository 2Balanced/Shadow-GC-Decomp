"""Wave 51 (M1): fn_804175C8: n and idx (the last root loop's own counter and index) in every
declaration slot."""
exec(open("probes/Game_MotionPlayWork_W51n3.py", encoding="utf-8").read().split("REPL = {}")[0])
BLOCK_START = FN.index("{\n") + 2
BLOCK_END = FN.index("    Vec3f baseRoot;\n")
decls = FN[BLOCK_START:BLOCK_END].splitlines(True)
REPL = {}
body = FN[:L4s] + ren(FN[L4s:L4e], [("i", "n"), ("index", "idx")]) + FN[L4e:]
for a in range(len(decls) + 1):
    for b in range(len(decls) + 1):
        for first in ("n", "idx"):
            d = list(decls)
            ins = {}
            ins.setdefault(a, []).append("    int n;\n")
            ins.setdefault(b, []).append("    int idx;\n")
            if first == "idx" and a == b:
                ins[a].reverse()
            elif a == b and first == "idx":
                pass
            out = []
            for k in range(len(d) + 1):
                out += ins.get(k, [])
                if k < len(d): out.append(d[k])
            f = body[:BLOCK_START] + "".join(out) + body[BLOCK_END:]
            name = "n%02d_i%02d%s" % (a, b, "r" if (a == b and first == "idx") else "")
            if a != b and first == "idx": continue
            REPL[name] = [(FN, f)]
SCORE = ["fn_804175C8"]
