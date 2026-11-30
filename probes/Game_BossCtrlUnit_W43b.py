"""Wave 43: BossCtrlUnit_StageObject::Tick with copy propagation off and named copies of the values
whose registers differ (the ArkCannon lever): the hits, the world, the area's world, the clumps."""
import itertools
SCORE = ["Tick__24BossCtrlUnit_StageObjectFf"]
OLD = open("src/Game/BossCtrlUnit.cpp", encoding="utf-8").read()
s = OLD.index("int BossCtrlUnit_StageObject::Tick(float dt) {")
e = OLD.index("    return false;\n}\n", s) + len("    return false;\n}\n")
FN = OLD[s:e]
def sub(text, pairs):
    for a, b in pairs:
        assert a in text, a
        text = text.replace(a, b, 1)
    return text
C = {
  "hitsc": [("        Vec3f hit;\n        fn_800091EC(&hit, fn_8001E9BC(HitObject(hits)));",
             "        UnkLineHits_80021FE4 *h = hits;\n        Vec3f hit;\n        fn_800091EC(&hit, fn_8001E9BC(HitObject(h)));"),
            ("        fn_80026FB4(hits, 1);", "        fn_80026FB4(h, 1);")],
  "backc": [("            Vec3f hit;\n            fn_800091EC(&hit, fn_8001E9BC(HitObject(backHits)));",
             "            UnkLineHits_80021FE4 *h2 = backHits;\n            Vec3f hit;\n            fn_800091EC(&hit, fn_8001E9BC(HitObject(h2)));"),
            ("            fn_80026FB4(backHits, 1);", "            fn_80026FB4(h2, 1);")],
  "worldc": [("        UnkLineHits_80021FE4 *backHits = fn_80021FE4(world, &back, 1, 6, 0, 0);",
              "        void *w = world;\n        UnkLineHits_80021FE4 *backHits = fn_80021FE4(w, &back, 1, 6, 0, 0);")],
  "hitc_rel": [("        fn_80026FB4(hits, 1);", "        UnkLineHits_80021FE4 *h = hits;\n        fn_80026FB4(h, 1);")],
  "awc": [("            } else if (areaWorld != current) {", "            } else if (void *aw = areaWorld, aw != current) {")],
}
REPL = {}
P = [(FN, "#pragma opt_propagation off\n" + FN + "#pragma opt_propagation reset\n")]
keys = list(C)
for n in (1, 2):
    for combo in itertools.combinations(keys, n):
        if "hitsc" in combo and "hitc_rel" in combo:
            continue
        pairs = sum((C[k] for k in combo), [])
        try:
            body = sub(FN, pairs)
        except AssertionError:
            continue
        nm = "_".join(combo)
        REPL["p_" + nm] = [(FN, "#pragma opt_propagation off\n" + body + "#pragma opt_propagation reset\n")]
        REPL["n_" + nm] = [(FN, body)]
