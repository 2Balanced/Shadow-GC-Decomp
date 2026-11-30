W = "    while (cur >> 31) {\n"
E = "    end = (unsigned char *)p + ((pos + 7) >> 3) - 8;\n"
E1 = "    end = (unsigned char *)p + ((pos + 7) >> 3);\n    end -= 8;\n"
W1 = "    for (;;) {\n        if ((cur >> 31) == 0) {\n            break;\n        }\n"
W2 = "    while (1) {\n        if (!(cur >> 31)) {\n            break;\n        }\n"
REPL = {"e1": [(E, E1)], "w1": [(W, W1)], "w1e1": [(W, W1), (E, E1)], "w2e1": [(W, W2), (E, E1)]}
SCORE = ["fn_803D3DE0"]
REPL = {}
EV = ["    end = (unsigned char *)p + ((pos + 7) >> 3) - 8;\n",
      "    end = ((unsigned char *)p + ((pos + 7) >> 3)) - 8;\n",
      "    end = (unsigned char *)p - 8 + ((pos + 7) >> 3);\n",
      "    end = &((unsigned char *)p)[(pos + 7) >> 3] - 8;\n",
      "    end = (unsigned char *)p + (((pos + 7) >> 3) - 8);\n",
      "    end = (unsigned char *)(p - 2) + ((pos + 7) >> 3);\n",
      "    end = (unsigned char *)p + ((pos + 7) / 8) - 8;\n",
      "    end = (unsigned char *)((unsigned int)p + ((pos + 7) >> 3) - 8);\n",
      ]
for i,e in enumerate(EV):
    REPL["x%d"%i] = [(W, W1), (E, e)]
