"""Wave 42: fn_801D78C4. Retail extends the priority byte right after loading it and keeps only the
extended value (the s8 parameter of CanInterrupt holds an int-converted value): the priority read
through an inline getter that returns int, or converted at the call."""
SCORE = ["fn_801D78C4"]
F = "/* The voice player to use for owner's voice of priority, or -1 (name inferred). */\n"
L1 = "                if (CanInterrupt(serif->m_priority, priority)) {\n"
L2A = "            if (CanInterrupt(serif->m_priority, priority) == true) {\n"
L2B = "                } else if (CanInterrupt(serif->m_priority, s_serif[found]->m_priority) == true) {\n"
G_INT = "inline int PriorityOf(const TObjSERIF *serif) { return serif->m_priority; }\n"
G_INT_NC = "inline int PriorityOf(TObjSERIF *serif) { return serif->m_priority; }\n"
G_S32 = "inline s32 PriorityOf(const TObjSERIF *serif) { return serif->m_priority; }\n"


def getter(g, both=True, first=True):
    r = [(F, g + F)]
    if first:
        r.append((L1, "                if (CanInterrupt(PriorityOf(serif), priority)) {\n"))
    r.append((L2A, "            if (CanInterrupt(PriorityOf(serif), priority) == true) {\n"))
    if both:
        r.append((L2B, "                } else if (CanInterrupt(PriorityOf(serif), PriorityOf(s_serif[found])) == true) {\n"))
    else:
        r.append((L2B, "                } else if (CanInterrupt(PriorityOf(serif), s_serif[found]->m_priority) == true) {\n"))
    return r


REPL = {
    "int_getter": getter(G_INT),
    "int_getter_nc": getter(G_INT_NC),
    "s32_getter": getter(G_S32),
    "int_getter_2only": getter(G_INT, both=False),
    "int_getter_nofirst": getter(G_INT, first=False),
    "int_cast": [(L1, "                if (CanInterrupt((int)serif->m_priority, priority)) {\n"),
                 (L2A, "            if (CanInterrupt((int)serif->m_priority, priority) == true) {\n"),
                 (L2B, "                } else if (CanInterrupt((int)serif->m_priority, (int)s_serif[found]->m_priority) == true) {\n")],
}
# combinations: the first loop cast; the second loop's current / incoming spelled as
# n (plain), c ((int) cast), g (int getter), s ((s8) cast)
def spell(kind, expr):
    if kind == "n":
        return expr
    if kind == "c":
        return "(int)" + expr
    if kind == "s":
        return "(s8)" + expr
    return "PriorityOf(" + expr.replace("->m_priority", "") + ")"
for a in "ncg":
    for b in "ncgs":
        for c in "ncgs":
            name = "x_" + a + b + c
            r = [(F, G_INT + F), (L1, "                if (CanInterrupt((int)serif->m_priority, priority)) {\n"),
                 (L2A, "            if (CanInterrupt(" + spell(a, "serif->m_priority") + ", priority) == true) {\n"),
                 (L2B, "                } else if (CanInterrupt(" + spell(b, "serif->m_priority") + ", " + spell(c, "s_serif[found]->m_priority") + ") == true) {\n")]
            REPL[name] = r
ST = "            if (serif->m_state != 1) {\n                return i;\n            }\n"
for lk, ldecl in (("int", "int cur = serif->m_priority;"), ("intg", "int cur = PriorityOf(serif);"),
                  ("s8", "s8 cur = serif->m_priority;"), ("s8c", "s8 cur = (int)serif->m_priority;")):
    for inc in "ncgs":
        for pos in ("pre", "post"):
            name = "loc_" + lk + "_" + inc + "_" + pos
            r = [(F, G_INT + F), (L1, "                if (CanInterrupt((int)serif->m_priority, priority)) {\n")]
            if pos == "pre":
                r.append((ST + L2A, "            " + ldecl + "\n" + ST + "            if (CanInterrupt(cur, priority) == true) {\n"))
            else:
                r.append((ST + L2A, ST + "            " + ldecl + "\n            if (CanInterrupt(cur, priority) == true) {\n"))
            r.append((L2B, "                } else if (CanInterrupt(cur, " + spell(inc, "s_serif[found]->m_priority") + ") == true) {\n"))
            REPL[name] = r
for fk, fexpr in (("fc", "(int)serif->m_priority"), ("fs", "(s8)serif->m_priority"), ("fn", "serif->m_priority")):
    for ck, cdecl in (("sc", "s8 cur = (int)serif->m_priority;"), ("ss", "s8 cur = (s8)serif->m_priority;")):
        for inc in "cs":
            name = "nat_" + fk + "_" + ck + "_" + inc
            REPL[name] = [(L1, "                if (CanInterrupt(" + fexpr + ", priority)) {\n"),
                          (ST + L2A, ST + "            " + cdecl + "\n            if (CanInterrupt(cur, priority) == true) {\n"),
                          (L2B, "                } else if (CanInterrupt(cur, " + spell(inc, "s_serif[found]->m_priority") + ") == true) {\n")]
FLD = "    /* 0x2A */ s8 m_priority;"
for ft in ("u8", "char", "unsigned char"):
    for lk in ("loc", "noloc"):
        name = "fld_" + ft.replace(" ", "") + "_" + lk
        r = [(FLD, "    /* 0x2A */ " + ft + " m_priority;")]
        if lk == "loc":
            r += [(ST + L2A, ST + "            s8 cur = serif->m_priority;\n            if (CanInterrupt(cur, priority) == true) {\n"),
                  (L2B, "                } else if (CanInterrupt(cur, s_serif[found]->m_priority) == true) {\n")]
        REPL[name] = r
