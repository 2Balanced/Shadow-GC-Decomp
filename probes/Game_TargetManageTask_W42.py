"""Wave 42: HasFlags/LacksFlags (retail: and r5,r0,r31, the target's flags first): the flags read
through an inline function, the test as an inline member, and other parameter spellings."""
SCORE_HL = ["HasFlags__FPCQ25boost17weak_ptr<6Target>Ul", "LacksFlags__FPCQ25boost17weak_ptr<6Target>Ul"]
H1 = "static bool HasFlags(TargetEntry target, u32 flags) {\n    return (target->lock()->m_flags & flags) != 0;\n}\n"
H2 = "static bool LacksFlags(TargetEntry target, u32 flags) {\n    bool has = (target->lock()->m_flags & flags) != 0;\n    return !has;\n}\n"
FO = "static inline u32 FlagsOf_(const Target *t) {\n    return t->m_flags;\n}\n\n"
AN = "static inline u32 AnyOf_(const Target *t, u32 mask) {\n    return t->m_flags & mask;\n}\n\n"
AN2 = "static inline bool AnyOf2_(const Target *t, u32 mask) {\n    return (t->m_flags & mask) != 0;\n}\n\n"


def both(e1, e2, pre=""):
    return [(H1, pre + "static bool HasFlags(TargetEntry target, u32 flags) {\n" + e1 + "}\n"),
            (H2, "static bool LacksFlags(TargetEntry target, u32 flags) {\n" + e2 + "}\n")]


REPL = {
    "flagsof": both("    return (FlagsOf_(target->lock().get()) & flags) != 0;\n",
                    "    bool has = (FlagsOf_(target->lock().get()) & flags) != 0;\n    return !has;\n", FO),
    "flagsof_swap": both("    return (flags & FlagsOf_(target->lock().get())) != 0;\n",
                         "    bool has = (flags & FlagsOf_(target->lock().get())) != 0;\n    return !has;\n", FO),
    "anyof": both("    return AnyOf_(target->lock().get(), flags) != 0;\n",
                  "    bool has = AnyOf_(target->lock().get(), flags) != 0;\n    return !has;\n", AN),
    "anyof2": both("    return AnyOf2_(target->lock().get(), flags);\n",
                   "    bool has = AnyOf2_(target->lock().get(), flags);\n    return !has;\n", AN2),
    "member": both("    return target->lock()->TestFlags_(flags) != 0;\n",
                   "    bool has = target->lock()->TestFlags_(flags) != 0;\n    return !has;\n"),
    "member_get": both("    return (target->lock()->GetFlags_() & flags) != 0;\n",
                       "    bool has = (target->lock()->GetFlags_() & flags) != 0;\n    return !has;\n"),
    "s32param_cast": both("    return (target->lock()->m_flags & (u32)(s32)flags) != 0;\n",
                          "    bool has = (target->lock()->m_flags & (u32)(s32)flags) != 0;\n    return !has;\n"),
    "flags_cast_int": both("    return ((int)target->lock()->m_flags & (int)flags) != 0;\n",
                           "    bool has = ((int)target->lock()->m_flags & (int)flags) != 0;\n    return !has;\n"),
}
_M = ("    /* Whether the target is active (name inferred). */\n",
      "    u32 TestFlags_(u32 mask) const {\n        return m_flags & mask;\n    }\n    u32 GetFlags_() const {\n        return m_flags;\n    }\n\n    /* Whether the target is active (name inferred). */\n")
HDR = {"member": {"Game/Target.h": [_M]}, "member_get": {"Game/Target.h": [_M]}}
_MB = ("    /* Whether the target is active (name inferred). */\n",
       "    bool HasAnyFlag_(u32 mask) const {\n        return (m_flags & mask) != 0;\n    }\n\n    /* Whether the target is active (name inferred). */\n")
REPL["member_bool"] = both("    return target->lock()->HasAnyFlag_(flags);\n",
                           "    bool has = target->lock()->HasAnyFlag_(flags);\n    return !has;\n")
REPL["member_bool_not"] = both("    return target->lock()->HasAnyFlag_(flags);\n",
                               "    return !target->lock()->HasAnyFlag_(flags);\n")
REPL["anyof2_not"] = both("    return AnyOf2_(target->lock().get(), flags);\n",
                          "    return !AnyOf2_(target->lock().get(), flags);\n", AN2)
HDR["member_bool"] = {"Game/Target.h": [_MB]}
HDR["member_bool_not"] = {"Game/Target.h": [_MB]}
SD = """static void StoreDistance(TargetEntry target, const TargetVector &position) {
    SetDistance(target->lock(), fn_8040CF2C(&(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
        &(const Vec3f &)target->lock()->GetPosition(VEC(position)), VEC(position))));
}
"""
ARG = """fn_8040CF2C(&(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
        &(const Vec3f &)target->lock()->GetPosition(VEC(position)), VEC(position)))"""
SDP = "static inline void SetDistanceP_(Target *t, float distance) {\n    TARGET_DISTANCE(t) = distance;\n}\n\n"
SD_V = {
    "sd_ptr": SDP + "static void StoreDistance(TargetEntry target, const TargetVector &position) {\n    SetDistanceP_(target->lock().get(), " + ARG + ");\n}\n",
    "sd_direct": "static void StoreDistance(TargetEntry target, const TargetVector &position) {\n    TARGET_DISTANCE(target->lock()) = " + ARG + ";\n}\n",
    "sd_direct_get": "static void StoreDistance(TargetEntry target, const TargetVector &position) {\n    TARGET_DISTANCE(target->lock().get()) = " + ARG + ";\n}\n",
    "sd_ptr_deref": SDP + "static void StoreDistance(TargetEntry target, const TargetVector &position) {\n    SetDistanceP_(&*target->lock(), " + ARG + ");\n}\n",
    "sd_ref": "static inline void SetDistanceR_(Target &t, float distance) {\n    TARGET_DISTANCE(&t) = distance;\n}\n\nstatic void StoreDistance(TargetEntry target, const TargetVector &position) {\n    SetDistanceR_(*target->lock(), " + ARG + ");\n}\n",
}
for k, v in SD_V.items():
    REPL[k] = [(SD, v)]
SCORE_SD = ["StoreDistance__FPCQ25boost17weak_ptr<6Target>RC12TargetVector"]
SCORE = SCORE_SD
