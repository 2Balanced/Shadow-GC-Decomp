"""Wave 51 (R1): fn_8044DE74 (strength reduction off): declaration orders with remaining, list,
mesh and skin in the colouring order colsim wants (retail r31, r30, r29, r28)."""
import itertools
SCORE = ["fn_8044DE74"]
OLD = """    R2SkinInstance *instance = &node->resEntry->instance;
    R2DisplayList *list;
    R2Matrix *ltm;
    R2Skin *skin;
    R2GxLightCallback callback;
    u32 remaining;
    R2Mesh *mesh;

"""
D = {"instance": "    R2SkinInstance *instance;\n", "list": "    R2DisplayList *list;\n", "ltm": "    R2Matrix *ltm;\n",
     "skin": "    R2Skin *skin;\n", "callback": "    R2GxLightCallback callback;\n", "remaining": "    u32 remaining;\n",
     "mesh": "    R2Mesh *mesh;\n"}
FIX = ["remaining", "list", "mesh", "skin"]
REPL = {}
others = ["instance", "ltm", "callback"]
for pos in itertools.product(range(5), repeat=3):
    order = FIX[:]
    for o, p in sorted(zip(others, pos), key=lambda t: -t[1]):
        order.insert(p, o)
    name = "_".join("%s%d" % (o[0], p) for o, p in zip(others, pos))
    REPL[name] = [(OLD, "".join(D[x] for x in order) + "\n    instance = &node->resEntry->instance;\n")]
