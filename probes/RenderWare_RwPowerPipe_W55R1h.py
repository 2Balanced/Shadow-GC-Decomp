"""Wave 55 (R1): fn_8049C1E0: W55R1g's l_debl_c1 (def and blockSize as struct fields, the final
sum into tempSize: 20 rows, no sum node left) with the six size statements interleaved."""
import os, itertools
SCORE = ["fn_8049C1E0"]
NL = chr(10)
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwPowerPipe_W55R1g.py"), encoding="utf-8").read())
V = REPL["l_debl_c1"][0][1]
V2 = REPL["l_debl_c2"][0][1]
T = ["            tempSize = sortSize + tempSize;" + NL,
     "            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +" + NL +
     "                       pipeline->numNodes * numClusters * 16 + tempSize;" + NL]
B = ["            sz.blockSize = numClusters * 8;" + NL,
     "            sz.blockSize += numClusters * 12;" + NL,
     "            sz.blockSize += pipeline->numNodes * numClusters * 4;" + NL,
     "            sz.blockSize += pipeline->numNodes * (numClusters + 1) * 4;" + NL]
OLD = "".join(T) + "".join(B)
assert OLD in V, "anchor"
REPL = {}
for vk, vv in (("c1", V), ("c2", V2)):
    for pos in itertools.combinations(range(6), 2):
        out, ti, bi = [], 0, 0
        for k in range(6):
            if k in pos:
                out.append(T[ti]); ti += 1
            else:
                out.append(B[bi]); bi += 1
        REPL["%s_p%d%d" % ((vk,) + pos)] = [(FN, vv.replace(OLD, "".join(out)))]
