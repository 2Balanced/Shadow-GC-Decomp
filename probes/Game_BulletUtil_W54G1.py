"""Wave 54 (agent G1): fn_8005A9D0. colsim on the traced graph: retail's registers follow when four
coalesced copies that every loop value neighbours go (the AssignVector parameter copies of the
object's two vectors: fn_800091D0 called directly, as fn_8005AFE4 does) AND the object is numbered
right above the hoisted &result.m_normal (a value of its own rather than a declared local)."""
SCORE = ["fn_8005A9D0"]
NL = chr(10)
O = "            void *object = node->m_object;" + NL
H = "            boost::shared_ptr<CharInfo> hit;" + NL
P = ("            AssignVector((Vec3f &)result.m_position, *fn_8001E9BC(object));" + NL +
     "            AssignVector((Vec3f &)result.m_normal, *fn_800266D4(object));" + NL)
PD = ("            fn_800091D0((Vec3f *)&result.m_position, fn_8001E9BC(object));" + NL +
      "            fn_800091D0((Vec3f *)&result.m_normal, fn_800266D4(object));" + NL)
PRAG = "#pragma opt_dead_assignments off" + NL + 'extern "C" HitResult fn_8005A9D0('
OBJ = {
    "decl": (None, None),
    "inl": ("            void *object = ContactObject(node);" + NL, None),
    "direct": ("", "node->m_object"),
    "directinl": ("", "ContactObject(node)"),
}
REPL = {}
for on, (odecl, oexpr) in OBJ.items():
    for pn, body in (("av", P), ("dir", PD)):
        for gn, gv in (("dead", []), ("nodead", [(PRAG, 'extern "C" HitResult fn_8005A9D0(')])):
            rep = []
            nb = body if oexpr is None else body.replace("(object)", "(" + oexpr + ")")
            if odecl is not None:
                rep.append((O + H, odecl + H))
            rep.append((P, nb))
            REPL[on + "_" + pn + "_" + gn] = rep + gv
