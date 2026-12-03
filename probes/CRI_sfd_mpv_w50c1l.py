SCORE = ["fn_803F567C"]
REPL = {}
E = """        h = n / fps / 60 / 60;
        m = n / fps / 60 % 60;
        s = n / fps % 60;
        f = n % fps;"""
V = {
"q1": "        r = n / fps;\n        h = r / 60 / 60;\n        m = r / 60 % 60;\n        s = r % 60;\n        f = n % fps;",
"q2": "        r = n / fps;\n        m10 = r / 60;\n        h = m10 / 60;\n        m = m10 % 60;\n        s = r % 60;\n        f = n % fps;",
"q3": "        f = n % fps;\n        s = n / fps % 60;\n        m = n / fps / 60 % 60;\n        h = n / fps / 60 / 60;",
"q4": "        s = n / fps;\n        f = n % fps;\n        m = s / 60;\n        s = s % 60;\n        h = m / 60;\n        m = m % 60;",
"q5": "        s = n / fps;\n        m = s / 60;\n        h = m / 60;\n        m = m % 60;\n        s = s % 60;\n        f = n % fps;",
"q6": "        f = n % fps;\n        s = n / fps;\n        m = s / 60;\n        h = m / 60;\n        m %= 60;\n        s %= 60;",
"q7": "        h = n / fps / 3600;\n        m = n / fps / 60 % 60;\n        s = n / fps % 60;\n        f = n % fps;",
"q8": "        r = n / fps;\n        f = n - r * fps;\n        m = r / 60;\n        s = r % 60;\n        h = m / 60;\n        m = m % 60;",
}
for k, v in V.items():
    REPL[k] = [(E, v)]
Q4 = REPL["q4"]
T = "    tc->x1e = n & 1;\n    n = (n >> 1) - bias;\n"
W = {
"t1": "    s = n >> 1;\n    tc->x1e = n & 1;\n    n = s - bias;\n",
"t2": "    f = n & 1;\n    n = (n >> 1) - bias;\n    tc->x1e = f;\n",
"t3": "    tc->x1e = n % 2;\n    n = n / 2 - bias;\n",
"t4": "    tc->x1e = (s16)(n & 1);\n    n = (n >> 1) - bias;\n",
"t5": "    h = n;\n    n = (n >> 1) - bias;\n    tc->x1e = h & 1;\n",
"t6": "    tc->x1e = n & 1;\n    n >>= 1;\n    n -= bias;\n",
}
for k, v in W.items():
    REPL["q4" + k] = Q4 + [(T, v)]
