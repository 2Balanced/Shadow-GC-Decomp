# Wave 59 (C4): fn_803CFF44's @N count. What each piece of W59c4e's isnb_m1 (0 rows) costs before
# the function's first constant ("COMPO", retail @613 after @147: 466 numbers; the wave 58 source
# has 465).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W58c4j as J
import CRI_sfxcnv_W58c4h as H
import CRI_sfxcnv_W59c4e as E
REPL = {}
REPL["base"] = []
REPL["swi"] = H.REPL["swi"]
REPL["isnb0"] = J.REPL["isn_b0"]
REPL["m1"] = E.REPL["base_m1"]
REPL["isnb"] = J.REPL["isn_b"]
REPL["isnb_m1"] = E.REPL["isnb_m1"]
REPL["isnb_m2"] = E.REPL["isnb_m2"]
SCORE = ["fn_803CFF44"]
