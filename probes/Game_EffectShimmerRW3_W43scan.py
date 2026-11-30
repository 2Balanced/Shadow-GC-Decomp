"""Wave 43 scan: file-wide optimizer pragmas, scored on the open functions (exploration only)."""
import os
SCORE = ['Draw__Q36Effect3RW316EffectShimmerRW3Fv', '__dt__Q36Effect3RW316EffectShimmerRW3Fv']
_src = open(os.path.join(os.path.dirname(__file__), '..', 'src', 'Game/EffectShimmerRW3.cpp'), encoding='utf-8').read()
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
