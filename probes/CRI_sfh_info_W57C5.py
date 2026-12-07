"""sfh_info on W55C5b's dc_pk_i (defer_codegen off, address order, peephole off per reader, the
__rlwinm/__rlwimi chain): spellings of the swap that might keep a value beside the word so it
takes r6 as retail (wave 57, C5)."""
import importlib.util, os
spec = importlib.util.spec_from_file_location("b", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_sfh_info_W55C5b.py"))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
SCORE = ["fn_8040102C"]
SW = B.SW
V = {
 "sep": """static inline u32 SfhSwap32(u32 v) {
    u32 a = __rlwinm(v, 8, 8, 15);
    u32 b = __rlwimi(a, v, 24, 0, 7);
    u32 c = __rlwimi(b, v, 24, 16, 23);
    return __rlwimi(c, v, 8, 24, 31);
}""",
 "nest": """static inline u32 SfhSwap32(u32 v) {
    return __rlwimi(__rlwimi(__rlwimi(__rlwinm(v, 8, 8, 15), v, 24, 0, 7), v, 24, 16, 23), v, 8, 24, 31);
}""",
 "copyv": """static inline u32 SfhSwap32(u32 v) {
    u32 w = v;
    u32 r = __rlwinm(w, 8, 8, 15);
    r = __rlwimi(r, w, 24, 0, 7);
    r = __rlwimi(r, w, 24, 16, 23);
    r = __rlwimi(r, v, 8, 24, 31);
    return r;
}""",
 "ptr": None,
}
REPL = {}
for k, s in V.items():
    if s:
        REPL[k] = B.build(swap=s)
T = "    *out = SfhSwap32(data->f_C0);\n    return 1;\n"
PS = """static inline u32 SfhSwap32p(u32 *p) {
    u32 r = __rlwinm(*p, 8, 8, 15);
    r = __rlwimi(r, *p, 24, 0, 7);
    r = __rlwimi(r, *p, 24, 16, 23);
    r = __rlwimi(r, *p, 8, 24, 31);
    return r;
}"""
fx = {"fn_8040102C": lambda f: f.replace(T, "    *out = SfhSwap32p((u32 *)&data->f_C0);\n    return 1;\n")}
REPL["ptr"] = B.build(swap=B.SWI + "\n\n" + PS, fix=fx)
R2 = "    *out = SfhSwap32(data->f_C0);\n"
fx2 = {"fn_8040102C": lambda f: f.replace(R2, "    {\n        u32 r = SfhSwap32(data->f_C0);\n        *out = r;\n    }\n")}
REPL["tmp"] = B.build(swap=B.SWI, fix=fx2)
fx3 = {"fn_8040102C": lambda f: f.replace(R2, "    *out = SfhSwap32(*(volatile u32 *)&data->f_C0);\n")}
REPL["vol"] = B.build(swap=B.SWI, fix=fx3)
