"""Wave 42: fn_8043E0E8 with `#pragma opt_propagation off` scoped to it, over the earlier shapes of
probes/Game_gcaxSndPlayer.py (retail copies the zeroed counter into the zero register)."""
import os
_old = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "Game_gcaxSndPlayer.py"), encoding="utf-8").read(), _old)
SCORE = ["fn_8043E0E8"]
START = "GcaxPlayer *fn_8043E0E8(void) {\n"
END = "    OSRestoreInterrupts(interrupt);\n    return player;\n}\n"
PRAG = [(START, "#pragma opt_propagation off\n" + START), (END, END + "#pragma opt_propagation reset\n")]
REPL = {}
for name, pairs in _old["REPL"].items():
    if name.startswith("bend") or name.startswith("b_"):
        continue
    REPL["prop_" + name] = list(pairs) + PRAG
