"""Wave 44: PlayerCharaColliImpl.cpp's AcceptHit, last 2 rows: the candidate's collider read in the
loop (for the compiler to hoist) instead of through a local."""
SCORE = ["AcceptHit__FP32UnkPlayerColliCandidate_80099088"]
A = "    CharaColliBase *collider;\n    const UnkPlayerColliFilter_80097E74 *filter = candidate->m_filter;\n"
B = "        ColliderList::const_iterator it = filter->m_ignore.begin();\n        collider = candidate->m_collider;\n        for (; it != filter->m_ignore.end(); it++) {\n            if (collider == (*it).get()) {\n"
F = "    const UnkPlayerColliFilter_80097E74 *filter = candidate->m_filter;\n"
REPL = {
    "base": [],
    "inloop": [(A, F), (B, "        ColliderList::const_iterator it = filter->m_ignore.begin();\n        for (; it != filter->m_ignore.end(); it++) {\n            if (candidate->m_collider == (*it).get()) {\n")],
    "inloop_for": [(A, F), (B, "        for (ColliderList::const_iterator it = filter->m_ignore.begin(); it != filter->m_ignore.end(); it++) {\n            if (candidate->m_collider == (*it).get()) {\n")],
    "inloop_rev": [(A, F), (B, "        for (ColliderList::const_iterator it = filter->m_ignore.begin(); it != filter->m_ignore.end(); it++) {\n            if ((*it).get() == candidate->m_collider) {\n")],
    "top_inloop": [(B, "        ColliderList::const_iterator it = filter->m_ignore.begin();\n        for (; it != filter->m_ignore.end(); it++) {\n            collider = candidate->m_collider;\n            if (collider == (*it).get()) {\n")],
}
