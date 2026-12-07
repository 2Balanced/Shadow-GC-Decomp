/* PoleHolder (class name from RTTI): the STONE_POLE gadget, a stone pole (STONEPOLE.BIN) that falls
 * over when a player comes within "RANGE_R m" and "RANGE_HEIGHT m" of it or when it is attacked.
 * The pole is a StonePole (class name from RTTI) of one of three kinds ("0:FLAT 1:SLOPE 2:AIR":
 * StonePoleFlat, StonePoleSlope, StonePoleAir) and carries five stones (FallingStone; "STEP_2..6
 * 0:SOFT 1:HARD": FallingStoneSoft, FallingStoneHard) that follow the pole's motion while it falls
 * and roll away "ROLLING_DISTANCE m" at "ROLLING_SPD m/sec" when it has fallen. Soft stones break
 * when the pole lands; hard ones can be attacked. File name from the gadget class. Names marked
 * "(name inferred)" are not original; member names are inferred. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first).
 *
 * Matching (wave 50). The five-step loops of StonePole::CreateStones and Update count with an int
 * against the array's element count (an unsigned long): the test is then on the counter converted
 * to unsigned, which GC/2.7 does not treat as a counted loop, so it keeps retail's `b` to the test
 * (and CreateStones' index argument comes from that conversion, hence `mr r6,r30` in the test block);
 * a u32 counter, or an int counter tested as unsigned int, drop the branch (`(u32)i < 5` and
 * `i < 5ul` keep it too; probes/Game_PoleHolder_W50f.py, W50g.py). The subclasses of
 * StonePole, their node tables and directions are defined just ahead of their members, after
 * StonePole's own code: the tables then follow the boost::bind type names in .rodata, as in retail.
 * FallingStone::OnRollEnd is inline in the class (it comes out among StonePoleFlat::OnLanded's
 * instances, before list::begin). An unused out-of-line test pools 0.0001f where retail has it
 * (see IsDestroyedOutOfLine). */
#define MSL_LIST_ACCESSORS
#define MSL_NEW_INLINE_BAD_ALLOC
#define PTRVECTOR_ULONG
#include <list>

#include <boost/bind.hpp>
#include <boost/function.hpp>
#include <cmath>

#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliAttack.h"
#include "Game/FileQueue.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetParticle.h"
#include "Game/GadgetSound.h"
#include "Game/MathConstants.h"
#include "Game/MathTypes.h"
#include "Game/Target.h"
#include "Game/Vector3.h"
#include "boost/detail/sp_counted_base_impl.hpp"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"
/* The numbers of the objects broken this frame: a std::vector<u32>, which MSL builds on
 * vector<void *> (Game/PtrVector.h); Game/FleetHolder.cpp emits the game's copies of its functions. */
#include "Game/PtrVector.h"

/* The orphan RTTI base lists that start this unit's .data (see docs/matching-gadgets.md). */
#include "Game/TNumEdit.h"

#include "Game/CharaColliBaseCharInfo.h"

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;
using SonicteamUSA::System::CharaColli::CharaColliBase;

/* The parameters of a debris spawn (layout as in Game/CandleStick.cpp). */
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

/* The motion play work of a model (see Game/GadgetModelInfo.h). */
struct _stMtnPlayWork;

/* What fn_80415D40 fills in about a motion (as in Game/DevilDoomModeCtrlUnit.cpp). */
struct UnkMotionFrames {
    /* 0x00 */ float field_0x0;
    /* 0x04 */ float m_end;
    /* 0x08 */ float field_0x8;
    /* 0x0C */ float m_frame;
};

/* The character info shared by objects without an owner (see Game/DefenseWall.cpp). */
extern boost::shared_ptr<CharInfo> lbl_805EE698;

extern "C" {
/* Builds the character info of a gadget type and loads a gadget model (see Game/GadgetUtil.h). */
boost::shared_ptr<GadgetCharInfo> fn_8015CD90(int arg0, int arg1);
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
/* Model helpers: hide (see Game/RainEffect.cpp), a part shown by name, the motion of a variant,
 * and its motion stopped and started (behaviour inferred). */
void fn_80162790(GadgetModelInfo *model);
bool fn_801629D8(GadgetModelInfo *model, const char *name, int animated);
boost::weak_ptr<_stMtnPlayWork> fn_801602B4(GadgetModelInfo *model, int variant);
void fn_80160384(GadgetModelInfo *model, int variant);
void fn_80160480(GadgetModelInfo *model, int variant);
/* The attack collision of a named node (see Game/ArkLaser.cpp). */
boost::weak_ptr<CharaColliAttack> fn_80161334(GadgetModelInfo *model, const char *name);
/* Motion play work: the frames of a slot, its speed and frame set, a play request, and a node's
 * matrix (see Game/ArkLaser.cpp and Game/MotionPlayWork.cpp). */
void fn_80415D40(_stMtnPlayWork *work, int slot, UnkMotionFrames *frames);
void fn_80416DC8(_stMtnPlayWork *work, int slot, float value);
void fn_80416E20(_stMtnPlayWork *work, int slot, float value);
int fn_80416F28(_stMtnPlayWork *work, int slot, int which, int op);
Mtx34f *fn_80415E70(_stMtnPlayWork *work, int node);
/* A node's matrix as a frame, and a position and a rotation read from a matrix (behaviour
 * inferred). */
void fn_80016370(Mtx34f *matrix, Mtx34f *node);
void fn_80049690(GadgetCharInfo *chara, Mtx34f *matrix);
void fn_800493C4(Vec3f *rotation, Mtx34f *matrix);
/* The collision manager, a collider from a table file, and the attack of a collider (see
 * Game/DefenseWall.cpp and Game/ArkLaser.cpp). */
void *fn_80021B08(void);
boost::shared_ptr<CharaColliBase> fn_800C86A8(void *manager, s32 table, const Vec3f *position,
                                              const Vec3f *rotation, int arg4, int arg5, int arg6,
                                              const boost::weak_ptr<CharInfo> &owner);
boost::weak_ptr<CharaColliAttack> fn_800C4374(void *manager, boost::shared_ptr<CharaColliBase> collider);
/* Whether |value| is below a small tolerance (see Game/CandleStick.cpp). */
bool fn_8000B044(float value);
/* A target for a character info (see Game/ArkCannon.cpp). */
boost::shared_ptr<Target> fn_801E7128(const boost::weak_ptr<CharInfo> &owner, int flags);
/* The attacker, and the reward for breaking the object (see Game/CandleStick.cpp). */
boost::shared_ptr<CharInfo> fn_8015D570(AttackCallbackParam &param);
void fn_8020642C(const boost::shared_ptr<CharInfo> &attacker, int reward);
/* The file loader and a file of it, and the debris launch (see Game/CandleStick.cpp). */
void *fn_800122D4(void);
s32 fn_80012700(void *manager, int arg1, const char *fileName);
void fn_8015D93C(UnkDebrisParam_8015F0B8 *param);
/* Sounds (see Game/CandleStick.cpp and Game/GadgetSound.h). */
void *fn_80053164(void);
void fn_801D54F4(void *manager, int id, GadgetCharInfo *charInfo, int arg3, int arg4);
/* Tells the owner record that its object is gone (see Game/BreakObj.cpp). */
void fn_800C9B34(UnkPlacement_800C9CD0 *owner);
/* Particles (see Game/BAShield.cpp). */
void fn_8015FA78(GadgetModelInfo *model, void *(*callback)(void *part, void *data), void *data);
void *fn_80169D00(void *part, void *data);
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_80167448(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);
/* A capsule drawn for debugging (see Game/BalloonGenerator.cpp). */
void fn_802E0C60(const Vec3f *center, const Vec3f *rotation, int axis, float halfHeight, float radius);
/* Vector helpers: v turned about Y, v scaled, v += value, its length, normalised. */
Vec3f fn_8040D0AC(const Vec3f *v, float angle);
void fn_8040CE38(Vec3f *v, float scale);
void fn_8040CFF8(Vec3f *vector, const Vec3f *value);
float fn_8040CE74(Vec3f *v);
}

/* fn_8040CD74 returns a - b by value (as in Game/AudioChannel.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* Copies value into vector through the game's out-of-line assignment (as in
 * Game/ElecFootingRotate.cpp). */
inline void AssignVector(Vec3f &vector, const Vec3f &value) {
    fn_800091D0(&vector, &value);
}

/* vector += value through the out-of-line addition (as in Game/CameraModeLookFront.cpp). */
inline Vec3f &operator+=(Vec3f &vector, const Vec3f &value) {
    fn_8040CFF8(&vector, &value);
    return vector;
}

/* The velocity an attack gives (see Game/ArkLaser.cpp). */
#define VELOCITY(param) reinterpret_cast<Vec3f *>((param).field_0x8 + (0x34 - 0x8))

/* An attack collision's third callback (see Game/CharaColliAttack.h). */
#define ATTACK_CALLBACK_28(attack) (*reinterpret_cast<UnkAttackCallback_80054E28 *>((attack)->field_0x28))

class PoleHolder;
class StonePole;

/* The gadget's parameters (names from the parameter table). */
struct PoleHolderParams {
    /* 0x00 */ u32 type;           /* 0:FLAT 1:SLOPE 2:AIR */
    /* 0x04 */ u32 fallDir;        /* FALL L/R 0:L 1:R */
    /* 0x08 */ float rangeR;       /* RANGE_R m, kept in units of 10 cm (inferred) */
    /* 0x0C */ float rangeHeight;  /* RANGE_HEIGHT m, kept as the half height */
    /* 0x10 */ float rollingSpeed; /* ROLLING_SPD m/sec */
    /* 0x14 */ float rollingDistance; /* ROLLING_DISTANCE m */
    /* 0x18 */ u32 steps[5];       /* STEP_2..6 0:SOFT 1:HARD */
};
SIZE_ASSERT(PoleHolderParams, 0x2C);

/* FallingStone (class name from RTTI): one of the stones a pole carries. */
class FallingStone {
  public:
    FallingStone(UnkPlacement_800C9CD0 *owner, StonePole *pole, u32 index);
    virtual ~FallingStone();
    /* The pole started to fall, landed, and the stone stops being dangerous. */
    virtual void OnFallStart();
    virtual void OnLanded();
    virtual void OnRollEnd() {}
    /* Breaks the stone into debris. */
    virtual void Break() = 0;
    /* Moves what is attached to the stone along with it. */
    virtual void UpdateAttachments() = 0;

    void Update(float dt, s32 state);
    void Reload();
    void UpdatePosition(float dt, s32 state);
    void UpdateMatrix();

    /* 0x04 */ u32 m_index;
    /* 0x08 */ StonePole *m_pole;
    /* 0x0C */ UnkPlacement_800C9CD0 *m_owner;
    /* 0x10 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x18 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x20 */ boost::weak_ptr<CharaColliAttack> m_attack;
    /* 0x28 */ float m_distance; /* how far the stone has rolled */
};
SIZE_ASSERT(FallingStone, 0x2C);

/* FallingStoneSoft (class name from RTTI): a stone that breaks when the pole lands. */
class FallingStoneSoft : public FallingStone {
  public:
    FallingStoneSoft(UnkPlacement_800C9CD0 *owner, StonePole *pole, u32 index);
    virtual ~FallingStoneSoft();
    virtual void Break();
    virtual void UpdateAttachments();

    void OnAttack(AttackCallbackParam &param);
};
SIZE_ASSERT(FallingStoneSoft, 0x2C);

/* FallingStoneHard (class name from RTTI): a stone that rolls on and can be broken by attacks. */
class FallingStoneHard : public FallingStone {
  public:
    FallingStoneHard(UnkPlacement_800C9CD0 *owner, StonePole *pole, u32 index);
    virtual ~FallingStoneHard();
    virtual void OnFallStart();
    virtual void OnLanded();
    virtual void OnRollEnd();
    virtual void Break();
    virtual void UpdateAttachments();

    void OnHit(AttackCallbackParam &param);
    void OnHitEnd(AttackCallbackParam &param);
    void OnAttack(AttackCallbackParam &param);
    /* An unused out-of-line test of the health floor (name inferred; see its definition). */
    bool IsDestroyedOutOfLine();

    /* 0x2C */ boost::shared_ptr<Target> m_target;
    /* 0x34 */ float m_health;
    /* 0x38 */ UnkSoundHandle_801D3DC8 m_sound;
};
SIZE_ASSERT(FallingStoneHard, 0x54);

/* StonePole (class name from RTTI): the pole, with its stones. */
class StonePole {
  public:
    StonePole(PoleHolder *holder, UnkPlacement_800C9CD0 *owner);
    virtual ~StonePole();
    /* The motion node a stone follows, and where a stone rolls off to. */
    virtual int GetNodeId(u32 index) = 0;
    virtual const Vec3f *GetDirection() = 0;
    /* Hooks for the kinds of pole. */
    virtual void OnUpdate(float dt);
    virtual void OnReload();
    virtual void OnPlaced();
    virtual void OnReset();
    virtual void OnFall();
    virtual void OnLanded();

    void Update(float dt);
    void ReloadPlacement(UnkPlacement_800C9CD0 *owner);
    void LoadFromOwner(UnkPlacement_800C9CD0 *owner);
    void Reset();
    void UpdateMatrix();
    void fn_800D8E1C();
    void RemoveBroken();
    void fn_800D8D14(u32 index);
    void Fall();
    void SetupCollision();
    void OnAttack(AttackCallbackParam &param);
    int fn_800D8390();
    void DrawRange();
    FallingStone *fn_800D954C(u32 index);
    void AddBroken(u32 index);
    bool IsBroken(u32 index);

    /* 0x04 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x0C */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x14 */ boost::shared_ptr<CharaColliBase> m_collider;
    /* 0x1C */ boost::weak_ptr<_stMtnPlayWork> m_motion;
    /* 0x24 */ u8 m_soundPlayed;
    /* 0x28 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_particle;
    /* 0x30 */ std::list<boost::shared_ptr<FallingStone> > m_stones;
    /* 0x3C */ PoleHolder *m_holder;
    /* 0x40 */ UnkPlacement_800C9CD0 *m_owner;
    /* 0x44 */ std::vector<u32> m_broken;
    /* 0x50 */ s32 m_state; /* 0 standing, 1 falling, 3 fallen */
    /* 0x54 */ u8 m_softBroken;
    /* 0x55 */ u8 m_motionStopped;
};
SIZE_ASSERT(StonePole, 0x58);

class PoleHolder : public Gadget {
  public:
    PoleHolder(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~PoleHolder();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Copies the owner's parameters. */
    void LoadFromOwner(UnkPlacement_800C9CD0 *owner);
    /* Makes the pole of the parameters' kind. */
    void fn_800D762C(UnkPlacement_800C9CD0 *owner);
    PoleHolderParams *GetParams() {
        return &m_params;
    }

    static const char *s_taskName;

    /* 0x30 */ boost::shared_ptr<StonePole> m_pole;
    /* 0x38 */ PoleHolderParams m_params;
    /* 0x64 */ u32 pad_0x64; /* the class size is a multiple of 8 */
};
SIZE_ASSERT(PoleHolder, 0x68);

/* The radius a stone rolls on and the pole's height (set in __sinit; names inferred). */
inline float DynamicFloat(float value) {
    return value;
}
// lbl_805EE7DC: stone radius
static const float lbl_805EE7DC = DynamicFloat(30.0f);
// lbl_805EE7E0: pole height
static const float lbl_805EE7E0 = DynamicFloat(30.0f);


FallingStone::FallingStone(UnkPlacement_800C9CD0 *owner, StonePole *pole, u32 index)
    : m_index(index), m_pole(pole), m_owner(owner), m_distance(0.0f) {
    m_chara = fn_8015CD90(0x2E, 4);
    m_chara.get()->field_0x30 = 1;
    m_model = fn_8015F800(1, "STONEPOLE.BIN");
}

FallingStone::~FallingStone() {}

void FallingStone::Update(float dt, s32 state) {
    UpdatePosition(dt, state);
    UpdateMatrix();
    m_model->fn_80162FB0(dt);
}

void FallingStone::Reload() {
    UpdatePosition(0.0f, 0);
    UpdateMatrix();
    m_model->fn_80162EF4();
    m_model->fn_8016108C();
}

void FallingStone::UpdatePosition(float dt, s32 state) {
    if (state != 3) {
        boost::shared_ptr<_stMtnPlayWork> work(m_pole->m_motion.lock());
        if (work.get() != 0) {
            Mtx34f matrix;
            Mtx34f *node = fn_80415E70(work.get(), m_pole->GetNodeId(m_index));
            fn_80016370(&matrix, node);
            fn_80049690(m_chara.px, &matrix);
            fn_800493C4(&m_chara.px->m_rotation, &matrix);
        }
    } else if (m_pole->m_holder->m_params.type != 0) {
        Vec3f move;
        fn_800091EC(&move, m_pole->GetDirection());
        fn_8040CE38(&move, dt);
        AssignVector(move, fn_8040D0AC(&move, m_pole->m_chara.px->m_rotation.y));
        m_chara->m_position += move;
        float length = fn_8040CF50(&move);
        m_distance += length;
        if (m_pole->m_holder->m_params.type == 1) {
            float turn = 2.0f * (length / lbl_805EE7DC);
            if (m_pole->m_holder->m_params.fallDir != 0) {
                m_chara.px->m_rotation.y += turn;
            } else {
                m_chara.px->m_rotation.y -= turn;
            }
        }
        if (m_distance > m_pole->m_holder->m_params.rollingDistance) {
            if (m_pole->m_holder->m_params.type == 1) {
                Break();
            }
            m_pole->AddBroken(m_index);
        }
    }
}

void FallingStone::UpdateMatrix() {
    if (m_model.get() != 0) {
        Mtx34f matrix;
        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara.px->m_position);
        fn_8040B80C(&matrix, m_chara.px->m_rotation.z);
        fn_8040B884(&matrix, m_chara.px->m_rotation.x);
        fn_8040B848(&matrix, m_chara.px->m_rotation.y);
        m_model->fn_801633DC(&matrix);
        UpdateAttachments();
    }
}

FallingStoneHard::FallingStoneHard(UnkPlacement_800C9CD0 *owner, StonePole *pole, u32 index)
    : FallingStone(owner, pole, index), m_health(2.0f) {
    fn_801629D8(m_model.get(), "StoneHard", 0);
    m_model->fn_80161F08("StoneColli", m_chara);
    m_target = fn_801E7128(m_chara, 0x2800);
    m_target->Deactivate();
    m_attack = fn_80161334(m_model.get(), "StoneColli");
    {
        boost::shared_ptr<CharaColliAttack> attack(m_attack.lock());
        if (attack.get() != 0) {
            attack->field_0x54 = 0;
            attack->m_power = 1.0f;
            attack->m_kind = 4;
            attack->m_flags = 1;
            attack->m_hitCallback = AttackCallback(boost::bind(&FallingStoneHard::OnHit, this, _1));
            ATTACK_CALLBACK_28(attack.get()) =
                AttackCallback(boost::bind(&FallingStoneHard::OnHitEnd, this, _1));
            attack->field_0x55 = 1;
            *reinterpret_cast<u32 *>(attack->field_0x3C) = 0;
            attack->m_attackCallback =
                AttackCallback(boost::bind(&FallingStoneHard::OnAttack, this, _1));
        }
    }
}

FallingStoneHard::~FallingStoneHard() {
    m_sound.fn_801D455C();
}

void FallingStoneHard::UpdateAttachments() {
    if (m_target.get() != 0) {
        m_target.get()->fn_800CCE38(&m_chara.px->m_position);
    }
    if (m_pole->m_holder->m_params.type == 1 && m_sound.m_id != 0) {
        fn_800CCE14(&m_sound, &m_chara.px->m_position);
    }
}

void FallingStoneHard::Break() {
    UnkDebrisParam_8015F0B8 debris(m_chara, 0);
    debris.model = fn_80012700(fn_800122D4(), 1, "CN0000ROLLOBJECTHEADBRK.DFF");
    debris.scale = 1.0f;
    debris.field_0x54 = 1;
    if (m_pole->m_holder->m_params.type == 0) {
        debris.field_0x4A = 1;
        debris.field_0x40 = m_pole->m_chara.px->m_position.y;
    } else {
        debris.field_0x4A = 0;
    }
    fn_8015D93C(&debris);
    fn_801D54F4(fn_80053164(), 0x7332, m_chara.get(), 0, 1);
}

void FallingStoneHard::OnFallStart() {
    boost::shared_ptr<CharaColliAttack> attack(m_attack.lock());
    if (attack.get() != 0) {
        attack->field_0x54 = 1;
    }
    if (m_target.get() != 0) {
        m_target->Activate();
    }
}

void FallingStoneHard::OnLanded() {
    if (m_pole->m_holder->m_params.type == 1) {
        m_sound = fn_801D3DC8(0x7334, m_chara.get(), this);
    }
}

void FallingStoneHard::OnRollEnd() {
    boost::shared_ptr<CharaColliAttack> attack(m_attack.lock());
    if (attack.get() != 0) {
        attack->field_0x54 = 0;
    }
}

void FallingStoneHard::OnHit(AttackCallbackParam &param) {
    fn_800091D0(VELOCITY(param), m_pole->GetDirection());
    fn_8040CE38(VELOCITY(param), 1.0f);
    *reinterpret_cast<float *>(param.field_0x8 + (0x4C - 0x8)) = fn_8040CF50(VELOCITY(param));
    AssignVector(*VELOCITY(param), fn_8040D0AC(VELOCITY(param), m_pole->m_chara.px->m_rotation.y));
    fn_8040CE74(VELOCITY(param));
    param.m_damage = 1.0f;
}

void FallingStoneHard::OnHitEnd(AttackCallbackParam &param) {
    if (param.m_result & 1) {
        if (!m_pole->IsBroken(m_index)) {
            Break();
            m_pole->AddBroken(m_index);
        }
    }
}

void FallingStoneHard::OnAttack(AttackCallbackParam &param) {
    param.m_result = 1;
    if (m_pole->m_state == 0 && !fn_8000B044(param.m_damage)) {
        m_pole->Fall();
    }
    m_health -= param.m_damage;
    if (m_health < 0.0001f) {
        param.m_result = 3;
        if (!m_pole->IsBroken(m_index)) {
            {
                boost::shared_ptr<CharInfo> attacker(fn_8015D570(param));
                if (attacker.get() != 0) {
                    fn_8020642C(attacker, 0x40);
                }
            }
            Break();
            m_pole->AddBroken(m_index);
        }
    }
}

FallingStoneSoft::FallingStoneSoft(UnkPlacement_800C9CD0 *owner, StonePole *pole, u32 index)
    : FallingStone(owner, pole, index) {
    fn_801629D8(m_model.get(), "StoneSoft", 0);
    m_model->fn_80161F08("StoneColli", m_chara);
    m_attack = fn_80161334(m_model.get(), "StoneColli");
    {
        boost::shared_ptr<CharaColliAttack> attack(m_attack.lock());
        if (attack.get() != 0) {
            attack->field_0x54 = 0;
            attack->field_0x55 = 1;
            attack->m_attackCallback =
                AttackCallback(boost::bind(&FallingStoneSoft::OnAttack, this, _1));
        }
    }
}

FallingStoneSoft::~FallingStoneSoft() {}

void FallingStoneSoft::UpdateAttachments() {}

void FallingStoneSoft::Break() {
    UnkDebrisParam_8015F0B8 debris(m_chara, 0);
    debris.model = fn_80012700(fn_800122D4(), 1, "CN0000ROLLOBJECTNMLBRK.DFF");
    debris.scale = 1.0f;
    debris.field_0x54 = 1;
    debris.field_0x4A = 0;
    fn_8015D93C(&debris);
}

void FallingStoneSoft::OnAttack(AttackCallbackParam &param) {
    param.m_result = 1;
    if (m_pole->m_state == 0 && !fn_8000B044(param.m_damage)) {
        m_pole->Fall();
    }
}

/* Makes the stone of a step (name inferred). */
// fn_800D9ACC: create falling stone
static boost::shared_ptr<FallingStone> fn_800D9ACC(UnkPlacement_800C9CD0 *owner,
                                                          StonePole *pole, u32 index, int hard) {
    if (hard == 1) {
        return boost::shared_ptr<FallingStone>(new FallingStoneHard(owner, pole, index));
    }
    return boost::shared_ptr<FallingStone>(new FallingStoneSoft(owner, pole, index));
}

StonePole::StonePole(PoleHolder *holder, UnkPlacement_800C9CD0 *owner)
    : m_soundPlayed(0), m_holder(holder), m_owner(owner), m_state(0), m_softBroken(0),
      m_motionStopped(0) {
    m_stones.clear();
    m_broken.clear();
    m_broken.reserve(5);
    m_chara = fn_8015CD90(0x2D, 4);
    m_chara.get()->field_0x30 = 1;
    m_model = fn_8015F800(1, "STONEPOLE.BIN");
    m_model->fn_80162A68(m_holder->m_params.type, 0);
    SetupCollision();
    m_model->fn_80160C28(m_holder->m_params.type);
    m_model->fn_80160B18(m_holder->m_params.type);
    m_motion = fn_801602B4(m_model.get(), m_holder->m_params.type);
    boost::shared_ptr<_stMtnPlayWork> work(m_motion.lock());
    if (m_holder->m_params.fallDir != 0) {
        fn_80416F28(work.get(), 0, 7, 0);
    }
    fn_80416DC8(work.get(), 0, 0.0f);
    LoadFromOwner(owner);
    UpdateMatrix();
    fn_800D8E1C();
}

StonePole::~StonePole() {
    if (m_state > 0) {
        fn_800C9B34(m_owner);
    }
}

bool StonePole::IsBroken(u32 index) {
    if (!m_broken.empty()) {
        for (u32 *it = m_broken.begin(); it != m_broken.end(); it++) {
            if (*it == index) {
                return true;
            }
        }
    }
    return false;
}

void StonePole::AddBroken(u32 index) {
    m_broken.push_back(index);
}

// fn_800D954C: get stone
FallingStone *StonePole::fn_800D954C(u32 index) {
    for (std::list<boost::shared_ptr<FallingStone> >::iterator it = m_stones.begin();
         it != m_stones.end(); it++) {
        if (it->get()->m_index == index) {
            return (*it).get();
        }
    }
    return 0;
}

void StonePole::OnLanded() {}

void FallingStone::OnLanded() {}

void StonePole::OnUpdate(float dt) {}

void StonePole::Update(float dt) {
    RemoveBroken();
    m_model->fn_80162FB0(dt);
    if (m_particle.get() != 0) {
        fn_8016761C(m_particle.get(), dt);
    }
    if (m_state == 0) {
        if (!m_motionStopped) {
            fn_80160480(m_model.get(), m_holder->m_params.type);
            m_motionStopped = 1;
        }
        if (fn_800D8390()) {
            Fall();
        }
    } else {
        if (m_collider.get() != 0) {
            m_collider.reset();
        }
        if (!m_softBroken) {
            UnkMotionFrames frames;
            fn_80415D40(m_motion.lock().get(), 0, &frames);
            if (frames.m_frame > 70.0f) {
                for (int i = 0; i < sizeof(m_holder->GetParams()->steps) / sizeof(m_holder->GetParams()->steps[0]); i++) {
                    if (m_holder->GetParams()->steps[i] == 0) {
                        FallingStone *stone = fn_800D954C(i);
                        if (stone != 0) {
                            stone->Break();
                            AddBroken(i);
                        }
                    }
                }
                fn_801D54F4(fn_80053164(), 0x7331, m_chara.get(), 0, 1);
                m_softBroken = 1;
            }
        }
        if (m_state == 1) {
            int done = fn_80416F28(m_motion.lock().get(), 0, 3, 1);
            if (done != 0) {
                m_state = 3;
                fn_80160480(m_model.get(), m_holder->m_params.type);
                m_motionStopped = 1;
                OnLanded();
                for (std::list<boost::shared_ptr<FallingStone> >::iterator it = m_stones.begin();
                     it != m_stones.end(); it++) {
                    it->get()->OnLanded();
                }
            }
        }
    }
    for (std::list<boost::shared_ptr<FallingStone> >::iterator it = m_stones.begin();
         it != m_stones.end(); it++) {
        it->get()->Update(dt, m_state);
    }
    OnUpdate(dt);
}

void StonePole::OnPlaced() {}

void StonePole::OnReload() {}

void StonePole::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    if (m_motionStopped) {
        fn_80160384(m_model.get(), m_holder->m_params.type);
        m_motionStopped = 0;
    }
    if (m_state > 0) {
        Reset();
        fn_800D8E1C();
    }
    LoadFromOwner(owner);
    UpdateMatrix();
    OnPlaced();
    m_model->fn_80162EF4();
    for (std::list<boost::shared_ptr<FallingStone> >::iterator it = m_stones.begin();
         it != m_stones.end(); it++) {
        it->get()->Reload();
    }
    DrawRange();
    m_model->fn_8016108C();
    if (m_collider.get() != 0) {
        m_collider->Reset();
    }
    OnReload();
}

void StonePole::LoadFromOwner(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara.px->m_position);
    fn_800C9ED4(owner, &m_chara.px->m_rotation);
}

void StonePole::OnReset() {}

void StonePole::Reset() {
    boost::shared_ptr<_stMtnPlayWork> work(m_motion.lock());
    fn_80416DC8(work.get(), 0, 0.0f);
    fn_80416E20(work.get(), 0, 0.0f);
    SetupCollision();
    OnReset();
    m_state = 0;
    m_softBroken = 0;
    m_soundPlayed = 0;
}

void StonePole::UpdateMatrix() {
    Mtx34f matrix;
    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_chara.px->m_position);
    fn_8040B848(&matrix, m_chara.px->m_rotation.y);
    m_model->fn_801633DC(&matrix);
    if (m_collider.get() != 0) {
        Vec3f center(0.0f, 0.5f * lbl_805EE7E0, 0.0f);
        center += m_chara->m_position;
        m_collider->SetCharInfo((CharInfo *)&center);
        m_collider->SetRotation(&m_chara.px->m_rotation);
    }
}

// fn_800D8E1C: create stones
void StonePole::fn_800D8E1C() {
    m_stones.clear();
    for (int i = 0; i < sizeof(m_holder->GetParams()->steps) / sizeof(m_holder->GetParams()->steps[0]); i++) {
        m_stones.push_back(fn_800D9ACC(m_owner, this, i, m_holder->GetParams()->steps[i]));
    }
}

void StonePole::RemoveBroken() {
    if (!m_broken.empty()) {
        for (u32 *it = m_broken.begin(); it != m_broken.end(); it++) {
            fn_800D8D14(*it);
        }
        m_broken.clear();
    }
}

// fn_800D8D14: remove stone
void StonePole::fn_800D8D14(u32 index) {
    for (std::list<boost::shared_ptr<FallingStone> >::iterator it = m_stones.begin();
         it != m_stones.end(); it++) {
        if (it->get()->m_index == index) {
            m_stones.erase(it);
            return;
        }
    }
}

void FallingStone::OnFallStart() {}

void StonePole::OnFall() {}

void StonePole::Fall() {
    for (std::list<boost::shared_ptr<FallingStone> >::iterator it = m_stones.begin();
         it != m_stones.end(); it++) {
        it->get()->OnFallStart();
    }
    OnFall();
    fn_801D54F4(fn_80053164(), 0x7335, m_chara.get(), 0, 1);
    fn_80416DC8(m_motion.lock().get(), 0, 1.0f);
    fn_80160384(m_model.get(), m_holder->m_params.type);
    m_motionStopped = 0;
    m_particle = fn_80166AF4();
    {
        UnkParticleAttach_80169D00 ref;
        ref.ctrl = m_particle;
        fn_8015FA78(m_model.get(), fn_80169D00, &ref);
        fn_80167448(m_particle.get(), -1);
    }
    m_state = 1;
}

/* Not called anywhere: the linker strips it from the game. The original pools FallingStoneHard's
 * health floor (0.0001f, OnAttack) between 0.0f and Fall's 1.0f, which is what compiling an
 * out-of-line test of it at this point of the file does (inferred from the order of the literals;
 * see docs/research-notes.md and ElecSmallCube.cpp). */
bool FallingStoneHard::IsDestroyedOutOfLine() {
    return m_health < 0.0001f;
}

void StonePole::SetupCollision() {
    if (m_collider.get() == 0) {
        s32 table = fn_80012700(fn_800122D4(), 1, "CN0000ROLLOBJECTNML.CCL");
        m_collider = fn_800C86A8(fn_80021B08(), table, &m_chara.px->m_position,
                                 &m_chara.px->m_rotation, 1, 7, 0, lbl_805EE698);
        boost::shared_ptr<CharaColliAttack> attack(fn_800C4374(fn_80021B08(), m_collider).lock());
        if (attack.get() != 0) {
            attack->field_0x54 = 0;
            attack->field_0x55 = 1;
            attack->m_attackCallback = AttackCallback(boost::bind(&StonePole::OnAttack, this, _1));
        }
    }
}

void StonePole::OnAttack(AttackCallbackParam &param) {
    param.m_result = 1;
    if (m_state == 0 && !fn_8000B044(param.m_damage)) {
        Fall();
    }
}

// fn_800D8390: is player near
int StonePole::fn_800D8390() {
    boost::shared_ptr<CharInfo> player(fn_800A8A7C(fn_80074194(), &m_chara.px->m_position).lock());
    if (player.get() == 0) {
        return false;
    }
    Vec3f from;
    fn_800091EC(&from, &m_chara.px->m_position);
    Vec3f to;
    fn_800091EC(&to, &player.px->m_position);
    from.y = 0.0f;
    to.y = 0.0f;
    Vec3f offset;
    fn_800091EC(&offset, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&to, &from));
    if (fn_8040CF50(&offset) > m_holder->m_params.rangeR) {
        return false;
    }
    if (std::fabs(player.px->m_position.y - m_chara.px->m_position.y) > m_holder->m_params.rangeHeight) {
        return false;
    }
    return true;
}

void StonePole::DrawRange() {
    Vec3f rotation(0.5f * lbl_805FAD38, 0.0f, 0.0f);
    fn_802E0C60(&m_chara.px->m_position, &rotation, 0, m_holder->m_params.rangeHeight,
                m_holder->m_params.rangeR);
}

/* The motion node each stone follows, and the direction the stones roll off in, for each kind of
 * pole (names inferred). */
// lbl_804B7918: flat nodes
static const int lbl_804B7918[5] = {0xF90C5, 0xF90C6, 0xF90C7, 0xF90C8, 0xF90C9};
// lbl_804B792C: slope nodes
static const int lbl_804B792C[5] = {0xF90D1, 0xF90D2, 0xF90D3, 0xF90D4, 0xF90D5};
// lbl_804B7940: air nodes
static const int lbl_804B7940[5] = {0xFDF49, 0xFDF4A, 0xFDF4B, 0xFDF4C, 0xFDF4D};

/* StonePoleFlat (class name from RTTI). */
class StonePoleFlat : public StonePole {
  public:
    StonePoleFlat(PoleHolder *holder, UnkPlacement_800C9CD0 *owner) : StonePole(holder, owner) {}
    virtual ~StonePoleFlat();
    virtual int GetNodeId(u32 index) {
        return lbl_804B7918[index];
    }
    virtual const Vec3f *GetDirection() {
        return reinterpret_cast<const Vec3f *>(&s_direction);
    }
    virtual void OnUpdate(float dt);
    virtual void OnReload();
    virtual void OnPlaced();
    virtual void OnReset();
    virtual void OnFall();
    virtual void OnLanded();

    static Vector3 s_direction;
};

/* StonePoleSlope (class name from RTTI). */
class StonePoleSlope : public StonePole {
  public:
    StonePoleSlope(PoleHolder *holder, UnkPlacement_800C9CD0 *owner) : StonePole(holder, owner) {
        OnPlaced();
    }
    virtual ~StonePoleSlope();
    virtual int GetNodeId(u32 index) {
        return lbl_804B792C[index];
    }
    virtual const Vec3f *GetDirection() {
        return reinterpret_cast<const Vec3f *>(&s_direction);
    }
    virtual void OnUpdate(float dt);
    virtual void OnPlaced();
    virtual void OnLanded();

    static Vector3 s_direction;
};

/* StonePoleAir (class name from RTTI). */
class StonePoleAir : public StonePole {
  public:
    StonePoleAir(PoleHolder *holder, UnkPlacement_800C9CD0 *owner) : StonePole(holder, owner) {
        OnPlaced();
    }
    virtual ~StonePoleAir();
    virtual int GetNodeId(u32 index) {
        return lbl_804B7940[index];
    }
    virtual const Vec3f *GetDirection() {
        return reinterpret_cast<const Vec3f *>(&s_direction);
    }
    virtual void OnPlaced();
    virtual void OnLanded();

    static Vector3 s_direction;
};

/* Never used; it starts the unit's .bss (see Game/BlackBull0210.cpp). */
// lbl_8057D840: unused
static u8 lbl_8057D840[0x3C];
Vector3 StonePoleFlat::s_direction = Vector3(0.0f, 0.0f, 0.0f);
Vector3 StonePoleSlope::s_direction = Vector3(0.0f, -14.101201f, 68.6502f);
Vector3 StonePoleAir::s_direction = Vector3(0.0f, -707.59344f, 0.0f);
/* Never used; it ends the unit's .bss. */
static u8 s_unused2[0xC8];

StonePoleFlat::~StonePoleFlat() {}

void StonePoleFlat::OnUpdate(float dt) {
    if (!m_stones.empty() && !m_soundPlayed) {
        UnkMotionFrames frames;
        fn_80415D40(m_motion.lock().get(), 0, &frames);
        if (frames.m_frame > 65.0f) {
            fn_801D54F4(fn_80053164(), 0x7333, m_chara.get(), 0, 1);
            m_soundPlayed = 1;
        }
    }
}

void StonePoleFlat::OnReload() {}

void StonePoleFlat::OnPlaced() {}

void StonePoleFlat::OnReset() {}

void StonePoleFlat::OnFall() {}

void StonePoleFlat::OnLanded() {
    for (std::list<boost::shared_ptr<FallingStone> >::iterator it = m_stones.begin();
         it != m_stones.end(); it++) {
        it->get()->OnRollEnd();
    }
    fn_80162790(m_model.get());
}

StonePoleSlope::~StonePoleSlope() {}

void StonePoleSlope::OnPlaced() {}

void StonePoleSlope::OnUpdate(float dt) {
    if (!m_stones.empty() && !m_soundPlayed) {
        UnkMotionFrames frames;
        fn_80415D40(m_motion.lock().get(), 0, &frames);
        if (frames.m_frame > 80.0f) {
            fn_801D54F4(fn_80053164(), 0x7333, m_chara.get(), 0, 1);
            m_soundPlayed = 1;
        }
    }
}

void StonePoleSlope::OnLanded() {
    fn_80162790(m_model.get());
}

StonePoleAir::~StonePoleAir() {}

void StonePoleAir::OnPlaced() {}

void StonePoleAir::OnLanded() {
    fn_80162790(m_model.get());
}

const char *PoleHolder::s_taskName = "PoleHolder";

PoleHolder::PoleHolder(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = s_taskName;
    LoadFromOwner(owner);
}

PoleHolder::~PoleHolder() {}

extern "C" void fn_800D7E88(void) {
    fn_8006B474("STONEPOLE.BIN", 1);
}

extern "C" void fn_800D7E84(void) {}

void PoleHolder::Instantiate(UnkPlacement_800C9CD0 *owner) {
    PoleHolder *holder = new PoleHolder(fn_801EB304(fn_8001C4F8(), 11), owner);
    holder->fn_800D762C(owner);
}

void PoleHolder::Behave(float dt) {
    if (m_pole.get() != 0) {
        m_pole->Update(dt);
        if (m_pole->m_stones.empty()) {
            m_flags |= 1;
        }
    }
}

void PoleHolder::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    PoleHolderParams params = m_params;
    LoadFromOwner(owner);
    if (params.type != m_params.type || params.fallDir != m_params.fallDir) {
        fn_800D762C(owner);
    } else {
        for (int i = 0; i < 5; i++) {
            if (params.steps[i] != m_params.steps[i]) {
                m_pole->fn_800D8E1C();
                break;
            }
        }
    }
    m_pole->ReloadPlacement(owner);
}

void PoleHolder::LoadFromOwner(UnkPlacement_800C9CD0 *owner) {
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_params.rangeR = 10.0f * m_params.rangeR;
    m_params.rangeHeight = 0.5f * (10.0f * m_params.rangeHeight);
    m_params.rollingSpeed = 10.0f * m_params.rollingSpeed;
    m_params.rollingDistance = 10.0f * m_params.rollingDistance;
}

// fn_800D762C: create pole
void PoleHolder::fn_800D762C(UnkPlacement_800C9CD0 *owner) {
    if (m_params.type == 0) {
        m_pole = boost::shared_ptr<StonePole>(new StonePoleFlat(this, owner));
    } else if (m_params.type == 1) {
        m_pole = boost::shared_ptr<StonePole>(new StonePoleSlope(this, owner));
    } else {
        m_pole = boost::shared_ptr<StonePole>(new StonePoleAir(this, owner));
    }
}

static GadgetParamDesc lbl_8052365C[] = {
    {2, "0:FLAT 1:SLOPE 2:AIR", 0, 0, 2, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {2, "FALL L/R 0:L 1:R", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {4, "RANGE_R m", 0, 0, 0, 10.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "RANGE_HEIGHT m", 0, 0, 0, 15.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "ROLLING_SPD m/sec", 0, 0, 0, 5.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "ROLLING_DISTANCE m", 0, 0, 0, 50.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {2, "STEP_2 0:SOFT 1:HARD", 1, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {2, "STEP_3 0:SOFT 1:HARD", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {2, "STEP_4 0:SOFT 1:HARD", 1, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {2, "STEP_5 0:SOFT 1:HARD", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {2, "STEP_6 0:SOFT 1:HARD", 1, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_8052383C = {
    "STONE_POLE", fn_800D7E88, fn_800D7E84, PoleHolder::Instantiate, 0, 0, 0x837, 1, 0, 0x14, lbl_8052365C,
};
