# Wave 56 (C6): the pan clamp of fn_803CDBA0, mixed forms (one bound as the MIN/MAX idiom, the other
# not): retail's expansions in fn_803CEA60 fold the upper bound but keep the lower bound's test.
import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
OLD = "    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n    if (pan == hn->pan[ch]) {\n"
assert OLD in SRC
UP = {
    "M": "    pan = MIN(pan, 15);\n",
    "Mr": "    pan = MIN(15, pan);\n",
    "g": "    pan = (pan > 15) ? 15 : pan;\n",
    "ge": "    pan = (pan >= 15) ? 15 : pan;\n",
    "lt": "    pan = (15 < pan) ? 15 : pan;\n",
    "if": "    if (pan > 15) {\n        pan = 15;\n    }\n",
    "ife": "    if (pan >= 15) {\n        pan = 15;\n    }\n",
}
LO = {
    "M": "    pan = MAX(pan, -15);\n",
    "Mr": "    pan = MAX(-15, pan);\n",
    "l": "    pan = (pan < -15) ? -15 : pan;\n",
    "le": "    pan = (pan <= -15) ? -15 : pan;\n",
    "if": "    if (pan < -15) {\n        pan = -15;\n    }\n",
    "ife": "    if (pan <= -15) {\n        pan = -15;\n    }\n",
}
REPL = {}
for (ku, u), (kl, l) in itertools.product(UP.items(), LO.items()):
    REPL[ku + "_" + kl] = [(OLD, u + l + "    if (pan == hn->pan[ch]) {\n")]
SCORE = ["fn_803CDBA0", "fn_803CEA60"]
