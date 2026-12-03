"""Wave 50 (L5): Update's erase of expired hits. Retail emits vector::begin before vector::end
(end must be referenced first in the source), with the end iterator kept in r28 straight from
the call (no copy through r0)."""
SCORE = ["Update__9CityLaserFf"]
A = """                        boost::weak_ptr<CharaColliBase> *last = m_hits.end();
                        m_hits.erase(std::remove_if(m_hits.begin(), m_hits.end(), IsExpired), last);"""
REPL = {
    "constlast": [(A, A.replace("*last =", "*const last ="))],
    "reflast": [(A, """                        boost::weak_ptr<CharaColliBase> *const &last = m_hits.end();
                        m_hits.erase(std::remove_if(m_hits.begin(), m_hits.end(), IsExpired), last);""")],
    "endstmt": [(A, """                        m_hits.end();
                        m_hits.erase(std::remove_if(m_hits.begin(), m_hits.end(), IsExpired), m_hits.end());""")],
    "lastsep": [(A, """                        boost::weak_ptr<CharaColliBase> *last;
                        last = m_hits.end();
                        m_hits.erase(std::remove_if(m_hits.begin(), m_hits.end(), IsExpired), last);""")],
    "first": [(A, """                        boost::weak_ptr<CharaColliBase> *last = m_hits.end();
                        boost::weak_ptr<CharaColliBase> *first = std::remove_if(m_hits.begin(), m_hits.end(), IsExpired);
                        m_hits.erase(first, last);""")],
    "endfirst": [(A, """                        boost::weak_ptr<CharaColliBase> *last = m_hits.end();
                        m_hits.erase(std::remove_if(m_hits.begin(), last, IsExpired), m_hits.end());""")],
}
