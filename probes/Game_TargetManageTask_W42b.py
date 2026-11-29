"""Wave 42: IsNotOfKind (retail: found path first, the owner's kind in r31 kept across both
destructors and compared afterwards, kind r30)."""
SCORE = ["IsNotOfKind__FPCQ25boost17weak_ptr<6Target>i"]
O = """static bool IsNotOfKind(TargetEntry target, int kind) {
    boost::shared_ptr<Target> locked(target->lock());
    boost::shared_ptr<CharInfo> owner(locked->m_owner.lock());
    if (owner.get() != 0) {
        int ownerKind = owner->field_0x5C;
        return ownerKind != kind;
    }
    return true;
}
"""
G1 = """static bool IsNotOfKind(TargetEntry target, int kind) {
    int ownerKind;
    {
        boost::shared_ptr<Target> locked(target->lock());
        boost::shared_ptr<CharInfo> owner(locked->m_owner.lock());
        if (owner.get() != 0) {
            ownerKind = owner->field_0x5C;
            goto compare;
        }
    }
    return true;
compare:
    return ownerKind != kind;
}
"""
G2 = """static bool IsNotOfKind(TargetEntry target, int kind) {
    bool result;
    int ownerKind;
    {
        boost::shared_ptr<Target> locked(target->lock());
        boost::shared_ptr<CharInfo> owner(locked->m_owner.lock());
        if (owner.get() == 0) {
            goto none;
        }
        ownerKind = owner->field_0x5C;
    }
    return ownerKind != kind;
none:
    return true;
}
"""
INL = """static inline bool KindDiffers(const int *ownerKind, int kind) {
    return *ownerKind != kind;
}

"""
I1 = INL + """static bool IsNotOfKind(TargetEntry target, int kind) {
    boost::shared_ptr<Target> locked(target->lock());
    boost::shared_ptr<CharInfo> owner(locked->m_owner.lock());
    if (owner.get() != 0) {
        int ownerKind = owner->field_0x5C;
        return KindDiffers(&ownerKind, kind);
    }
    return true;
}
"""
REPL = {"g1": [(O, G1)], "g2": [(O, G2)], "inl_ptr": [(O, I1)]}
