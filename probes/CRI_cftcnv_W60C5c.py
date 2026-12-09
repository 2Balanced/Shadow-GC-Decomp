"""cftcnv wave 60 (C5): on the optimizewithasm off source, `#pragma peephole off` placed at the END of
the two asm functions' bodies.  GC/2.7 samples the peephole's rlwinm forwarding (srwi + slwi ->
clrrwi, extrwi + slwi -> rlwinm) at the end of a function; t5/t6 tests: off at the end keeps both
shifts as retail does."""
SCORE = ["fn_8040977C", "fn_804091B4"]
E91 = "        mtspr GQR4, g2\n    }\n}\n\n#pragma optimizewithasm reset\n/* The packed-input"
E77 = "        mtspr GQR4, g2\n    }\n}\n\n#pragma optimizewithasm reset\n/* SFX's"
def endoff(e):
    return (e, e.replace("    }\n}\n", "    }\n#pragma peephole off\n}\n#pragma peephole reset\n", 1))
REPL = {"base": [], "pe_end": [endoff(E91), endoff(E77)], "pe_end91": [endoff(E91)], "pe_end77": [endoff(E77)]}
