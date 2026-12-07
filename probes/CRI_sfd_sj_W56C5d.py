"""sfd_sj: optimization_level 1 plus single optimizations switched back on (wave 56, C5)."""
import itertools
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790", "fn_803EF558", "fn_803EFE5C"]
FNS = {
 "790": "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {",
 "558": "s32 fn_803EF558(SfdSjHn *hn, s32 i, s32 n) {",
 "e5c": "s32 fn_803EFE5C(SfdSjHn *hn, SfdTrnEnt *ent, SfdSjBufCprm *cprm) {",
}
OPTS = ["opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_assignments",
        "opt_loop_invariants", "opt_strength_reduction", "opt_dead_code"]
AB = "PCLDISX"
def wrap(head, pre, post):
    i = OLD.index(head)
    j = OLD.index("\n}\n", i) + 3
    return [(OLD[i:j], pre + OLD[i:j] + post)]
REPL = {"base": []}
for n in range(0, 8):
    for combo in itertools.combinations(range(7), n):
        pre = "#pragma optimization_level 1\n" + "".join("#pragma %s on\n" % OPTS[c] for c in combo)
        post = "#pragma optimization_level 4\n"
        tag = "".join(AB[c] for c in combo) or "none"
        r = []
        for k, h in FNS.items():
            r += wrap(h, pre, post)
        REPL[tag] = r
