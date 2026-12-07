/* EggShadowAndroid (namespace and class names from RTTI; its task's s_taskName is
 * "EggShadowAndroid"): the Shadow android, EGG_SHADOWANDROID in the stage editor
 * (enemy/EggShadowAndroidData.one, motions from the player's SHADOW.MTP). Its body
 * EggShadowAndroid::EggShadowAndroid is an EnemyWalkerCommon (Game/Enemy.h) that stands or appears
 * at an offset (AppearType), jumps with jet effects at its feet, leaves a belt behind it while it
 * homes in (EggShadowAndroid::Belt) and fires lock-on missiles from eight launchers; its AI is
 * EggShadowAndroidAI (Game/EggShadowAndroidAI.cpp). File name inferred from the class. Names
 * marked "(name inferred)" are not original. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). Matching since wave 51 (vfDisp_0x64, see there). */
/* See EnemyReferer (Game/Enemy.h): keeps EnemyTemplate's destructor out of line, as in EggPawn.cpp. */
#define ENEMY_REFERER_DTOR
/* See UnkCharacterFileManager_8027A9A8 (Game/CharacterFiles.h). */
#define CHARACTER_FILES_GET_HANDLE_EXTERN

#include "Game/EggShadowAndroid.h"
#include "Game/CharInfo.h"
#include "Game/CharaColliAttack.h"
#include "Game/CharacterFiles.h"
#include "Game/EffBelt.h"
#include "Game/EffLocusMultiVtx.h"
#include "Game/EnemyRender.h"
#include "Game/Gadget.h"
#include "Game/GadgetClassDesc.h"
#include "Game/MathTypes.h"
#include "Game/MotionSequenceModule.h"
#include "Game/Player.h"
#include "Game/Random.h"
#include "Game/ResourceOneFile.h"
#include "Game/Task.h"
#include "Game/UnkWords_8007A4D4.h"
#include "Game/WeaponBullet.h"
#include "Game/WeaponLockonTarget.h"
#include "Effect/System/EffectElement.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"

using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;
using Effect::System::EffectElement;

namespace EggShadowAndroid {

/* EggShadowAndroid::EggShadowAndroidTask (class name from RTTI; vtable 0x805530AC): the task that
 * runs an android. */
class EggShadowAndroidTask : public EnemyTemplate<EggShadowAndroid, EggShadowAndroidAI> {
  public:
    EggShadowAndroidTask(Task *parent, UnkPlacement_800C9CD0 *placement);
    virtual ~EggShadowAndroidTask();

    /* The stage editor's hooks (names inferred). */
    static void fn_8029C1F4(UnkPlacement_800C9CD0 *placement);
    static void fn_8029C274();
    static void fn_8029C24C();

    static const char *lbl_805EB5A0;
};
SIZE_ASSERT(EggShadowAndroidTask, 0x3E8);

/* EggShadowAndroid::Belt (class name from RTTI; vtable 0x80553934): the belt the android trails
 * while it homes in, a Test::EffBelt that follows the body (names inferred). */
class Belt : public Task {
  public:
    Belt(Task *parent, EggShadowAndroid *owner, float width);
    virtual ~Belt();
    virtual void Tick(float dt);

    void fn_8029D83C();

    /* 0x28 */ Test::EffBelt *m_belt;
    /* 0x2C */ EggShadowAndroid *m_owner;
};
SIZE_ASSERT(Belt, 0x30);

} // namespace EggShadowAndroid

/* The cursor a parameter's label callback receives (layout as in Helicopter.cpp). */
class UnkLabelQuery_800CBC20 {
  public:
    /* 0x0 */ const GadgetParamDesc *params;
    /* 0x4 */ s32 index; /* the parameter being shown */
    /* 0x8 */ s32 value; /* its current value */
};

/* A bullet type's record (layout as in BulletCannon.cpp; struct name unknown). */
struct UnkBulletType_80546018 {
    /* 0x00 */ void (*initialize)(void);
    /* 0x04 */ void (*finalize)(void);
    /* 0x08 */ void (*create)(const Weapon::UnkShotInfo_80051D10 &info);
    /* 0x0C */ u32 field_0xC;
    /* 0x10 */ float m_reach;
};

/* The missile's record. */
extern UnkBulletType_80546018 lbl_8051DDA0;

extern "C" {
/* The enemies' shared helpers (behaviour inferred). */
void fn_8019AA40(Enemy *enemy, u16 sound, int arg);
bool fn_801A2030(void);
/* Resources and models (see BkSoldier.cpp). */
void *fn_80012684(void *loader, int slot, int kind);
int fn_80012608(void *loader, int slot, int kind);
void *fn_8001258C(void *loader, int handle, const char *name);
boost::shared_ptr<EnemyRender> fn_802CDB08(int slot, const UnkEnemyMotionTable_801A7D90 &table, void *model,
                                           void *motion);
/* An effect at a matrix, timed by time (see ClumpFrameEffects.cpp). */
boost::weak_ptr<EffectElement> fn_801D2C28(int kind, const Mtx34f *matrix, int id,
                                           const float *time);
/* The target of a player character's target object (see ArkCannon.cpp). */
boost::weak_ptr<Target> fn_80206574(Player::PlayerTargetBase *target);
/* Whether a task is still alive (see PlayerEffect.cpp). */
bool fn_8004EAC0(Task *task);
/* Moves a character by its velocity and lands it (behaviour inferred). */
void fn_80093728(Vec3f *position, Vec3f *velocity, Vec3f *acceleration, const Vec3f *up,
                 UnkWords_8007A4D4 *flags, float dt);
void fn_80076CA8(UnkWords_8007A4D4 *bits, int bit);
/* The character info's vector at 0x18 (inline; first emitted by another unit). */
Vec3f *fn_8028F324(Enemy *enemy);
/* Vector and matrix routines (see GunBigfoot.cpp and BkSoldier.cpp). */
void fn_8040CFF8(Vec3f *vector, const Vec3f *value);
void fn_8040FAA0(Vec3f *translation, const Mtx34f *matrix);
Vec3f fn_8040B618(const Mtx34f *matrix, const Vec3f *vector);
Vec3f fn_8040FB08(const Mtx34f *matrix);
UnkVec2f_8000A9E8 fn_8040F760(const Vec3f *direction);
Vec3f fn_8040CEE8(const Vec3f *v);
Vec3f fn_8040CDA8(const Vec3f *v, float scale);
}

/* A motion table built in place (not original; as in BkWorm.cpp). */
struct UnkMotionTable_80195CE8 : public UnkEnemyMotionTable_801A7D90 {
    UnkMotionTable_80195CE8(const UnkEnemyMotionEntry_80195CE8 *e, s32 c) {
        entries = e;
        count = c;
    }
};

/* Three floats copied as a plain struct (not original). */
struct Vec3fWords {
    float x;
    float y;
    float z;
};

/* The motion table (steps in .sdata2, .sdata and .rodata). The two steps in .sdata take the
 * motions the constructor finds in the resource file. */
static const MotionSequenceStep lbl_805F8628[] = {{0x67, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_805F8630[] = {{0x6A, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_805F8638[] = {{0x68, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_805F8640[] = {{0x88, -1, -1, 5, 1}};
static const MotionSequenceStep lbl_804FB9C0[] = {{0x6C, -1, -1, 20, 2}, {0x6D, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_804FB9D0[] = {{0x6E, -1, -1, 10, 0}, {0x6F, -1, -1, 0, 0}};
static const MotionSequenceStep lbl_805F8648[] = {{0x71, -1, -1, 0, 1}};
static const MotionSequenceStep lbl_805F8650[] = {{0x7F, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_805F8658[] = {{0x80, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_805F8660[] = {{0x81, -1, -1, 10, 0}};
static MotionSequenceStep lbl_805EB588[] = {{3, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_804FB9E0[] = {
    {0x43, -1, -1, 0, 0}, {0x44, -1, -1, 0, 2}, {0x45, -1, -1, 0, 0}};
static const MotionSequenceStep lbl_804FB9F8[] = {
    {0x46, -1, -1, 0, 0}, {0x47, -1, -1, 0, 2}, {0x48, -1, -1, 0, 0}};
static MotionSequenceStep lbl_805EB590[] = {{2, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_805F8668[] = {{0x82, -1, -1, 0, 0}};
static const MotionSequence lbl_804FBA10[] = {
    {lbl_805F8628, 1, -3}, {lbl_805F8630, 1, -3}, {lbl_805F8638, 1, -3}, {lbl_805F8640, 1, -3},
    {lbl_804FB9C0, 2, -3}, {lbl_804FB9D0, 2, -3}, {lbl_805F8648, 1, -3}, {lbl_805F8650, 1, -3},
    {lbl_805F8658, 1, -3}, {lbl_805F8660, 1, -3}, {lbl_805EB588, 1, -3}, {lbl_804FB9E0, 3, -3},
    {lbl_804FB9F8, 3, -3}, {lbl_805EB590, 1, -3}, {lbl_805F8668, 1, -3},
};
static MotionSequenceTable lbl_805EB598 = {lbl_804FBA10, 15};

/* The model's motion table. */
static const UnkEnemyMotionEntry_80195CE8 lbl_805F8670[] = {{3, -1}};

/* The belt's colour (name inferred). */
// lbl_805F0398: belt color
static UnkColor_8040D2EC lbl_805F0398 = UnkColor_8040D2EC(0x7F, 0x40, 0);

namespace EggShadowAndroid {

const char *EggShadowAndroidTask::lbl_805EB5A0 = "EggShadowAndroid";

Belt::Belt(Task *parent, EggShadowAndroid *owner, float width) : Task(parent), m_owner(owner) {
    m_name = "Android Belt";
    m_belt = new Test::EffBelt(0x3C, lbl_805F0398, width);
    if (m_owner != 0) {
        m_owner->fn_8029C7D0();
    }
}

Belt::~Belt() {
    if (m_belt != 0) {
        m_belt->m_flags |= 1;
    }
    if (m_owner != 0) {
        m_owner->fn_8029C764();
    }
}

void Belt::Tick(float dt) {
    if (m_belt != 0 && !fn_8004EAC0(m_belt)) {
        m_belt = 0;
    }
    if (m_belt == 0) {
        m_flags |= 1;
    } else if (m_belt != 0) {
        m_belt->fn_802DDCC8(fn_8040FB08(m_owner->GetPartMatrix(1)));
    }
}

void Belt::fn_8029D83C() {
    if (m_belt != 0) {
        m_belt->fn_802DDC94();
        m_belt = 0;
    }
    if (m_owner != 0) {
        m_owner->fn_8029C764();
    }
}

EggShadowAndroid::EggShadowAndroid() : EnemyWalkerCommon(0xE), m_belt(0), m_hit(0), m_noGround(0) {
    m_enemy = this;
    m_tube = 0;
    m_attackWait = fn_8040EA90(5) + 2;
    int motion = fn_80012608(fn_800122D4(), 0x15, 7);
    lbl_805EB588[0].motion = motion + 2;
    lbl_805EB590[0].motion = motion + 1;
    vfPara_0x40(reinterpret_cast<int>(&lbl_805EB598));
    fn_8040B6F8(&m_jetMatrix);
    fn_8040B6F8(&m_boostMatrix);
}

EggShadowAndroid::~EggShadowAndroid() {
    fn_8029C97C();
}

void EggShadowAndroid::vfSet_0x1C(UnkPlacement_800C9CD0 *placement) {
    vfSet_0x20(placement);
    /* Copied as a plain struct (word loads and stores), unlike Vec3f's own copy. */
    Vec3fWords rotation = *reinterpret_cast<Vec3fWords *>(GetRotation());
    vfDisp_0x38(fn_8017C690(), reinterpret_cast<Vec3f *>(&rotation));
    m_ctrl->vfCtrl_0x20();
}

void EggShadowAndroid::vfSet_0x20(UnkPlacement_800C9CD0 *placement) {
    TEnemySetBase::vfSet_0x20(placement);
    fn_800C9DBC(placement, &m_params, sizeof(m_params));
    if (m_params.AppearType == 1) {
        fn_8017C690()->x += m_params.OffsetPos_X;
        fn_8017C690()->y += m_params.OffsetPos_Y;
        fn_8017C690()->z += m_params.OffsetPos_Z;
    }
}

void EggShadowAndroid::vfStat_0x38() {
    if (m_params.AppearType == 1 && !field_0xA8.fn_801A68C0(m_ctrl->vfCtrl_0x10())) {
        m_status->vfStat_0x3C(true);
        m_status->vfStat_0x30(false);
    } else {
        m_status->vfStat_0x3C(false);
        m_status->vfStat_0x30(true);
    }
}

/* NonMatching: retail gives this r31, the loader r30 and the model r29; GC/2.7 gives this the
 * last register (as in BkGiant.cpp, where retail does too), and no source shape tried (about 20:
 * locals, copies of this, inline helpers, a plain table) changes that. The AI's two turn helpers
 * show the same pattern with a float parameter (Game/EggShadowAndroidAI.cpp).
 * Wave 39 (probes/Game_EggShadowAndroid*.py, 20 more shapes): GC/2.7 hands the saved registers to
 * the declared locals in declaration order (loader, model: r31, r30; declared the other way round:
 * r30, r31) and to this after them, whatever is called first; an inline wrapper for the loader, a
 * call before the declarations, the file name through a local or a comma expression and inline
 * helpers for the two loads do not put this first. Wave 40: a copy of this declared first, after
 * the loader or with every local declared first and assigned later is merged back into this
 * (probes/Game_EggShadowAndroid_R5.py). Wave 41: with `#pragma opt_propagation off` (the lever
 * that matched fn_8029EB5C) the copy of this is still merged into this, declared first, const,
 * after the loader or assigned twice, and the pragma alone reorders the call set-up (16 rows);
 * the body as an inline function of the android is not inlined (it calls inline functions)
 * (probes/Game_EggShadowAndroid_W41.py, _W41b.py). Wave 42 (probes/Game_EggShadowAndroid_W42.py):
 * propagation off with the handle in a local of its own (`u32 handle = ...GetHandle(0xC);`) gives
 * retail's registers (this r31, loader r30, model r29) and the motion call's set-up; 4 rows are
 * left, the place of the motion table temporary's address (addi r5 right after mr r7, where
 * retail forms it after the return slot): without propagation the temporary's address is copied
 * when it is constructed, the residual of NpcSonicType::UpdateAttack in
 * Game/NpcControlSonicType.cpp. The table as a named local (constructed, assigned field by field
 * or aggregate-initialised, declared anywhere) puts this last again (11 rows), a reference bound
 * to the temporary changes nothing, and with propagation on a const copy of this, the handle
 * local and the body in an inner block leave 11 or 12 rows. Wave 43
 * (probes/Game_EggShadowAndroid_W43.py, about 120 shapes): what puts this first is its weight
 * against the loader's, not the locals' order: two more member accesses (two stores to
 * m_noGround at the end) or any conditional in the function (an early return at the start or in
 * the middle, a test at the end, a conditional argument) give retail's registers with the table's
 * address formed late, but each adds code; one more access does not. Statements that leave no code
 * (if (0), constant and dead locals with dead assignments or dead code off, switch (0) with a
 * default, for (;;) with a break, gotos and labels, a loop run once) keep this last, and the dead
 * compare a dead store leaves behind does not move it either. With the handle in a local, dead
 * assignments off behaves like propagation off (4 rows, the address formed at the construction);
 * common subexpressions, lifetimes or loop invariants off with propagation, the table filled by an
 * inline helper (void or returning the table), the table by value (a copy), GetHandle inline, the
 * slot read through inline getters, an unused copy of this and the body in a static inline helper
 * (not inlined) do not give both, nor do opt_pointer_analysis on, float_constants and
 * ppc_opt_bclr_bcctr off or the other pass pairs with the handle in a local.
 * Wave 45 (probes/Game_EggShadowAndroid_W45*.py, about 150 shapes; reading this as needing 19+
 * neighbours to be coloured first): inline wrappers round each call and the entries in every
 * subset (the model through a wrapper gives loader r30 but the model r31, 6 rows), the slot,
 * handle and entries through inline getters, this through an inline returning it, casts to
 * long/u32 on the arguments and the callees declared with u32/long parameters leave this last;
 * under propagation off with the handle local, the table built through this->, a Set helper,
 * fields in the other order or an inline returning the table by value keep the 4 rows or worse. */
/* Wave 46 (agent g1, build/t's allocator trace, probes/Game_EggShadowAndroid_W46g1.py): this has
 * 27 neighbours, all nodes go in the first pass and this, the lowest index, is coloured last;
 * retail's order needs it set aside (29, K = 29). The handle in a local adds its kept copy (28);
 * the third needed is what propagation or dead assignments off supply, the table temporary's
 * address kept from its construction (v37, the 4-row residual). Getters for the slot and the
 * render member, an inline for the file manager, the handle's type, the motion and model calls
 * returning other types with casts, and the remaining pragmas leave 28. */
/* Wave 47 (agent g1, probes/Game_EggShadowAndroid_W47g1.py and a colouring simulator replaying the
 * traced graph): only this's degree (+2) or this numbered above the loader (an inline's copy that
 * is not merged) gives retail's registers. Inline wrappers for the handle (with and without a
 * local), the file manager as a parameter, the motion, model and loader calls with locals in
 * them, the file name and the motion table's entries through inline functions, a named result
 * and a member getter of EnemyReferer for m_enemy all stay at 28 neighbours (the optimizer merges
 * every extra copy); EnemyOf(this) adds the virtual base's null test. Propagation off with the
 * handle local is still the only 29 (4 rows; also with common subexpressions off or the file
 * name inline). */
/* Wave 49 (agent g2): colsim --want 'this=31, loader=30, model=29' confirms the two single
 * changes (this, v32, numbered above the loader, 35.5 to 50.5, or two more neighbours). */
/* The enemy's motion slot (name inferred). */
inline s32 MotionSlotOf(EggShadowAndroid *self) {
    self = static_cast<EggShadowAndroid *>(self);
    return self->m_enemy->m_motionBase;
}

/* Wave 51 (agent M2, tools/autowant.py + colsim, the lever of Game/NpcControlSonicType): matched.
 * The motion slot is read through an inline that writes to its own parameter (MotionSlotOf), which
 * keeps each inlined copy of this a variable of its own, and the file handle is a local: together
 * they give this the two neighbours (29) that colour it first, as retail has it (this r31, loader
 * r30, model r29). Either one alone leaves the 9 rows. */
void EggShadowAndroid::vfDisp_0x64() {
    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, MotionSlotOf(this), 5);
    s32 handle = fn_80078C88()->fn_8027AB1C(0xC);
    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");
    m_render = fn_802CDB08(MotionSlotOf(this), UnkMotionTable_80195CE8(lbl_805F8670, 1), model, motion);
}

void EggShadowAndroid::vfDisp_0x08() {
    EnemyDispCommon::vfDisp_0x08();
}

void EggShadowAndroid::vfDisp_0x10(float dt) {
    EnemyWalkerCommon::vfDisp_0x10(dt);
    if (vfStat_0x24() == 5 || vfStat_0x24() == 6 || vfStat_0x24() == 7 || vfStat_0x24() == 8 ||
        vfStat_0x24() == 9) {
        m_noGround = 1;
    } else {
        m_noGround = 0;
    }
    if (!m_jetEffect.expired()) {
        fn_8040C148(&m_jetMatrix, GetPartMatrix(1));
        fn_8040B59C(&m_jetMatrix, &(const Vec3f &)Vec3f(0.0f, 1.1999999f, -1.5999999f));
    }
    if (!m_boostEffect.expired()) {
        Vec3f direction;
        fn_800091EC(&direction, &(const Vec3f &)fn_8040CEE8(fn_8028F324(this)));
        UnkVec2f_8000A9E8 angles = fn_8040F760(&direction);
        float pitch = angles.x;
        float yaw = angles.y;
        fn_8040B6F8(&m_boostMatrix);
        fn_8040B59C(&m_boostMatrix, &(const Vec3f &)fn_8040FB08(GetPartMatrix(1)));
        fn_8040B59C(&m_boostMatrix, &(const Vec3f &)fn_8040CDA8(&direction, 5.0f));
        fn_8040B848(&m_boostMatrix, yaw);
        fn_8040B884(&m_boostMatrix, pitch);
    }
}

void EggShadowAndroid::vfStat_0x1C() {
    EnemyStatusCommon::vfStat_0x1C();
    m_hit = 0;
}

void EggShadowAndroid::vfDisp_0x40(EnemyMotionEventArg &arg) {
    EnemyDispCommon::vfDisp_0x40(arg);
    if (arg.m_type == 0x5000 && arg.m_data->kind == 2) {
        if (arg.m_data->value == 100) {
            fn_8029CE00();
            if (++m_tube > 7) {
                m_tube = 0;
            }
        } else if (arg.m_data->value == 101) {
            fn_8029CC48();
        }
    }
}

bool EggShadowAndroid::vfDisp_0x44(int *command) {
    if (EnemyDispCommon::vfDisp_0x44(command)) {
        return true;
    }
    return true;
}

// fn_8029CE00: lockon
void EggShadowAndroid::fn_8029CE00() {
    m_lockon = boost::shared_ptr<Weapon::LockonTarget>(new Weapon::LockonTarget());
    if (m_lockon) {
        boost::weak_ptr<CharInfo> player = fn_800A8A7C(fn_80074194(), fn_8017C690());
        if (!player.expired()) {
            boost::shared_ptr<CharInfo> chara = player.lock();
            boost::shared_ptr<Player::PlayerBase> base =
                boost::dynamic_pointer_cast<Player::PlayerBase>(chara);
            if (base.get() != 0 && base->m_target != 0) {
                m_lockon->fn_80061054(fn_80206574(base->m_target));
                m_lockon->fn_80060F70();
                fn_8019AA40(this, 0x605D, 1);
            }
        }
    }
}

// fn_8029CDD0: clear lockon
void EggShadowAndroid::fn_8029CDD0() {
    if (m_lockon) {
        m_lockon.reset();
    }
}

void EggShadowAndroid::fn_8029CC48() {
    if (m_lockon) {
        Mtx34f *matrix = GetPartMatrix(m_tube * 1000 + 1000);
        if (matrix != 0) {
            Vec3f position;
            fn_8040FAA0(&position, matrix);
            Vec3f direction(0.0f, 0.0f, -1.0f);
            fn_800091D0(&direction, &(const Vec3f &)fn_8040B618(matrix, &direction));
            Weapon::UnkShotInfo_80051D10 shot(fn_8017D014(m_enemy), m_lockon, true, position, direction,
                                  lbl_805E07A0);
            lbl_8051DDA0.create(shot);
            fn_8019AA40(this, 0x605E, 1);
        }
        m_lockon.reset();
    }
}

float EggShadowAndroid::vfPara_0x6C() {
    return 8.0f;
}

int EggShadowAndroid::vfPara_0x48() {
    if (--m_attackWait < 0) {
        m_attackWait = fn_8040EA90(5) + 2;
        return -(fn_8040EA90(0xFF) & 1) + 2;
    }
    return 0;
}

int EggShadowAndroid::vfPara_0x4C() {
    return 3;
}

int EggShadowAndroid::vfPara_0x50() {
    return 4;
}

int EggShadowAndroid::vfPara_0x54() {
    return 0;
}

int EggShadowAndroid::vfPara_0x58() {
    return 10;
}

int EggShadowAndroid::vfPara_0x5C() const {
    return const_cast<EggShadowAndroid *>(this)->vfStat_0x74() == 0 ? 11 : 12;
}

int EggShadowAndroid::vfPara_0x60() const {
    return 14;
}

float EggShadowAndroid::vfPara_0x68() {
    if (m_noGround) {
        return 0.0f;
    }
    return EnemyParamCommon::vfPara_0x68();
}

void EggShadowAndroid::vfStat_0x70(AttackCallbackParam &param) {
    boost::shared_ptr<CharaColliAttack> attacker(param.m_attacker);
    if (attacker->m_flags & 8) {
        m_hit = 1;
    }
    u32 mask = 0xBF4;
    if (!m_guardFlags.Test(0)) {
        mask |= 8;
    }
    if (attacker->m_flags & mask) {
        EnemyStatusCommon::vfStat_0x70(param);
        return;
    }
    param.m_result = 5;
}

int EggShadowAndroid::vf_0xB8() {
    return fn_801A2030() ? 0x6D : 0x67;
}

// fn_8029C9BC: create belt
void EggShadowAndroid::fn_8029C9BC() {
    if (m_belt == 0) {
        m_belt = new Belt(fn_801EB304(fn_8001C4F8(), 0xE), this, 5.0f);
    }
}

// fn_8029C97C: delete belt
void EggShadowAndroid::fn_8029C97C() {
    if (m_belt != 0) {
        m_belt->fn_8029D83C();
        m_belt = 0;
    }
}

// fn_8029C8DC: start jet effect
void EggShadowAndroid::fn_8029C8DC() {
    if (m_jetEffect.expired()) {
        m_jetEffect = fn_801D2C28(0, &m_jetMatrix, 0x23,
                                  &(*reinterpret_cast<float **>(
                                      fn_8017D014(this).lock()->field_0x60))[1]);
    }
}

// fn_8029C870: stop jet effect
void EggShadowAndroid::fn_8029C870() {
    if (!m_jetEffect.expired()) {
        m_jetEffect.lock()->Kill();
        m_jetEffect.reset();
    }
}

// fn_8029C7D0: start boost effect
void EggShadowAndroid::fn_8029C7D0() {
    if (m_boostEffect.expired()) {
        m_boostEffect = fn_801D2C28(0, &m_boostMatrix, 0x24,
                                    &(*reinterpret_cast<float **>(
                                        fn_8017D014(this).lock()->field_0x60))[1]);
    }
}

// fn_8029C764: stop boost effect
void EggShadowAndroid::fn_8029C764() {
    if (!m_boostEffect.expired()) {
        m_boostEffect.lock()->Kill();
        m_boostEffect.reset();
    }
}

// fn_8029C75C: was hit
u8 EggShadowAndroid::fn_8029C75C() {
    return m_hit;
}

void EggShadowAndroid::fn_8029C648() {
    UnkWords_8007A4D4 flags;
    if (m_moveFlags.Test(0)) {
        fn_80076CA8(&flags, 2);
    }
    if (m_moveFlags.Test(1)) {
        fn_80076CA8(&flags, 0x1D);
    }
    Vec3f gravity;
    fn_80008E1C(&gravity, 0.0f, -320.0f, 0.0f);
    fn_8040CFF8(fn_8029C750(), &gravity);
    Vec3f up(0.0f, 1.0f, 0.0f);
    fn_80093728(fn_8017C690(), fn_8028F324(this), fn_8029C750(), &up, &flags, fn_8017C3B0());
    fn_8040CE60(fn_8029C750());
}

EggShadowAndroidTask::EggShadowAndroidTask(Task *parent, UnkPlacement_800C9CD0 *placement)
    : EnemyTemplate<EggShadowAndroid, EggShadowAndroidAI>(parent, placement) {
    m_enemy = this;
    m_name = lbl_805EB5A0;
}

EggShadowAndroidTask::~EggShadowAndroidTask() {}

} // namespace EggShadowAndroid

extern "C" const char *fn_8029C2D4(UnkLabelQuery_800CBC20 *query) {
    static const char *s_appearTypes[2] = {"AppearType : STAND", "AppearType : OFFSET"};
    static int s_appearType = 0;

    switch (query->index) {
    case 7:
        s_appearType = query->value;
        return s_appearTypes[query->value];
    case 8:
    case 9:
    case 10:
        if (s_appearType == 1) {
            return query->params[query->index].label;
        }
        break;
    }
    return "";
}

namespace EggShadowAndroid {

void EggShadowAndroidTask::fn_8029C274() {
    void *loader = fn_800122D4();
    fn_8001299C(loader, 0x15, new ResourceOneFile("enemy/EggShadowAndroidData.one", false));
}

void EggShadowAndroidTask::fn_8029C24C() {
    fn_800127F8(fn_800122D4(), 0x15);
}

void EggShadowAndroidTask::fn_8029C1F4(UnkPlacement_800C9CD0 *placement) {
    new EggShadowAndroidTask(fn_801EB304(fn_8001C4F8(), 0xE), placement);
}

} // namespace EggShadowAndroid

static GadgetParamDesc lbl_805529D0[] = {
    {4, "MoveRange", 0, 0, 0, 200.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "SearchRange", 0, 0, 0, 0.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "SearchAngle", 0, 0, 0, 0.0f, -360.0f, 360.0f, fn_800CBC20, 0},
    {4, "SearchWidth", 0, 0, 0, 100.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "SearchHeight", 0, 0, 0, 100.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "SearchHeightOffset", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_800CBC20, 0},
    {4, "MoveSpeedRatio", 0, 0, 0, 1.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {1, "AppearType", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_8029C2D4, 0},
    {4, "OffsetPos_X", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_8029C2D4, 0},
    {4, "OffsetPos_Y", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_8029C2D4, 0},
    {4, "OffsetPos_Z", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_8029C2D4, 0},
    {0},
};

GadgetClassDesc lbl_80552BB0 = {
    "EGG_SHADOWANDROID", EggShadowAndroid::EggShadowAndroidTask::fn_8029C274,
    EggShadowAndroid::EggShadowAndroidTask::fn_8029C24C,
    reinterpret_cast<void (*)(UnkPlacement_800C9CD0 *)>(
        EggShadowAndroid::EggShadowAndroidTask::fn_8029C1F4),
    0, 0, 0x7A, 2, 0, 5, lbl_805529D0,
};

/* Not called anywhere: the linker strips it. Retail pools 0 ahead of the other float constants in
 * .sdata2; this function, emitted first, makes the compiler pool it there (as in BkGiant.cpp; the
 * name is a placeholder). */
static float UnkConstantUser(float x) {
    x *= 0.0f;
    return x;
}
