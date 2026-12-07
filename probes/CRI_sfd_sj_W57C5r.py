"""fn_803EF558 at level 4: rf_cfirst (W57C5p) written directly in fn_803EF558 (no SfdSjGetN), so
SfdSjGetAll's locals number above the function's own (wave 57, C5)."""
import importlib.util, os, itertools
spec = importlib.util.spec_from_file_location("p", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_sfd_sj_W57C5p.py"))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
SCORE = P.SCORE
BODY, F, RF = P.BODY, P.F, P.RF
S = "        sj = io->u.s.cprm.sj;\n        SfdSjGetAll(sj, 1, &c1, &c2);\n"
head = "static inline s32 SfdSjGetN(SfdSjHn *hn, s32 i, s32 n) {\n"
assert RF.startswith(head)
DECL = ["    s32 rest;\n", "    s32 err = 0;\n", "    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n",
        "    SfdTrnIo *io = &h->ent[0].io;\n", "    SfdTrnIo *save = io;\n", "    SfdSj *sj = io->u.s.cprm.sj;\n"]
CK = "    SfdChunk c1;\n    SfdChunk c2;\n    SfdChunk ck1;\n    SfdChunk ck2;\n"
rest_of = RF[len(head):]
for d in DECL + [CK]:
    assert d in rest_of, d
    rest_of = rest_of.replace(d, "", 1)
REPL = {}
# h, io, save, sj keep their dependency order; rest and err move
def mk(order, name):
    t = "#pragma opt_propagation off\ns32 fn_803EF558(SfdSjHn *hn, s32 i, s32 n) {\n" + "".join(order) + CK + rest_of + "#pragma opt_propagation reset\n"
    REPL[name] = [(BODY + "\n" + F, t)]
core = DECL[2:]
for ri in range(5):
    for ei in range(5):
        o = list(core)
        o.insert(ri, "R")
        o.insert(ei if ei < len(o) else len(o), "E")
        order = [DECL[0] if x == "R" else DECL[1] if x == "E" else x for x in o]
        mk(order, "o%d%d" % (ri, ei))
