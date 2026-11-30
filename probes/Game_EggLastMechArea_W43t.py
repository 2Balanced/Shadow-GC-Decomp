"""Wave 43: fn_803349A0 - int against s32 (long) for its locals and Gap (the type lever of
Game/TGiCommandWindow.cpp's UpdateWindow; the areas are s32 in Game/EggLastMech.h)."""
import itertools
SCORE = ["fn_803349A0"]
_src = open("src/Game/EggLastMechArea.cpp", encoding="utf-8").read()
F = 'extern "C" int fn_803349A0(UnkPart_80334C78 *part) {\n'
_s = _src.index(F)
_e = _src.index("\n}\n", _s) + 3
FN = _src[_s:_e]
GAP = "inline int Gap(int a, int b) {\n    return a > b ? a - b : b - a;\n}\n"
assert GAP in _src
REPL = {}
for pt, rt, ct, gt in itertools.product(("int", "s32"), ("int", "s32"), ("int", "s32"), ("int", "s32")):
    fn = FN.replace("    int player = ", "    %s player = " % pt).replace("    int boss = ", "    %s boss = " % pt)
    fn = fn.replace("    int bossRow = ", "    %s bossRow = " % rt).replace("    int playerRow = ", "    %s playerRow = " % rt)
    fn = fn.replace("    int bossColumn = ", "    %s bossColumn = " % ct).replace("    int playerColumn = ", "    %s playerColumn = " % ct)
    fn = fn.replace("    int rows = ", "    %s rows = " % gt)
    gap = GAP.replace("inline int Gap(int a, int b)", "inline %s Gap(%s a, %s b)" % (gt, gt, gt))
    REPL["p%s_r%s_c%s_g%s" % (pt, rt, ct, gt)] = [(GAP, gap), (FN, fn)]
