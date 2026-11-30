"""Wave 44: PlayerCharaColliImpl.cpp's AcceptHit with a candidate that points to const (the lever of
Game/VehicleColliMove.cpp's AcceptHit)."""
SCORE = [("AcceptHit__FP32UnkPlayerColliCandidate_80099088", "AcceptHit__FPC32UnkPlayerColliCandidate_80099088")]
REPL = {
    "constcand": [("typedef bool (*UnkPlayerColliFilterFn_80099088)(UnkPlayerColliCandidate_80099088 *candidate);", "typedef bool (*UnkPlayerColliFilterFn_80099088)(const UnkPlayerColliCandidate_80099088 *candidate);"),
                  ("static bool AcceptHit(UnkPlayerColliCandidate_80099088 *candidate) {", "static bool AcceptHit(const UnkPlayerColliCandidate_80099088 *candidate) {")],
}
