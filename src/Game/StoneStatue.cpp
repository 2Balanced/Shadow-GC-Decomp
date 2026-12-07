/* StoneStatue (class name from RTTI): the STONE_STATUE gadget, a statue (STONESTATUE.BIN, "MIRROR"
 * picks one of two looks) with a cylinder of "RANGE_RADIUS" by "RANGE_HEIGHT" around it. While
 * "ACTIVE", it wakes up with a sound when the nearest character enters the cylinder and from then
 * on turns towards that character, playing a grinding sound while it turns. Attacks wear down a
 * health kept in a StoneStatueSetState by the owner record; when it is gone the attacker is
 * rewarded and the statue breaks into debris, dropping a weapon if it was active. File name from
 * the class. Names marked "(name inferred)" are not original. Definitions are in reverse address
 * order (deferred inlining emits functions last-defined first).
 *
 * Matching since wave 48 (pi through Game/MathConstants.h; DrawRange's rotation a temporary bound to
 * a const reference; the yaw copied through an inline helper, as in Coaster.cpp). */
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliAttack.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetParticle.h"
#include "Game/GadgetSound.h"
#include "Game/MathConstants.h"
#include "Game/SetAdapterState.h"
#include "Game/Vector3.h"
#include "Game/FileQueue.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;
using SonicteamUSA::System::CharaColli::CharaColliBase;

/* Target (class name from RTTI): a point other objects can aim at (see Spring.cpp). */
class Target {
  public:
    /* Moves the target to position (name inferred). */
    void fn_800CCE38(const Vec3f *position);

    /* Sets bit 0 of the flags: other objects aim at it (name and meaning inferred). */
    void TurnOn() {
        m_flags |= 1;
    }

    /* 0x00 */ u8 field_0x0[0x30];
    /* 0x30 */ u32 m_flags;
};

/* The parameters of a debris spawn (layout as in BombingWall.cpp). */
struct UnkDebrisParam_8015F0B8 {
    UnkDebrisParam_8015F0B8(const boost::shared_ptr<CharInfo> &info, int index);

    /* 0x00 */ u8 field_0x0[0x34];
    /* 0x34 */ float scale;
    /* 0x38 */ u8 field_0x38[0x40 - 0x38];
    /* 0x40 */ float field_0x40;
    /* 0x44 */ s32 model;
    /* 0x48 */ u8 field_0x48[0x4A - 0x48];
    /* 0x4A */ u8 field_0x4A;
    /* 0x4B */ u8 field_0x4B;
    /* 0x4C */ s32 field_0x4C;
    /* 0x50 */ u8 field_0x50[0x54 - 0x50];
    /* 0x54 */ u8 field_0x54;
    /* 0x55 */ u8 field_0x55[0x5C - 0x55];
};
SIZE_ASSERT(UnkDebrisParam_8015F0B8, 0x5C);

class UnkColliderManager_80021B08;

extern "C" {
/* The character info of a new gadget, and the sound manager (see GadgetUtil.h). */
boost::shared_ptr<GadgetCharInfo> fn_8015CD90(int arg0, int arg1);
void *fn_80053164(void);
/* Loads a gadget model, and the model's helpers (see CandleStick.cpp and ContainerUnbreak.cpp). */
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
bool fn_80161FC8(GadgetModelInfo *model, int variant, const boost::weak_ptr<CharInfo> &info);
int fn_801625D8(GadgetModelInfo *model, int index, int animated);
/* The collision of a model part, and the attack of a collision (see GadgetModelInfo.cpp and
 * ArkLaser.cpp). */
boost::weak_ptr<CharaColliBase> fn_80161614(GadgetModelInfo *model, int id);
UnkColliderManager_80021B08 *fn_80021B08(void);
boost::weak_ptr<CharaColliAttack> fn_800C4374(UnkColliderManager_80021B08 *manager,
                                              boost::shared_ptr<CharaColliBase> collider);
/* Creates a Target for owner (see ArkCannon.cpp). */
boost::shared_ptr<Target> fn_801E7128(const boost::weak_ptr<CharInfo> &owner, int flags);
/* Whether the task may be destroyed now (behaviour inferred; see DiablonPartsHPGauge.cpp), the
 * attacker of an attack and its reward (see DefenseShield.cpp). */
bool fn_8004EAC0(Task *task);
boost::shared_ptr<CharInfo> fn_8015D570(AttackCallbackParam &param);
void fn_8020642C(const boost::shared_ptr<CharInfo> &attacker, int reward);
/* The file loader, and a file of it (see BreakObj.cpp). */
void *fn_800122D4(void);
s32 fn_80012700(void *manager, int arg1, const char *fileName);
/* Drops weapon at position (see SetWeapon.cpp). */
/* Launches the debris described by param (behaviour inferred). */
void fn_8015D93C(UnkDebrisParam_8015F0B8 *param);
void fn_8011E938(int weapon, const Vec3f *position, Vec3f *rotation);
/* Takes the gadget out of its owner record for good (behaviour inferred; see BreakObj.cpp). */
void fn_800C9B34(UnkPlacement_800C9CD0 *owner);
/* Plays sound id at the character info, and starts a looping sound (see CandleStick.cpp). */
void fn_801D54F4(void *manager, int id, GadgetCharInfo *charInfo, int arg3, int arg4);
UnkSoundHandle_801D3DC8 fn_801D3E58(int soundId, GadgetCharInfo *charInfo, void *owner);
/* Particle controller helpers (see DefenseShield.cpp). */
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_80167010(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);
void fn_8015FA78(GadgetModelInfo *model, void *(*callback)(void *part, void *data), void *data);
void *fn_80169D00(void *part, void *data);
/* The nearest character to a position (see ArkCannon.cpp). */
boost::weak_ptr<CharInfo> fn_800A8A7C(UnkCharaList_80074194 *list, const Vec3f *position);
/* Vector helpers (see ArkCannon.cpp): normalising, a vector turned about the vertical axis, the
 * cross product and the angle between two vectors. */
float fn_8040CE74(Vector3 *v);
Vector3 fn_8040D0AC(const Vector3 *v, float angle);
Vector3 fn_8040CFB8(const Vector3 *a, const Vector3 *b);
float fn_8040F8FC(const Vector3 *a, const Vector3 *b);
/* Whether |value| is below a small tolerance (see CandleStick.cpp). */
bool fn_8000B044(float value);
/* Draws a debug cylinder (see ArkLaser.cpp). */
void fn_802E0C60(const Vec3f *center, const Vector3 &rotation, int axis, float halfHeight, float radius);
}

/* a - b by value (fn_8040CD74 called as returning its result; see Game/AttackObject.cpp). */
inline Vector3 operator-(const Vector3 &a, const Vector3 &b) {
    return ((Vector3 (*)(const Vector3 *, const Vector3 *))fn_8040CD74)(&a, &b);
}

namespace std {
float fabs(float x);
}

/* A value (name inferred). As a call it is not a constant expression, so the offset below is
 * stored by a static initializer, as in retail (as in VehicleArrow.cpp). */
inline float DynamicFloat(float value) {
    return value;
}

/* Degrees to radians (name inferred; as in Coaster.cpp). */
inline float fn_8000AB90(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* How far below the statue's position its range starts (name inferred). */
// lbl_805EE824: range offset
static float lbl_805EE824 = DynamicFloat(50.0f);

/* The debris model of each look. */
// lbl_805E5058: debris files
static const char *lbl_805E5058[2] = {"CN0000STONESTATUEBRK.DFF", "CN0000STONESTATUEBRK.DFF"};

/* StoneStatueSetState (class name from RTTI): the statue's health, kept by the owner record
 * (member name inferred). */
class StoneStatueSetState : public SetAdapterState {
  public:
    /* 0x4 */ float m_health;
};
SIZE_ASSERT(StoneStatueSetState, 0x8);

/* The parameters the owner supplies (names from the parameter table). */
struct StoneStatueParams {
    /* 0x0 */ u32 active;
    /* 0x4 */ u32 mirror;
    /* 0x8 */ float radius; /* RANGE_RADIUS, in units of 10 once read */
    /* 0xC */ float height; /* RANGE_HEIGHT, likewise */
};

class StoneStatue : public Gadget {
  public:
    StoneStatue(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~StoneStatue();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Method names are inferred. */
    /* Copies the owner's position, rotation and parameters, and restores the health. */
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    /* Places the model and the target. */
    void RebuildTransform();
    /* Whether the nearest character is inside the range. */
    bool IsCharacterInRange();
    /* Turns towards the nearest character. */
    void fn_800DC690(float dt);
    /* The attack callback of the model's collision. */
    void OnAttack(AttackCallbackParam &param);
    /* Breaks the statue into debris and ends it. */
    void Break();
    /* Draws the range. */
    void DrawRange();

    static const char *s_taskName;

    /* Member names are inferred. */
    /* 0x30 */ bool m_awake;
    /* 0x34 */ StoneStatueParams m_params;
    /* 0x44 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x4C */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x54 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_particle;
    /* 0x5C */ UnkSoundHandle_801D3DC8 m_sound;
    /* 0x78 */ boost::weak_ptr<CharaColliAttack> m_attack;
    /* 0x80 */ boost::shared_ptr<Target> m_target;
};
SIZE_ASSERT(StoneStatue, 0x88);

const char *StoneStatue::s_taskName = "StoneStatue";

extern "C" void fn_800DD604(void) {
    fn_8006B474("STONESTATUE.BIN", 1);
}

extern "C" void fn_800DD600(void) {}

void StoneStatue::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new StoneStatue(fn_801EB304(fn_8001C4F8(), 11), owner);
}

StoneStatue::StoneStatue(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner), m_awake(false) {
    m_name = s_taskName;
    m_chara = fn_8015CD90(0x2F, 4);
    m_chara->field_0x30 = 1;
    if (owner->m_adapterState == 0) {
        fn_800C9930(owner, new StoneStatueSetState);
    }
    ReadPlacement(owner);
    m_model = fn_8015F800(1, "STONESTATUE.BIN");
    m_model->fn_80162A68(m_params.mirror, 0);
    fn_80161FC8(m_model.get(), 0, m_chara);
    {
        boost::weak_ptr<CharaColliBase> collider = fn_80161614(m_model.get(), 0);
        m_attack = fn_800C4374(fn_80021B08(), collider.lock());
        boost::shared_ptr<CharaColliAttack> attack = m_attack.lock();
        if (attack.get() != 0) {
            attack->field_0x54 = 0;
            attack->field_0x55 = 1;
            attack->m_attackCallback = AttackCallback(boost::bind(&StoneStatue::OnAttack, this, _1));
        }
    }
    m_target = fn_801E7128(m_chara, 0x2400);
    m_target->TurnOn();
    RebuildTransform();
    m_particle = fn_80166AF4();
    {
        UnkParticleAttach_80169D00 attach;
        attach.ctrl = m_particle;
        fn_8015FA78(m_model.get(), fn_80169D00, &attach);
        fn_80167010(m_particle.get(), -1);
    }
}

StoneStatue::~StoneStatue() {
    m_sound.fn_801D455C();
}

/* Copies the yaw of a rotation (name inferred; as in Coaster.cpp). An inline function in the
 * original: retail calls the smart pointer's operator-> out of line before it. */
inline void GetYaw(float *yaw, const Vec3f &rotation) {
    *yaw = rotation.y;
}

/* Whether two angles are about the same (name inferred). */
// fn_800DCCA4: is same angle
static bool fn_800DCCA4(float a, float b) {
    return fn_8000B044(a - b);
}

void StoneStatue::Behave(float dt) {
    if (m_params.active != 0) {
        if (!m_awake && IsCharacterInRange()) {
            fn_801D54F4(fn_80053164(), 0x7336, m_chara.get(), 0, 1);
            m_awake = true;
        }
        if (m_awake) {
            float before;
            GetYaw(&before, m_chara->m_rotation);
            fn_800DC690(dt);
            if (fn_800DCCA4(before, m_chara->m_rotation.y)) {
                m_sound.fn_801D455C();
            } else if (m_sound.m_id == 0) {
                m_sound = fn_801D3E58(0x7337, m_chara.get(), this);
            }
        }
    }
    RebuildTransform();
    m_model->fn_80162FB0(dt);
    if (m_particle.get() != 0) {
        fn_8016761C(m_particle.get(), dt);
    }
}

void StoneStatue::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    StoneStatueParams previous = m_params;
    ReadPlacement(owner);
    if (m_params.mirror != previous.mirror) {
        fn_801625D8(m_model.get(), m_params.mirror, 0);
    }
    RebuildTransform();
    m_model->fn_80162EF4();
    m_model->fn_8016108C();
    DrawRange();
}

void StoneStatue::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_params.radius = 10.0f * m_params.radius;
    m_params.height = 10.0f * m_params.height;
    m_awake = false;
    StoneStatueSetState *state = dynamic_cast<StoneStatueSetState *>(m_owner->m_adapterState);
    state->m_health = 2.0f;
}

void StoneStatue::RebuildTransform() {
    if (m_model.get() != 0) {
        Mtx34f matrix;

        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara->m_position);
        fn_8040B848(&matrix, m_chara->m_rotation.y);
        m_model->fn_801633DC(&matrix);
    }
    if (m_target.get() != 0) {
        m_target->fn_800CCE38(&m_chara->m_position);
    }
}

bool StoneStatue::IsCharacterInRange() {
    boost::shared_ptr<CharInfo> chara = fn_800A8A7C(fn_80074194(), &m_chara->m_position).lock();
    if (chara.get() == 0) {
        return false;
    }
    Vector3 self = AsVector3(m_chara->m_position);
    Vector3 other = AsVector3(chara->m_position);
    self.y = 0.0f;
    other.y = 0.0f;
    Vector3 offset = other - self;
    if (fn_8040CF50(AsVec3f(offset)) > m_params.radius) {
        return false;
    }
    float height = chara->m_position.y - (m_chara->m_position.y - lbl_805EE824);
    if (height < 0.0f || height > m_params.height) {
        return false;
    }
    return true;
}

// fn_800DC690: turn to character
void StoneStatue::fn_800DC690(float dt) {
    boost::shared_ptr<CharInfo> chara = fn_800A8A7C(fn_80074194(), &m_chara->m_position).lock();
    if (chara.get() != 0) {
        Vector3 self = AsVector3(m_chara->m_position);
        Vector3 other = AsVector3(chara->m_position);
        self.y = 0.0f;
        other.y = 0.0f;
        Vector3 offset = other - self;
        Vector3 forward(0.0f, 0.0f, 1.0f);
        forward = fn_8040D0AC(&forward, m_chara->m_rotation.y);
        fn_8040CE74(&offset);
        Vector3 side = fn_8040CFB8(&offset, &forward);
        float angle = fn_8040F8FC(&offset, &forward);
        float step = dt * fn_8000AB90(40.0f);
        if (std::fabs(angle) < fn_8000AB90(5.0f)) {
            return;
        }
        if (std::fabs(angle) < step) {
            m_chara->m_rotation.y += angle;
        } else if (side.y > 0.0f) {
            m_chara->m_rotation.y -= step;
        } else {
            m_chara->m_rotation.y += step;
        }
    }
}

void StoneStatue::OnAttack(AttackCallbackParam &param) {
    StoneStatueSetState *state = dynamic_cast<StoneStatueSetState *>(m_owner->m_adapterState);
    state->m_health -= param.m_damage;
    if (state->m_health < 0.0001f) {
        if (fn_8004EAC0(this)) {
            {
                boost::shared_ptr<CharInfo> attacker = fn_8015D570(param);
                if (attacker.get() != 0) {
                    fn_8020642C(attacker, 0x41);
                }
            }
            Break();
        }
        param.m_result = 3;
    } else {
        param.m_result = 1;
    }
}

void StoneStatue::Break() {
    fn_801D54F4(fn_80053164(), 0x7335, m_chara.get(), 0, 1);
    UnkDebrisParam_8015F0B8 debris(m_chara, 0);
    debris.model = fn_80012700(fn_800122D4(), 1, lbl_805E5058[m_params.mirror]);
    debris.field_0x40 = m_chara->m_position.y;
    debris.scale = 1.0f;
    debris.field_0x4A = 0;
    debris.field_0x54 = 1;
    fn_8015D93C(&debris);
    if (m_params.active != 0) {
        fn_8011E938(0x1F, &m_chara->m_position, &m_chara->m_rotation);
    }
    fn_800C9B34(m_owner);
    m_flags |= 1;
}

void StoneStatue::DrawRange() {
    Vector3 center = AsVector3(m_chara->m_position);
    center.y -= lbl_805EE824;
    float halfHeight = 0.5f * m_params.height;
    center.y += halfHeight;
    fn_802E0C60(AsVec3f(center), Vector3(0.5f * lbl_805FAD38, 0.0f, 0.0f), 0, halfHeight, m_params.radius);
}

static GadgetParamDesc lbl_80523B18[] = {
    {2, "ACTIVE 0:off 1:On", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {2, "MIRROR 0:off 1:On", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {4, "RANGE_RADIUS m", 0, 0, 0, 10.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "RANGE_HEIGHT m", 0, 0, 0, 6.5f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_80523BE0 = {
    "STONE_STATUE", fn_800DD604, fn_800DD600, StoneStatue::Instantiate, 0, 0, 0x838, 1, 0, 10,
    lbl_80523B18,
};
