"""Wave 42, RenderWare/RpUVAnim: fn_8045462C, declaration orders (hill climbing from $SEED)."""
import os, random
SRC = open("src/RenderWare/RpUVAnim.c", newline="").read().replace("\r\n", "\n")
a = SRC.index("u32 *fn_8045462C(u32 *object) {")
FN = SRC[a:SRC.index("\n }}\n", a) + 5]
BODY = """    for (i = 0; i < 2; i++) {
        uv = (R2Matrix *)ext[i];
        if (uv != NULL) {
            uv->at.z = first;
            uv->up.y = first;
            uv->right.x = first;
            uv->up.x = second;
            uv->right.z = second;
            uv->right.y = second;
            uv->at.y = second;
            uv->at.x = second;
            uv->up.z = second;
            uv->pos.z = second;
            uv->pos.y = second;
            uv->pos.x = second;
            uv->flags |= 0x00020003;
        }
    }
    for (i = 0; i < 8; i++) {
        interp = (u32 *)ext[2 + i];
        if (interp != NULL) {
            data = (f32 *)(interp + 19);
            stride = interp[9];
            j = 0;
            channel = (u32 *)(((u32 *)interp[0])[5] + 0x20);
            callback = interp[15];

            for (; j < (s32)interp[11]; j++) {
                if (*channel < 2) {
                    target = (R2Matrix *)ext[*channel];
                    if (target != NULL) {
                        R2Matrix matrix;
                        if ((u32)fn_804532E4 == callback) {
                            matrix.right.x = data[2];
                            matrix.right.y = data[3];
                            matrix.right.z = 0.0f;
                            matrix.up.x = data[4];
                            matrix.up.y = data[5];
                            matrix.up.z = 0.0f;
                            matrix.at.x = 0.0f;
                            matrix.at.y = 0.0f;
                            matrix.at.z = 0.0f;
                            matrix.pos.x = data[6];
                            matrix.pos.y = data[7];
                            matrix.pos.z = 0.0f;
                            fn_8047EBA0((u32 *)&matrix);
                        } else if ((u32)fn_804535C8 == callback) {
                            R2V3d axis = {0.0f, 0.0f, 1.0f};
                            matrix.right.x = data[3];
                            matrix.right.y = data[5];
                            matrix.right.z = 0.0f;
                            matrix.up.x = 0.0f;
                            matrix.up.y = data[4];
                            matrix.up.z = 0.0f;
                            matrix.at.x = 0.0f;
                            matrix.at.y = 0.0f;
                            matrix.at.z = 0.0f;
                            matrix.pos.x = data[6];
                            matrix.pos.y = data[7];
                            matrix.pos.z = 0.0f;
                            fn_8047EBA0((u32 *)&matrix);
                            fn_8047F59C((u32 *)&matrix, (u32 *)lbl_8051BD40, 2);
                            fn_8047EFC8((u32 *)&matrix, (u32 *)&axis, 2, 180.0f * (data[2] / 3.1415927f));
                            fn_8047F59C((u32 *)&matrix, (u32 *)lbl_8051BD4C, 2);
                        } else {
                            ((void (*)(R2Matrix *, f32 *))callback)(&matrix, data);
                        }
                        fn_8047F72C((u32 *)target, (u32 *)&matrix, 1);
                        data = (f32 *)((u8 *)data + stride);
                    }
                }
                channel++;
            }
        }
    }
    fn_804A2BE0(object, (u32 *)ext[0], (u32 *)ext[1]);
    return object;
}
"""
D = {"channel": "    u32 *channel;\n", "ext": "    u32 *ext = (u32 *)((u8 *)object + uvAnimMaterialOffset);\n",
     "i": "    s32 i;\n", "interp": "    u32 *interp;\n", "stride": "    u32 stride;\n", "callback": "    u32 callback;\n",
     "j": "    s32 j;\n", "data": "    f32 *data;\n", "target": "    R2Matrix *target;\n", "uv": "    R2Matrix *uv;\n",
     "first": "    f32 first = 1.0f;\n", "second": "    f32 second = 0.0f;\n"}
D["k"] = "    s32 k;" + chr(10)
def fn(order):
    return ("#pragma push\n#pragma opt_loop_invariants off\nu32 *fn_8045462C(u32 *object) {\n" +
            "".join(D[o] for o in order) + "\n" + BODY + "#pragma pop\n")
seed = os.environ.get("SEED", "channel,ext,first,second,uv,i,interp,stride,callback,j,data,target").split(",")
D["slot"] = "    u32 *slot;" + chr(10)
REPL = {"seed": [(FN, fn(seed))]}
if not os.environ.get("ONLY") and not os.environ.get("PTR"):
    n = 0
    for x in range(len(seed)):
        for y in range(len(seed)):
            if x == y:
                continue
            o = list(seed); v = o.pop(x); o.insert(y, v)
            if o.index("ext") > min(o.index("first"), 99) and False:
                continue
            REPL["m%d_%s" % (n, ",".join(o))] = [(FN, fn(o))]
            n += 1
SCORE = ["fn_8045462C"]
if os.environ.get("PTR"):
    BODY = BODY.replace("""    for (i = 0; i < 8; i++) {
        interp = (u32 *)ext[2 + i];""", """    slot = ext;
    for (i = 0; i < 8; i++) {
        interp = (u32 *)slot[2];""").replace("""                channel++;
            }
        }
    }
""", """                channel++;
            }
        }
        slot++;
    }
""")
    D["slot"] = "    u32 *slot;\n"
    seed = os.environ.get("SEED", "ext,channel,slot,first,second,uv,i,interp,stride,callback,j,data,target").split(",")
    REPL = {"seed": [(FN, fn(seed))]}
    if not os.environ.get("ONLY"):
        n = 0
        for x in range(len(seed)):
            for y in range(len(seed)):
                if x == y:
                    continue
                o = list(seed); v = o.pop(x); o.insert(y, v)
                REPL["p%d_%s" % (n, ",".join(o))] = [(FN, fn(o))]
                n += 1
if os.environ.get("PTR2"):
    BODY2 = BODY.replace("""    slot = ext;
    for (i = 0; i < 8; i++) {""", """    for (i = 0, slot = ext; i < 8; i++) {""")
    BODY3 = BODY.replace("""    slot = ext;
    for (i = 0; i < 8; i++) {""", """    i = 0;
    slot = ext;
    for (; i < 8; i++) {""")
    BODY4 = BODY.replace("""        if (interp != NULL) {
            data = (f32 *)(interp + 19);""", """        if (interp != NULL) {
            u32 *channel;

            data = (f32 *)(interp + 19);""")
    seed = os.environ.get("SEED").split(",")
    REPL = {}
    for nm, bd in (("b2", BODY2), ("b3", BODY3), ("b4", BODY4)):
        BODY = bd
        REPL[nm] = [(FN, fn(seed if nm != "b4" else [x for x in seed if x != "channel"]))]
    BODY = BODY4.replace("""    slot = ext;
    for (i = 0; i < 8; i++) {""", """    for (i = 0, slot = ext; i < 8; i++) {""")
    REPL["b24"] = [(FN, fn([x for x in seed if x != "channel"]))]
if os.environ.get("PTR3"):
    BODY = BODY.replace("""    slot = ext;
    for (i = 0; i < 8; i++) {""", """    for (i = 0, slot = ext; i < 8; i++) {""")
    if os.environ.get("K"):
        BODY = BODY.replace("""    for (i = 0; i < 2; i++) {
        uv = (R2Matrix *)ext[i];""", """    for (k = 0; k < 2; k++) {
        uv = (R2Matrix *)ext[k];""")
        D["k"] = "    s32 k;" + chr(10)
    seed = os.environ.get("SEED").split(",")
    REPL = {"seed": [(FN, fn(seed))]}
    n = 0
    for x in range(len(seed)):
        for y in range(len(seed)):
            if x == y:
                continue
            o = list(seed); v = o.pop(x); o.insert(y, v)
            REPL["q%d_%s" % (n, ",".join(o))] = [(FN, fn(o))]
            n += 1
if os.environ.get("FINAL"):
    o = "channel,slot,ext,first,second,uv,k,i,interp,stride,callback,j,data,target".split(",")
    t = fn(o)
    REPL = {"final": [(FN, t)], "nopragma": [(FN, t.replace("#pragma push\n#pragma opt_loop_invariants off\n", "").replace("#pragma pop\n", ""))]}
