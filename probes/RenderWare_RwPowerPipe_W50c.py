"""Wave 50 (R1): fn_8049B350 under propagation off: the outer counter's type and start."""
SCORE = ["fn_8049B350"]
DK = "        RwUInt32 k;\n        RwUInt32 j;\n"
LOOP = "            for (k = 0; k < pipeline->numNodes - 1; k++) {\n"
REPL = {}
for t in ("RwInt32", "u16", "s16", "u8", "unsigned long", "long"):
    REPL["t_" + t.replace(" ", "_")] = [(DK, "        %s k;\n        RwUInt32 j;\n" % t)]
REPL["kj"] = [(LOOP, "            for (k = j = 0; k < pipeline->numNodes - 1; k++) {\n")]
REPL["while"] = [(LOOP, "            k = 0;\n            for (; k < pipeline->numNodes - 1; k++) {\n")]
REPL["early"] = [(LOOP, "            for (; k < pipeline->numNodes - 1; k++) {\n"), ("        diff = node - pipeline->nodes;\n", "        k = 0;\n        diff = node - pipeline->nodes;\n")]
REPL["do"] = [(LOOP, "            k = 0;\n            if (k < pipeline->numNodes - 1) do {\n"),
              ("                    }\n                }\n            }\n        }\n    }\n    pipeline->numNodes--;", "                    }\n                }\n            } while (++k < pipeline->numNodes - 1);\n        }\n    }\n    pipeline->numNodes--;")]
