"""Wave 43 pragma sweep (build/t/gensweep.py): each function alone in one optimizer pragma
(closed with reset after it), pairs, and whole-file variants as the acceptance check."""
SCORE = []
REPL = {
    'base': [],
    'file_cse': [('#include <dolphin/types.h>\n', '#pragma opt_common_subs off\n#include <dolphin/types.h>\n')],
    'file_licm': [('#include <dolphin/types.h>\n', '#pragma opt_loop_invariants off\n#include <dolphin/types.h>\n')],
    'file_life': [('#include <dolphin/types.h>\n', '#pragma opt_lifetimes off\n#include <dolphin/types.h>\n')],
    'file_ptr': [('#include <dolphin/types.h>\n', '#pragma opt_pointer_analysis on\n#include <dolphin/types.h>\n')],
    'file_prop': [('#include <dolphin/types.h>\n', '#pragma opt_propagation off\n#include <dolphin/types.h>\n')],
    'file_sr': [('#include <dolphin/types.h>\n', '#pragma opt_strength_reduction off\n#include <dolphin/types.h>\n')],
    'file_dead': [('#include <dolphin/types.h>\n', '#pragma opt_dead_assignments off\n#include <dolphin/types.h>\n')],
    'file_sched': [('#include <dolphin/types.h>\n', '#pragma scheduling off\n#include <dolphin/types.h>\n')],
    'file_peep': [('#include <dolphin/types.h>\n', '#pragma peephole off\n#include <dolphin/types.h>\n')],
}
