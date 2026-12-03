SCORE = ["fn_803F6A70"]
REPL = {}
A = """        tc = &hn->tm.tc68;
        base = &hn->tm.tc3c;
"""
C = ("        if (ck.len == 4 && fn_803D7224(ck.data) == 0x80) {\n            sj->vt->putchunk(sj, 0, &ck);", "        if (ck.len == 4 && (s32)fn_803D7224(ck.data) == 0x80) {\n            sj->vt->putchunk(sj, 0, &ck);")
V = {
"a": A,
"b": "        {\n            SfdMpvTc *p = &hn->tm.tc68;\n            SfdMpvTc *q = &hn->tm.tc3c;\n            tc = p++;\n            base = q++;\n        }\n",
"c": "        {\n            SfdMpvTc *p = &hn->tm.tc68;\n            tc = p++;\n        }\n        base = &hn->tm.tc3c;\n",
"d": "        tc = &hn->tm.tc68;\n        {\n            SfdMpvTc *q = &hn->tm.tc3c;\n            base = q++;\n        }\n",
"e": "        {\n            SfdMpvTc *q = &hn->tm.tc3c;\n            SfdMpvTc *p = &hn->tm.tc68;\n            tc = p++;\n            base = q++;\n        }\n",
}
for k, v in V.items():
    REPL[k] = [(A, v), C]
