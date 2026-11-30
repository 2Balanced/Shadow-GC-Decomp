"""Wave 44: VehicleSweep.cpp's fn_801BFFD8: the eight scalars at the top, with world, hits, node,
object and previous, hit, again each kept in retail's register order, in every interleaving, and
the filter's pointer at every position (280 orders; ALTS for tools/shapesearch.py -m alt)."""
import itertools
DECL = {
    "world": "    void *world;\n", "hits": "    CollisionResultList *hits;\n",
    "previous": "    CollisionResultList *previous;\n", "hit": "    bool hit;\n", "again": "    bool again;\n",
    "node": "    UnkColliContactNode_800587A0 *node;\n", "object": "    void *object;\n",
    "self": "    const UnkSweepFilter_801BFF9C *self;\n",
}
CUR = "".join(DECL[n] for n in ["world", "hits", "self", "node", "object", "previous", "hit", "again"])
A = ["world", "hits", "node", "object"]
B = ["previous", "hit", "again"]
orders = []
for pos in itertools.combinations(range(7), 3):
    seq, a, b = [], iter(A), iter(B)
    for i in range(7):
        seq.append(next(b) if i in pos else next(a))
    for s in range(8):
        o = seq[:s] + ["self"] + seq[s:]
        t = "".join(DECL[n] for n in o)
        if t != CUR:
            orders.append(t)
ALTS = {"top": (CUR, orders)}
