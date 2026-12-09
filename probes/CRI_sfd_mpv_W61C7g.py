# wave 61 C7 (after C2's match, 22aa26c6): a pragma-free form of the copied zero? Needs (1) the
# head's code = 0 a LATER lifetime of code (code's first lifetime live before the c1.len check) and
# (2) a temporary's li 0 just before it in the head block that survives the IR optimizer (live).
# n1: (1) through a live first lifetime: code reused for fn_803EF8B8's result (no X: expect 15).
SCORE = ["fn_803F770C"]
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import CRI_sfd_mpv_W61C7c as C
AFTER = C.AFTER
_T = C._T
ERR = "    if ((err = fn_803EF8B8(hn, sj, &si)) != 0) {\n        return err;\n    }\n"
assert _T.count(ERR) == 1
REPL = {"n1": AFTER + [(ERR, "    if ((code = fn_803EF8B8(hn, sj, &si)) != 0) {\n        return code;\n    }\n")]}
# Result: n1 16 (474): code/len swapped as in the 15-row form (plus the err/code result rows): a live
# first lifetime alone leaves code's head zero a plain li (no earlier temporary zero to copy).
# Why no pragma-free form was found (reasoning, recorded so it is not re-tried blind): the earlier
# zero X must reach the back end (live in the IR) yet leave no instruction. X is coalesced into code
# (retail has one li there), so X may not be live where code is redefined (B10/B24/B30) or it would
# interfere; its uses are then confined to the head and the else-if path before FIND1's join
# (pos != NULL, c2.len == 0, pos = NULL), where every use of a known zero is either constant-
# propagated in the IR (X dead again) or becomes a register operand (cmpw/mr instead of retail's
# cmpwi/li). A long compare (wave 58/59: not folded by the optimizer) would keep X alive, but code
# generation leaves its compare or a dead `b` block, which retail's function does not have (no
# unreachable instruction in fn_803F770C). Code's head zero being a later lifetime also needs a
# live earlier assignment of code: reusing code for fn_803EF8B8's result (n1) is the only plausible
# one, and it is not enough alone.
