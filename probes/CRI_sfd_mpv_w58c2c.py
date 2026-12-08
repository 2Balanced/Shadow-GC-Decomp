SCORE = ["fn_803F6A70"]
OLD = """        hn->tm.x1F0 += a2;
        d = fn_80402344(hn->tm.x1F0, hn->tm.tc3c.x28, b2) - hn->tm.x164;
"""
V = {
"a": "        d = fn_80402344(hn->tm.x1F0 += a2, hn->tm.tc3c.x28, b2) - hn->tm.x164;\n",
"b": "        d = fn_80402344((hn->tm.x1F0 += a2, hn->tm.x1F0), hn->tm.tc3c.x28, b2) - hn->tm.x164;\n",
"c": "        d = fn_80402344(hn->tm.x1F0 = hn->tm.x1F0 + a2, hn->tm.tc3c.x28, b2) - hn->tm.x164;\n",
"e": "        d = hn->tm.tc3c.x28;\n        hn->tm.x1F0 += a2;\n        d = fn_80402344(hn->tm.x1F0, d, b2) - hn->tm.x164;\n",
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
