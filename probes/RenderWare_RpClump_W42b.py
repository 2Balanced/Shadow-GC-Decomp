"""Wave 42, RenderWare/RpClump: fn_80457468 (RpClumpDestroy): the light and camera loops."""
SCORE = ["fn_80457468"]
L2 = """    current = (u32 *)node[4];
    sentinel = node + 4;
    while (current != sentinel) {
        link = (u32 *)((u8 *)(current - 1) - clumpLightExtOffset);
        { u32 *callback = *(u32 **)((u8 *)link + clumpLightExtOffset);
        current = *(u32 **)current;
        fn_80457630((u8 *)callback, (u8 *)link);
        fn_8045ACD4(link);
        if (link == NULL) break;
     }}

    current = (u32 *)node[6];
    sentinel = node + 6;
    while (current != sentinel) {
        link = (u32 *)((u8 *)(current - 1) - clumpCameraExtOffset);
        { u32 *callback = *(u32 **)((u8 *)link + clumpCameraExtOffset);
        current = *(u32 **)current;
        fn_80457664((u8 *)callback, (u8 *)link);
        fn_804859F8(link);
        if (link == NULL) break;
     }}
"""
A = """    {
        u32 *light;
        u32 *cur = (u32 *)node[4];
        u32 *end = node + 4;

        while (cur != end) {
            light = (u32 *)((u8 *)(cur - 1) - clumpLightExtOffset);
            cur = *(u32 **)cur;
            fn_80457630(*(u8 **)((u8 *)light + clumpLightExtOffset), (u8 *)light);
            fn_8045ACD4(light);
            if (light == NULL) break;
        }
    }
    {
        u32 *camera;
        u32 *cur = (u32 *)node[6];
        u32 *end = node + 6;

        while (cur != end) {
            camera = (u32 *)((u8 *)(cur - 1) - clumpCameraExtOffset);
            cur = *(u32 **)cur;
            fn_80457664(*(u8 **)((u8 *)camera + clumpCameraExtOffset), (u8 *)camera);
            fn_804859F8(camera);
            if (camera == NULL) break;
        }
    }
"""
import itertools
REPL = {}
DECLS = {"light": "        u32 *light;\n", "cur": "        u32 *cur = (u32 *)node[4];\n", "end": "        u32 *end = node + 4;\n"}
for order in itertools.permutations(["light", "cur", "end"]):
    d1 = "".join(DECLS[o] for o in order)
    d2 = d1.replace("light", "camera").replace("node[4]", "node[6]").replace("node + 4", "node + 6")
    body = A.replace("""        u32 *light;
        u32 *cur = (u32 *)node[4];
        u32 *end = node + 4;
""", d1).replace("""        u32 *camera;
        u32 *cur = (u32 *)node[6];
        u32 *end = node + 6;
""", d2)
    REPL["o_" + "-".join(order)] = [(L2, body)]
INL = """static inline void ClumpDestroyLightsN(u32 *node) {
DECLS
    while (cur != end) {
        light = (u32 *)((u8 *)(cur - 1) - clumpLightExtOffset);
        cur = *(u32 **)cur;
        fn_80457630(*(u8 **)((u8 *)light + clumpLightExtOffset), (u8 *)light);
        fn_8045ACD4(light);
        if (light == NULL) break;
    }
}

static inline void ClumpDestroyCamerasN(u32 *node) {
DECLS2
    while (cur != end) {
        camera = (u32 *)((u8 *)(cur - 1) - clumpCameraExtOffset);
        cur = *(u32 **)cur;
        fn_80457664(*(u8 **)((u8 *)camera + clumpCameraExtOffset), (u8 *)camera);
        fn_804859F8(camera);
        if (camera == NULL) break;
    }
}

"""
DECLS = {"light": "    u32 *light;\n", "cur": "    u32 *cur = (u32 *)node[4];\n", "end": "    u32 *end = node + 4;\n"}
REPL = {}
n = 0
for order in itertools.permutations(["light", "cur", "end"]):
    d1 = "".join(DECLS[o] for o in order)
    d2 = d1.replace("light", "camera").replace("node[4]", "node[6]").replace("node + 4", "node + 6")
    inl = INL.replace("DECLS2", d2).replace("DECLS", d1).replace("LightsN", "Lights%d" % n).replace("CamerasN", "Cameras%d" % n)
    REPL["i_" + "-".join(order)] = [(L2, "    ClumpDestroyLights%d(node);\n    ClumpDestroyCameras%d(node);\n" % (n, n)),
                                    ("u32 fn_80457468(u32 *node) {", inl + "u32 fn_80457468(u32 *node) {")]
    n += 1
INL2 = """static inline u32 *ClumpDestroyLightN(u32 *light) {
    fn_80457630(*(u8 **)((u8 *)light + clumpLightExtOffset), (u8 *)light);
    fn_8045ACD4(light);
    return light;
}

static inline u32 *ClumpDestroyCameraN(u32 *camera) {
    fn_80457664(*(u8 **)((u8 *)camera + clumpCameraExtOffset), (u8 *)camera);
    fn_804859F8(camera);
    return camera;
}

static inline void ClumpDestroyLightsN(u32 *node) {
DECLS
    while (cur != end) {
        light = (u32 *)((u8 *)(cur - 1) - clumpLightExtOffset);
        cur = *(u32 **)cur;
        if (ClumpDestroyLightN(light) == NULL) break;
    }
}

static inline void ClumpDestroyCamerasN(u32 *node) {
DECLS2
    while (cur != end) {
        camera = (u32 *)((u8 *)(cur - 1) - clumpCameraExtOffset);
        cur = *(u32 **)cur;
        if (ClumpDestroyCameraN(camera) == NULL) break;
    }
}

"""
REPL = {}
n = 0
for order in itertools.permutations(["light", "cur", "end"]):
    d1 = "".join(DECLS[o] for o in order)
    d2 = d1.replace("light", "camera").replace("node[4]", "node[6]").replace("node + 4", "node + 6")
    inl = INL2.replace("DECLS2", d2).replace("DECLS", d1).replace("LightsN", "Lights%d" % n).replace("CamerasN", "Cameras%d" % n).replace("LightN", "Light%d" % n).replace("CameraN", "Camera%d" % n)
    REPL["j_" + "-".join(order)] = [(L2, "    ClumpDestroyLights%d(node);\n    ClumpDestroyCameras%d(node);\n" % (n, n)),
                                    ("u32 fn_80457468(u32 *node) {", inl + "u32 fn_80457468(u32 *node) {")]
    # loops in place, callbacks inline
    body = A.replace("""            fn_80457630(*(u8 **)((u8 *)light + clumpLightExtOffset), (u8 *)light);
            fn_8045ACD4(light);
            if (light == NULL) break;""", "            if (ClumpDestroyLight%d(light) == NULL) break;" % n).replace("""            fn_80457664(*(u8 **)((u8 *)camera + clumpCameraExtOffset), (u8 *)camera);
            fn_804859F8(camera);
            if (camera == NULL) break;""", "            if (ClumpDestroyCamera%d(camera) == NULL) break;" % n)
    dd1 = "".join(DECLS[o].replace("    ", "        ", 1) for o in order)
    dd2 = dd1.replace("light", "camera").replace("node[4]", "node[6]").replace("node + 4", "node + 6")
    body = body.replace("""        u32 *light;
        u32 *cur = (u32 *)node[4];
        u32 *end = node + 4;
""", dd1).replace("""        u32 *camera;
        u32 *cur = (u32 *)node[6];
        u32 *end = node + 6;
""", dd2)
    inl_cb = inl[:inl.index("static inline void ClumpDestroyLights")]
    REPL["k_" + "-".join(order)] = [(L2, body), ("u32 fn_80457468(u32 *node) {", inl_cb + "u32 fn_80457468(u32 *node) {")]
    n += 1
L1 = """    { u32 *sentinel = node + 2;
    u32 *current;
    u32 *link = (u32 *)node[2];
    while (link != sentinel) {
        current = link - 0x10;
        link = *(u32 **)link;
        fn_80482144(lbl_8056D7E0, current);
        if (current[5] != 0) {
            fn_8048071C(current[5]);
        }
        if (current[6] != 0) {
            if (current[6] != 0) {
                fn_8045985C(current[6]);
            }
            current[6] = 0;
            { u32 child = current[1];
            if (child != 0 && fn_804622F0(current) != 0) {
                fn_8048722C(child);
            }
         }}
        fn_8048D834(current);
        { u8 *manager = *(u8 **)(lbl_805F15B4 + clumpModule.globalsOffset);
        ((void (*)(u8 *, u32 *))*(u32 *)(lbl_805F15B4 + 0x11C))(manager, current);
        if (current == NULL) break;
     }}
"""
assert L1 in open("src/RenderWare/RpClump.c", newline="").read().replace("\r\n", "\n")
BASE_I = REPL["j_end-cur-light"] if False else None
INLJ = INL.replace("DECLS2", "".join(DECLS[o] for o in ("end", "cur", "light")).replace("light", "camera").replace("node[4]", "node[6]").replace("node + 4", "node + 6")).replace("DECLS", "".join(DECLS[o] for o in ("end", "cur", "light"))).replace("LightsN", "LightsZ").replace("CamerasN", "CamerasZ")
A1 = """static inline void ClumpDestroyAtomicsN(u32 *node) {
DECLS
    while (link != sentinel) {
        current = link - 0x10;
        link = *(u32 **)link;
        fn_80482144(lbl_8056D7E0, current);
        if (current[5] != 0) {
            fn_8048071C(current[5]);
        }
        if (current[6] != 0) {
            if (current[6] != 0) {
                fn_8045985C(current[6]);
            }
            current[6] = 0;
            child = current[1];
            if (child != 0 && fn_804622F0(current) != 0) {
                fn_8048722C(child);
            }
        }
        fn_8048D834(current);
        ((void (*)(u8 *, u32 *))*(u32 *)(lbl_805F15B4 + 0x11C))(*(u8 **)(lbl_805F15B4 + clumpModule.globalsOffset), current);
        if (current == NULL) break;
    }
}

"""
D1 = {"s": "    u32 *sentinel = node + 2;\n", "c": "    u32 *current;\n", "l": "    u32 *link = (u32 *)node[2];\n", "h": "    u32 child;\n"}
REPL = {}
n = 0
for order in itertools.permutations("sclh"):
    a1 = A1.replace("DECLS", "".join(D1[o] for o in order)).replace("AtomicsN", "Atomics%d" % n)
    REPL["a_" + "".join(order)] = [(L1, "    ClumpDestroyAtomics%d(node);\n    { u32 *sentinel; u32 *current; u32 *link;\n" % n),
                                  (L2, "    ClumpDestroyLightsZ(node);\n    ClumpDestroyCamerasZ(node);\n"),
                                  ("u32 fn_80457468(u32 *node) {", INLJ + a1 + "u32 fn_80457468(u32 *node) {")]
    n += 1
FINAL_INL = INL.replace("DECLS2", "".join(DECLS[o] for o in ("end", "cur", "light")).replace("light", "camera").replace("node[4]", "node[6]").replace("node + 4", "node + 6")).replace("DECLS", "".join(DECLS[o] for o in ("end", "cur", "light"))).replace("LightsN", "Lights").replace("CamerasN", "Cameras")
FINAL_INL = ("/* RpClumpDestroy's light and camera loops: each member is taken out of the clump and destroyed. */\n" + FINAL_INL)
REPL = {"final": [(L2, "    ClumpDestroyLights(node);\n    ClumpDestroyCameras(node);\n"), ("u32 fn_80457468(u32 *node) {", FINAL_INL + "u32 fn_80457468(u32 *node) {")]}
