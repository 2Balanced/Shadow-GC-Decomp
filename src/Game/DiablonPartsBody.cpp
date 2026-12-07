/* Boss::Diablon::Parts::Body (class name from RTTI): the Diablon boss's body, the root part with a
 * model. It builds the boss's other parts, puts eight colliders on nodes of its model whose attack
 * callbacks pass damage to the parts (ActionDamage), plays the motions the parts' actions ask for,
 * turns its upper body towards the player, handles its motions' sound and vibration events and
 * keeps the boss on the ground. File name inferred from the class. Names marked "(name inferred)"
 * are not original. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first). */
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Effect/System/EffectElement.h"
#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliAttack.h"
#include "Game/CharaColliBaseCharInfo.h"
#include "Game/Diablon.h"
#include "Game/GadgetSound.h"
#include "Game/GeometryLine.h"
#include "Game/MathConstants.h"
#include "Game/MathTypes.h"
#include "Game/Vibration.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Effect::System::EffectElement;
using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;
using SonicteamUSA::System::CharaColli::CharaColliBase;

class UnkHintManager_801FB180;
UnkHintManager_801FB180 *fn_80109D64();

/* What CharInfo's word at 0x60 points to (struct name unknown; see Game/DiablonController.cpp). */
struct UnkCharTime {
    /* 0x0 */ float m_frameTime;
    /* 0x4 */ u32 field_0x4;
};

/* The float arc cosine of <cmath> (out of line; the copy linked is Game/VehicleAirSaucer.cpp's). */
namespace std {
float acos(float x);
} // namespace std

extern "C" {
/* The collider manager, a sphere and a capsule collider for owner, and the attack collision of a
 * collider (see Game/DiablonPartsBarrier.cpp and Game/DevilDoomCtrlUnit.cpp). */
void *fn_80021B08(void);
/* The resource loader (see Game/ResourceOneFile.h). */
void *fn_800122D4(void);
boost::shared_ptr<CharaColliBase> fn_800C7EA8(void *manager, const Vec3f *position, u32 flags,
                                              int arg3, int arg4,
                                              const boost::weak_ptr<CharInfo> &owner,
                                              const Vec3f *offset, float radius);
boost::shared_ptr<CharaColliBase> fn_800C799C(void *manager, const Vec3f *position,
                                              const Vec3f *arg2, int arg3, int arg4, int arg5,
                                              int arg6, const boost::weak_ptr<CharInfo> &owner,
                                              const Vec3f *offset, const Vec3f *rotation,
                                              int arg10, float arg11, float arg12);
boost::weak_ptr<CharaColliAttack> fn_800C4374(void *manager,
                                              boost::shared_ptr<CharaColliBase> collider);
void fn_80096B64(CharaColliAttack *attack, int arg1, const AttackCallback &callback);
void fn_80054DD0(CharaColliAttack *attack, int arg1, int arg2, float arg3, const AttackCallback &onHit,
                 const AttackCallback &onEnd);
/* Whether the hit is to be ignored (see Game/EggLastMech.cpp). */
bool fn_80053538(AttackCallbackParam *param);
/* Rewards the attacker (see Game/ArkCannon.cpp). */
void fn_8020642C(const boost::shared_ptr<CharInfo> &attacker, int reward);

/* Effects: one at a position facing a direction, one following a matrix, and one of the boss's
 * effect set following a matrix (behaviour inferred). */
boost::weak_ptr<EffectElement> fn_801D2AFC(int arg0, const Vec3f *position, const Vec3f *direction,
                                           int id, u32 *arg4);
boost::weak_ptr<EffectElement> fn_801D2C28(int arg0, const Mtx34f *matrix, int id, u32 *arg3);
boost::weak_ptr<EffectElement> fn_802DC998(u32 effects, const Mtx34f *matrix, int id);

/* The sound manager, and plays sound id at the character info (see Game/BAGunShip.cpp). */
void *fn_80053164(void);
void fn_801D54F4(void *manager, int id, CharInfo *source, int arg3, int arg4);

/* Controller vibrations (see Game/BKTank.cpp). */
boost::weak_ptr<Vibration::RequestHandle> fn_8034DF48(int pattern, int arg1);
boost::weak_ptr<Vibration::RequestHandle> fn_8034DE08(int pattern, const Vec3f *position, int arg2);

/* The next event of a motion (behaviour inferred; pass the motion first, then 0). */
int fn_80415854(void *motion, int arg1, u16 *type, s32 **data, int arg4);

/* A 32-bit flag word (see Game/EggLastMech.h); fn_8006127C clears bit. */
void fn_80014E04(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);

/* value clamped to [min, max], and the smaller of a and b (behaviour from their bodies). */
const float &fn_80070460(const float &value, const float &min, const float &max);
const float &fn_800704AC(const float &a, const float &b);

/* The ground line test (see Game/BlackDoomCtrlUnit.cpp) and the hit's result (behaviour
 * inferred). */
void *fn_80020D40(void);
void *fn_80021E24(void *manager, const Sonicteam::System::Geometry::Line *line, int arg2, int arg3,
                  int arg4, int arg5);
void fn_80356400(const Vec3f *position, const Vec3f *normal, float size);
void fn_800265A4(void *hits, int arg1);

/* The hint manager showing message id of branch (see Game/DiablonBehaviorBeam.cpp). */
s32 fn_801FAF00(UnkHintManager_801FB180 *manager, s32 id, s32 branch, int arg3, int arg4);
/* The boss's damage (behaviour inferred). */
void fn_80336888(void *gauge, UnkClumpFade_80027D5C *fade, float arg2, float arg3, float arg4, float arg5);

/* Vector helpers. */
Vec3f fn_8040FB08(const Mtx34f *matrix); /* its translation */
}

extern const Vec3f lbl_805E07A0; /* the zero vector */
extern const Vec3f lbl_805E07B8;

/* Converts degrees to radians (name inferred; see Game/DiablonBehaviorEvent.cpp). */
inline float ToRadians(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* A length (name inferred). As a call it is not a constant expression, so the constant below is
 * stored by a static initializer, as in retail (as in Game/DiablonPartsBarrier.cpp). */
inline float Span(float length) {
    return length;
}

/* Unused (name inferred). */
// lbl_805F069C: height
static float lbl_805F069C = Span(10.0f);

namespace Boss {
namespace Diablon {

extern "C" {
/* Changes the boss's health by amount (behaviour inferred). */
void fn_802D96B0(Diablon *diablon, int amount);
}

namespace Parts {

/* A collider of the body (struct name inferred): its radius, whether it is rebuilt as a capsule,
 * whether hits on it hurt the boss, and the motion hit id that strengthens it. */
struct UnkColliderInfo_802D67F0 {
    /* 0x0 */ float m_radius;
    /* 0x4 */ u8 m_capsule;
    /* 0x5 */ u8 m_damage;
    /* 0x8 */ s32 m_hitId;
};

// lbl_805019CC: colliders
static const UnkColliderInfo_802D67F0 lbl_805019CC[8] = {
    {15.0f, 0, 1, -99}, {18.0f, 0, 0, -99}, {18.0f, 0, 0, -99}, {15.0f, 1, 0, -99},
    {14.0f, 1, 0, 1},   {17.0f, 1, 0, 1},   {14.0f, 1, 0, 0},   {17.0f, 1, 0, 0},
};

static const ModelNode lbl_80501A2C[23] = {
    {10, 0}, {9, 0},  {21, 0}, {20, 0}, {25, 0}, {23, 0}, {24, 0}, {22, 0},
    {13, 0}, {14, 0}, {15, 0}, {2, 0},  {1, 0},  {19, 0}, {18, 0}, {7, 0},
    {5, 0},  {8, 0},  {6, 0},  {12, 0}, {3, 0},  {4, 0},  {11, 0},
};

static const s32 lbl_80501AE4[21] = {
    4032, 4060, 4070, 4046, 4056, 6000, 8000, 7000, 4010, 5001, 5002,
    5003, 5004, 4032, 4056, 4046, 4020, 4052, 4053, 4042, 4043,
};

// lbl_80501B38: model desc
static const ModelDesc lbl_80501B38 = {2, 10, lbl_80501A2C, 23, lbl_80501AE4, 21};

class Body : public ModelBase {
  public:
    Body(PartsBase *parent, const boost::shared_ptr<Diablon> &owner, const Mtx34f *parentMatrix);
    virtual ~Body();
    virtual void Tick(float dt);
    virtual void vf_0x10(const Action &action);

    /* Names inferred. */
    void fn_802D70B0();
    void fn_802D7010();
    void fn_802D6F6C();
    void fn_802D6ED8();
    void fn_802D6DC8();
    void fn_802D6C18();
    boost::weak_ptr<CharaColliAttack> fn_802D67F0(const boost::shared_ptr<CharaColliBase> &collider,
                                                   const UnkColliderInfo_802D67F0 *info);
    void fn_802D6444(int hitId);
    void fn_802D643C(AttackCallbackParam &param);
    void fn_802D6440(AttackCallbackParam &param);
    void fn_802D626C(AttackCallbackParam &param);

    static PartsBase *fn_802D6214(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                  const Mtx34f *parentMatrix);

    /* 0x28 */ boost::weak_ptr<EffectElement> m_effects[4];
    /* 0x48 */ boost::weak_ptr<EffectElement> m_hitEffect;
    /* 0x50 */ boost::shared_ptr<CharaColliBase> m_colliders[8];
    /* 0x90 */ boost::weak_ptr<CharaColliAttack> m_attacks[8];
    /* 0xD0 */ UnkSoundHandle_801D3DC8 m_sound;
    /* 0xEC */ u32 m_flags; /* 0 turning towards the player */
    /* 0xF0 */ float m_turn;
};
SIZE_ASSERT(Body, 0xF4);

/* The other parts (defined in their own units); only their factories are used here. */
class Charge {
  public:
    static PartsBase *fn_802D7B64(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                  const Mtx34f *node);
};
class ChargeMeter {
  public:
    /* The meters on the left (node 1) and the right (node 2) (names inferred). */
    static PartsBase *fn_802D80A0(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                      const Mtx34f *node);
    static PartsBase *fn_802D8044(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                       const Mtx34f *node);
};
class Head {
  public:
    static PartsBase *fn_802D82F0(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                  const Mtx34f *node, const Mtx34f *node2);
};
class Shoulder {
  public:
    static PartsBase *fn_802D86B4(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                  const Mtx34f *node);
};
class Barrier {
  public:
    static PartsBase *fn_802E8938(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                  const Mtx34f *node);
};
class Beam {
  public:
    static PartsBase *fn_8031C5C4(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                  const Mtx34f *node);
};
class Bomb {
  public:
    static PartsBase *fn_8031DB34(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                  const Mtx34f *node);
};

Body::Body(PartsBase *parent, const boost::shared_ptr<Diablon> &owner, const Mtx34f *parentMatrix)
    : ModelBase(parent, "Body", owner, &lbl_80501B38, parentMatrix) {
    fn_80014E04(&m_flags);
    field_0x1C = 1;
    Head::fn_802D82F0(this, owner, fn_802DA7B8(0), fn_802DA7B8(6));
    ChargeMeter::fn_802D80A0(this, owner, fn_802DA7B8(1));
    ChargeMeter::fn_802D8044(this, owner, fn_802DA7B8(2));
    Shoulder::fn_802D86B4(this, owner, fn_802DA7B8(3));
    Shoulder::fn_802D86B4(this, owner, fn_802DA7B8(4));
    Charge::fn_802D7B64(this, owner, fn_802DA7B8(7));
    Barrier::fn_802E8938(this, owner, fn_802DA7B8(7));
    fn_802D7010();
    fn_802D6DC8();
}

Body::~Body() {
    fn_802D6F6C();
    if (!m_hitEffect.expired()) {
        m_hitEffect.lock()->Retire();
    }
}

void Body::Tick(float dt) {
    if (fn_80014E34(&m_flags, 0)) {
        float angle = std::acos(fn_802D9570(m_owner.get()));
        float turn = angle / (60.0f * (lbl_805FAD38 / 180.0f));
        float min;
        float max = 0.05f + m_turn;
        min = m_turn - 0.05f;
        m_turn = fn_80070460(turn, min, max);
        m_turn = fn_800704AC(m_turn, 1.0f);
        fn_802DA80C(m_turn);
    }
    ModelBase::Tick(dt);
    if (fn_80014E34(fn_802DA7AC(), 3)) {
        m_owner->m_flags.Set(4);
    } else {
        m_owner->m_flags.Reset(4);
    }
    fn_802D6ED8();
    fn_802D70B0();
    void *manager = fn_80020D40();
    Sonicteam::System::Geometry::Line line;
    fn_800091D0(&line.m_start, &Vec3f(m_owner->m_position.x, 10.0f, m_owner->m_position.z));
    fn_800091D0(&line.m_end, &Vec3f(m_owner->m_position.x, -10.0f, m_owner->m_position.z));
    void *hits = fn_80021E24(manager, &line, 1, 12, 0, 0);
    if (hits != 0) {
        Vec3f position(m_owner->m_position.x, 0.2f, m_owner->m_position.z);
        Vec3f up(0.0f, 1.0f, 0.0f);
        fn_80356400(&position, &up, 10.0f);
        fn_800265A4(hits, 1);
    }
}

void Body::vf_0x10(const Action &action) {
    int open = m_owner->m_flags.Test(0) ? 0 : 1;
    fn_8006127C(&m_flags, 0);
    switch (action.m_type) {
    case 0:
        fn_802DA880(open, 20.0f);
        break;
    case 1:
        switch (static_cast<const ActionMove &>(action).m_direction) {
        case 0:
            fn_802DA880(2, 30.0f);
            fn_801D54F4(fn_80053164(), 0x7E3A, m_owner.get(), 0, 1);
            break;
        case 1:
            fn_802DA880(3, 30.0f);
            fn_801D54F4(fn_80053164(), 0x7E3B, m_owner.get(), 0, 1);
            break;
        case 2:
            fn_802DA838(open, open + 4, 10.0f);
            fn_80014E1C(&m_flags, 0);
            m_turn = 0.0f;
            break;
        default:
            fn_802DA838(open, open + 6, 10.0f);
            fn_80014E1C(&m_flags, 0);
            m_turn = 0.0f;
            break;
        }
        break;
    case 2:
        fn_802DA880(8, 10.0f);
        break;
    case 3:
        fn_802DA880(9, 0.0f);
        break;
    case 4:
        fn_802DA880(10, 0.0f);
        break;
    case 5:
        fn_802DA880(open + 11, 10.0f);
        Beam::fn_8031C5C4(this, m_owner, fn_802DA7B8(5));
        break;
    case 6:
        fn_802DA880(open + 13, 0.0f);
        break;
    case 7:
        fn_802DA880(open, 32.0f);
        break;
    case 8:
        fn_802DA880(open + 15, 10.0f);
        Bomb::fn_8031DB34(this, m_owner, fn_802DA7B8(8));
        break;
    case 9:
        fn_802DA880(open + 17, 0.0f);
        break;
    case 10:
        fn_802DA880(open, 32.0f);
        break;
    case 11:
        fn_802DA85C(22, 4030);
        fn_802D96B0(m_owner.get(), -static_cast<const ActionDamage &>(action).m_damage);
        if (!m_owner->m_flags.Test(6)) {
            m_owner->m_flags.Set(6);
            UnkHintManager_801FB180 *hint = fn_80109D64();
            fn_801FAF00(hint, m_owner->m_params->field_0x94, 0, 1, 0);
            fn_801FAF00(hint, m_owner->m_params->field_0x98, 0, 0, 0);
        }
        fn_80336888(m_owner->m_controller, &m_owner->m_fade, 1.0f, 0.0f, 0.0f, 1.0f);
        break;
    case 12:
        m_hitEffect = fn_801D2C28(0, fn_802DA7B8(8), 0x228,
                                  &reinterpret_cast<UnkCharTime *&>(m_owner->field_0x60)->field_0x4);
        fn_801D54F4(fn_80053164(), 0x7E42, m_owner.get(), 0, 1);
        break;
    case 15:
        fn_802DA880(19, 0.0f);
        break;
    case 16:
        fn_802DA880(20, 0.0f);
        fn_802D6C18();
        break;
    case 17:
        fn_802DA880(21, 0.0f);
        break;
    }
}

// fn_802D70B0: handle motion events
void Body::fn_802D70B0() {
    void *motion = fn_802DA7F4();
    int hitId = -1;
    u16 type;
    s32 *data;
    while (fn_80415854(motion, 0, &type, &data, 0)) {
        motion = 0;
        switch (type) {
        case 0xD000:
            hitId = *data;
            break;
        case 0x5003:
            switch (*data) {
            case 0x1D:
                fn_801D54F4(fn_80053164(), 0x7E41, m_owner.get(), 0, 1);
                fn_8034DF48(12, -2);
                break;
            case 0x1F:
                fn_801D54F4(fn_80053164(), 0x7E36, m_owner.get(), 0, 1);
                fn_8034DE08(8, &m_owner->m_position, -2);
                break;
            case 0x20:
                fn_801D54F4(fn_80053164(), 0x7E37, m_owner.get(), 0, 1);
                break;
            case 0x21:
                fn_8034DF48(12, -2);
                break;
            }
            break;
        }
    }
    fn_802D6444(hitId);
}

void Body::fn_802D7010() {
    for (int i = 0; i < 4; i++) {
        const Mtx34f *node = fn_802DA7B8(i + 9);
        m_effects[i] = fn_802DC998(m_owner->field_0x6C, node, 16);
    }
    m_sound = fn_801D3DC8(0x7E38, reinterpret_cast<GadgetCharInfo *>(m_owner.get()), this);
}

void Body::fn_802D6F6C() {
    for (int i = 0; i < 4; i++) {
        if (!m_effects[i].expired()) {
            m_effects[i].lock()->Stop();
            m_effects[i].reset();
        }
    }
    m_sound.fn_801D455C();
}

// fn_802D6ED8: update colliders
void Body::fn_802D6ED8() {
    fn_80021B08();
    for (int i = 0; i < 8; i++) {
        if (m_colliders[i].get() != 0) {
            const Mtx34f *node = fn_802DA7B8(i + 13);
            Vec3f position;
            fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(node));
            m_colliders[i].get()->vf_0x3C(reinterpret_cast<CharInfo *>(&position));
        }
    }
}

void Body::fn_802D6DC8() {
    fn_800122D4();
    void *manager = fn_80021B08();
    for (int i = 0; i < 8; i++) {
        m_colliders[i] = fn_800C7EA8(manager, &lbl_805E07A0, 0x202, 4, 0, m_owner, &lbl_805E07A0,
                                     lbl_805019CC[i].m_radius);
        if (m_colliders[i].get() != 0) {
            m_colliders[i]->SetField2C(1);
            m_attacks[i] = fn_802D67F0(m_colliders[i], &lbl_805019CC[i]);
        }
    }
}

// fn_802D6C18: create capsules
void Body::fn_802D6C18() {
    void *manager = fn_80021B08();
    for (int i = 0; i < 8; i++) {
        if (lbl_805019CC[i].m_capsule) {
            m_colliders[i] = fn_800C799C(
                manager, &lbl_805E07A0,
                &Vec3f(ToRadians(90.0f), ToRadians(0.0f), ToRadians(0.0f)), 0, 0x202, 4, 0, m_owner,
                &Vec3f(0.0f, 0.0f, 80.0f), &lbl_805E07B8, 0, 80.0f, lbl_805019CC[i].m_radius);
            if (m_colliders[i].get() != 0) {
                m_colliders[i]->SetField2C(1);
                m_attacks[i] = fn_802D67F0(m_colliders[i], &lbl_805019CC[i]);
            }
        }
    }
}

boost::weak_ptr<CharaColliAttack> Body::fn_802D67F0(const boost::shared_ptr<CharaColliBase> &collider,
                                                     const UnkColliderInfo_802D67F0 *info) {
    void *manager = fn_80021B08();
    boost::weak_ptr<CharaColliAttack> attack = fn_800C4374(manager, collider);
    boost::shared_ptr<CharaColliAttack> locked = attack.lock();
    if (locked.get() != 0) {
        if (info->m_damage) {
            fn_80096B64(locked.get(), 1, AttackCallback(boost::bind(&Body::fn_802D626C, this, _1)));
        }
        fn_80054DD0(locked.get(), 1, 1, 1.0f, AttackCallback(boost::bind(&Body::fn_802D6440, this, _1)),
                    AttackCallback(boost::bind(&Body::fn_802D643C, this, _1)));
        locked->m_owner = m_owner;
    }
    return attack;
}

// fn_802D6444: set attack kinds
void Body::fn_802D6444(int hitId) {
    for (int i = 0; i < 8; i++) {
        if (!fn_80053538(reinterpret_cast<AttackCallbackParam *>(&m_attacks[i]))) {
            boost::shared_ptr<CharaColliAttack> attack = m_attacks[i].lock();
            if (hitId == lbl_805019CC[i].m_hitId) {
                attack->m_kind = 4;
            } else {
                attack->m_kind = 1;
            }
        }
    }
}

void Body::fn_802D6440(AttackCallbackParam &param) {}

void Body::fn_802D643C(AttackCallbackParam &param) {}

void Body::fn_802D626C(AttackCallbackParam &param) {
    if (m_owner->m_executer != 0) {
        fn_802D9E4C(m_owner->m_executer, ActionDamage(param.m_damage));
    }
    param.m_result = 1;
    fn_801D2AFC(0, reinterpret_cast<Vec3f *>(param.field_0x8 + (0x18 - 0x8)),
                reinterpret_cast<Vec3f *>(param.field_0x8 + (0x24 - 0x8)), 0x225,
                &reinterpret_cast<UnkCharTime *&>(m_owner->field_0x60)->field_0x4);
    if (!fn_80053538(&param)) {
        boost::shared_ptr<CharaColliAttack> attacker = param.m_attacker.lock();
        boost::shared_ptr<CharInfo> chara = attacker->m_owner.lock();
        if (chara.get() != 0) {
            fn_8020642C(chara, 0x70);
        }
    }
    fn_801D54F4(fn_80053164(), 0x7E3C, m_owner.get(), 0, 1);
}

PartsBase *Body::fn_802D6214(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                             const Mtx34f *parentMatrix) {
    return new Body(parent, owner, parentMatrix);
}

} // namespace Parts
} // namespace Diablon
} // namespace Boss
