"""Wave 54 (agent G3): fn_8043CA7C case 25: the sample offset's node index (operand orders, a local)."""
SCORE = ["fn_8043CA7C"]
OLD = """        u16 format = ((GcaxSample *)sample)->m_format;
        u32 start = lbl_805F1404->m_aramBanks[bank].m_address + (((GcaxSample *)sample)->m_loopStart + ((GcaxSample *)sample)->m_offset);
        u32 end = lbl_805F1404->m_aramBanks[bank].m_address + (((GcaxSample *)sample)->m_end + ((GcaxSample *)sample)->m_offset);
        u32 current = lbl_805F1404->m_aramBanks[bank].m_address + (((GcaxSample *)sample)->m_current + ((GcaxSample *)sample)->m_offset);"""
S = "((GcaxSample *)sample)->"
A = "lbl_805F1404->m_aramBanks[bank].m_address"
REPL = {"base": []}
for k, (o, a) in enumerate([("{0}m_offset", A), ("off", A)]):
    for f in ("{0}{1} + {2}", "{2} + {0}{1}"):
        for g in ("{a} + ({x})", "({x}) + {a}"):
            def e(fld):
                x = f.format(S, fld, o.format(S))
                return g.format(a=a, x=x)
            body = "        u16 format = %sm_format;\n" % S
            if o == "off":
                for pos in (0, 1):
                    decl = "        u32 off = %sm_offset;\n" % S
                    b = (decl + body) if pos == 0 else (body + decl)
                    b += "".join("        u32 %s = %s;\n" % (n, e(fl)) for n, fl in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current")))
                    REPL["v%d_%d_%d_p%d" % (k, len(REPL), 0, pos)] = [(OLD, b.rstrip("\n"))]
            else:
                b = body + "".join("        u32 %s = %s;\n" % (n, e(fl)) for n, fl in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current")))
                REPL["v%d_%d" % (k, len(REPL))] = [(OLD, b.rstrip("\n"))]
