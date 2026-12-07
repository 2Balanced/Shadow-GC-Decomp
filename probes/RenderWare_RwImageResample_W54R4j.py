"""Wave 54 (R4), after the width/height locals: fn_8048A790 matched; fn_8048A96C inlines it twice and colsim wants one copy's
pixel and srcYEnd numbered low (block locals?). Declarations moved into the row block."""
SCORE = ["fn_8048A790", "fn_8048A96C"]
import re as _re, itertools as _it
_src = open("src/RenderWare/RwImageResample.c").read()
_m = _re.search(r"(RwImage \*fn_8048A790\(RwImage \*destImage, const RwImage \*sourceImage\) \{\n)((?:    \S.*;\n)+)(    RwRGBAReal color;\n)", _src)
HEAD, DECLS, COLOR = _m.group(1), _m.group(2), _m.group(3)
DL = [l for l in DECLS.splitlines(True)]
NAME = {}
for l in DL:
    NAME[l.split()[-1].strip("*;")] = l.strip()
ORDER = [l.split()[-1].strip("*;") for l in DL]
LOOP = "    for (y = 0; y < destHeight; y++) {\n"
REPL = {}
MOV = ["pixel", "srcYEnd", "x", "srcX"]
for r in range(1, 6):
    for sub in _it.combinations(MOV, r):
        for rev in (0, 1):
            if rev and r == 1:
                continue
            blk = list(sub)[::-1] if rev else list(sub)
            top = [n for n in ORDER if n not in sub]
            new = HEAD + "".join("    %s\n" % NAME[n] for n in top) + COLOR
            loop = LOOP + "".join("        %s\n" % NAME[n] for n in blk) + "\n"
            name = "b_" + "_".join(blk)
            REPL[name] = [(HEAD + DECLS + COLOR, new), (LOOP, loop)]
