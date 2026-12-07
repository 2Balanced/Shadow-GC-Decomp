"""sfd_sj: per-function optimization_level (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EFD90", "fn_803EFBD8", "fn_803EF790", "fn_803EF558", "fn_803EFE5C"]
REPL = {"base": []}
FNS = {
 "d90": "void fn_803EFD90(SfdSjHn *hn) {",
 "bd8": "s32 fn_803EFBD8(SfdSjHn *hn, SfdSjCprm *cprm) {",
 "790": "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {",
 "558": "s32 fn_803EF558(SfdSjHn *hn, s32 i, s32 n) {",
 "e5c": "s32 fn_803EFE5C(SfdSjHn *hn, SfdTrnEnt *ent, SfdSjBufCprm *cprm) {",
}
import re
def wrap(head, pre, post):
    i = OLD.index(head)
    j = OLD.index("\n}\n", i) + 3
    return [(OLD[i:j], pre + OLD[i:j] + post)]
for k, h in FNS.items():
    for lv in (1, 2, 3):
        REPL["%s_L%d" % (k, lv)] = wrap(h, "#pragma optimization_level %d\n" % lv, "#pragma optimization_level 4\n")
