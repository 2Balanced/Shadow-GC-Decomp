SCORE = ["fn_803F6DB8"]
P1 = "    { SfdMpvTc *p = &hn->tm.tcC0; src = p++; }\n    { SfdMpvTc *p = &hn->tm.tcEC; dst = p++; }\n    w = hn->work;\n"
IF = "    if (src->x24 < hn->tm.tc118.x24) {\n        *dst = *src;\n    }\n"
REPL = {
 "wtop": [(P1, "    w = hn->work;\n    { SfdMpvTc *p = &hn->tm.tcC0; src = p++; }\n    { SfdMpvTc *p = &hn->tm.tcEC; dst = p++; }\n")],
 "wafter": [(P1, "    { SfdMpvTc *p = &hn->tm.tcC0; src = p++; }\n    { SfdMpvTc *p = &hn->tm.tcEC; dst = p++; }\n"), (IF, IF + "    w = hn->work;\n")],
 "wmid": [(P1, "    { SfdMpvTc *p = &hn->tm.tcC0; src = p++; }\n    w = hn->work;\n    { SfdMpvTc *p = &hn->tm.tcEC; dst = p++; }\n")],
}
