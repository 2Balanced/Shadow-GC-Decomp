"""fn_803EF558 at level 4: rf_cfirst (W57C5p) with SfdSjGetAll written out in the body, so the
reloaded SJ is one of the function's own locals (wave 57, C5)."""
import importlib.util, os
spec = importlib.util.spec_from_file_location("p", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_sfd_sj_W57C5p.py"))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
SCORE = P.SCORE
BODY, FF, RF = P.BODY, P.FF, P.RF
S = "        sj = io->u.s.cprm.sj;\n        SfdSjGetAll(sj, 1, &c1, &c2);\n"
def body(v):
    return ("        %s = io->u.s.cprm.sj;\n"
            "        num = %s->vt->getnum(%s, 1);\n"
            "        %s->vt->getchunk(%s, 1, 0x7FFFFFFF, &c1);\n"
            "        if (c1.len < num) {\n"
            "            %s->vt->getchunk(%s, 1, 0x7FFFFFFF, &c2);\n"
            "            %s->vt->ungetchunk(%s, 1, &c2);\n"
            "        } else {\n"
            "            c2.data = NULL;\n"
            "            c2.len = 0;\n"
            "        }\n"
            "        %s->vt->ungetchunk(%s, 1, &c1);\n") % ((v,) * 11)
REPL = {}
ANCH = {"top": "    s32 rest;\n", "aft_err": "    s32 err = 0;\n", "aft_sj": "    SfdSj *sj = io->u.s.cprm.sj;\n", "aft_c2": "    SfdChunk ck2;\n", "aft_rest": None}
for v in ("sj", "sj2"):
    for npos in ("top", "aft_sj", "aft_c2"):
        for spos in (("top", "aft_err", "aft_sj", "aft_c2") if v == "sj2" else ("-",)):
            t = RF.replace(S, body(v))
            t = t.replace(ANCH[npos], ANCH[npos] + "    s32 num;\n", 1)
            if v == "sj2":
                t = t.replace(ANCH[spos], ANCH[spos] + "    SfdSj *sj2;\n", 1)
            REPL["%s_n%s_s%s" % (v, npos, spos)] = [(BODY, t), FF]
