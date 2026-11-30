"""Wave 43: PlayerCharaColliImpl's open functions under scoped optimizer pragmas."""
import os
_h = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragmas.py"), encoding="utf-8").read(), _h)
SCORE = ["AcceptHit__FP32UnkPlayerColliCandidate_80099088", "Update__Q26Player20PlayerCharaColliImplFv", "fn_80098224", "fn_800986F0"]
_src = open("src/Game/PlayerCharaColliImpl.cpp", encoding="utf-8").read()
REPL = {}
REPL.update(_h["variants"](_src, 'static bool AcceptHit(UnkPlayerColliCandidate_80099088 *candidate) {', "a_"))
REPL.update(_h["variants"](_src, 'void PlayerCharaColliImpl::Update() {', "u_"))
