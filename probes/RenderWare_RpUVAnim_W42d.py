"""Wave 42, RenderWare/RpUVAnim: fn_8045462C (RpUVAnimMaterialApplyUpdate) rewritten from retail."""
SYMBOLS = {"fn_8045462C": "u32 *fn_8045462C(u32 *object) {"}
IDENT = """        uv->right.x = first;
        uv->up.y = first;
        uv->at.z = first;
"""
V1 = """    u32 *ext = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    f32 first = 1.0f;
    f32 second = 0.0f;
    R2Matrix *uv;
    s32 i;

    uv = (R2Matrix *)ext[0];
    if (uv != NULL) {
        ((f32 *)uv)[10] = first;
        ((f32 *)uv)[5] = first;
        ((f32 *)uv)[0] = first;
        ((f32 *)uv)[4] = second;
        ((f32 *)uv)[2] = second;
        ((f32 *)uv)[1] = second;
        ((f32 *)uv)[9] = second;
        ((f32 *)uv)[8] = second;
        ((f32 *)uv)[6] = second;
        ((f32 *)uv)[14] = second;
        ((f32 *)uv)[13] = second;
        ((f32 *)uv)[12] = second;
        uv->flags |= 0x00020003;
    }
    uv = (R2Matrix *)ext[1];
    if (uv != NULL) {
        ((f32 *)uv)[10] = first;
        ((f32 *)uv)[5] = first;
        ((f32 *)uv)[0] = first;
        ((f32 *)uv)[4] = second;
        ((f32 *)uv)[2] = second;
        ((f32 *)uv)[1] = second;
        ((f32 *)uv)[9] = second;
        ((f32 *)uv)[8] = second;
        ((f32 *)uv)[6] = second;
        ((f32 *)uv)[14] = second;
        ((f32 *)uv)[13] = second;
        ((f32 *)uv)[12] = second;
        uv->flags |= 0x00020003;
    }
    for (i = 0; i < 8; i++) {
        u32 *interp = (u32 *)ext[2 + i];
        if (interp != NULL) {
            f32 *data = (f32 *)(interp + 19);
            u32 stride = interp[9];
            s32 j = 0;
            u32 *channel = (u32 *)(((u32 *)interp[0])[5] + 0x20);
            u32 callback = interp[15];

            for (; j < (s32)interp[11]; j++) {
                if (*channel < 2) {
                    R2Matrix *target = (R2Matrix *)ext[*channel];
                    if (target != NULL) {
                        R2Matrix matrix;
                        if (callback == (u32)fn_804532E4) {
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
                        } else if (callback == (u32)fn_804535C8) {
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
"""
BODIES = {"fn_8045462C": {"v1": V1}}
SRC = open("src/RenderWare/RpUVAnim.c", newline="").read().replace("\r\n", "\n")
a = SRC.index("u32 *fn_8045462C(u32 *object) {")
FN = SRC[a:SRC.index("\n }}\n", a) + 5]
NEWFN = "u32 *fn_8045462C(u32 *object) {\n" + V1 + "}\n"
REPL = {}
for name, pr in (("li_off", "#pragma opt_loop_invariants off\n"), ("cse_off", "#pragma opt_common_subs off\n"),
                 ("sr_off", "#pragma opt_strength_reduction off\n"), ("prop_off", "#pragma opt_propagation off\n")):
    REPL[name] = [(FN, "#pragma push\n" + pr + NEWFN + "#pragma pop\n")]
SCORE = ["fn_8045462C"]
IDBLK = V1[V1.index("    uv = (R2Matrix *)ext[0];"):V1.index("    for (i = 0; i < 8; i++) {")]
KLOOP = """    for (i = 0; i < 2; i++) {
        uv = (R2Matrix *)ext[i];
        if (uv != NULL) {
            uv->at.z = uv->up.y = uv->right.x = 1.0f;
            uv->pos.x = uv->pos.y = uv->pos.z = uv->up.z = uv->at.x = uv->at.y = uv->right.y =
                uv->right.z = uv->up.x = 0.0f;
            uv->flags |= 0x00020003;
        }
    }
"""
KLOOP2 = KLOOP.replace("""            uv->at.z = uv->up.y = uv->right.x = 1.0f;
            uv->pos.x = uv->pos.y = uv->pos.z = uv->up.z = uv->at.x = uv->at.y = uv->right.y =
                uv->right.z = uv->up.x = 0.0f;
""", """            uv->at.z = first;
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
""")
NEWK = NEWFN.replace(IDBLK, KLOOP)
NEWK2 = NEWFN.replace(IDBLK, KLOOP2)
REPL = {"k1": [(FN, NEWK)], "k2": [(FN, NEWK2)],
        "k1_li": [(FN, "#pragma push\n#pragma opt_loop_invariants off\n" + NEWK + "#pragma pop\n")],
        "k2_li": [(FN, "#pragma push\n#pragma opt_loop_invariants off\n" + NEWK2 + "#pragma pop\n")]}
BODIES = {}
