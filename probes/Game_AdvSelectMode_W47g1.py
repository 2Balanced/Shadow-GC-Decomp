"""Wave 47 (g1): UpdateMap. Colouring simulator: the first ShowStage block's info pointer (v38) must
be numbered outside the declared locals (an inline function's result)."""
SCORE = ["UpdateMap__Q37AdvReal10SelectMode6ScreenFb"]
N = chr(10)
F = "void Screen::UpdateMap(bool keys) {"
H = ("static inline const UnkStageInfo_804C4A18 *StageInfo_(int index) {" + N + "    fn_800B74B4();" + N +
     "    return &lbl_804C4A18[index];" + N + "}" + N)
P1 = "            index = fn_802BF3C0(x, y, false);" + N + "            if (index != -1) {" + N
P2 = "            index = fn_802BF2EC(x, y, true);" + N + "            if (index != -1) {" + N
OLD = "                fn_800B74B4();" + N + "                const UnkStageInfo_804C4A18 *info = &lbl_804C4A18[index];" + N
NEW = "                const UnkStageInfo_804C4A18 *info = StageInfo_(index);" + N
OLDB = "            fn_800B74B4();" + N + "            const UnkStageInfo_804C4A18 *info = &lbl_804C4A18[index];" + N
NEWB = "            const UnkStageInfo_804C4A18 *info = StageInfo_(index);" + N
REPL = {
    "first": [(F, H + F), (P1 + OLD, P1 + NEW)],
    "second": [(F, H + F), (P2 + OLD, P2 + NEW)],
    "both": [(F, H + F), (P1 + OLD, P1 + NEW), (P2 + OLD, P2 + NEW)],
    "all": [(F, H + F), (P1 + OLD, P1 + NEW), (P2 + OLD, P2 + NEW), (OLDB, NEWB)],
}
F2 = "void Screen::DrawTexts() {"
HP = ("static inline TextPlace *PlaceAt_(TextPlace *places, int i) {" + N + "    return &places[i + 1];" + N + "}" + N)
PL = "            place = &places[i + 1];" + N
REPL.update({
    "dt_inl": [(F2, HP + F2), (PL, "            place = PlaceAt_(places, i);" + N)],
    "dt_inl2": [(F2, HP + F2), (PL, "            TextPlace *place = PlaceAt_(places, i);" + N), ("    TextPlace *place;" + N, "")],
})
SCORE.append("DrawTexts__Q37AdvReal10SelectMode6ScreenFv")
