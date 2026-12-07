/* Boss::Diablon::Parts::Barrier (class name from RTTI): the Diablon boss's barrier, a part that
 * follows a node of the boss. It has a sphere collision whose attack callback turns every hit
 * away and shows a barrier effect facing the attacker. Once flag 3 is set the barrier drops (its
 * collision off, flag 2 clear) for the boss's barrier down time, then grows back to full size and
 * stays up until flag 3 clears again. File name inferred from the class. Names marked "(name
 * inferred)" are not original. Definitions are in reverse address order (deferred inlining emits
 * functions last-defined first). */
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Effect/System/EffectElement.h"
#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliAttack.h"
#include "Game/Diablon.h"
#include "Game/MathTypes.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Effect::System::EffectElement;
using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;
using SonicteamUSA::System::CharaColli::CharaColliBase;

extern "C" {
/* Vector helpers (behaviour inferred from their bodies). */
Vec3f fn_8040CEE8(const Vec3f *vector);  /* normalised */
Vec3f fn_8040FB08(const Mtx34f *matrix); /* its translation */
UnkVec2f_8000A9E8 fn_8040F760(const Vec3f *direction); /* the angles turning the y axis onto it (inferred) */

/* The collider manager, a sphere collider for owner, and the attack collision of a collider
 * (see Bomb.cpp and BlockChange.cpp). */
void *fn_80021B08(void);
boost::shared_ptr<CharaColliBase> fn_800C7EA8(void *manager, const Vec3f *position,
                                              u32 flags, int arg3, int arg4,
                                              const boost::weak_ptr<CharInfo> &owner,
                                              const Vec3f *offset, float radius);
boost::weak_ptr<CharaColliAttack> fn_800C4374(void *manager, boost::shared_ptr<CharaColliBase> collider);
/* Sets the attack callback of an attack collision (see BKTank.cpp). */
void fn_80096B64(CharaColliAttack *attack, int arg1, const AttackCallback &callback);

/* Starts effect id of the boss's effect set (Diablon+0x6C) following matrix (behaviour inferred;
 * see DiablonPartsBeam.cpp). */
boost::weak_ptr<EffectElement> fn_802DC998(u32 effects, const Mtx34f *matrix, int id);

/* The sound manager, and plays sound id at the character info (see BAGunShip.cpp). */
void *fn_80053164(void);
void fn_801D54F4(void *manager, int id, CharInfo *source, int arg3, int arg4);
}

extern const Vec3f lbl_805E07A0; /* the zero vector */

/* Assigns value to vector through the out-of-line vector assignment (name inferred). */
inline void AssignVector(Vec3f &vector, const Vec3f &value) {
    fn_800091D0(&vector, &value);
}

typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* A length (name inferred). As a call it is not a constant expression, so the constants below are
 * stored by a static initializer, as in retail (as in SecretDisk.cpp). */
inline float Span(float length) {
    return length;
}

/* The barrier's full radius, and its height above the node (names inferred). */
static float lbl_805F075C = Span(40.0f);
// lbl_805F0760: height
static float lbl_805F0760 = Span(15.0f);

namespace Boss {
namespace Diablon {
namespace Parts {

class Barrier : public PartsBase {
  public:
    Barrier(PartsBase *parent, const boost::shared_ptr<Diablon> &owner, const Mtx34f *node);
    virtual ~Barrier();
    virtual void Tick(float dt);

    /* Names inferred. */
    void fn_802E91DC(float dt);
    void fn_802E9150();
    void fn_802E90DC();
    void fn_802E8D78();
    void fn_802E8A64();
    void fn_802E8990(AttackCallbackParam &param);

    static PartsBase *fn_802E8938(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                  const Mtx34f *node);

    /* 0x24 */ const Mtx34f *m_node;
    /* 0x28 */ Vec3f m_position;
    /* 0x34 */ Mtx34f m_matrix; /* the barrier effect's */
    /* 0x64 */ Vec3f m_direction; /* from the last attacker to the barrier */
    /* 0x70 */ float m_effectTime; /* how long the effect still shows */
    /* 0x74 */ boost::shared_ptr<CharaColliBase> m_collider;
    /* 0x7C */ boost::weak_ptr<CharaColliAttack> m_attack;
    /* 0x84 */ boost::weak_ptr<EffectElement> m_effect;
    /* 0x8C */ float m_scale;
    /* 0x90 */ s32 m_state;
    /* 0x94 */ float m_timer;
};
SIZE_ASSERT(Barrier, 0x98);

Barrier::Barrier(PartsBase *parent, const boost::shared_ptr<Diablon> &owner, const Mtx34f *node)
    : PartsBase(parent, "Barrier", owner) {
    m_node = node;
    fn_802E8D78();
    fn_800091D0(&m_direction, &Vec3f(0.0f, 1.0f, 0.0f));
    m_effectTime = 0.0f;
    m_state = 0;
    m_scale = 0.0f;
}

Barrier::~Barrier() {
    fn_802E8A64();
    if (!m_effect.expired()) {
        m_effect.lock()->Retire();
    }
}

void Barrier::Tick(float dt) {
    AssignVector(m_position, fn_8040FB08(m_node));
    m_position.y += lbl_805F0760;
    switch (m_state) {
    case 0:
        m_owner->m_flags.Reset(2);
        m_collider->vf_0x10(-1);
        m_scale = 0.0f;
        m_state++;
        break;
    case 1:
        if (m_owner->m_flags.Test(3)) {
            m_state = 100;
            m_timer = m_owner->m_params->m_barrierDownTime;
        }
        break;
    case 100:
        m_timer -= dt;
        if (m_timer <= 0.0f) {
            m_state++;
        }
        break;
    case 101:
        m_owner->m_flags.Set(2);
        m_collider->vf_0x0C(-1);
        m_scale = 0.01f;
        m_state++;
        break;
    case 102:
        m_scale += dt / 0.5f;
        if (m_scale >= 1.0f) {
            m_scale = 1.0f;
            m_state++;
        }
    case 103:
        if (!m_owner->m_flags.Test(3)) {
            m_state = 0;
        }
        break;
    }
    if (m_owner->m_flags.Test(2)) {
        fn_802E90DC();
    }
    fn_802E91DC(dt);
}

void Barrier::fn_802E91DC(float dt) {
    if (!m_effect.expired()) {
        fn_802E9150();
        m_effectTime -= dt;
        if (m_effectTime <= 0.0f) {
            m_effectTime = 0.0f;
            m_effect.lock()->Stop();
            m_effect.reset();
        }
    }
}

void Barrier::fn_802E9150() {
    Mtx34f translation;
    fn_8040B034(&translation, &m_position);
    fn_8040C148(&m_matrix, &translation);
    UnkVec2f_8000A9E8 angles = fn_8040F760(&m_direction);
    fn_8040B848(&m_matrix, angles.y);
    fn_8040B884(&m_matrix, angles.x);
    fn_8040B720(&m_matrix, m_scale, m_scale, m_scale);
}

void Barrier::fn_802E90DC() {
    if (m_collider.get() != 0) {
        /* Slot 0x3C reads a position from the start of what it is given. */
        m_collider->vf_0x3C(reinterpret_cast<CharInfo *>(&m_position));
        m_collider->vf_0x48(m_scale * lbl_805F075C, 0.0f, 0.0f, -2);
    }
}

void Barrier::fn_802E8D78() {
    void *manager = fn_80021B08();
    if (m_collider.get() != 0) {
        fn_802E8A64();
    }
    Vec3f position;
    m_collider = fn_800C7EA8(manager, &position, 0x202, 4, 0, m_owner, &lbl_805E07A0, lbl_805F075C);
    m_collider->SetField2C(1);
    m_attack = fn_800C4374(manager, m_collider);
    boost::shared_ptr<CharaColliAttack> attack = m_attack.lock();
    if (attack.get() != 0) {
        fn_80096B64(attack.get(), 1, AttackCallback(boost::bind(&Barrier::fn_802E8990, this, _1)));
    }
    fn_802E90DC();
}

void Barrier::fn_802E8A64() {
    if (m_collider.get() != 0) {
        m_collider.reset();
    }
}

void Barrier::fn_802E8990(AttackCallbackParam &param) {
    param.m_result = 5;
    m_effectTime = 0.25f;
    AssignVector(m_direction,
                 fn_8040CEE8(&(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                     &m_position, reinterpret_cast<Vec3f *>(param.field_0x8 + (0x18 - 0x8)))));
    fn_802E9150();
    if (m_effect.expired()) {
        m_effect = fn_802DC998(m_owner->field_0x6C, &m_matrix, 10);
    }
    m_owner->m_flags.Set(5);
    fn_801D54F4(fn_80053164(), 0x7E40, m_owner.px, 0, 1);
}

PartsBase *Barrier::fn_802E8938(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                const Mtx34f *node) {
    return new Barrier(parent, owner, node);
}

} // namespace Parts
} // namespace Diablon
} // namespace Boss
