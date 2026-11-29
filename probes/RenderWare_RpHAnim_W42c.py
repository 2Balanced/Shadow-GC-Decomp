"""Wave 42, RenderWare/RpHAnim.c: fn_80446780 (key frame stream size), optimizer pragmas."""
SCORE = ["fn_80446780"]
NL = chr(10)
OLD = "u32 fn_80446780(u32 *object) {" + NL + "    return object[1] * 0x24;" + NL + "}" + NL
REPL = {
    "base": [],
    "peep": [(OLD, "#pragma peephole off" + NL + OLD + "#pragma peephole reset" + NL)],
    "sched": [(OLD, "#pragma scheduling off" + NL + OLD + "#pragma scheduling reset" + NL)],
    "opt1": [(OLD, "#pragma optimization_level 1" + NL + OLD + "#pragma optimization_level reset" + NL)],
    "opt2": [(OLD, "#pragma optimization_level 2" + NL + OLD + "#pragma optimization_level reset" + NL)],
    "opt3": [(OLD, "#pragma optimization_level 3" + NL + OLD + "#pragma optimization_level reset" + NL)],
    "optsize": [(OLD, "#pragma optimize_for_size on" + NL + OLD + "#pragma optimize_for_size reset" + NL)],
}
