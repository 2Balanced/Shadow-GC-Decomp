"""Wave 43: Relocate__Q36Effect6System13EffectManagerFPQ36Effect6System22UnkEffectData_80425860 under scoped optimizer pragmas (probes/_w43_pragmas.py)."""
import os
_h = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragmas.py"), encoding="utf-8").read(), _h)
SCORE = ["Relocate__Q36Effect6System13EffectManagerFPQ36Effect6System22UnkEffectData_80425860"]
REPL = _h["variants"](open("src/Game/EffectManager.cpp", encoding="utf-8").read(), '''bool EffectManager::Relocate(UnkEffectData_80425860 *data) {''')
