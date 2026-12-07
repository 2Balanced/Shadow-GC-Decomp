"""Wave 53 (R1): fn_8049C1E0 after size02 (19 rows): spellings of the temporary size's sums
(colsim: its second web wanted after the cluster products, v184)."""
import itertools
SCORE = ["fn_8049C1E0"]
OLD = """            tempSize = sortSize + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
A = "pipeline->numNodes * 20"
B = "pipeline->numNodes * numClusters * 36"
C = "pipeline->numNodes * numClusters * 16"
S1 = {"s": "tempSize = sortSize + tempSize;", "p": "tempSize += sortSize;", "t": "tempSize = tempSize + sortSize;", "n": None}
S2 = {
 "abc": "tempSize = %s + %s + %s + tempSize;" % (A, B, C),
 "a(bc)": "tempSize = %s + (%s + %s) + tempSize;" % (A, B, C),
 "a+(bc+t)": "tempSize = %s + (%s + %s + tempSize);" % (A, B, C),
 "t+abc": "tempSize = tempSize + %s + %s + %s;" % (A, B, C),
 "(bc)+t,a": "tempSize = %s + %s + tempSize;\n            tempSize = %s + tempSize;" % (B, C, A),
 "bc+=,a+=": "tempSize += %s + %s;\n            tempSize += %s;" % (B, C, A),
 "bc:=,a:=": "tempSize = (%s + %s) + tempSize;\n            tempSize = %s + tempSize;" % (B, C, A),
 "nnc": "tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * (36 + 16) + tempSize;",
 "a(b+c)": "tempSize = %s + pipeline->numNodes * numClusters * 36 + tempSize;" % A,
}
REPL = {}
for (k1, s1), (k2, s2) in itertools.product(S1.items(), S2.items()):
    if s1 is None:
        s2b = s2.replace("+ tempSize;", "+ (sortSize + tempSize);", 1) if "+ tempSize;" in s2 else None
        if s2b is None:
            continue
        REPL["%s_%s" % (k1, k2)] = [(OLD, "            %s\n" % s2b)]
    else:
        REPL["%s_%s" % (k1, k2)] = [(OLD, "            %s\n            %s\n" % (s1, s2))]
