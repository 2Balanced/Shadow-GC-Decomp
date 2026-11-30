"""Wave 43 scan: file-wide optimizer pragmas, scored on the open functions (exploration only)."""
import os
SCORE = ['Settle__FRC5Vec3fRC5Vec3ff', 'Sweep__FP5Vec3fPQ27Vehicle12TVehicleBaseP5Vec3fP5Vec3fP15CollisionEffectP28UnkColliMoveContact_803334A4PC21UnkColliList_80095314i', 'AcceptHit__FPC30UnkCollisionCandidate_80021934', '__dt__27UnkColliMoveFilter_80333AE4Fv', '__ct__27UnkColliMoveFilter_80333AE4Fv', 'insert__21UnkColliList_80095314F25UnkColliListIter_8009519830UnkColliListInputIter_803342C430UnkColliListInputIter_803342C4']
_src = open(os.path.join(os.path.dirname(__file__), '..', 'src', 'Game/VehicleColliMove.cpp'), encoding='utf-8').read()
_first = _src.splitlines(True)[0]
REPL = {
    'base': [],
    'cse_off': [(_first, '#pragma opt_common_subs off' + chr(10) + _first)],
    'prop_off': [(_first, '#pragma opt_propagation off' + chr(10) + _first)],
    'ol2': [(_first, '#pragma optimization_level 2' + chr(10) + _first)],
    'ol3': [(_first, '#pragma optimization_level 3' + chr(10) + _first)],
    'sched_off': [(_first, '#pragma scheduling off' + chr(10) + _first)],
    'lifet_off': [(_first, '#pragma opt_lifetimes off' + chr(10) + _first)],
    'loopinv_off': [(_first, '#pragma opt_loop_invariants off' + chr(10) + _first)],
    'strength_off': [(_first, '#pragma opt_strength_reduction off' + chr(10) + _first)],
    'pa_on': [(_first, '#pragma opt_pointer_analysis on' + chr(10) + _first)],
}
