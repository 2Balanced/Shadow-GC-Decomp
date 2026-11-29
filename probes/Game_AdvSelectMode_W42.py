"""Wave 42: Screen::DrawTexts, case 1's loop: retail gives the place pointer r28 and the mission
(stage->m_missions[i]) r27; GC/2.7 the other way round. Declarations of place and the mission."""
SCORE = ["DrawTexts__Q37AdvReal10SelectMode6ScreenFv"]
L0 = """        for (int i = 0; i < 3; i++) {
            place = &places[i + 1];
"""
TOP = "    TextPlace *place;\n    char score[32];\n"
M = "stage->m_missions[i]."
REPL = {
  "base": [],
  "place_in_loop": [(TOP, "    char score[32];\n"), (L0, "        for (int i = 0; i < 3; i++) {\n            TextPlace *place = &places[i + 1];\n")],
}
def mission(order_first, top_place=True):
    pairs = []
    if top_place:
        if order_first:
            new = "        for (int i = 0; i < 3; i++) {\n            UnkMissionSave_800BB74C *mission = &stage->m_missions[i];\n            place = &places[i + 1];\n"
        else:
            new = "        for (int i = 0; i < 3; i++) {\n            place = &places[i + 1];\n            UnkMissionSave_800BB74C *mission = &stage->m_missions[i];\n"
    else:
        pairs.append((TOP, "    char score[32];\n"))
        if order_first:
            new = "        for (int i = 0; i < 3; i++) {\n            UnkMissionSave_800BB74C *mission = &stage->m_missions[i];\n            TextPlace *place = &places[i + 1];\n"
        else:
            new = "        for (int i = 0; i < 3; i++) {\n            TextPlace *place = &places[i + 1];\n            UnkMissionSave_800BB74C *mission = &stage->m_missions[i];\n"
    pairs.append((L0, new))
    return pairs
import os as _os
_SRC = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "src", "Game", "AdvSelectMode.cpp"), encoding="utf-8").read()
_S = _SRC.index(L0)
_E = _SRC.index("        break;\n    case 2: {", _S)
LOOP = _SRC[_S:_E]
def mloop(order_first, top_place):
    pairs = mission(order_first, top_place)
    new_loop = LOOP
    for o, n in pairs:
        if o == L0:
            new_loop = new_loop.replace(L0, n)
    new_loop = new_loop.replace(M, "mission->")
    out = [(LOOP, new_loop)]
    if not top_place:
        out.insert(0, (TOP, "    char score[32];\n"))
    return out
REPL.update({
  "m_after_top": mloop(False, True),
  "m_before_top": mloop(True, True),
  "m_after_in": mloop(False, False),
  "m_before_in": mloop(True, False),
})
def noplace():
    nl = LOOP.replace("            place = &places[i + 1];\n", "")
    nl = nl.replace("place[4].", "places[i + 5].").replace("place[8].", "places[i + 9].").replace("place[12].", "places[i + 13].").replace("place->", "places[i + 1].")
    return [(TOP, "    char score[32];\n"), (LOOP, nl)]
REPL["no_place"] = noplace()
def place_ref():
    nl = LOOP.replace("            place = &places[i + 1];\n", "            TextPlace &p = places[i + 1];\n")
    nl = nl.replace("place[4].", "(&p)[4].").replace("place[8].", "(&p)[8].").replace("place[12].", "(&p)[12].").replace("place->", "p.")
    return [(TOP, "    char score[32];\n"), (LOOP, nl)]
REPL["place_ref"] = place_ref()
