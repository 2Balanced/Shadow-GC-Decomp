SCORE = ["fn_803F42F4"]
N1 = "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n"
N2 = "        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n"
N1IF = "        if (si.c1.len < 3) {\n            n1 = si.c1.len;\n        } else {\n            n1 = 3;\n        }\n"
N2IF = "        if (si.c2.len < 3) {\n            n2 = si.c2.len;\n        } else {\n            n2 = 3;\n        }\n"
LIM = "        lim = n2 + n1 - 3;\n        p = tmp;\n"
LIM2 = "        lim = n1 + n2 - 3;\n        p = tmp;\n"
REPL = {
 "a": [(N1, N1IF)],
 "b": [(N1, N1IF), (N2, N2IF)],
 "c": [(N2, N2IF)],
 "a2": [(N1, N1IF), (LIM, LIM2)],
 "b2": [(N1, N1IF), (N2, N2IF), (LIM, LIM2)],
 "c2": [(N2, N2IF), (LIM, LIM2)],
 "l2": [(LIM, LIM2)],
}
