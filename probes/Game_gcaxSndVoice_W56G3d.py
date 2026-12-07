"""Wave 56 (agent G3): fn_8043CA7C case 0's end through an inline (result copied into the local)
under opt_propagation/opt_lifetimes off, with case 25's split start (W56G3b s_aofv_PL)."""
exec(open("probes/Game_gcaxSndVoice_W56G3.py", encoding="utf-8").read().split("REPL = {\"base\": []}\nfor nm, ty")[0])
REPL = {"base": [PL, PLR] + FIX25}
REPL["sum3"] = X + [(LEND, "        u32 end = Sum3(%sm_offset * 2, %sm_end, %s);%s" % (S, S, A, NL)), PL, PLR] + FIX25
REPL["ret"] = X + [(LEND, "        u32 end = Ret(" + E("m_end") + ");" + NL), PL, PLR] + FIX25
REPL["adpcm"] = X + [(LEND, "        u32 end = Adpcm((GcaxSample *)sample, %sm_end, bank);%s" % (S, NL)), PL, PLR] + FIX25
