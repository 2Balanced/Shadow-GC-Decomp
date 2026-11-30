r'''RenderWare/RpClump.c (wave 43): RpClumpClone (fn_80457090): the atomic clone callback adds the
new atomic after the frame test, as retail lays it out.'''
OLD = '''    if (((u32 *)atomic)[1] != 0) {
        fn_80458CBC(newAtomic, *(void **)(((u32 *)atomic)[1] + 0xA0));
        fn_80457608(data->dstClump, newAtomic);
    } else {
        u32 error[2];

        fn_80456FD8(newAtomic);
        error[0] = 2;
        error[1] = fn_8047DC28(5);
        fn_8047DB84(error);
        return NULL;
    }
    return atomic;
'''
NEW = '''    if (((u32 *)atomic)[1] != 0) {
        fn_80458CBC(newAtomic, *(void **)(((u32 *)atomic)[1] + 0xA0));
    } else {
        u32 error[2];

        fn_80456FD8(newAtomic);
        error[0] = 2;
        error[1] = fn_8047DC28(5);
        fn_8047DB84(error);
        return NULL;
    }
    fn_80457608(data->dstClump, newAtomic);
    return atomic;
'''
REPL = {"after": [(OLD, NEW)]}
SCORE = ["fn_80457090"]
import itertools
W0 = '''    {
        u32 *end = data.srcClump + 2;
        u32 *link = (u32 *)data.srcClump[2];
        u32 *next;
        u8 *atomic;

        while (link != end) {
            next = (u32 *)*link;
            atomic = (u8 *)(link - 0x10);
            if (ClumpCloneAtomic(atomic, &data) == NULL) {
                break;
            }
            link = next;
        }
    }
'''
D = {"e": "        u32 *end;\n", "l": "        u32 *link;\n", "n": "        u32 *next;\n", "a": "        u8 *atomic;\n"}
def w(order):
    return "    {\n" + "".join(D[k] for k in order) + '''
        link = (u32 *)data.srcClump[2];
        end = data.srcClump + 2;
        while (link != end) {
            next = (u32 *)*link;
            atomic = (u8 *)(link - 0x10);
            if (ClumpCloneAtomic(atomic, &data) == NULL) {
                break;
            }
            link = next;
        }
    }
'''
for order in itertools.permutations("elna"):
    o = "".join(order)
    REPL["w_" + o] = [(OLD, NEW), (W0, w(o))]
W1 = '''    {
        u32 *link;
        u32 *next;
        u8 *atomic;

        link = (u32 *)data.srcClump[2];
        while (link != data.srcClump + 2) {
            next = (u32 *)*link;
            atomic = (u8 *)(link - 0x10);
            if (ClumpCloneAtomic(atomic, &data) == NULL) {
                break;
            }
            link = next;
        }
    }
'''
REPL["end_expr"] = [(OLD, NEW), (W0, W1)]
F0 = '''u32 fn_80457090(u32 *object) {
    ClumpCloneData data;
'''
for order in ("nae", "ane", "ena", "nea", "aen", "ean"):
    D2 = {"e": "    u32 *end;\n", "n": "    u32 *next;\n", "a": "    u8 *atomic;\n"}
    F1 = F0 + "".join(D2[k] for k in order)
    W2 = '''    {
        u32 *link;

        link = (u32 *)data.srcClump[2];
        end = data.srcClump + 2;
        while (link != end) {
            next = (u32 *)*link;
            atomic = (u8 *)(link - 0x10);
            if (ClumpCloneAtomic(atomic, &data) == NULL) {
                break;
            }
            link = next;
        }
    }
'''
    REPL["top_" + order] = [(OLD, NEW), (W0, W2), (F0, F1)]
W3 = '''    {
        u32 *end = data.srcClump + 2;
        u32 *link = (u32 *)data.srcClump[2];
        u32 *next;

        while (link != end) {
            next = (u32 *)*link;
            if (ClumpCloneAtomic((u8 *)(link - 0x10), &data) == NULL) {
                break;
            }
            link = next;
        }
    }
'''
REPL["arg_expr"] = [(OLD, NEW), (W0, W3)]
W4 = '''    {
        u32 *link;
        u32 *end;
        u32 *next;

        link = (u32 *)data.srcClump[2];
        end = data.srcClump + 2;
        while (link != end) {
            next = (u32 *)*link;
            if (ClumpCloneAtomic((u8 *)(link - 0x10), &data) == NULL) {
                break;
            }
            link = next;
        }
    }
'''
REPL["arg_expr2"] = [(OLD, NEW), (W0, W4)]
W5 = W4.replace("        u32 *link;\n        u32 *end;\n        u32 *next;\n", "        u32 *next;\n        u32 *link;\n        u32 *end;\n")
REPL["arg_expr3"] = [(OLD, NEW), (W0, W5)]
W6 = W4.replace("        u32 *link;\n        u32 *end;\n        u32 *next;\n", "        u32 *next;\n        u32 *end;\n        u32 *link;\n")
REPL["arg_expr4"] = [(OLD, NEW), (W0, W6)]
