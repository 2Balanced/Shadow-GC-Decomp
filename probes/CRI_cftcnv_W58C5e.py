# Wave 58 (C5): cftcnv @N, continued from W57c6b. Retail's pool is @55, ours @63; the four for loops
# as while loops give @59 (W57c6b). docs/research-notes.md (wave 57 C6): a variable used again after
# its first lifetime costs one number per new lifetime under opt_lifetimes. fn_80408740 reuses i in
# four loops and v in two: four new lifetimes, the four numbers still missing?
import os, re, importlib.util
_s = importlib.util.spec_from_file_location("w57", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W57c6b.py"))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
F740, W740, towhile_all = _m.F740, _m.W740, _m.towhile_all
SCORE = ["fn_80408740", "fn_80408BB8", "fn_80408F2C"]
FN = "void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {\n"
END = "\n}\n\n/* The alpha table of the second"
assert F740.startswith(FN) and END in _m.SRC
LIFE = [(FN, "#pragma opt_lifetimes off\n" + FN), (END, "\n}\n#pragma opt_lifetimes reset\n\n/* The alpha table of the second")]
def sep(f):
    # one counter per loop and one ramp value per loop
    f = f.replace("    Sint32 i;\n    Float32 v;\n", "    Sint32 i, j, k, m;\n    Float32 v, w;\n")
    parts = re.split(r"(?=\n    (?:for \(|i = ))", f)
    out = parts[0]
    names = ["i", "j", "k", "m"]
    n = 0
    for p in parts[1:]:
        c = names[n]; n += 1
        p = re.sub(r"\bi\b", c, p)
        if n == 4:
            p = re.sub(r"\bv\b", "w", p)
        out += p
    return out
REPL = {"base": [], "w740": [(F740, W740)], "w740_life": [(F740, W740)] + LIFE, "for_life": LIFE,
        "w740_sep": [(F740, sep(W740))], "for_sep": [(F740, sep(F740))]}
# Which reuse costs what (all with while loops): counters only, values only, no named value.
def sepc(f):
    return sep(f).replace("Float32 v, w;", "Float32 v;").replace("w = ", "v = ").replace("= w;", "= v;")
def chain(f):
    f = re.sub(r"        v = (.*);\n        tbl\[(\w)\]\[3\] = v;\n        tbl\[\w\]\[2\] = v;\n        tbl\[\w\]\[1\] = v;\n",
               r"        tbl[\2][3] = tbl[\2][2] = tbl[\2][1] = \1;\n", f)
    return f
REPL["w740_sepc"] = [(F740, sepc(W740))]
REPL["w740_sepchain"] = [(F740, chain(sepc(W740)).replace("    Float32 v;\n", ""))]
