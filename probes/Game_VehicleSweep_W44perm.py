"""Wave 44: VehicleSweep.cpp's fn_801BFFD8: every order of the seven scalars declared at the top,
with the filter's pointer declared where it is set (ALTS for tools/shapesearch.py -m alt)."""
import itertools
DECL = {
    "world": "    void *world;\n", "hits": "    CollisionResultList *hits;\n",
    "previous": "    CollisionResultList *previous;\n", "hit": "    bool hit;\n", "again": "    bool again;\n",
    "node": "    UnkColliContactNode_800587A0 *node;\n", "object": "    void *object;\n",
}
SELF = "    const UnkSweepFilter_801BFF9C *self;\n"
CUR = DECL["world"] + DECL["hits"] + SELF + DECL["node"] + DECL["object"] + DECL["previous"] + DECL["hit"] + DECL["again"]
ALTS = {
    "top": (CUR, ["".join(DECL[n] for n in p) for p in itertools.permutations(list(DECL))]),
    "self": ("    self = &filter;\n", ["    const UnkSweepFilter_801BFF9C *self = &filter;\n"]),
}
ALTS_MODE = "cross"
