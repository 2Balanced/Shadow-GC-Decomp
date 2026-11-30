"""Wave 44: VehicleColliMove.cpp's Settle: orders of the eight scalars declared at the top (a
random sample of 3000 of the 40320; ALTS for tools/shapesearch.py -m alt)."""
import itertools, random
DECL = {
    "world": "    void *world;\n", "i": "    int i;\n", "self": "    const UnkColliMoveFilter_80333AE4 *self;\n",
    "object": "    void *object;\n", "node": "    UnkColliContactNode_800587A0 *node;\n", "hits": "    CollisionResultList *hits;\n",
    "inner": "    void *touched;\n", "clear": "    bool clear;\n",
}
CUR = "".join(DECL[n] for n in ["world", "i", "self", "object", "node", "hits", "inner", "clear"])
perms = list(itertools.permutations(list(DECL)))
random.Random(44).shuffle(perms)
ALTS = {"top": (CUR, [t for t in ("".join(DECL[n] for n in p) for p in perms[:3000]) if t != CUR])}
