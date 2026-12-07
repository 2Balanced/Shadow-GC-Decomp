"""Wave 55 (R1): fn_8049C1E0: the temporary size's later sums in one statement, grouped so that the
sort size is added inside the expression after the cluster products (its sum a back-end temporary
numbered after v184), with the first web kept in tempSize or in a local of its own."""
SCORE = ["fn_8049C1E0"]
NL = chr(10)
S2 = ("            tempSize = sortSize + tempSize;" + NL +
      "            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +" + NL +
      "                       pipeline->numNodes * numClusters * 16 + tempSize;" + NL)
N20 = "pipeline->numNodes * 20"
P36 = "pipeline->numNodes * numClusters * 36"
P16 = "pipeline->numNodes * numClusters * 16"
FORMS = {
    "g1": "%s + (%s + %s + (sortSize + tempSize))" % (N20, P36, P16),
    "g2": "%s + ((%s + %s) + (sortSize + tempSize))" % (N20, P36, P16),
    "g3": "%s + %s + %s + (sortSize + tempSize)" % (N20, P36, P16),
    "g4": "(%s + %s) + (sortSize + tempSize) + %s" % (P36, P16, N20),
    "g5": "%s + ((sortSize + tempSize) + (%s + %s))" % (N20, P36, P16),
    "g6": "%s + (%s + %s + sortSize + tempSize)" % (N20, P36, P16),
    "g7": "%s + (%s + (%s + (sortSize + tempSize)))" % (N20, P36, P16),
    "g8": "(%s + %s) + (sortSize + tempSize)" % (N20, P36 + " + " + P16),
}
REPL = {"base": []}
for k, e in FORMS.items():
    REPL[k] = [(S2, "            tempSize = " + e + ";" + NL)]
