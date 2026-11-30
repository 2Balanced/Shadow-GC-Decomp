"""Wave 44: PlayerCharaColliImpl.cpp's AcceptHit, last 2 rows: retail loads the candidate's collider
between the load of begin()'s result and its store into the iterator."""
ALTS = {
    "load": ("        collider = candidate->m_collider;\n        for (; it != filter->m_ignore.end(); it++) {\n", [
        "        collider = static_cast<const UnkPlayerColliCandidate_80099088 *>(candidate)->m_collider;\n        for (; it != filter->m_ignore.end(); it++) {\n",
        "        for (collider = candidate->m_collider; it != filter->m_ignore.end(); it++) {\n",
        "        collider = const_cast<const UnkPlayerColliCandidate_80099088 *>(candidate)->m_collider;\n        for (; it != filter->m_ignore.end(); it++) {\n",
    ]),
    "it": ("        ColliderList::const_iterator it = filter->m_ignore.begin();\n        collider = candidate->m_collider;\n        for (; it != filter->m_ignore.end(); it++) {\n", [
        "        ColliderList::const_iterator it;\n        collider = candidate->m_collider;\n        for (it = filter->m_ignore.begin(); it != filter->m_ignore.end(); it++) {\n",
        "        ColliderList::const_iterator it;\n        for (it = filter->m_ignore.begin(), collider = candidate->m_collider; it != filter->m_ignore.end(); it++) {\n",
        "        for (ColliderList::const_iterator it = (collider = candidate->m_collider, filter->m_ignore.begin()); it != filter->m_ignore.end(); it++) {\n",
        "        ColliderList::const_iterator it(filter->m_ignore.begin());\n        collider = candidate->m_collider;\n        for (; it != filter->m_ignore.end(); it++) {\n",
        "        ColliderList::const_iterator it = filter->m_ignore.begin();\n        for (collider = candidate->m_collider; it != filter->m_ignore.end(); it++) {\n",
        "        ColliderList::const_iterator it = filter->m_ignore.begin();\n        for (collider = candidate->m_collider; it != filter->m_ignore.end(); ++it) {\n",
        "        collider = candidate->m_collider;\n        for (ColliderList::const_iterator it = filter->m_ignore.begin(); it != filter->m_ignore.end(); it++) {\n",
    ]),
    "cand": ("static bool AcceptHit(UnkPlayerColliCandidate_80099088 *candidate) {\n    CharaColliBase *collider;\n", [
        "static bool AcceptHit(UnkPlayerColliCandidate_80099088 *candidate) {\n    CharaColliBase *collider;\n    const UnkPlayerColliCandidate_80099088 *view = candidate;\n",
    ]),
}
