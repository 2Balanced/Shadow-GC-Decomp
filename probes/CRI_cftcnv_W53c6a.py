_s = open("src/CRI/cftcnv.c", "rb").read().decode().replace("\r\n", "\n")
_h = "void fn_80409C84(CftFrm *frm, CftSrc *src, Uint32 *mode) {\n"
_a = _s.index(_h); _e = _s.index("\n}\n", _a) + 3
_F = _s[_a:_e]
P = "#pragma opt_propagation off\n"
PR = "#pragma opt_propagation reset\n"
D = ("    void *f18[5];\n", "    void *f18[4];\n")
REPL = {}
for nm, sig in [("c2", "void fn_80409C84(const CftFrm *frm, const CftSrc *src, Uint32 *const mode) {\n"),
                ("c2b", "void fn_80409C84(const CftFrm *frm, const CftSrc *src, const Uint32 *mode) {\n"),
                ("c0", _h)]:
    REPL[nm] = [D, (_F, P + _F.replace(_h, sig) + PR)]
SCORE = ["fn_80409C84"]
DECL = "void fn_80409C84(CftFrm *frm, CftSrc *src, Uint32 *mode);\n"
REPL = {}
for nm, sig in [("k1", "void fn_80409C84(const CftFrm *frm, const CftSrc *src, const Uint32 *mode)"),
                ("k2", "void fn_80409C84(const CftFrm *frm, const CftSrc *src, Uint32 *mode)"),
                ("k3", "void fn_80409C84(CftFrm *frm, CftSrc *src, const Uint32 *mode)")]:
    REPL[nm] = [D, (DECL, sig + ";\n"), (_F, P + _F.replace(_h, sig + " {\n") + PR)]
