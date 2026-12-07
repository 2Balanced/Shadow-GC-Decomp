"""Wave 55 (agent G3): fn_8043CA7C: W55G3i's int_top (r[6] in the local lo) with the set-up
statements in every order (colsim wants byte 5's load numbered after the index multiply)."""
import itertools
SCORE = ["fn_8043CA7C"]
exec(open("probes/Game_gcaxSndVoice_W55G3i.py", encoding="utf-8").read().split("REPL = {\"ofaL\"")[0])
REP0 = list(BASE)
REP0.append((DECL_TOP, DECL_TOP + "    int lo;" + NL))
REP0.append((V6, "    lo = r[6];" + NL + "    if (velocity < lo) {" + NL + "        velocity = lo;"))
S = {
 "c": "    curve = first + r[5] * 0x80;",
 "p": "    player = voice->m_group->m_owner;",
 "s": SPLIT,
 "h": "    channel = voice->m_group->m_channel;",
}
ORIG = NL.join(["    curve = first + r[5] * 0x80;", "    player = voice->m_group->m_owner;", OLD, "    channel = voice->m_group->m_channel;"])
assert ORIG in SRC
REPL = {}
for perm in itertools.permutations("cpsh"):
    REPL["".join(perm)] = [(ORIG, NL.join(S[k] for k in perm))] + [x for x in REP0 if x[0] != OLD]
