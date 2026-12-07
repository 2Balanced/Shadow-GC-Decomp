import itertools
SCORE = ["fn_803F2BB8"]
H = "s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *skip, s32 rest) {\n"
RI = "static inline s32 SfdMpsKeep(s32 r) {\n    return r;\n}\n\n"
SITES = {
 "c1": ("        code = fn_803D4874(buf);\n        if (code == 0x80000) {", "        code = SfdMpsKeep(fn_803D4874(buf));\n        if (code == 0x80000) {"),
 "x4": ("hn->x1f94 = fn_803EF478(hn, sjin) + 4;", "hn->x1f94 = SfdMpsKeep(fn_803EF478(hn, sjin)) + 4;"),
 "c2": ("    if (len >= 4) {\n        code = fn_803D4874(buf);\n    } else {", "    if (len >= 4) {\n        code = SfdMpsKeep(fn_803D4874(buf));\n    } else {"),
 "q1": ("fn_803D47C4(mps, fn_803FC0D8(hn, 0x57), fn_803FC0D8(hn, 0x58));", "fn_803D47C4(mps, SfdMpsKeep(fn_803FC0D8(hn, 0x57)), fn_803FC0D8(hn, 0x58));"),
 "q2": ("fn_803D47C4(mps, fn_803FC0D8(hn, 0x57), fn_803FC0D8(hn, 0x58));", "fn_803D47C4(mps, fn_803FC0D8(hn, 0x57), SfdMpsKeep(fn_803FC0D8(hn, 0x58)));"),
 "q3": ("fn_803D4770(mps, fn_803FC0D8(hn, 0x5B), fn_803FC0D8(hn, 0x5C));", "fn_803D4770(mps, SfdMpsKeep(fn_803FC0D8(hn, 0x5B)), fn_803FC0D8(hn, 0x5C));"),
 "q4": ("fn_803D4770(mps, fn_803FC0D8(hn, 0x5B), fn_803FC0D8(hn, 0x5C));", "fn_803D4770(mps, fn_803FC0D8(hn, 0x5B), SfdMpsKeep(fn_803FC0D8(hn, 0x5C)));"),
 "ec": ("if (fn_803D46EC(mps, buf, len, &hlen, (s32 *)&flags) != 0) {", "if (SfdMpsKeep(fn_803D46EC(mps, buf, len, &hlen, (s32 *)&flags)) != 0) {"),
 "e1": ("        err = fn_803F1478(hn, 0xFF000D03);", "        err = SfdMpsKeep(fn_803F1478(hn, 0xFF000D03));"),
 "f6": ("    if (flags == 0x80000 && fn_803F0864(hn) != 0) {", "    if (flags == 0x80000 && SfdMpsKeep(fn_803F0864(hn)) != 0) {"),
 "f0": ("    } else if (flags == 0x80000 && fn_803F080C(hn) != 0) {", "    } else if (flags == 0x80000 && SfdMpsKeep(fn_803F080C(hn)) != 0) {"),
 "lp": ("if (fn_803D4874(p) & 0xD0000) {", "if (SfdMpsKeep(fn_803D4874(p)) & 0xD0000) {"),
 "e2": ("err = fn_803F2900(hn, buf, len, &pused, &res);", "err = SfdMpsKeep(fn_803F2900(hn, buf, len, &pused, &res));"),
}
REPL = {"base": []}
keys = list(SITES)
for r in (1, 2):
    for combo in itertools.combinations(keys, r):
        REPL["k_" + "_".join(combo)] = [(H, RI + H)] + [SITES[k] for k in combo]
REPL = {"base": []}
for r in (3, 4):
    for combo in itertools.combinations(["c1", "c2", "q1", "q2", "q3", "q4", "e1"], r):
        if "c1" in combo:
            REPL["k_" + "_".join(combo)] = [(H, RI + H)] + [SITES[k] for k in combo]
