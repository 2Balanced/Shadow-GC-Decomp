"""Wave 43: fn_80162FB0's saved registers (retail: collider iterator r31, this r30, contacts r29,
motion and part iterators r29). The iterator initialised before the arguments, combined with the
contacts read through an inline function or declared elsewhere, and the later iterators placed."""
SCORE = ["fn_80162FB0__15GadgetModelInfoFf"]
SIG = [("this", r"^mr\s+(r\d+),r3$"), ("it", r"^lwz\s+(r\d+),28\(r1\)"), ("c", r"addic\.\s+(r\d+),r3,12"),
       ("mot", r"^lwz\s+(r\d+),20\(r1\)"), ("part", r"^lwz\s+(r\d+),12\(r1\)")]
H = "void GadgetModelInfo::fn_80162FB0(float dt) {\n"
A = """        ColliDetectArgs args;
        for (ColliderIter it = m_colliders.begin(); it != m_colliders.end();
             ++it) {
"""
IB = """        ColliderIter it = m_colliders.begin();
        ColliDetectArgs args;
        for (; it != m_colliders.end(); ++it) {
"""
C = """            UnkColliContacts_8001EE04 *contacts =
                (UnkColliContacts_8001EE04 *)((u8 *)it->m_colli.get() + 0xC);
"""
CI = """            UnkColliContacts_8001EE04 *contacts = ContactsOf(it->m_colli.get());
"""
CIA = """            UnkColliContacts_8001EE04 *contacts = ContactsOf(&*it->m_colli);
"""
CN = """            contacts =
                (UnkColliContacts_8001EE04 *)((u8 *)it->m_colli.get() + 0xC);
"""
HELP = """/* The contacts of a collider (the object holds them 0xC bytes in; name inferred). */
inline UnkColliContacts_8001EE04 *ContactsOf(CharaColliBase *collider) {
    return reinterpret_cast<UnkColliContacts_8001EE04 *>(reinterpret_cast<u8 *>(collider) + 0xC);
}

"""
M = "    for (MotionIter motion = m_motions.begin(); motion != m_motions.end();\n         ++motion) {\n"
M2 = "    for (motion = m_motions.begin(); motion != m_motions.end();\n         ++motion) {\n"
P = "    for (PartIter part = m_parts.begin(); part != m_parts.end(); ++part) {\n"
P2 = "    for (part = m_parts.begin(); part != m_parts.end(); ++part) {\n"
IF = "    if (!m_flags.Test(0) && !m_flags.Test(1)) {\n"
REPL = {
  "inl": [(H, HELP + H), (C, CI)],
  "inl_arrow": [(H, HELP + H), (C, CIA)],
  "ib4a": [(A, IB)],
  "ib4a_inl": [(A, IB), (H, HELP + H), (C, CI)],
  "ib4a_inl_arrow": [(A, IB), (H, HELP + H), (C, CIA)],
  "ib4a_c_after_it": [(A, IB.replace("        ColliDetectArgs args;\n", "        UnkColliContacts_8001EE04 *contacts;\n        ColliDetectArgs args;\n")), (C, CN)],
  "ib4a_c_after_args": [(A, IB.replace("        ColliDetectArgs args;\n", "        ColliDetectArgs args;\n        UnkColliContacts_8001EE04 *contacts;\n")), (C, CN)],
  "ib4a_mp_top": [(A, IB), (H, H + "    MotionIter motion;\n    PartIter part;\n"), (M, M2), (P, P2)],
  "ib4a_mp_after_if": [(A, IB), (IF, "    MotionIter motion;\n    PartIter part;\n" + IF), (M, M2), (P, P2)],
  "ib4a_inl_mp_top": [(A, IB), (H, HELP + H + "    MotionIter motion;\n    PartIter part;\n"), (C, CI), (M, M2), (P, P2)],
  "ib4a_c_top": [(A, IB), (H, H + "    UnkColliContacts_8001EE04 *contacts;\n"), (C, CN)],
  "ib4a_c_if": [(A, IB), (IF, IF + "        UnkColliContacts_8001EE04 *contacts;\n"), (C, CN)],
  "ib4a_it_top": [(A, IB.replace("        ColliderIter it = m_colliders.begin();\n", "        it = m_colliders.begin();\n")), (H, H + "    ColliderIter it;\n")],
}
