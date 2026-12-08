"""sfh_info wave 58 (C5) on W55C5b's dc_pk_i (defer_codegen off, address order, peephole off per
reader, the __rlwinm/__rlwimi chain): a dead definition kept by opt_dead_assignments off as a
neighbour of the word, so the word is coloured past r5 (fn_8040102C)."""
import importlib.util, os
spec = importlib.util.spec_from_file_location("b", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_sfh_info_W55C5b.py"))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
SCORE = ["fn_8040102C"]
T = "    *out = SfhSwap32(data->f_C0);\n"
H = "s32 fn_8040102C(SfhInfo *sh, s32 *out) {\n"
def mk(inl, call="    *out = SfhSwap32x(data->f_C0);\n", pragmas=("opt_dead_assignments",), hd=None):
    def f(s):
        s = s.replace(T, call)
        if hd:
            s = s.replace(H + "    SfhData *data;\n", hd)
        pre = "".join("#pragma %s off\n" % p for p in pragmas)
        post = "".join("#pragma %s reset\n" % p for p in pragmas)
        return inl + "\n\n" + pre + s.rstrip("\n") + "\n" + post
    return B.build(swap=B.SWI, fix={"fn_8040102C": f})
REPL = {}
REPL["d_add"] = mk("""static inline u32 SfhSwap32x(u32 v) {
    u32 r = __rlwinm(v, 8, 8, 15);
    u32 d = v + 1;
    r = __rlwimi(r, v, 24, 0, 7);
    r = __rlwimi(r, v, 24, 16, 23);
    r = __rlwimi(r, v, 8, 24, 31);
    return r;
}""")
REPL["d_rot"] = mk("""static inline u32 SfhSwap32x(u32 v) {
    u32 r = __rlwinm(v, 8, 8, 15);
    u32 d = __rlwinm(v, 8, 0, 31);
    r = __rlwimi(r, v, 24, 0, 7);
    r = __rlwimi(r, v, 24, 16, 23);
    r = __rlwimi(r, v, 8, 24, 31);
    return r;
}""")
REPL["d_data"] = mk(B.SWI.replace("SfhSwap32(", "SfhSwap32x("), call="    *out = SfhSwap32x(data->f_C0);\n    data = (SfhData *)((u32)data + 1);\n")
REPL["d_first"] = mk("""static inline u32 SfhSwap32x(u32 v) {
    u32 d = v + 1;
    u32 r = __rlwinm(v, 8, 8, 15);
    r = __rlwimi(r, v, 24, 0, 7);
    r = __rlwimi(r, v, 24, 16, 23);
    r = __rlwimi(r, v, 8, 24, 31);
    return r;
}""")
REPL["d_last"] = mk("""static inline u32 SfhSwap32x(u32 v) {
    u32 r = __rlwinm(v, 8, 8, 15);
    u32 d;
    r = __rlwimi(r, v, 24, 0, 7);
    r = __rlwimi(r, v, 24, 16, 23);
    d = v + 1;
    r = __rlwimi(r, v, 8, 24, 31);
    return r;
}""")
