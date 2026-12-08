"""sfh_info wave 58 (C5): W58C5c's dead carry-writing redefinition applied to all seven readers."""
import re
SRC = open("src/CRI/sfh_info.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_8040102C", "fn_804010C8", "fn_80401164", "fn_80401200", "fn_804014E0", "fn_804016A8", "fn_80400AD4"]
SW = """static inline u32 SfhSwap32(u32 v) {
    return (v >> 24) | ((v >> 8) & 0xFF00) | ((v << 8) & 0xFF0000) | (v << 24);
}"""
SW2 = """static inline u32 SfhSwap32b(u32 v) {
    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | (v >> 24);
}"""
PRE = "#pragma opt_lifetimes off\n#pragma opt_dead_assignments off\n"
POST = "#pragma opt_dead_assignments reset\n#pragma opt_lifetimes reset\n"
FUNCS = re.findall(r"s32 fn_[0-9A-F]+\(.*?\n}\n", SRC, re.S)
def build(per_fn=True, top=False, swap=SW2, tail="    w = %s->%s;\n    r = SfhSwap32b(w);\n    w = (s32)%s >> 1;\n    *out = r;\n", decl="    u32 w;\n    u32 r;\n"):
    r = []
    for f in FUNCS:
        m = re.search(r"    \*out = SfhSwap32\((\w+)->([\w.]+)\);\n", f)
        if not m:
            continue
        p, fld = m.group(1), m.group(2)
        g = f.replace(m.group(0), tail % (p, fld, p))
        g = re.sub(r"(\n    (?:SfhData \*data|SfhEnt \*e);\n)", lambda mm: mm.group(1) + decl, g, count=1)
        if per_fn:
            g = PRE + g + POST
        r.append((f, g))
    r.append((SW, SW + "\n\n" + swap))
    if top:
        r.append(("#define CRI_SFH_INLINES", PRE + "#define CRI_SFH_INLINES"))
    return r
REPL = {"per": build(), "top": build(per_fn=False, top=True)}
SCORE = ["fn_80400AD4"]
def ad4(tail, decl="    u32 w;\n    u32 r;\n"):
    base = build()
    out = []
    for old, new in base:
        if "fn_80400AD4" in old:
            m = re.search(r"    \*out = SfhSwap32\((\w+)->([\w.]+)\);\n", old)
            g = old.replace(m.group(0), tail)
            g = g.replace("\n    SfhEnt *e;\n", "\n    SfhEnt *e;\n" + decl, 1)
            new = PRE + g + POST
        out.append((old, new))
    return out
T0 = "    w = e->u.a.f_1C;\n    r = SfhSwap32b(w);\n"
for k, x in {"self": "(s32)w >> 1", "out": "(s32)out >> 1", "sh": "(s32)sh >> 1", "id": "(s32)id >> 1",
             "wdiv": "(s32)w / 2", "ediv": "(s32)e / 2", "e31": "(s32)e >> 31", "w31": "(s32)w >> 31"}.items():
    REPL["e_" + k] = ad4(T0 + "    w = %s;\n    *out = r;\n" % x)
REPL["e_rw"] = ad4(T0 + "    w = (s32)e >> 1;\n    *out = r;\n", decl="    u32 r;\n    u32 w;\n")
REPL["e_none"] = ad4("    *out = SfhSwap32b(e->u.a.f_1C);\n", decl="")
REPL["f1"] = ad4(T0 + "    d = (s32)w >> 1;\n    w = (s32)w >> 1;\n    *out = r;\n", decl="    s32 d;\n    u32 w;\n    u32 r;\n")
REPL["f2"] = ad4(T0 + "    d = (s32)w >> 1;\n    w = (s32)w >> 1;\n    *out = r;\n", decl="    u32 w;\n    u32 r;\n    s32 d;\n")
REPL["f3"] = ad4(T0 + "    w = (s32)w >> 1;\n    d = (s32)w >> 1;\n    *out = r;\n", decl="    s32 d;\n    u32 w;\n    u32 r;\n")
REPL["f4"] = ad4(T0 + "    d = (s32)e >> 1;\n    w = (s32)w >> 1;\n    *out = r;\n", decl="    s32 d;\n    u32 w;\n    u32 r;\n")
REPL["f5"] = ad4("    w = e->u.a.f_1C;\n    d = (s32)w >> 1;\n    r = SfhSwap32b(w);\n    w = (s32)w >> 1;\n    *out = r;\n", decl="    s32 d;\n    u32 w;\n    u32 r;\n")
REPL["f6"] = ad4(T0 + "    d = (s32)w >> 1;\n    w = (s32)w >> 1;\n    *out = r;\n", decl="    u32 w;\n    s32 d;\n    u32 r;\n")
for k, dec in {"a": "    s32 d;\n    u32 w;\n    u32 r;\n", "b": "    u32 w;\n    u32 r;\n    s32 d;\n", "c": "    u32 w;\n    s32 d;\n    u32 r;\n", "d": "    u32 r;\n    u32 w;\n    s32 d;\n"}.items():
    REPL["g7" + k] = ad4(T0 + "    d = (s32)w >> 2;\n    w = (s32)w >> 1;\n    *out = r;\n", decl=dec)
    REPL["g8" + k] = ad4(T0 + "    w = (s32)w >> 1;\n    d = (s32)r >> 1;\n    *out = r;\n", decl=dec)
    REPL["g9" + k] = ad4("    w = e->u.a.f_1C;\n    d = (s32)w >> 2;\n    r = SfhSwap32b(w);\n    w = (s32)w >> 1;\n    *out = r;\n", decl=dec)
SCORE = ["fn_8040102C", "fn_804010C8", "fn_80401164", "fn_80401200", "fn_804014E0", "fn_804016A8", "fn_80400AD4"]
U_T = "    w = %s->%s;\n    r = SfhSwap32b(w);\n    d = (s32)w >> 2;\n    w = (s32)w >> 1;\n    *out = r;\n"
U_D = "    s32 d;\n    u32 w;\n    u32 r;\n"
def build2(tail, decl, top=False, per_fn=True):
    r = []
    for f in FUNCS:
        m = re.search(r"    \*out = SfhSwap32\((\w+)->([\w.]+)\);\n", f)
        if not m:
            continue
        p, fld = m.group(1), m.group(2)
        g = f.replace(m.group(0), tail.replace("%s->%s", p + "->" + fld).replace("%s", p))
        g = re.sub(r"(\n    (?:SfhData \*data|SfhEnt \*e);\n)", lambda mm: mm.group(1) + decl, g, count=1)
        if per_fn:
            g = PRE + g + POST
        r.append((f, g))
    r.append((SW, SW + "\n\n" + SW2))
    if top:
        r.append(("#define CRI_SFH_INLINES", PRE + "#define CRI_SFH_INLINES"))
    return r
REPL["u1"] = build2(U_T, U_D)
REPL["u1top"] = build2(U_T, U_D, top=True, per_fn=False)
SCORE = [re.search(r"fn_[0-9A-F]+", f).group(0) for f in FUNCS]
def build3(inl, call):
    r = []
    for f in FUNCS:
        m = re.search(r"    \*out = SfhSwap32\((\w+)->([\w.]+)\);\n", f)
        if not m:
            continue
        r.append((m.group(0) + "    return 1;\n}\n" + f[f.index(m.group(0)) + len(m.group(0)) + len("    return 1;\n}\n"):] if False else f,
                  f.replace(m.group(0), call % (m.group(1) + "->" + m.group(2)))))
    r.append((SW, SW + "\n\n" + SW2 + "\n\n" + inl))
    r.append(("#define CRI_SFH_INLINES", PRE + "#define CRI_SFH_INLINES"))
    return r
REPL["i1"] = build3("""static inline void SfhPut32(s32 *out, u32 w) {
    s32 d;
    u32 r;

    r = SfhSwap32b(w);
    d = (s32)w >> 2;
    w = (s32)w >> 1;
    *out = r;
}""", "    SfhPut32(out, %s);\n")
REPL["i2"] = build3("""static inline void SfhPut32(s32 *out, u32 v) {
    s32 d;
    u32 w;
    u32 r;

    w = v;
    r = SfhSwap32b(w);
    d = (s32)w >> 2;
    w = (s32)w >> 1;
    *out = r;
}""", "    SfhPut32(out, %s);\n")
REPL["i3"] = build3("""static inline u32 SfhGet32(u32 w) {
    s32 d;
    u32 r;

    r = SfhSwap32b(w);
    d = (s32)w >> 2;
    w = (s32)w >> 1;
    return r;
}""", "    *out = SfhGet32(%s);\n")
