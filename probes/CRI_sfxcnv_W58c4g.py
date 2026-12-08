# Wave 58 (C4): fn_803CFF44's handle/destination swap. Retail's colours fit hn and frm live past
# the callback load in the five expansions that end a case (dst has those five r12 copies as
# neighbours, hn and frm do not): forms that keep them live after the switch (the unsupported
# composition reported after it).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
DEF = """    case 0x71:
    case 0xF1:
    case 0x111:
    default:
        fn_803D104C(hn, frm, "E4111902: sfxcnv_ChkCompoByCbFunc : compo is not support.");
        break;
    }
}
"""
MDECL = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n    int mode;\n"
for s in (DEF, MDECL):
    assert SRC.count(s) == 1, s
ERR = '        fn_803D104C(hn, frm, "E4111902: sfxcnv_ChkCompoByCbFunc : compo is not support.");\n'
REPL = {}
REPL["flag"] = [(MDECL, MDECL + "    int err = 0;\n"), (DEF, """    case 0x71:
    case 0xF1:
    case 0x111:
    default:
        err = 1;
        break;
    }
    if (err != 0) {
""" + ERR + "    }\n}\n")]
REPL["flag_inv"] = [(MDECL, MDECL + "    int ok = 1;\n"), (DEF, """    case 0x71:
    case 0xF1:
    case 0x111:
    default:
        ok = 0;
        break;
    }
    if (ok == 0) {
""" + ERR + "    }\n}\n")]
# every case returns, the report after the switch
BODY = SRC[SRC.index(MDECL):SRC.index(DEF) + len(DEF)]
RET = BODY.replace("        break;\n", "        return;\n").replace("            break;\n", "            return;\n")
RET = RET.replace("""    case 0x71:
    case 0xF1:
    case 0x111:
    default:
""" + ERR + "        return;\n    }\n}\n", "    }\n" + ERR.replace("        fn_", "    fn_") + "}\n")
REPL["ret"] = [(BODY, RET)]
SCORE = ["fn_803CFF44"]
