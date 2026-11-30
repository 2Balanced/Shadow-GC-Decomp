"""Wave 43 (w5): fn_804A1A08 (bump texture): the addressing choice kept as a branch."""
SCORE = ["fn_804A1A08"]
A1 = "        addressing = (u == v) ? v : 0;\n        filter = baseTexture->filterAddressing & 0xFF;\n"
A2 = "        addressing = (u == v) ? v : 0;\n        filter = heightTexture->filterAddressing & 0xFF;\n"
FORMS = {
    "neq": "        addressing = (u != v) ? 0 : v;\n",
    "rev": "        addressing = (v == u) ? v : 0;\n",
    "selu": "        addressing = (u == v) ? u : 0;\n",
    "cast": "        addressing = (u == v) ? (s32)v : 0;\n",
    "if": "        addressing = 0;\n        if (u == v) addressing = v;\n",
    "ifelse": "        if (u == v) {\n            addressing = v;\n        } else {\n            addressing = 0;\n        }\n",
    "int": "        addressing = (u == v) ? (int)v : 0;\n",
    "tmp": "        {\n            s32 a = 0;\n            if (u == v) a = v;\n            addressing = a;\n        }\n",
    "zerou": "        addressing = (u == v) ? v : 0U;\n",
}
REPL = {}
for k, f in FORMS.items():
    REPL[k] = [(A1, f + "        filter = baseTexture->filterAddressing & 0xFF;\n"),
               (A2, f + "        filter = heightTexture->filterAddressing & 0xFF;\n")]
