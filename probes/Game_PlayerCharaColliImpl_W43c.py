"""Wave 43: fn_80098224, fn_800986F0 and AcceptHit under scoped optimizer pragmas."""
import os
_h = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragmas.py"), encoding="utf-8").read(), _h)
SCORE = ["AcceptHit__FP32UnkPlayerColliCandidate_80099088", "fn_80098224", "fn_800986F0"]
_src = open("src/Game/PlayerCharaColliImpl.cpp", encoding="utf-8").read()
REPL = {}
REPL.update(_h["variants"](_src, 'extern "C" bool fn_800986F0(Vec3f *normal, u32 groundMask, u32 mask, u32 exclude,', "s_"))
REPL.update(_h["variants"](_src, 'extern "C" UnkCopyVector3_800091EC fn_80098224(boost::shared_ptr<PlayerBase> *player,', "t_"))
