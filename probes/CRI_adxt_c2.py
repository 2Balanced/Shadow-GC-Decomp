O = "        *ntime = adxt->f9c + *ntime + 1;\n"
V = ["        *ntime = *ntime + adxt->f9c + 1;\n",
     "        *ntime = 1 + adxt->f9c + *ntime;\n",
     "        *ntime = 1 + (adxt->f9c + *ntime);\n",
     "        *ntime = adxt->f9c + *ntime;\n        *ntime = *ntime + 1;\n",
     "        *ntime += adxt->f9c;\n        (*ntime)++;\n",
     "        *ntime = adxt->f9c + (*ntime + 1);\n",
     "        *ntime = *ntime + (adxt->f9c + 1);\n",
     "        *ntime = adxt->f9c + 1 + *ntime;\n",
]
REPL = {"v%d" % i: [(O, v)] for i, v in enumerate(V)}
SCORE = ["adxt_GetTime"]
