"""Wave 42: fn_80051850 - every case assigns the result and breaks (the skeleton's usual shape)."""
SCORE = ["fn_80051850"]
SRC = open("src/Game/RwSkeleton.cpp", encoding="utf-8").read()
s = SRC.index("extern \"C\" int fn_80051850(int event, void *param) {")
e = SRC.index("extern \"C\" void fn_80051830(char *path)")
OLD = SRC[s:e]
def fn(c13, tern="? 1 : 0", decl="int result"):
    return """extern "C" int fn_80051850(int event, void *param) {
    %s = fn_80050EBC(event, param);
    if (result != 2) {
        return result;
    }
    result = fn_80048E90(event, param);
    if (event == 21) {
        lbl_80575CF0.m_quit = 1;
    }
    if (result == 2) {
        switch (event) {
        case 15:
            result = fn_80050F00(s_defaultVideoMode) %s;
            break;
        case 1:
            fn_80051850(2, param);
            result = 1;
            break;
        case 28: {
            int processed;
            if (strcmp((const char *)param, "-vms") == 0) {
                s_defaultVideoMode = 0;
                processed = 1;
            } else {
                processed = 0;
            }
            result = processed %s;
            break;
        }
        case 3:
            result = 1;
            break;
        case 10:
            result = 1;
            break;
        case 14:
            Terminate();
            result = 1;
            break;
        case 13:
            %s
            break;
        case 17:
            fn_80050F08();
            result = 1;
            break;
        case 16:
            result = Initialize() %s;
            break;
        }
    }
    return result;
}

""" % (decl, tern, tern, c13, tern)
REPL = {
  "all_break_ne": [(OLD, fn("result = fn_80051598(param) != 0;"))],
  "all_break_tern": [(OLD, fn("result = fn_80051598(param) ? 1 : 0;"))],
  "all_break_ne_tern_ne": [(OLD, fn("result = fn_80051598(param) != 0;", "!= 0"))],
  "all_break_bool": [(OLD, fn("result = (bool)fn_80051598(param);"))],
}
