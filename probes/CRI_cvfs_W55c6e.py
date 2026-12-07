import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
REPL = {"base": []}
SCORE = ["cvFsGetFileSize", "cvFsOpen", "cvFsAddDev"]
