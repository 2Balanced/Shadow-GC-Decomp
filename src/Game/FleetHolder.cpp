/* FleetHolder (class name from RTTI): the EggFleet gadget, Eggman's airship fleet (EGGFLEET.BIN):
 * a battleship ("0:BATTLE") with three cannons or the mother ship ("1:MOTHER") with eight, moving
 * back and forth along its axis ("MOVE_LENGHT m", "MOVE_SPEED m/s"). Its EggFleet (class name
 * from RTTI) keeps the ship's model and the EggCannons (class name from the RTTI of their shared_ptr
 * control block); each cannon turns towards the nearest character within "RANGE_R m" and
 * "RANGE_HEIGHT m" and every "FIRE_TIMING s" one of them fires an EggCannonBullet (class name from
 * RTTI), a task flying straight at the character's position until it hits something. The cannons'
 * health lives in the owner's adapter state, an EggFleetData (class name from RTTI), so that it
 * survives the gadget. Also here: Gadget's empty slot 0x14 (0x800CBC1C, which the gadget vtables
 * share) and the label function most parameter tables use (fn_800CBC20).
 *
 * Status: NonMatching, a first draft (wave 48). The unit was cut from the range at 0x800CBC1C
 * (text 0x800CBC1C-0x800D216C, see config/GUPE8P/splits.txt); the functions below follow the
 * disassembly but have not been matched yet. Member and method names are inferred. Definitions
 * are in reverse address order (deferred inlining emits functions last-defined first). */
#define MSL_VECTOR_BACK
#define MSL_VECTOR_AT
#define MSL_VECTOR_ERASE_ONE
#define MSL_ALGORITHM_COPY
#include <algorithm>
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Game/CharInfo.h"
#include "Game/Vector3.h"
#include "Game/CharaColliAttack.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetCollision.h"
#include "Game/GadgetDebris.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetParticle.h"
#include "Game/GadgetSound.h"
#include "Game/GadgetUtil.h"

#include "Game/Mission.h"
#include "Game/SetAdapterState.h"
#include "Game/Vibration.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"
#include <vector>

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;

class FleetHolder;
class EggFleet;
class EggCannon;
class GiMissionTarget;
struct _stMtnPlayWork;


namespace SonicteamUSA {
namespace System {
namespace Collision {
/* The hits of a collision query (class name from the RTTI of its shared_ptr control block). */
class CollisionResultList;
} // namespace Collision
namespace CharaColli {
class CharaColliBase;
}
} // namespace System
} // namespace SonicteamUSA

/* Target (class name from RTTI): a point characters aim at (see Spring.cpp). */
class Target {
  public:
    /* Moves the target to position (name inferred). Inline: this unit emits the copy the game
     * links (0x800CCE38). */
    void fn_800CCE38(const Vec3f *position) {
        AsVector3(m_position) = AsVector3(*position);
    }

    /* 0x00 */ u8 field_0x0[0x8];
    /* 0x08 */ Vec3f m_position;
    /* 0x14 */ u8 field_0x14[0x30 - 0x14];
    /* 0x30 */ u32 m_flags;
};

extern "C" {
/* A 32-bit flag word (see Game/BASwitch.cpp). */
void fn_80014E04(u32 *flags);
void fn_80014E10(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
void fn_800C9930(UnkPlacement_800C9CD0 *owner, SetAdapterState *state);

/* The file queue (see Game/FileQueue.h). */
void fn_8006B474(const char *fileName, int arg1);

/* GadgetModelInfo methods not declared in its header (see Game/ArkCannon.cpp). */
bool fn_80161FC8(GadgetModelInfo *model, int variant, const boost::weak_ptr<CharInfo> &info);
boost::weak_ptr<CharaColliAttack> fn_80161428(GadgetModelInfo *model, int variant);
boost::weak_ptr<CharaColliAttack> fn_80161334(GadgetModelInfo *model, const char *node);
boost::weak_ptr<SonicteamUSA::System::CharaColli::CharaColliBase> fn_80161518(GadgetModelInfo *model,
                                                                             const char *node);
boost::weak_ptr<_stMtnPlayWork> fn_801602B4(GadgetModelInfo *model, int index);
void fn_80161230(GadgetModelInfo *model, int index, int arg2);
void fn_80162790(GadgetModelInfo *model);
void fn_8016271C(GadgetModelInfo *model);
void fn_8016198C(GadgetModelInfo *model, const char *node);
bool fn_801629D8(GadgetModelInfo *model, const char *name, int arg2);
bool fn_80169EF0(Mtx34f *matrix, boost::shared_ptr<GadgetModelInfo> model, int arg2, int id);
void fn_8015FA78(GadgetModelInfo *model, void *(*callback)(void *part, void *data), void *data);
void *fn_80169D00(void *part, void *data);
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
void fn_80096B64(CharaColliAttack *attack, int arg1, const AttackCallback &callback);

/* Particles (see Game/EscapePlane.cpp). */
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_80167010(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_80167448(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);
void fn_80166F88(GadgetParticle::GadgetParticleCtrl *ctrl);

/* Targets and the mission targets (see Game/ArkCannon.cpp and Game/EscapePlane.cpp). */
boost::shared_ptr<Target> fn_801E72DC(int flags);
boost::shared_ptr<Target> fn_801E7128(const boost::weak_ptr<CharInfo> &owner, int flags);
boost::shared_ptr<GiMissionTarget> fn_802B4254(int kind, int arg1, int type);
void fn_802B4498(GiMissionTarget *target, float radius);
void fn_802B4510(GiMissionTarget *target, u8 flag);
void fn_802B44C8(GiMissionTarget *target, const Vec3f *position);

/* Sounds and the rumble (see Game/GadgetSound.h). */
void fn_801D54F4(void *manager, int id, void *source, int arg3, int arg4);
UnkSoundHandle_801D3DC8 fn_801D3EF0(int soundId, EggFleet *owner);
boost::weak_ptr<Vibration::RequestHandle> fn_8034DE74(int arg0, int arg1, float strength);
boost::weak_ptr<Vibration::RequestHandle> fn_8034DF48(int arg0, int arg1);
void *fn_80009548(void);
void fn_8000D664(void *camera, int arg1, float a, float b, float c);

/* The attacker of an attack, and its reward (see Game/ArkCannon.cpp). */
boost::shared_ptr<CharInfo> fn_8015D570(AttackCallbackParam &param);
void fn_8020642C(const boost::shared_ptr<CharInfo> &attacker, int reward);



/* The owner (Game/SetAdapterState.cpp). */
void fn_800C9B04(UnkPlacement_800C9CD0 *owner);

/* The mission (behaviour inferred). */
void *fn_8006D6A8(void);
boost::weak_ptr<Mission::Mission> fn_800740E4(void *manager, int arg1);

/* Debris (see Game/GadgetDebris.h) and the model loader (see Game/BreakObj.cpp). */
void *fn_800122D4(void);
s32 fn_80012700(void *manager, int arg1, const char *fileName);

/* The motion (see Game/MotionSequenceModule.h). */
int fn_80416F28(_stMtnPlayWork *work, int arg1, int arg2, int arg3);

/* Vector and matrix helpers (see Game/ArkCannon.cpp). */
void fn_8040CE04(Vec3f *vector, const Vec3f *value);
float fn_8040CE74(Vec3f *vector);
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);
Vec3f fn_8040CDA8(const Vec3f *vector, float scale);
void fn_8040CFF8(Vec3f *vector, const Vec3f *value);
Vec3f fn_8040CFB8(const Vec3f *a, const Vec3f *b);
float fn_8040F8FC(const Vec3f *a, const Vec3f *b);
Vec3f fn_8040D044(const Vec3f *vector, float angle);
Vec3f fn_8040D0AC(const Vec3f *vector, float angle);
Vec3f fn_8040D118(const Vec3f *vector, float angle);
Mtx34f fn_8040BEF8(const Mtx34f *matrix);
Vec3f fn_8040B618(const Mtx34f *matrix, const Vec3f *point);
Mtx34f fn_8001E044(const Mtx34f *a, const Mtx34f *b);
Mtx34f fn_80049778(const Vec3f *axis, float angle);
void fn_80049690(void *frame, const Mtx34f *matrix);
void fn_800493C4(void *frame, const Mtx34f *matrix);
const float &fn_80070460(const float &value, const float &lowest, const float &highest);
void fn_802E0AA0(const Mtx34f *matrix, const void *colour, float size);
void fn_802E0C60(Vec3f *out, const Vec3f *centre, int arg2, float a, float b);
/* The direction of a vector, and the Euler angles of a direction (behaviour inferred). */
Vec3f fn_8040F760(const Vec3f *vector);
void fn_800576CC(Vec3f *rotation, const Vec3f *direction);
}

/* A 32-bit flag word (struct name unknown; see Game/BASwitch.cpp). */
struct UnkFlags_80014E04 {
    UnkFlags_80014E04() {
        fn_80014E04(&m_bits);
    }
    void Clear() {
        fn_80014E10(&m_bits);
    }
    void Set(int bit) {
        fn_80014E1C(&m_bits, bit);
    }
    void Reset(int bit) {
        fn_8006127C(&m_bits, bit);
    }
    bool Test(int bit) {
        return fn_80014E34(&m_bits, bit);
    }

    u32 m_bits;
};

extern "C" {
/* vector += value (behaviour inferred). */
void fn_8040CFF8(Vec3f *vector, const Vec3f *value);
/* A random number below n (behaviour inferred). */
u32 fn_8040EA90(u32 n);
}

/* fn_8040CD74 called as returning a - b by value (see Game/ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* Calls slot 0x24 of the mission (behaviour inferred). */
inline void CallVirtual24(Mission::Mission *mission, int arg1, int arg2) {
    (*(void (**)(void *, int, int))(*(u8 **)mission + 0x24))(mission, arg1, arg2);
}

/* vector += value through the library's function. */
inline void AddVector(Vec3f &vector, const Vec3f &value) {
    fn_8040CFF8(&vector, &value);
}

/* The game state (struct name unknown; as far as it is used here). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x90];
    /* 0x090 */ u32 m_frame; /* (meaning inferred) */
    /* 0x094 */ u8 field_0x94[0x150 - 0x94];
};
extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* Sets a collider's flags through its slot 0x58 (behaviour inferred). */
inline void CallSetFlags(SonicteamUSA::System::CharaColli::CharaColliBase *colli, u32 flags, int arg2) {
    (*(void (**)(void *, u32, int))(*(u8 **)colli + 0x58))(colli, flags, arg2);
}

/* What a fleet type is made of (struct name unknown; names inferred). */
struct EggFleetType {
    /* 0x00 */ const float &m_health;     /* of each cannon */
    /* 0x04 */ float m_height;            /* of the ship's centre above its placement */
    /* 0x08 */ u32 m_cannonCount;
    /* 0x0C */ const u32 *m_cannonNodes;  /* the model node of each cannon */
    /* 0x10 */ const s32 *m_cannonSmoke;  /* the smoke of each cannon's wreck */
    /* 0x14 */ u8 m_smokes;
    /* 0x18 */ s32 m_smoke;
    /* 0x1C */ s32 m_reward;
    /* 0x20 */ u16 m_sounds[3];
    /* 0x28 */ const Vec3f *m_targetOffset;
    /* 0x2C */ float m_targetRadius;
    /* 0x30 */ s32 m_targetType;
};
SIZE_ASSERT(EggFleetType, 0x34);

/* The cannons' model nodes and their smokes. */
static const u32 s_battleNodes[3] = {0xFDF5C, 0xFDF5D, 0xFDF5E};
static const s32 s_battleSmoke[3] = {1, 2, 3};
static const u32 s_motherNodes[8] = {0xFDF62, 0xFDF63, 0xFDF64, 0xFDF65,
                                     0xFDF66, 0xFDF67, 0xFDF68, 0xFDF69};
static const s32 s_motherSmoke[8] = {1, 2, 3, 4, 5, 6, 7, 8};

/* MSL's std::fabs for floats, which the game calls out of line (as in BlackBullCtrlUnit.cpp). */
namespace std {
float fabs(float x);
}

/* A value. As a call it is not a constant expression, so the constants below are stored by the
 * static initializer, as in retail. */
inline float DynamicFloat(float value) {
    return value;
}

static const float s_battleHeight = DynamicFloat(500.0f);
static const float s_motherHeight = DynamicFloat(1250.0f);
static Vec3f s_battleTarget(0.0f, 200.0f, -600.0f);
static Vec3f s_motherTarget(0.0f, -200.0f, -1400.0f);
static const float s_battleRadius = std::fabs(s_battleTarget.z) + 1000.0f;
static const float s_motherRadius = std::fabs(s_motherTarget.z) + 1000.0f;
static const float s_shotOffset = DynamicFloat(100.0f);
static const float s_shotRadius = DynamicFloat(15.0f);
static const float s_shotSpeed = DynamicFloat(250.0f);
static const float s_shotNear = DynamicFloat(10.0f);
static const float s_shotRange = DynamicFloat(10000.0f);

static EggFleetType s_typeTemplates[2] = {
    {80.0f, s_battleHeight, 3, s_battleNodes, s_battleSmoke, 1, 5, 0x43, {0x7346, 0x7347, 0x7348},
     &s_battleTarget, s_battleRadius, 0},
    {120.0f, s_motherHeight, 8, s_motherNodes, s_motherSmoke, 0, -2, 0x44, {0x7346, 0x7347, 0x7348},
     &s_motherTarget, s_motherRadius, 1},
};
static EggFleetType s_types[2] = {s_typeTemplates[0], s_typeTemplates[1]};

/* The parameters of the owner record. */
struct FleetHolderParams {
    /* 0x00 */ u32 type; /* 0 battleship, 1 mother ship */
    /* 0x04 */ float range;
    /* 0x08 */ float height;
    /* 0x0C */ float moveLength;
    /* 0x10 */ float moveSpeed;
    /* 0x14 */ float fireTiming;
};

/* EggFleetData (class name from RTTI): the owner's adapter state, the health of each cannon. */
class EggFleetData : public SetAdapterState {
  public:
    EggFleetData() {}

    /* 0x04 */ float m_health;
    /* 0x08 */ float m_cannonHealth[8];
};
SIZE_ASSERT(EggFleetData, 0x28);

class FleetHolder : public Gadget {
  public:
    FleetHolder(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~FleetHolder();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    static void Instantiate(UnkPlacement_800C9CD0 *owner);
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    void CreateFleet(UnkPlacement_800C9CD0 *owner);

    static const char *s_taskName;

    /* 0x30 */ boost::shared_ptr<EggFleet> m_fleet;
    /* 0x38 */ FleetHolderParams m_params;
};
SIZE_ASSERT(FleetHolder, 0x50);

class EggFleet {
  public:
    EggFleet(FleetHolder *holder, UnkPlacement_800C9CD0 *owner);
    ~EggFleet();

    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    void Reload();
    void Update(float dt);
    void UpdateMatrix();
    bool IsEnemyInRange();
    void OnAttack(AttackCallbackParam &param);
    void Damage(const boost::shared_ptr<CharInfo> &attacker, float damage);
    void Sink();
    void Wreck();
    void ShowDebug();
    void RemoveCannon(u32 index);
    void AddDeadCannon(u32 index);
    bool IsCannonDead(u32 index);

    /* 0x00 */ EggFleetType *m_type;
    /* 0x04 */ FleetHolder *m_holder;
    /* 0x08 */ UnkPlacement_800C9CD0 *m_owner;
    /* 0x0C */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x14 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x1C */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_smoke;
    /* 0x24 */ boost::shared_ptr<Target> m_target;
    /* 0x2C */ boost::shared_ptr<GiMissionTarget> m_missionTarget;
    /* 0x34 */ s32 m_state; /* 0 waiting, 1 sailing, 2 sunk */
    /* 0x38 */ UnkFlags_80014E04 m_flags;
    /* 0x3C */ float m_travel;
    /* 0x40 */ float m_fireTime;
    /* 0x44 */ float m_hitTime;
    /* 0x48 */ std::vector<boost::shared_ptr<EggCannon> > m_cannons;
    /* 0x54 */ std::vector<u32> m_deadCannons;
    /* 0x60 */ UnkSoundHandle_801D3DC8 m_sound;
};
SIZE_ASSERT(EggFleet, 0x7C);

class EggCannon {
  public:
    EggCannon(u32 index, EggFleet *fleet);
    ~EggCannon();

    void Update(float dt);
    void Reload();
    void Explode();
    void AimBase(boost::shared_ptr<CharInfo> enemy, float dt);
    void AimBarrel(boost::shared_ptr<CharInfo> enemy, float dt);
    void PlaceBase();
    void FindBase();
    void PlaceBarrel();
    void FindBarrel();
    void OnAttack(AttackCallbackParam &param);

    /* 0x00 */ u32 m_index;
    /* 0x04 */ EggFleet *m_fleet;
    /* 0x08 */ UnkFlags_80014E04 m_flags; /* bit 0: fire */
    /* 0x0C */ boost::shared_ptr<GadgetCharInfo> m_baseChara;
    /* 0x14 */ boost::shared_ptr<GadgetCharInfo> m_barrelChara;
    /* 0x1C */ boost::shared_ptr<GadgetModelInfo> m_base;
    /* 0x24 */ boost::shared_ptr<GadgetModelInfo> m_barrel;
    /* 0x2C */ boost::shared_ptr<Target> m_target;
    /* 0x34 */ float m_baseAngle;
    /* 0x38 */ float m_barrelAngle;
    /* 0x3C */ Mtx34f m_baseMatrix;
    /* 0x6C */ Mtx34f m_barrelMatrix;
};
SIZE_ASSERT(EggCannon, 0x9C);

class EggCannonBullet : public Task {
  public:
    EggCannonBullet(Task *parent, const Vec3f &position, const Vec3f &direction, const Vec3f &goal);
    virtual ~EggCannonBullet();
    virtual void Tick(float dt);

    void UpdateMatrix();
    void OnColliDetect(ColliDetectArgs &args);
    void OnAttack(AttackCallbackParam &param);

    static const char *s_taskName;

    /* 0x28 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x30 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x38 */ boost::shared_ptr<Target> m_target;
    /* 0x40 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_smoke;
    /* 0x48 */ s32 m_state; /* 0 flying, 1 flying on, 2 hit */
    /* 0x4C */ Vec3f m_goal;
    /* 0x58 */ Vec3f m_direction;
    /* 0x64 */ float m_distance;
    /* 0x68 */ float m_spin;
    /* 0x6C */ u32 field_0x6C;
};
SIZE_ASSERT(EggCannonBullet, 0x70);

/* The label function most parameter tables use: the label of the row asked for. */
struct UnkLabelQuery_800CBC20 {
    /* 0x0 */ GadgetParamDesc *m_table;
    /* 0x4 */ s32 m_index;
};

const char *EggCannonBullet::s_taskName = "EggCannonBullet";

EggCannonBullet::EggCannonBullet(Task *parent, const Vec3f &position, const Vec3f &direction,
                                 const Vec3f &goal)
    : Task(parent), m_state(0), m_goal(goal), m_direction(direction) {
    m_distance = 0.0f;
    m_spin = 0.0f;
    m_name = s_taskName;
    fn_8040CE74(&m_direction);
    m_chara = fn_8015CD90(0x31, 4);
    fn_800091D0(&m_chara->m_position, &position);
    Vec3f heading = fn_8040F760(&m_direction);
    Vec3f rotation;
    fn_800576CC(&rotation, &heading);
    m_chara->m_rotation.x = rotation.x;
    m_chara->m_rotation.y = rotation.y;
    m_chara->m_rotation.z = rotation.z;
    m_model = fn_8015F800(1, "EGGFLEET.BIN");
    fn_801629D8(m_model.get(), "CannonBullet", 0);
    m_model->fn_80161F08("CannonBulletColli", m_chara);
    fn_800D0B64(&m_model->field_0x4, boost::bind(&EggCannonBullet::OnColliDetect, this, _1));
    boost::shared_ptr<SonicteamUSA::System::CharaColli::CharaColliBase> colli =
        fn_80161518(m_model.get(), "CannonBulletColli").lock();
    if (colli.get() != 0) {
        CallSetFlags(colli.get(), 0x100100, -1);
    }
    boost::shared_ptr<CharaColliAttack> attack = fn_80161334(m_model.get(), "CannonBulletColli").lock();
    if (attack.get() != 0) {
        fn_80096B64(attack.get(), 1, boost::bind(&EggCannonBullet::OnAttack, this, _1));
    }
    m_target = fn_801E7128(m_chara, 0x2800);
    m_target->m_flags |= 1;
    UpdateMatrix();
    m_smoke = fn_80166AF4();
    UnkParticleAttach_80169D00 attach;
    attach.ctrl = m_smoke;
    fn_8015FA78(m_model.get(), fn_80169D00, &attach);
    fn_80167448(m_smoke.get(), -1);
    fn_80167010(m_smoke.get(), -1);
}

EggCannonBullet::~EggCannonBullet() {}

void EggCannonBullet::Tick(float dt) {
    if (m_model.get() != 0) {
        m_model->fn_80162FB0(dt);
    }
}

void EggCannonBullet::OnAttack(AttackCallbackParam &param) {
    param.m_result = 3;
    if (m_state != 2) {
        m_state = 2;
    }
}

void EggCannonBullet::OnColliDetect(ColliDetectArgs &args) {
    if (m_state != 2) {
        m_state = 2;
    }
}

void EggCannonBullet::UpdateMatrix() {
    if (m_model.get() != 0) {
        Mtx34f matrix;
        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara->m_position);
        fn_8040B848(&matrix, m_chara->m_rotation.y);
        fn_8040B884(&matrix, m_chara->m_rotation.x);
        fn_8040B80C(&matrix, m_chara->m_rotation.z);
        m_model->fn_801633DC(&matrix);
    }
    if (m_target.get() != 0) {
        m_target->fn_800CCE38(&m_chara->m_position);
    }
}

EggCannon::EggCannon(u32 index, EggFleet *fleet) : m_index(index), m_fleet(fleet) {
    m_baseAngle = 0.0f;
    m_barrelAngle = 0.0f;
    m_baseChara = fn_8015CD90(0x31, 4);
    m_baseChara->field_0x30 = 1;
    m_barrelChara = fn_8015CD90(0x31, 4);
    m_barrelChara->field_0x30 = 1;
    m_base = fn_8015F800(1, "EGGFLEET.BIN");
    m_barrel = fn_8015F800(1, "EGGFLEET.BIN");
    m_target = fn_801E7128(m_baseChara, 0x2800);
    m_target->m_flags |= 1;
    FindBase();
    PlaceBase();
    FindBarrel();
    PlaceBarrel();
}

EggCannon::~EggCannon() {}

void EggCannon::Update(float dt) {
    boost::shared_ptr<CharInfo> enemy = fn_800A8A7C(fn_80074194(), &m_baseChara->m_position).lock();
    FindBase();
    if (enemy.get() != 0) {
        AimBase(enemy, dt);
    }
    PlaceBase();
    FindBarrel();
    if (enemy.get() != 0) {
        AimBarrel(enemy, dt);
    }
    PlaceBarrel();
    m_base->fn_80162FB0(dt);
    m_barrel->fn_80162FB0(dt);
}

void EggCannon::Reload() {
    FindBase();
    PlaceBase();
    FindBarrel();
    PlaceBarrel();
    m_base->fn_80162EF4();
    m_base->fn_8016108C();
    m_barrel->fn_80162EF4();
    m_barrel->fn_8016108C();
}

void EggCannon::FindBase() {
    if (m_base.get() != 0) {
        u32 node = m_fleet->m_type->m_cannonNodes[m_index];
        fn_80169EF0(&m_baseMatrix, m_fleet->m_model, m_fleet->m_holder->m_params.type, node);
    }
}

void EggCannon::PlaceBase() {
    if (m_base.get() != 0) {
        Mtx34f turn;
        fn_8040C148(&turn, &lbl_805E0720);
        fn_8040B848(&turn, m_baseAngle);
        fn_8040C148(&m_baseMatrix, &(const Mtx34f &)fn_8001E044(&m_baseMatrix, &turn));
        fn_80049690(m_baseChara.get(), &m_baseMatrix);
        fn_800493C4(&m_baseChara->m_rotation, &m_baseMatrix);
        m_base->fn_801633DC(&m_baseMatrix);
    }
}

void EggCannon::AimBase(boost::shared_ptr<CharInfo> enemy, float dt) {
    Mtx34f matrix;
    fn_8040C148(&matrix, &(const Mtx34f &)fn_8040BEF8(&m_baseMatrix));
    Vector3 local(AsVector3(fn_8040B67C(&matrix, &enemy->m_position)));
    Vector3 forward(0.0f, 0.0f, 1.0f);
    local.y = 0.0f;
    fn_8040CE74(AsVec3f(local));
    Vector3 side(AsVector3(fn_8040CFB8(AsVec3f(forward), AsVec3f(local))));
    m_baseAngle = fn_8040F8FC(AsVec3f(forward), AsVec3f(local));
    if (side.y < 0.0f) {
        m_baseAngle = -m_baseAngle;
    }
}

void EggCannon::FindBarrel() {
    if (m_barrel.get() != 0) {
        fn_80169EF0(&m_barrelMatrix, m_base, 2, 0xFDF60);
    }
}

void EggCannon::PlaceBarrel() {
    if (m_barrel.get() != 0) {
        Mtx34f turn;
        fn_8040C148(&turn, &lbl_805E0720);
        fn_8040B884(&turn, m_barrelAngle);
        fn_8040C148(&m_barrelMatrix, &(const Mtx34f &)fn_8001E044(&m_barrelMatrix, &turn));
        fn_80049690(m_barrelChara.get(), &m_barrelMatrix);
        fn_800493C4(&m_barrelChara->m_rotation, &m_barrelMatrix);
        m_barrel->fn_801633DC(&m_barrelMatrix);
    }
    if (m_target.get() != 0) {
        m_target->fn_800CCE38(&m_barrelChara->m_position);
    }
}

/* Degrees to radians. */
inline float DegToRad(float degrees) {
    return (lbl_805FAD38 / 180.0f) * degrees;
}

void EggCannon::AimBarrel(boost::shared_ptr<CharInfo> enemy, float dt) {
    Mtx34f matrix;
    fn_8040C148(&matrix, &(const Mtx34f &)fn_8040BEF8(&m_barrelMatrix));
    Vector3 local(AsVector3(fn_8040B67C(&matrix, &enemy->m_position)));
    Vector3 forward(0.0f, 1.0f, 0.0f);
    local.x = 0.0f;
    fn_8040CE74(AsVec3f(local));
    Vector3 side(AsVector3(fn_8040CFB8(AsVec3f(forward), AsVec3f(local))));
    m_barrelAngle = fn_8040F8FC(AsVec3f(forward), AsVec3f(local));
    m_barrelAngle = fn_80070460(m_barrelAngle, DegToRad(0.0f), DegToRad(60.0f));
}

void EggCannon::Explode() {
    if (!m_fleet->m_flags.Test(1)) {
        if (m_fleet->m_smoke.get() != 0) {
            fn_80167010(m_fleet->m_smoke.get(), m_fleet->m_type->m_cannonSmoke[m_index]);
        }
        fn_8034DF48(8, -2);
    }
    {
        UnkDebrisParam_8015F0B8 debris(boost::shared_ptr<CharInfo>(m_baseChara), 0);
        debris.model = fn_80012700(fn_800122D4(), 1, "CN0402EGGCANONBASEBRK.DFF");
        *(float *)&debris.field_0x38[0x40 - 0x38] = m_baseChara->m_position.y;
        debris.scale = 1.0f;
        ((u8 *)&debris.field_0x48)[2] = 0;
        debris.field_0x54 = 1;
        fn_8015D93C(&debris);
    }
    {
        UnkDebrisParam_8015F0B8 debris(boost::shared_ptr<CharInfo>(m_barrelChara), 0);
        debris.model = fn_80012700(fn_800122D4(), 1, "CN0402EGGCANONBRLBRK.DFF");
        *(float *)&debris.field_0x38[0x40 - 0x38] = m_baseChara->m_position.y;
        debris.scale = 1.0f;
        ((u8 *)&debris.field_0x48)[2] = 0;
        debris.field_0x54 = 1;
        fn_8015D93C(&debris);
    }
}

void EggCannon::OnAttack(AttackCallbackParam &param) {
    EggFleetData *data = dynamic_cast<EggFleetData *>(m_fleet->m_owner->m_adapterState);
    data->m_cannonHealth[m_index] -= param.m_damage;
    param.m_result = 1;
    if (data->m_cannonHealth[m_index] < 0.0001f) {
        if (!m_fleet->IsCannonDead(m_index)) {
            m_fleet->Damage(fn_8015D570(param), 12.0f);
            m_fleet->AddDeadCannon(m_index);
        }
        param.m_result = 3;
    }
}

EggFleet::EggFleet(FleetHolder *holder, UnkPlacement_800C9CD0 *owner)
    : m_holder(holder), m_owner(owner), m_state(0) {
    m_travel = 0.0f;
    m_hitTime = 0.0f;
    m_type = &s_types[m_holder->m_params.type];
    m_chara = fn_8015CD90(0x30, 4);
    m_chara->field_0x30 = 1;
    ReadPlacement(owner);
    if (owner->m_adapterState == 0) {
        EggFleetData *data = new EggFleetData;
        fn_800C9930(owner, data);
        data->m_health = m_type->m_health;
        for (u32 i = 0; i < m_type->m_cannonCount; i++) {
            data->m_cannonHealth[i] = 4.0f;
        }
    }
    m_model = fn_8015F800(1, "EGGFLEET.BIN");
    m_model->fn_80162A68(m_holder->m_params.type, 0);
    fn_80161FC8(m_model.get(), m_holder->m_params.type, m_chara);
    boost::shared_ptr<CharaColliAttack> collision =
        fn_80161428(m_model.get(), m_holder->m_params.type).lock();
    if (collision.get() != 0) {
        collision->field_0x54 = 0;
        collision->field_0x55 = 1;
        collision->m_attackCallback = AttackCallback(boost::bind(&EggFleet::OnAttack, this, _1));
    }
    m_target = fn_801E72DC(0x800);
    m_target->m_flags |= 1;
    m_missionTarget = fn_802B4254(0, 0, m_type->m_targetType);
    fn_802B4498(m_missionTarget.get(), m_type->m_targetRadius);
    fn_802B4510(m_missionTarget.get(), 1);
    UpdateMatrix();
    m_smoke = fn_80166AF4();
    {
        UnkParticleAttach_80169D00 attach;
        attach.ctrl = m_smoke;
        fn_8015FA78(m_model.get(), fn_80169D00, &attach);
        if (m_type->m_smokes) {
            fn_80167010(m_smoke.get(), m_type->m_smoke);
        }
    }
    m_cannons.clear();
    m_deadCannons.clear();
    m_cannons.reserve(m_type->m_cannonCount);
    m_deadCannons.reserve(m_type->m_cannonCount);
    for (u32 i = 0; i < m_type->m_cannonCount; i++) {
        m_cannons.push_back(boost::shared_ptr<EggCannon>(new EggCannon(i, this)));
    }
}

EggFleet::~EggFleet() {
    m_sound.fn_801D455C();
}

#pragma opt_propagation off
void EggFleet::Update(float dt) {
    if (!m_deadCannons.empty()) {
        for (std::vector<u32>::iterator it = m_deadCannons.begin(); it != m_deadCannons.end(); ++it) {
            RemoveCannon(*it);
        }
        m_deadCannons.clear();
    }
    switch (m_state) {
    case 0:
        if (m_flags.Test(0)) {
            m_sound = fn_801D3EF0(m_type->m_sounds[0], this);
            m_fireTime = m_holder->m_params.fireTiming;
            m_state = 1;
            m_flags.Reset(0);
        }
        break;
    case 1:
        if (m_flags.Test(1)) {
            Sink();
            Wreck();
            m_flags.Reset(1);
        }
        break;
    case 2:
        if (m_flags.Test(2)) {
            m_smoke = fn_80166AF4();
            UnkParticleAttach_80169D00 attach;
            attach.ctrl = m_smoke;
            fn_8015FA78(m_model.get(), fn_80169D00, &attach);
            fn_80167448(m_smoke.get(), -1);
            fn_80167010(m_smoke.get(), -1);
            m_flags.Reset(2);
        }
        break;
    }
    switch (m_state) {
    case 0:
        if (IsEnemyInRange()) {
            m_flags.Set(0);
        }
        break;
    case 1:
        if (m_travel < m_holder->m_params.moveLength) {
            Vec3f step(0.0f, 0.0f, 1.0f);
            float distance = dt * m_holder->m_params.moveSpeed;
            m_travel += distance;
            if (m_travel > m_holder->m_params.moveLength) {
                float over = m_travel - m_holder->m_params.moveLength;
                m_travel = m_holder->m_params.moveLength;
                distance -= over;
            }
            fn_800091D0(&step, &(const Vec3f &)fn_8040D044(&step, m_chara->m_rotation.z));
            fn_800091D0(&step, &(const Vec3f &)fn_8040D118(&step, m_chara->m_rotation.x));
            fn_800091D0(&step, &(const Vec3f &)fn_8040D0AC(&step, m_chara->m_rotation.y));
            fn_8040CE38(&step, distance);
            AddVector(m_chara->m_position, step);
        }
        if (!m_cannons.empty()) {
            m_fireTime -= dt;
            if (m_fireTime < 0.0f) {
                u32 index = fn_8040EA90(m_cannons.size());
                fn_80014E1C(&m_cannons.at(index)->m_flags.m_bits, 0);
                m_fireTime = m_holder->m_params.fireTiming;
            }
        }
        break;
    case 2:
        if (m_holder->m_params.type == 0) {
            boost::shared_ptr<_stMtnPlayWork> work = fn_801602B4(m_model.get(), 0).lock();
            if (work.get() != 0 && fn_80416F28(work.get(), 0, 3, 1) != 0) {
                m_holder->m_flags |= 1;
            }
        }
        break;
    }
    UpdateMatrix();
    m_model->fn_80162FB0(dt);
    if (m_smoke.get() != 0) {
        fn_8016761C(m_smoke.get(), dt);
    }
    if (m_flags.Test(3)) {
        m_hitTime -= dt;
        if (m_hitTime < 0.0f) {
            fn_8016271C(m_model.get());
            m_flags.Set(4);
            m_flags.Reset(3);
        } else if (lbl_8057D6A0.m_frame & 2) {
            fn_80162790(m_model.get());
        } else {
            fn_8016271C(m_model.get());
        }
    } else {
        m_flags.Reset(4);
    }
    for (boost::shared_ptr<EggCannon> *it = m_cannons.begin(); it != m_cannons.end(); ++it) {
        (*it)->Update(dt);
    }
}
#pragma opt_propagation reset

void EggFleet::Reload() {
    ReadPlacement(m_owner);
    UpdateMatrix();
    m_model->fn_80162EF4();
    m_model->fn_8016108C();
    ShowDebug();
    for (boost::shared_ptr<EggCannon> *it = m_cannons.begin(); it != m_cannons.end(); ++it) {
        (*it)->Reload();
    }
}

void EggFleet::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    m_state = 0;
    m_travel = 0.0f;
}

/* Moves the sound to position (declared in Game/GadgetSound.h). */
extern "C" inline void fn_800CCE14(UnkSoundHandle_801D3DC8 *sound, const Vec3f *position) {
    AsVector3(sound->m_position) = AsVector3(*position);
}

void EggFleet::UpdateMatrix() {
    Vector3 position(AsVector3(m_chara->m_position));
    position.z -= m_type->m_height;
    Mtx34f matrix;
    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_chara->m_position);
    fn_8040B80C(&matrix, m_chara->m_rotation.z);
    fn_8040B884(&matrix, m_chara->m_rotation.x);
    fn_8040B848(&matrix, m_chara->m_rotation.y);
    if (m_model.get() != 0) {
        m_model->fn_801633DC(&matrix);
    }
    if (m_target.get() != 0) {
        m_target->fn_800CCE38(AsVec3f(position));
    }
    if (m_missionTarget.get() != 0) {
        Vector3 offset(AsVector3(fn_8040B618(&matrix, m_type->m_targetOffset)));
        const Vec3f &at = fn_8040CDD0(AsVec3f(offset), &m_chara->m_position);
        fn_802B44C8(m_missionTarget.get(), &at);
    }
    if (m_sound.m_id != 0) {
        fn_800CCE14(&m_sound, AsVec3f(position));
    }
}

bool EggFleet::IsEnemyInRange() {
    boost::shared_ptr<CharInfo> enemy = fn_800A8A7C(fn_80074194(), &m_chara->m_position).lock();
    if (enemy.get() == 0) {
        return false;
    }
    Vector3 here(AsVector3(m_chara->m_position));
    Vector3 there(AsVector3(enemy->m_position));
    here.y = 0.0f;
    there.y = 0.0f;
    Vector3 offset(AsVector3(((VectorSubtractFn)fn_8040CD74)(AsVec3f(there), AsVec3f(here))));
    if (fn_8040CF50(AsVec3f(offset)) > m_holder->m_params.range) {
        return false;
    }
    if (enemy->m_position.y - m_chara->m_position.y > m_holder->m_params.height) {
        return false;
    }
    return true;
}

void EggFleet::Damage(const boost::shared_ptr<CharInfo> &attacker, float damage) {
    if (!m_flags.Test(1) && m_state != 2) {
        EggFleetData *data = dynamic_cast<EggFleetData *>(m_owner->m_adapterState);
        data->m_health -= damage;
        if (data->m_health < 0.0001f) {
            m_flags.Set(1);
            m_flags.Reset(3);
            if (attacker.get() != 0) {
                fn_8020642C(attacker, m_type->m_reward);
            }
        } else {
            m_flags.Set(3);
            m_hitTime = 0.5f;
        }
    }
}

void EggFleet::OnAttack(AttackCallbackParam &param) {
    param.m_result = 1;
    Damage(fn_8015D570(param), param.m_damage);
    if (m_flags.Test(1)) {
        param.m_result = 3;
    }
}

void EggFleet::Sink() {
    m_sound.fn_801D455C();
    Vector3 position(AsVector3(m_chara->m_position));
    position.z -= m_type->m_height;
    fn_801D54F4(fn_80053164(), m_type->m_sounds[2], &position, 0, 1);
    for (boost::shared_ptr<EggCannon> *it = m_cannons.begin(); it != m_cannons.end(); ++it) {
        (*it)->Explode();
    }
    m_cannons.clear();
    fn_8000D664(fn_80009548(), 0, 2.0f, 1.0f, 20.0f);
    fn_8034DE74(7, -2, 2.0f);
    fn_800C9B04(m_owner);
    {
        boost::shared_ptr<Mission::Mission> mission = fn_800740E4(fn_8006D6A8(), 0).lock();
        Mission::Mission *target = mission.get();
        if (target != 0) {
            target->AddCount(1, 0);
        }
    }
    m_missionTarget.reset();
    m_state = 2;
}

void EggFleet::Wreck() {
    if (m_holder->m_params.type == 0) {
        m_smoke.reset();
        m_model->fn_80162804();
        m_model->fn_80162A68(5, 0);
        m_model->fn_80160C28(0);
        m_model->fn_80160B18(0);
        UpdateMatrix();
        m_flags.Set(2);
        fn_80161230(m_model.get(), m_holder->m_params.type, -1);
    } else {
        fn_80162790(m_model.get());
        fn_80161230(m_model.get(), m_holder->m_params.type, -1);
        m_smoke.reset();
        m_smoke = fn_80166AF4();
        {
            UnkParticleAttach_80169D00 attach;
            attach.ctrl = m_smoke;
            fn_8015FA78(m_model.get(), fn_80169D00, &attach);
        }
        fn_80167448(m_smoke.get(), 9);
    }
    m_target.reset();
}

bool EggFleet::IsCannonDead(u32 index) {
    if (!m_deadCannons.empty()) {
        for (std::vector<u32>::iterator it = m_deadCannons.begin(); it != m_deadCannons.end(); ++it) {
            if (*it == index) {
                return true;
            }
        }
    }
    return false;
}

void EggFleet::AddDeadCannon(u32 index) {
    m_deadCannons.push_back(index);
}

void EggFleet::RemoveCannon(u32 index) {
    for (boost::shared_ptr<EggCannon> *it = m_cannons.begin(); it != m_cannons.end(); ++it) {
        if (index == (*it)->m_index) {
            (*it)->Explode();
            m_cannons.erase(it);
            return;
        }
    }
}

void EggFleet::ShowDebug() {
    Vec3f position;
    Vec3f rotation(0.0f, 0.0f, 0.0f);
    fn_800C9F14(m_owner, &position);
    fn_800C9ED4(m_owner, &rotation);
}

FleetHolder::FleetHolder(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = s_taskName;
    ReadPlacement(owner);
}

FleetHolder::~FleetHolder() {}

extern "C" void fn_800CC030(void) {
    fn_8006B474("EGGFLEET.BIN", 1);
}

extern "C" void fn_800CC02C(void) {}

void FleetHolder::Instantiate(UnkPlacement_800C9CD0 *owner) {
    FleetHolder *holder = new FleetHolder(fn_801EB304(fn_8001C4F8(), 11), owner);
    holder->CreateFleet(owner);
}

void FleetHolder::CreateFleet(UnkPlacement_800C9CD0 *owner) {
    m_fleet = boost::shared_ptr<EggFleet>(new EggFleet(this, owner));
}

void FleetHolder::Behave(float dt) {
    if (m_fleet) {
        m_fleet->Update(dt);
    }
}

void FleetHolder::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    FleetHolderParams params = m_params;
    ReadPlacement(owner);
    if (params.type != m_params.type) {
        CreateFleet(owner);
    }
    m_fleet->Reload();
}

void FleetHolder::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_params.range = 10.0f * m_params.range;
    m_params.height = 0.5f * (10.0f * m_params.height);
    m_params.moveLength = 10.0f * m_params.moveLength;
    m_params.moveSpeed = 10.0f * m_params.moveSpeed;
}

const char *FleetHolder::s_taskName = "FleetHolder";

extern "C" const char *fn_800CBC20(UnkLabelQuery_800CBC20 *query) {
    return query->m_table[query->m_index].label;
}

void Gadget::fn_800CBC1C() {}

/* The parameter table and the type record. */
GadgetParamDesc lbl_80522D78[] = {
    {2, "0:BATTLE 1:MOTHER", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {4, "RANGE_R m", 0, 0, 0, 100.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "RANGE_HEIGHT m", 0, 0, 0, 50.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "MOVE_LENGHT m", 0, 0, 0, 0.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "MOVE_SPEED m/s", 0, 0, 0, 2.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "FIRE_TIMING s", 0, 0, 0, 20.0f, 0.1f, 65536.0f, fn_800CBC20, 0},
    {0, 0, 0, 0, 0, 0.0f, 0.0f, 0.0f, 0, 0},
};

GadgetClassDesc lbl_80522E90 = {
    "EggFleet", fn_800CC030, fn_800CC02C, FleetHolder::Instantiate, 0, 0, 0x1069, 1, 0, 0x1E, lbl_80522D78,
};
