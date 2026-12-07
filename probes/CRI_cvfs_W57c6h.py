# Wave 57 (C6): @N count check: this wave's cvfs.c against main's (wt38/int) source.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
MAIN = open("C:/Users/2Balanced/Documents/Development/Shadow-Decomp-work/wt38/int/src/CRI/cvfs.c", newline="").read().replace("\r\n", "\n")
REPL = {"base": [], "main": [(SRC, MAIN)]}
SCORE = ["cvFsOpen", "cvFsGetFileSize"]
