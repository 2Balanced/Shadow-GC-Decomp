"""Wave 43 pragma sweep (build/t/gensweep.py): each function alone in one optimizer pragma
(closed with reset after it), pairs, and whole-file variants as the acceptance check."""
SCORE = []
REPL = {
    'base': [],
    'file_cse': [('#include "Game/MathTypes.h"\n', '#pragma opt_common_subs off\n#include "Game/MathTypes.h"\n')],
    'file_licm': [('#include "Game/MathTypes.h"\n', '#pragma opt_loop_invariants off\n#include "Game/MathTypes.h"\n')],
    'file_life': [('#include "Game/MathTypes.h"\n', '#pragma opt_lifetimes off\n#include "Game/MathTypes.h"\n')],
    'file_ptr': [('#include "Game/MathTypes.h"\n', '#pragma opt_pointer_analysis on\n#include "Game/MathTypes.h"\n')],
    'file_prop': [('#include "Game/MathTypes.h"\n', '#pragma opt_propagation off\n#include "Game/MathTypes.h"\n')],
    'file_sr': [('#include "Game/MathTypes.h"\n', '#pragma opt_strength_reduction off\n#include "Game/MathTypes.h"\n')],
    'file_dead': [('#include "Game/MathTypes.h"\n', '#pragma opt_dead_assignments off\n#include "Game/MathTypes.h"\n')],
    'file_sched': [('#include "Game/MathTypes.h"\n', '#pragma scheduling off\n#include "Game/MathTypes.h"\n')],
    'file_peep': [('#include "Game/MathTypes.h"\n', '#pragma peephole off\n#include "Game/MathTypes.h"\n')],
}
REPL["no_life_pragma"] = [("#pragma opt_lifetimes off\nfloat fn_80015B60(", "float fn_80015B60(")]
