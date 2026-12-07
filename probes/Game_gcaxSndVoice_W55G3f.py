"""Wave 55 (agent G3): fn_8043CA7C on W55G3d's ofaL; case 0's end (and start/current) written into
both stores instead of a local (colsim wants end numbered after the doubled address)."""
SCORE = ["fn_8043CA7C"]
exec(open("probes/Game_gcaxSndVoice_W55G3d.py", encoding="utf-8").read().split("REPL = {}")[0])
NEWC0 = NL.join(line(v, f, "ofaL") for v, f in FIELDS.items())
BASE = [(OLD, SPLIT), (OLDC0, NEWC0)]
def expr(f):
    return "%s + %s + %s" % (O, S(f), A)
REPL = {"ofaL": BASE}
def drop(var, f):
    r = list(BASE)
    r.append(("        u32 %s = %s;%s" % (var, expr(f), NL), ""))
    hi = {"start": "0x1E", "end": "0x20", "current": "0x22"}[var]
    lo = {"start": "0x1F", "end": "0x21", "current": "0x23"}[var]
    r.append(("        mix[%s] = %s >> 0x10;" % (hi, var), "        mix[%s] = (%s) >> 0x10;" % (hi, expr(f))))
    r.append(("        mix[%s] = %s;%s        mix[%s]" % (lo, var, NL, {"0x1F": "0x20", "0x21": "0x22", "0x23": "0x2B"}[lo]) if False else ("        mix[%s] = %s;" % (lo, var), "        mix[%s] = %s;" % (lo, expr(f)))))
    return r
REPL["noend"] = drop("end", "m_end")
REPL["nocur"] = drop("current", "m_current")
REPL["nostart"] = drop("start", "m_loopStart")
