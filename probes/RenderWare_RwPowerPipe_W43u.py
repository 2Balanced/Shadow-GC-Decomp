"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): the larger of the two sizes."""
SCORE = ["fn_8049C1E0"]
OLD = """            size = lockSize;
            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;
"""
V = {
    "t1": "            size = (tempSize + blockSize > lockSize) ? tempSize + blockSize : lockSize;\n",
    "t2": "            blockSize = tempSize + blockSize;\n            size = lockSize;\n            if (blockSize > lockSize) size = blockSize;\n",
    "t3": "            tempSize += blockSize;\n            size = lockSize;\n            if (tempSize > lockSize) size = tempSize;\n",
    "t4": "            tempSize = tempSize + blockSize;\n            size = lockSize;\n            if (tempSize > size) size = tempSize;\n",
    "t5": "            size = lockSize;\n            if (tempSize + blockSize > size) size = tempSize + blockSize;\n",
    "t6": "            tempSize = tempSize + blockSize;\n            size = (tempSize > lockSize) ? tempSize : lockSize;\n",
    "t7": "            if (tempSize + blockSize > lockSize) {\n                size = tempSize + blockSize;\n            } else {\n                size = lockSize;\n            }\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
