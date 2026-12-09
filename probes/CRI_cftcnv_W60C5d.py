"""cftcnv wave 60 (C5): the whole file with the peephole off (does any other function need it?)."""
SCORE = ["fn_80408680", "fn_80408740", "fn_80408BB8", "fn_80408F2C", "fn_804091B4", "fn_8040977C", "fn_80409C84", "fn_80409D20"]
REPL = {"base": [], "peep_off": [('#include "CRI/c8.h"\n', '#include "CRI/c8.h"\n#pragma peephole off\n')]}
