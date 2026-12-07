import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
REPL = {"base": []}
SCORE = ["fn_8040A630", "fn_80409E1C", "fn_8040A0E0"]
