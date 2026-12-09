# wave 61 C7: fn_803F770C reference forms. "base" = src (code = 0 ahead of the c1.len check,
# 2 rows: li code in the check's block); "after" = code = 0 after the check (retail's place,
# 15 rows: code and len swap).
SCORE = ["fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
HEAD0 = "    code = 0;\n    if (si.c1.len == 0) {\n        return 0;\n    }\n"
assert _T.count(HEAD0) == 1
CHK = "    if (si.c1.len == 0) {\n        return 0;\n    }\n"
AFTER = [(HEAD0, CHK + "    code = 0;\n")]
REPL = {"base": [], "after": AFTER}
# Results: base 2, after 15 (474 both). Trace of "after" (build/t/neigh.py, dup3.py, colsim.simulate
# against autowant's 120-node want map): code (v40) has 12 physical + 14 coalesced neighbours and is
# pushed by degree at 28 right after sj's cost push; only v33/v40 (len/code) are off. Single extra
# edges code--X that give retail's colouring: X = v102 (the check's c1.len load, coalesced into r4),
# or any of the coalesced temporaries where code is dead now: v104/v118 (the call results copied
# into code: code would have to be live at their definition), v163/v165, v189/v191, v214/v216
# (SfdMpvChkSpace's result on the three q/pos returns), v168/v170/v182 (case 8's FIND: first result,
# c1.len load, c2 result) and v193/v195/v207 (the same in case 4); retail never reuses r30 there, so
# none is excluded by the final code, but each needs code live past its last use. One NEW coalesced
# temporary coalesced into an existing value also works almost anywhere code is live (dup3: into end,
# q's load, FIND1's pos/n1/c2 result/head result, the *pcode block, every FINDB value; 1 to 4 of them
# all give retail's colours); only FIND1's split loop and memcpys (and the parameters) break
# pcode/more/n1 instead.
