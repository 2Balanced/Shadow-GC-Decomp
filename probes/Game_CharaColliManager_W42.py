"""Wave 42: the const lever on fn_800C5478's and fn_800C5D74's manager (a const parameter with a
non-const local of the old name made from it)."""
SCORE = ["fn_800C5478", "fn_800C5D74"]
S1 = "CollisionResultList *fn_800C5478(Manager *manager, const UnkSphere_8004E6CC *sphere, u32 kind, bool collect,"
S2 = "CollisionResultList *fn_800C5D74(Manager *manager, const UnkDebugLine_80020A20 *line, u32 kind, bool collect,"
import os as _os
_SRC = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "src", "Game", "CharaColliManager.cpp"), encoding="utf-8").read()
def cm(sig):
    s = _SRC
    k = s.index(sig)
    b = s.index("{", k)
    new = sig.replace("Manager *manager", "const Manager *manager_c")
    s = s[:k] + new + s[k + len(sig):b + 1] + "\n    Manager *manager = (Manager *)manager_c;" + s[b + 1:]
    return [(_SRC, s)]
REPL = {"base": [], "c_5478": cm(S1), "c_5D74": cm(S2)}
