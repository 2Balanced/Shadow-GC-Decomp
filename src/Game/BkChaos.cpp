/* BkChaos (namespace and class names from RTTI; its task's s_taskName is "BkChaos"): the Black
 * Arms chaos, BK_CHAOS in the stage editor (enemy/BkChaosData.one). Its body BkChaos::BkChaos is an
 * EnemyFlyerCommon (Game/BkChaos.h) made of ChibiNum small chaos, BkChaos::BkChibiChaos: with
 * ShapeType CHIBI they fly about the body's home and gather into it after CombineStartTime (never
 * when it is negative), with ShapeType OYA they start gathered. Gathered, the body grows with the
 * chibis in it and attacks; a hit or the vacuum lets them go again, and each chibi can be hit on
 * its own. Its AI is BkChaosAI (Game/BkChaosAI.cpp). File name inferred from the class. Names
 * marked "(name inferred)" and all member names are not original. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first). The unit's code reaches
 * its .data through a pooled base address, so the linker keeps that section whole:
 * Game/CharaColliBaseCharInfo.h and Game/TNumEdit.h supply the RTTI base lists the .data starts
 * with (as in BkSoldier.cpp).
 *
 * Linked (wave 43; probes/Game_BkChaos_W43*.py). The last two functions and the data:
 * - BkChibiChaos::Update (case 1's subtraction, set up r5, r3, r4 by retail): the difference is
 *   written with an operator over the core position's type (operator- below); the inline
 *   Subtract, the direct call and the forms of waves 39-41 gave r4, r5, r3.
 * - StretchCallback (retail: the parameter r31, the node index r27 tested unsigned): copy
 *   propagation off around it, the chaos and the lean read through inline functions, the index as
 *   a u32 ternary and the angles bound to a reference to the returned value. Without the reference
 *   the yaw is loaded into f4 and added into f28 (2 rows); without the inline chaos the index and
 *   the parameter keep each other's registers (waves 39-42: 6 rows at best).
 * - .rodata and .sdata: the body's motion table and BkChaosTask::s_taskName are defined after the
 *   chibi's constructor, behind the RTTI names and records of its two bound callback types.
 * - .data (kept whole): a never-called function at the end of the file uses sp_counted_base's
 *   vtable first, which puts its zeroed copy after EnemyTemplate's as in retail.
 * Wave 39-42 history: StretchCallback had 15 rows (6 with `#pragma opt_propagation off` and
 * `u32 index = param->m_id != 0x1774;`, the bool's clrlwi and the yaw left), Update 2 rows. The
 * upper height test matches since wave 40: the position's height is read through the inline
 * PositionY. Retail also pools 2.0 ahead of Update's constants in .sdata2.
 *
 * What matched the other four (wave 39): vfStat_0x98 takes its attacker through a non-const
 * reference and GetChibiLife is defined over a const chaos - GC/2.7 moves a load above the
 * prologue's stores exactly when the object it reads is const; vfSet_0x20 passes its three
 * values to an inline function (arguments are evaluated right to left); vfDisp_0x40 names the
 * cylinder's two constants; StretchCallback reads field_0x2FC as volatile for its test, because
 * retail loads it again for the decrement. */
#define BK_CHAOS_UNIT
/* See EnemyBaseAI (Game/EnemyAI.h): the area radius helper, fn_8018346C. */
#define ENEMY_BASE_AI_HELPERS

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <string>

/* CharaColliBaseCharInfo.h before TNumEdit.h: the order of the casts sets the order of the RTTI
 * base lists in .data (as in BkLarva.cpp). */
#include "Game/CharaColliBaseCharInfo.h"
#include "Game/TNumEdit.h"

#include "Game/CharInfo.h"
#include "Game/CharCommand.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliAttack.h"
#include "Game/EnemyCharInfo.h"
#include "Game/EnemyRender.h"
#include "Game/Gadget.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetSound.h"
#include "Game/MathConstants.h"
#include "Game/MathTypes.h"
#include "Game/Random.h"
#include "Game/ResourceOneFile.h"
#include "Game/BossDef.h"
#include "Game/DebugDisp.h"
#include "Effect/System/EffectElement.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <boost/function.hpp>
/* After the shared_ptr headers: retail emits the instances of shared_ptr's function templates
 * before those of boost::bind (as in ThrowBomb.cpp). */
#include <boost/bind.hpp>

/* The links of a node of a list of pointers; the node keeps its value after them (see
 * Game/BulletManagerTask.cpp and Game/ElecSecurityCode.h, which declare the same list). */
struct UnkPtrListLink_8001B5B8 {
    /* 0x0 */ UnkPtrListLink_8001B5B8 *prev;
    /* 0x4 */ UnkPtrListLink_8001B5B8 *next;
};

/* A position in the list implementation below. */
struct UnkPtrListPosition_8001B674 {
    UnkPtrListPosition_8001B674(const UnkPtrListPosition_8001B674 &other) : node(other.node) {}

    /* 0x0 */ UnkPtrListLink_8001B5B8 *node;
};

/* The list implementation the game's lists of pointers share. */
struct UnkPtrList_8001B5B8 {
    /* 0x0 */ u32 m_size;
    /* 0x4 */ UnkPtrListLink_8001B5B8 m_end;
};

extern "C" {
/* The list implementation's constructor and destructor, its first and its end position, its
 * size and first value, removing and appending a value (see Game/BulletManagerTask.cpp). */
void fn_8001BE04(UnkPtrList_8001B5B8 *list);
void fn_8001B5B8(UnkPtrList_8001B5B8 *list, short flag);
UnkPtrListPosition_8001B674 fn_8001B6B0(UnkPtrList_8001B5B8 *list);
UnkPtrListPosition_8001B674 fn_8001B674(UnkPtrList_8001B5B8 *list);
u32 fn_80058F00(UnkPtrList_8001B5B8 *list);
void *&fn_80058F48(UnkPtrList_8001B5B8 *list);
void fn_8001B42C(UnkPtrList_8001B5B8 *list, void *const &value);
void fn_8001D820(UnkPtrList_8001B5B8 *list, void *const &value);
}

namespace BkChaos {

class BkChibiChaos;

/* Keeps the inline function that calls it out of line, as the list's members are. */
inline void ChibiListKeep() {}

/* The chibis of a chaos: the game's list of pointers holding BkChibiChaos pointers. Its members
 * are inline and emitted after their users, as the game's list template's are (names inferred). */
class UnkChibiList_802AF998 : public UnkPtrList_8001B5B8 {
  public:
    struct Node : public UnkPtrListLink_8001B5B8 {
        /* 0x8 */ BkChibiChaos *value;
    };

    class iterator {
      public:
        iterator(const iterator &other) : m_node(other.m_node) {
            ChibiListKeep();
        }
        iterator(const UnkPtrListPosition_8001B674 &position) : m_node(position.node) {
            ChibiListKeep();
        }

        BkChibiChaos *&operator*() const {
            ChibiListKeep();
            return static_cast<Node *>(m_node)->value;
        }
        iterator &operator++() {
            ChibiListKeep();
            m_node = m_node->next;
            return *this;
        }
        iterator operator++(int) {
            iterator old(*this);
            m_node = m_node->next;
            return old;
        }
        bool operator!=(const iterator &other) const {
            ChibiListKeep();
            return m_node != other.m_node;
        }

        /* 0x0 */ UnkPtrListLink_8001B5B8 *m_node;
    };

    UnkChibiList_802AF998() {
        ChibiListKeep();
        fn_8001BE04(this);
    }
    ~UnkChibiList_802AF998() {
        ChibiListKeep();
        fn_8001B5B8(this, 0);
    }

    iterator fn_802AFA08() {
        return iterator(fn_8001B6B0(this));
    }
    iterator fn_802AF998() {
        return iterator(fn_8001B674(this));
    }
    u32 size() {
        return fn_80058F00(this);
    }
    BkChibiChaos *&fn_802B0B50() {
        ChibiListKeep();
        return reinterpret_cast<BkChibiChaos *&>(fn_80058F48(this));
    }
    void fn_802B2A5C(BkChibiChaos *const &value) {
        ChibiListKeep();
        fn_8001D820(this, reinterpret_cast<void *const &>(value));
    }
    void fn_802B1E78(BkChibiChaos *const &value) {
        ChibiListKeep();
        fn_8001B42C(this, reinterpret_cast<void *const &>(value));
    }
};

} // namespace BkChaos

#include "Game/BkChaos.h"

using Effect::System::EffectElement;
using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;
using SonicteamUSA::System::CharaColli::CharaColliBase;

/* MSL's std::fabs for floats, which the game calls out of line (as in BkSoldier.cpp). */
namespace std {
float fabs(float x);
}

/* The cursor a parameter's label callback receives (layout as in Helicopter.cpp; the value of a
 * float parameter is at 0xC). */
class UnkLabelQuery_800CBC20 {
  public:
    /* 0x0 */ const GadgetParamDesc *params;
    /* 0x4 */ s32 index; /* the parameter being shown */
    /* 0x8 */ s32 value; /* its current value */
    /* 0xC */ float fvalue;
};

/* Target (class name from RTTI; see EnemyTarget.cpp). */
class Target {
  public:
    void fn_800CCE38(const Vec3f *position);

    void Activate() {
        m_flags |= 1;
    }
    void Deactivate() {
        m_flags &= ~1;
    }

    /* 0x00 */ u8 field_0x0[0x30];
    /* 0x30 */ u32 m_flags;
};

/* What a motion passes to its node callbacks (layout as in BlackBull0412ModeCtrlUnit.cpp). */
struct _stMtnCallbackParam {
    /* 0x0 */ void *m_frame; /* the node's matrix */
    /* 0x4 */ void *m_data;
    /* 0x8 */ s32 m_id;
};
struct _stMtnPlayWork;

/* The matrix stack (as in MotionPlayWork.cpp). */
struct MotionMatrixStack {
    /* 0x0 */ Mtx34f *m_matrices;
    /* 0x4 */ s32 m_size;
    /* 0x8 */ s32 m_top;
};
extern MotionMatrixStack *lbl_805F13A8;

class UnkUVAnimManager_801EB994;
UnkUVAnimManager_801EB994 *fn_8010A458();

/* a - b (0x8000AD64, Game/CameraAdjust.cpp). */
Vec3f operator-(const Vec3f &a, const Vec3f &b);

extern "C" {
/* The enemies' shared helpers (behaviour inferred). */
void fn_8019AA40(Enemy *enemy, u16 sound, int arg);
UnkSoundHandle_801D3DC8 fn_8019A908(Enemy *enemy, u16 sound, int arg);
/* The distance from the enemy to a point, and the enemy's centre (behaviours inferred). */
float fn_8019B298(Enemy *enemy, const Vec3f *point);
Vec3f *fn_80198BD8(Enemy *enemy);
/* Resources and models (see BkSoldier.cpp). */
void *fn_80012684(void *loader, int slot, int kind);
void *fn_80012608(void *loader, int slot, int kind);
void *fn_8001277C(void *loader, int slot, int kind);
boost::shared_ptr<EnemyRender> fn_802CDB08(int slot, const UnkEnemyMotionTable_801A7D90 &table, void *model,
                                           void *motion);
boost::shared_ptr<EnemyRender> fn_802CD8E4(int slot, const UnkEnemyMotionTable_801A7D90 &table);
/* The model: its motion work, a node's matrix, hiding and showing it, its fade, placing it and
 * its update (behaviours inferred). */
_stMtnPlayWork *fn_802CD420(EnemyRender *render);
Mtx34f *fn_802CD560(EnemyRender *render, int node);
void fn_802CD5CC(EnemyRender *render);
void fn_802CD5F0(EnemyRender *render);
void fn_802CD638(EnemyRender *render, float alpha);
void fn_802CD768(EnemyRender *render, const Vec3f *position, const Vec3f *rotation);
void fn_802CD7E8(EnemyRender *render);
/* A motion's node callbacks (see BossCallbackContainer.cpp). */
void fn_80415808(_stMtnPlayWork *work, int id, void (*callback)(_stMtnCallbackParam *), void *data);
Mtx34f *fn_80415E70(_stMtnPlayWork *work, int node);
/* The matrix of a node, and back (see BkSoldier.cpp). */
void fn_80016370(Mtx34f *matrix, void *node);
void fn_800163F4(void *node, const Mtx34f *matrix);
/* The UV animations (see EggMecaCtrlUnit.cpp). */
void fn_801EB660(UnkUVAnimManager_801EB994 *manager, const std::string &name, void *data);
void fn_801EB550(UnkUVAnimManager_801EB994 *manager, const std::string &name);
/* The kind of a model's motion (behaviour inferred). */
u16 fn_801A4494(void *model);
/* The collider of the status: the attack collider's shape and its size (see
 * EnemyStatusCommon.cpp). */
void fn_801A9540(EnemyCharaColliModule *module, int part);
void fn_801A9508(EnemyCharaColliModule *module, int part);
void fn_801A95B4(EnemyCharaColliModule *module, float size);
/* Effects at a matrix and a position (see BkWorm.cpp). */
boost::weak_ptr<EffectElement> fn_801A1ED8(const Mtx34f *matrix, int id);
boost::weak_ptr<EffectElement> fn_801A1E48(const Mtx34f *matrix, int id);
boost::weak_ptr<EffectElement> fn_801A1F1C(const Vec3f *position, int id);
/* The collider manager, a collider of the shapes of an attack table, its attack collision and
 * the callbacks (see EggPierrot.cpp). */
void *fn_80021B08(void);
void *fn_8019A890(int slot, int index);
boost::shared_ptr<CharaColliBase> fn_800C81F4(void *manager, boost::weak_ptr<CharInfo> info,
                                              const void *shapes, int type, u16 typeArg);
boost::weak_ptr<CharaColliAttack> fn_800C4374(void *manager,
                                              boost::shared_ptr<CharaColliBase> collider);
void fn_80054DD0(CharaColliAttack *attack, int arg1, int arg2, float arg3, const AttackCallback &onHit,
                 const AttackCallback &onEnd);
void fn_80096B64(CharaColliAttack *attack, int arg1, const AttackCallback &callback);
/* Targets (see BKTank.cpp). */
boost::shared_ptr<Target> fn_801E7128(const boost::weak_ptr<CharInfo> &owner, int flags);
/* Sounds (see ThrowBomb.cpp). */
void *fn_80053164(void);
void fn_801D54F4(void *manager, int id, const CharInfo *source, int arg3, int arg4);
/* Whether the attacker was the player (see BkLarva.cpp). */
bool fn_8021C958(const boost::shared_ptr<CharInfo> &attacker);
/* The vacuum command's owner, and the vacuum taking the enemy's model (see BkLarva.cpp). */
boost::weak_ptr<CharInfo> fn_801DADFC(VacuumCommand *command);
void fn_8028CFC4(VacuumCommand *command, const boost::shared_ptr<EnemyRender> &render,
                 const Vec3f *position, const Vec3f *rotation, int arg4);
/* The debug print. */
void fn_803A953C(const char *format, ...);
/* The smaller of two floats, and whether a float is zero (behaviours inferred). */
const float &fn_800704AC(const float &a, const float &b);
bool fn_8000B044(float value);
/* Moves position by velocity and velocity by acceleration (behaviour inferred). */
void fn_804103E8(Vec3f *position, Vec3f *velocity, const Vec3f *acceleration, float drag,
                 float dt);
/* Moves an angle toward a target (behaviour inferred). */
float fn_8040F314(float value, float target, float step);
/* The angles of a direction (behaviour inferred). */
UnkVec2f_8000A9E8 fn_8040F760(const Vec3f *direction);
/* Vector and matrix routines (see BkLarva.cpp and Cage.cpp). */
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);
Vec3f fn_8040CDA8(const Vec3f *v, float scale);
Vec3f fn_800091A4(const Vec3f *v, float scale);
Vec3f fn_8040CEE8(const Vec3f *v);
Vec3f fn_8040D0AC(const Vec3f *v, float angle);
void fn_8040CE38(Vec3f *v, float scale);
void fn_8040CE60(Vec3f *vector);
void fn_8040CFF8(Vec3f *v, const Vec3f *value);
void fn_8040E970(Vec3f *vector);
Vec3f fn_800496F8(const Mtx34f *matrix);
Vec3f fn_8040B67C(const Mtx34f *matrix, const Vec3f *point);
Mtx34f fn_8040BEF8(const Mtx34f *matrix);
void fn_8040B790(Mtx34f *matrix, const Vec3f *scale);
void fn_8040BAC4(Mtx34f *matrix, const Mtx34f *other);
void fn_804114D0(Vec3f *translation, const Mtx34f *matrix);
}

/* Turns current toward target by at most step (0x8012773C; see Game/AngleUtil.h, which this unit
 * does not include: its inline copy would be emitted here). */
float fn_8012773C(float target, float current, float step);

/* fn_8040CD74 called as returning a - b by value (see ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);
/* fn_800496F8 called as returning a vector the game copies out of line (not original: the game's
 * vector class has its copy constructor out of line). */
typedef Fn8040CopyVector3 (*MatrixTranslationFn)(const Mtx34f *matrix);

/* a - b through fn_8040CD74, for a vector returned by value (the game's vector class's operator;
 * written as an operator, GC/2.7 sets up the call's arguments in retail's order r5, r3, r4, where
 * an inline function or the direct call gives r4, r5, r3; probes/Game_BkChaos_W43.py). */
inline Vec3f operator-(const Fn8040CopyVector3 &a, const Vec3f &b) {
    return ((VectorSubtractFn)fn_8040CD74)(reinterpret_cast<const Vec3f *>(&a), &b);
}

/* The vector type's out-of-line assignment and addition (names inferred; as in BkLarva.cpp). */
inline void AssignVector(Vec3f &dst, const Vec3f &src) {
    fn_800091D0(&dst, &src);
}
inline void AddVector(Vec3f &dst, const Vec3f &value) {
    fn_8040CFF8(&dst, &value);
}
inline void ScaleVector(Vec3f &v, float scale) {
    fn_8040CE38(&v, scale);
}

/* v / scale (not original). */
inline Vec3f operator/(const Vec3f &v, float scale) {
    return fn_8040CDA8(&v, 1.0f / scale);
}

/* Degrees to radians (name inferred; as in BalloonGenerator.cpp). */
inline float fn_8000AB90(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* A motion table built in place (not original; as in BkWorm.cpp). */
struct UnkMotionTable_80195CE8 : public UnkEnemyMotionTable_801A7D90 {
    UnkMotionTable_80195CE8(const UnkEnemyMotionEntry_80195CE8 *e, s32 c) {
        entries = e;
        count = c;
    }
};

/* The chaos's home and the time its chibis take to gather (names inferred; inline, so they are
 * read before the statements that use them, as retail has it). */
inline Vec3f *fn_80322BCC(Enemy *enemy) {
    return &enemy->Enemy::field_0x48;
}

/* Three floats copied as a plain struct (not original; as in BkGiant.cpp). */
struct Vec3fWords {
    float x;
    float y;
    float z;
};

/* The vectors an attack passes (offsets from OnHit; names inferred; as in BkLarva.cpp). */
#define HIT_POSITION(param) (*reinterpret_cast<Vec3f *>(&(param).field_0x8[0x18 - 0x8]))
#define HIT_DIRECTION(param) (*reinterpret_cast<Vec3f *>(&(param).field_0x8[0x34 - 0x8]))

/* A value (name inferred). As a call it is not a constant expression, so the range below is
 * stored by a static initializer, as in retail (as in VehicleArrow.cpp). */
inline float DynamicFloat(float value) {
    return value;
}

/* How close the target has to be for the rolling attack, by the chaos's size (name inferred). */
// lbl_805F0484: roll range
static const float lbl_805F0484 = DynamicFloat(50.0f);

namespace BkChaos {

/* BkChaos::BkChibiChaos (class name from the RTTI of its callback binders): one of the small chaos
 * a chaos is made of. Its state: 0 flying about the body's home, 1 flying into the body, 2 flying
 * out of it, 3 in it, 4 hit (names inferred). */
class BkChibiChaos {
  public:
    BkChibiChaos(BkChaos *owner);
    ~BkChibiChaos();

    Fn8040CopyVector3 fn_802B1D20();
    void fn_802B1C94();
    void fn_802B14A4(float dt);
    void fn_802B1418(AttackCallbackParam &param);
    void fn_802B1320(AttackCallbackParam &param);
    void fn_802B1178(CharCommand &command);
    void fn_802B2D3C(AttackCallbackParam &param) {}

    /* 0x00 */ s32 m_state;
    /* 0x04 */ u32 field_0x4;
    /* 0x08 */ BkChaos *m_owner;
    /* 0x0C */ boost::shared_ptr<UnkEnemyInfo_8017D014> m_info;
    /* 0x14 */ boost::shared_ptr<CharaColliBase> m_collider;
    /* 0x1C */ boost::shared_ptr<EnemyRender> m_render;
    /* 0x24 */ boost::shared_ptr<Target> m_target;
    /* 0x2C */ u32 m_flags; /* 1 leave the body, 2 gather, 4 gone */
    /* 0x30 */ Vec3f m_offset;
};
SIZE_ASSERT(BkChibiChaos, 0x3C);

/* BkChaos::BkChaosTask (class name from RTTI; vtable 0x805564A4): the task that runs a chaos. */
class BkChaosTask : public EnemyTemplate<BkChaos, BkChaosAI> {
  public:
    BkChaosTask(Task *parent, UnkPlacement_800C9CD0 *placement);
    virtual ~BkChaosTask();

    /* The stage editor's hooks (names inferred). */
    static void fn_802AF300(UnkPlacement_800C9CD0 *placement);
    static void fn_802AF380();
    static void fn_802AF358();

    static const char *lbl_805EBBB0;
};
SIZE_ASSERT(BkChaosTask, 0x3F8);

} // namespace BkChaos

/* The motion tables (steps in .sdata2 and .rodata). */
static const MotionSequenceStep lbl_805F88C0[] = {{3, -1, -1, 10, 1}};
static const MotionSequenceStep lbl_805F88C8[] = {{3, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_805F88D0[] = {{2, -1, -1, 10, 0}};
static const MotionSequenceStep lbl_805F88D8[] = {{1, -1, -1, 10, 0}};
static const MotionSequence lbl_804FD558[] = {
    {lbl_805F88C0, 1, -3}, {lbl_805F88C8, 1, -3}, {lbl_805F88D0, 1, -3}, {lbl_805F88D8, 1, -3},
};
static const MotionSequenceTable lbl_805F88E0 = {lbl_804FD558, 4};

/* The chibi's model's motion table. */
static const UnkEnemyMotionEntry_80195CE8 lbl_804FD578[] = {{9, -1}, {10, 2000}, {6, 2000}};

namespace BkChaos {

inline float GetCombineTime(BkChaos *chaos) {
    return chaos->m_params.CombineTime;
}

BkChibiChaos::BkChibiChaos(BkChaos *owner) : m_owner(owner) {
    m_flags = 0;
    m_info = fn_801A0030(0xA3);
    fn_8019FD64(reinterpret_cast<EnemyCharInfo *>(m_info.get()),
                boost::bind(&BkChibiChaos::fn_802B1178, this, _1));
    fn_800091D0(&m_info->m_position, &m_owner->Enemy::field_0x48);
    m_render = fn_802CD8E4(0x11, UnkMotionTable_80195CE8(lbl_804FD578, 3));
    if (m_render.get() != 0) {
        fn_802CD768(m_render.get(), &m_info->m_position, &m_info->m_rotation);
        fn_802CD7E8(m_render.get());
    }
    void *shapes = fn_8019A890(0x11, 0xD);
    if (m_render.get() != 0 && m_info.get() != 0 && shapes != 0) {
        m_collider = fn_800C81F4(fn_80021B08(), boost::weak_ptr<CharInfo>(m_info), shapes, 5, 0);
        m_collider->SetField2C(1);
        boost::weak_ptr<CharaColliAttack> attack(fn_800C4374(fn_80021B08(), m_collider));
        if (boost::shared_ptr<CharaColliAttack> collision = attack.lock()) {
            fn_80054DD0(collision.get(), 1, 1, 1.0f,
                        AttackCallback(boost::bind(&BkChibiChaos::fn_802B1418, this, _1)),
                        AttackCallback(boost::bind(&BkChibiChaos::fn_802B2D3C, this, _1)));
            fn_80096B64(collision.get(), 1,
                        AttackCallback(boost::bind(&BkChibiChaos::fn_802B1320, this, _1)));
        }
    }
    m_target = fn_801E7128(boost::weak_ptr<CharInfo>(m_info), 0x20C80);
    m_owner->m_chibis.fn_802B2A5C(this);
    if (m_owner->m_params.ShapeType == 0) {
        m_state = 0;
        fn_802B1C94();
        fn_800091D0(&m_offset, &(const Vec3f &)Vec3f(fn_8040EC80(10.0f, fn_8018346C(m_owner)), 0.0f, 0.0f));
        AssignVector(m_offset, fn_8040D0AC(&m_offset, fn_8040EC80(0.0f, 2.0f * lbl_805FAD38)));
        m_offset.y = fn_8040EC80(m_owner->m_minY, m_owner->m_maxY);
        m_collider->vf_0x0C(-1);
        m_target->Activate();
        fn_802CD5F0(m_render.get());
    } else {
        m_state = 3;
        m_collider->vf_0x10(-1);
        m_target->Deactivate();
        fn_802CD5CC(m_render.get());
        m_owner->m_combined++;
    }
}

} // namespace BkChaos

/* The body's model's motion table. Defined after the chibi's constructor: retail has it in .rodata
 * behind the names of the constructor's two bound callback types, which GC/2.7 creates while it
 * reads the constructor. */
static const UnkEnemyMotionEntry_80195CE8 lbl_804FD6FC[] = {{8, -1}, {4, -1}, {7, 5000}};

namespace BkChaos {

/* Defined here for the same reason: retail has it in .sdata behind the callback types' RTTI
 * records. */
const char *BkChaosTask::lbl_805EBBB0 = "BkChaos";

BkChibiChaos::~BkChibiChaos() {
    m_owner->m_chibis.fn_802B1E78(this);
}

// fn_802B1D20: random point
Fn8040CopyVector3 BkChibiChaos::fn_802B1D20() {
    Vec3f point(fn_8040EC80(10.0f, fn_8018346C(m_owner)), 0.0f, 0.0f);
    AssignVector(point, fn_8040D0AC(&point, fn_8040EC80(0.0f, 2.0f * lbl_805FAD38)));
    point.x += m_owner->Enemy::field_0x48.x;
    point.y = fn_8040EC80(m_owner->m_minY, m_owner->m_maxY);
    point.z += m_owner->Enemy::field_0x48.z;
    return Fn8040CopyVector3(point);
}

// fn_802B1C94: scatter
void BkChibiChaos::fn_802B1C94() {
    fn_800091D0(&m_info->m_position, &reinterpret_cast<const Vec3f &>(fn_802B1D20()));
    UnkVec2f_8000A9E8 angles = fn_8040F760(&(m_info->m_position - *fn_80198BD8(m_owner)));
    m_info->m_rotation.x = angles.x;
    m_info->m_rotation.y = angles.y;
}

/* The character's height (name inferred). Read through an inline function, the position is loaded
 * before m_maxY in the upper height test below, which compares m_maxY with it as retail does
 * (wave 40, probes/Game_BkChaos_R2.py). */
inline float PositionY(CharInfo *info) {
    return info->m_position.y;
}

void BkChibiChaos::fn_802B14A4(float dt) {
    if (m_flags & 4) {
        delete this;
        return;
    }
    switch (m_state) {
    case 0: {
        float turn = dt * fn_8000AB90(0.5f);
        AssignVector(m_offset, fn_8040D0AC(&m_offset, fn_8040EC80(-turn, turn)));
        m_offset.y = 0.8f * m_offset.y + 0.2f * fn_8040EC80(m_owner->m_minY, m_owner->m_maxY);
        Vec3f target;
        fn_800091EC(&target, &m_owner->Enemy::field_0x48);
        target.x += m_offset.x;
        target.y = m_offset.y;
        target.z += m_offset.z;
        const Vec3f &toTarget = ((VectorSubtractFn)fn_8040CD74)(&target, &m_info->m_position);
        fn_800091D0(&m_info->field_0x24, &toTarget);
        ScaleVector(m_info->field_0x24, fn_8040EC80(0.0f, 1.0f));
        for (UnkChibiList_802AF998::iterator it = m_owner->m_chibis.fn_802AFA08(); it != m_owner->m_chibis.fn_802AF998();) {
            BkChibiChaos *other = *it++;
            if (other == this) {
                continue;
            }
            Vec3f away;
            fn_800091EC(&away, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                                   &m_info->m_position, &other->m_info->m_position));
            float distance = fn_8040CF50(&away);
            if (distance > 0.1f && distance < 50.0f) {
                AddVector(m_info->field_0x24,
                          fn_800091A4(&(const Vec3f &)fn_8040CEE8(&away), 10.0f) / distance);
            }
        }
        fn_804103E8(&m_info->m_position, &m_info->field_0x18, &m_info->field_0x24, 0.1f, dt);
        UnkVec2f_8000A9E8 angles = fn_8040F760(&m_info->field_0x18);
        m_info->m_rotation.x = fn_8040F314(m_info->m_rotation.x, angles.x, 0.1f);
        m_info->m_rotation.y = fn_8040F314(m_info->m_rotation.y, angles.y, 0.1f);
        Vec3f fromHome;
        fn_800091EC(&fromHome, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                                   &m_info->m_position, &m_owner->Enemy::field_0x48));
        fromHome.y = 0.0f;
        if (fn_8040CF50(&fromHome) > fn_8018346C(m_owner)) {
            Vec3f edge;
            fn_800091EC(&edge, &(const Vec3f &)fn_8040CDD0(
                                   &(const Vec3f &)fn_8040CDA8(&(const Vec3f &)fn_8040CEE8(&fromHome),
                                                               fn_8018346C(m_owner)),
                                   fn_80322BCC(m_owner)));
            m_info->m_position.x = edge.x;
            m_info->m_position.z = edge.z;
        }
        if (m_info->m_position.y < m_owner->m_minY) {
            m_info->m_position.y = m_owner->m_minY;
            m_info->field_0x18.y = 0.0f;
        }
        if (m_owner->m_maxY < PositionY(m_info.get())) {
            m_info->m_position.y = m_owner->m_maxY;
            m_info->field_0x18.y = 0.0f;
        }
        if (m_flags & 2) {
            m_state = 1;
        }
        break;
    }
    case 1: {
        Vec3f toCore;
        fn_800091EC(&toCore, &(const Vec3f &)(m_owner->fn_802AF888() - m_info->m_position));
        Vec3f velocity;
        fn_800091EC(&velocity,
                    &(const Vec3f &)fn_8040CDA8(
                        &(const Vec3f &)fn_8040CDA8(&(const Vec3f &)fn_8040CEE8(&toCore),
                                                    fn_8018346C(m_owner)),
                        1.0f / GetCombineTime(m_owner)));
        fn_800091D0(&m_info->field_0x18, &velocity);
        fn_804103E8(&m_info->m_position, &m_info->field_0x18, &lbl_805E07A0, 0.1f, dt);
        UnkVec2f_8000A9E8 angles = fn_8040F760(&m_info->field_0x18);
        m_info->m_rotation.x = fn_8040F314(m_info->m_rotation.x, angles.x, 0.1f);
        m_info->m_rotation.y = fn_8040F314(m_info->m_rotation.y, angles.y, 0.1f);
        if (fn_8040CF50(&toCore) < dt * fn_8040CF50(&velocity)) {
            m_collider->vf_0x10(-1);
            m_target->Deactivate();
            fn_802CD5CC(m_render.get());
            m_state = 3;
            m_owner->m_combined++;
            fn_801D54F4(fn_80053164(), 0x606E, m_info.get(), 0, 1);
        }
        break;
    }
    case 2: {
        Vec3f toPoint;
        fn_800091EC(&toPoint, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                                  &m_offset, &m_info->m_position));
        float distance = fn_8040CF50(&toPoint);
        if (distance > 0.01f) {
            float speed = distance / 0.9f;
            speed = fn_800704AC(speed, fn_8018346C(m_owner) / GetCombineTime(m_owner));
            Vec3f velocity;
            fn_800091EC(&velocity,
                        &(const Vec3f &)fn_8040CDA8(&(const Vec3f &)fn_8040CDA8(&toPoint, speed),
                                                    1.0f / distance));
            if (!fn_8000B044(dt)) {
                const Vec3f &acceleration = fn_8040CDA8(
                    &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&velocity, &m_info->field_0x18),
                    1.0f / dt);
                fn_800091D0(&m_info->field_0x24, &acceleration);
            } else {
                fn_8040CE60(&m_info->field_0x24);
            }
        } else {
            fn_8040CE60(&m_info->field_0x24);
        }
        fn_804103E8(&m_info->m_position, &m_info->field_0x18, &m_info->field_0x24, 0.1f, dt);
        UnkVec2f_8000A9E8 angles = fn_8040F760(&m_info->field_0x18);
        m_info->m_rotation.x = fn_8040F314(m_info->m_rotation.x, angles.x, 0.1f);
        m_info->m_rotation.y = fn_8040F314(m_info->m_rotation.y, angles.y, 0.1f);
        if (distance < 5.0f) {
            m_state = 1;
        }
        break;
    }
    case 3:
        if (m_flags & 1) {
            m_flags &= ~1;
            m_collider->vf_0x0C(-1);
            m_target->Activate();
            fn_802CD5F0(m_render.get());
            m_owner->m_combined--;
            fn_800091D0(&m_info->m_position,
                        &reinterpret_cast<const Vec3f &>(m_owner->fn_802AF888()));
            fn_800091D0(&m_offset, &reinterpret_cast<const Vec3f &>(fn_802B1D20()));
            m_state = 2;
            break;
        }
        return;
    case 4:
        fn_801A1F1C(&m_info->m_position, 0x2D0);
        delete this;
        return;
    }
    fn_802CD638(m_render.get(), m_owner->Enemy::field_0xEC);
    fn_802CD768(m_render.get(), &m_info->m_position, &m_info->m_rotation);
    fn_802CD7E8(m_render.get());
    m_target->fn_800CCE38(&m_info->m_position);
}

/* Not called anywhere: the linker strips it. Retail pools 2 ahead of Update's float constants in
 * .sdata2; this function, emitted just before Update, makes the compiler pool it there (the name
 * is a placeholder). */
static float UnkConstantUser2(float x) {
    return x * 2.0f;
}

void BkChibiChaos::fn_802B1418(AttackCallbackParam &param) {
    boost::shared_ptr<CharInfo> attacker = param.m_attacker.lock()->m_owner.lock();
    fn_800091D0(&HIT_DIRECTION(param), &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                                           &HIT_POSITION(param), &attacker->m_position));
}

void BkChibiChaos::fn_802B1320(AttackCallbackParam &param) {
    if (param.m_damage > 0.0f) {
        param.m_result = 1;
        boost::shared_ptr<CharaColliAttack> attack = param.m_attacker.lock();
        if (attack.get() != 0) {
            boost::shared_ptr<CharInfo> attacker = attack->m_owner.lock();
            m_owner->m_hits++;
            m_owner->fn_802AFD80(attacker);
            m_owner->fn_802AFA44();
        }
        m_state = 4;
    } else {
        param.m_result = 8;
    }
}

void BkChibiChaos::fn_802B1178(CharCommand &command) {
    switch (command.TypeId()) {
    case 0x14:
        if (m_render.get() != 0) {
            VacuumCommand *vacuum = static_cast<VacuumCommand *>(&command);
            fn_8028CFC4(vacuum, m_render, &m_info->m_position, &m_info->m_rotation, 1);
            boost::shared_ptr<CharInfo> attacker = fn_801DADFC(vacuum).lock();
            m_owner->fn_802AFD80(attacker);
            m_owner->fn_802AFA44();
            m_flags |= 4;
        }
        command.Flags() |= 2;
    }
    if (!(command.Flags() & 2)) {
        command.vf_0x0C(boost::weak_ptr<CharInfo>(m_info));
    }
    if (!(command.Flags() & 2)) {
        command.Flags() |= 2;
        fn_803A953C("Command isn't Received ! : (%d)%s\n",
                    *reinterpret_cast<const u16 *>(command.field_0x4), command.vf_0x14());
    }
}

/* The motion's node callbacks (names inferred). The body's scale follows its size. */
// fn_802B112C: scale callback
static void fn_802B112C(_stMtnCallbackParam *param) {
    float size = *static_cast<float *>(param->m_data);
    Vec3f scale(size, size, size);
    fn_8040B790(&lbl_805F13A8->m_matrices[lbl_805F13A8->m_top], &scale);
}

/* A node follows node 3000. */
// fn_802B10C4: follow callback
static void fn_802B10C4(_stMtnCallbackParam *param) {
    Vec3f position;
    /* A named node: retail moves the call's result through r0 (as in BkLarva.cpp). */
    Mtx34f *node = fn_80415E70(static_cast<_stMtnPlayWork *>(param->m_data), 3000);
    fn_804114D0(&position, node);
    static_cast<Mtx34f *>(param->m_frame)->values[0][3] = position.x;
    static_cast<Mtx34f *>(param->m_frame)->values[1][3] = position.y;
    static_cast<Mtx34f *>(param->m_frame)->values[2][3] = position.z;
}

/* The chaos a motion callback's parameter carries (name inferred). */
static inline BkChaos *ChaosOf(const _stMtnCallbackParam *param) {
    return static_cast<BkChaos *>(param->m_data);
}

/* How far a stretching node leans for scale; the two nodes lean opposite ways (name inferred). */
static inline float Lean(float scale, u32 index) {
    return (1.0f - scale) * (index ? 0.0012f : -0.0012f);
}

/* The two stretching nodes lean toward the target and stretch with its distance. Copy propagation
 * off, the chaos and the lean read through inline functions, the node index as a u32 and the
 * angles bound to a reference to the returned value give retail's registers (wave 43,
 * probes/Game_BkChaos_W43b.py to _W43f.py). */
#pragma opt_propagation off
// fn_802B0DC8: stretch callback
static void fn_802B0DC8(_stMtnCallbackParam *param) {
    BkChaos *chaos = ChaosOf(param);
    Mtx34f matrix;
    fn_80016370(&matrix, param->m_frame);
    float stretch = 1.0f;
    float scale;
    float pitch = 0.0f;
    float yaw = pitch;
    Vec3f toTarget;
    fn_800091EC(&toTarget, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&chaos->Enemy::field_0x6C,
                                                                          chaos->fn_8017C690()));
    float distance = fn_8040CF50(&toTarget);
    scale = 1.0f;
    float reach = 50.0f * chaos->m_size;
    if (distance > reach) {
        scale = distance / reach;
    }
    u32 index = param->m_id == 0x1774 ? 0 : 1;
    if (fn_801A4494(chaos->vfDisp_0x1C()) == 1) {
        Vec3f local;
        fn_800091EC(&local, &(const Vec3f &)fn_8040B67C(&(const Mtx34f &)fn_8040BEF8(&matrix),
                                                        &chaos->Enemy::field_0x6C));
        Vec3f direction;
        fn_800091EC(&direction, &(const Vec3f &)fn_8040CEE8(&local));
        const UnkVec2f_8000A9E8 &angles = fn_8040F760(&direction);
        pitch = angles.x;
        yaw = angles.y;
        yaw += Lean(scale, index);
        if (yaw > fn_8000AB90(60.0f)) {
            yaw = fn_8000AB90(60.0f);
        } else if (yaw < -fn_8000AB90(60.0f)) {
            yaw = -fn_8000AB90(60.0f);
        }
        if (pitch > fn_8000AB90(40.0f)) {
            pitch = fn_8000AB90(40.0f);
        } else if (pitch < fn_8000AB90(-80.0f)) {
            pitch = fn_8000AB90(-80.0f);
        }
        /* Read as volatile (not original as far as is known): retail loads the count again for
         * the decrement, which GC/2.7 only does for a volatile object. */
        if (*(volatile s32 *)&chaos->field_0x2FC > 0) {
            stretch = scale;
            chaos->field_0x2FC--;
        }
    }
    float turn = 10.0f * chaos->fn_8017C3B0();
    float rate = (scale / 0.16666667f) * chaos->fn_8017C3B0();
    chaos->m_tilt[index].y = fn_8012773C(yaw, chaos->m_tilt[index].y, turn);
    chaos->m_tilt[index].x = fn_8012773C(pitch, chaos->m_tilt[index].x, turn);
    chaos->m_tilt[index].z = fn_8012773C(0.0f, chaos->m_tilt[index].z, turn);
    float value = chaos->m_tiltRate[index];
    if (stretch > value) {
        value += rate;
        if (value > stretch) {
            value = stretch;
        }
    } else if (stretch < value) {
        value -= rate;
        if (value < stretch) {
            value = stretch;
        }
    } else {
        value = stretch;
    }
    chaos->m_tiltRate[index] = value;
    Mtx34f rotation;
    fn_8040B6F8(&rotation);
    fn_8001E070(&rotation, &chaos->m_tilt[index], 1);
    fn_8040B720(&rotation, 1.0f, 1.0f, chaos->m_tiltRate[index]);
    fn_8040BAC4(&matrix, &rotation);
    fn_800163F4(param->m_frame, &matrix);
}
#pragma opt_propagation reset

BkChaos::BkChaos() : EnemyFlyerCommon(10), m_minY(0.0f), m_maxY(0.0f) {
    m_enemy = this;
    vfPara_0x40(reinterpret_cast<int>(&lbl_805F88E0));
    m_combined = 0;
    m_hits = 0;
    m_combineTimer = 0.0f;
    void *loader = fn_800122D4();
    void *body = fn_8001277C(loader, m_motionBase, 4);
    fn_801EB660(fn_8010A458(), "CHAOSBODY_UVA", body);
    void *drop = fn_8001277C(loader, m_motionBase, 6);
    fn_801EB660(fn_8010A458(), "CHIBIDROP_UVA", drop);
    fn_8040E970(&m_tilt[0]);
    fn_8040E970(&m_tilt[1]);
    m_tiltRate[0] = 1.0f;
    m_tiltRate[1] = 1.0f;
    field_0x2FC = 0;
    field_0x300 = 0;
}

BkChaos::~BkChaos() {
    if (!m_effect.expired()) {
        m_effect.lock()->Stop();
        m_effect.reset();
    }
    m_sound.fn_801D455C();
    m_rollSound.fn_801D455C();
    while (m_chibis.size() != 0) {
        delete m_chibis.fn_802B0B50();
    }
    if (m_render.get() != 0) {
        _stMtnPlayWork *work = fn_802CD420(m_render.get());
        if (work != 0) {
            fn_80415808(work, 0x1773, 0, 0);
            fn_80415808(work, 0xFA0, 0, 0);
            fn_80415808(work, 0x1776, 0, 0);
            fn_80415808(work, 0x1774, 0, 0);
        }
    }
    fn_801EB550(fn_8010A458(), "CHIBIDROP_UVA");
    fn_801EB550(fn_8010A458(), "CHAOSBODY_UVA");
}

void BkChaos::vfSet_0x1C(UnkPlacement_800C9CD0 *placement) {
    vfSet_0x20(placement);
    /* Copied as a plain struct (word loads and stores), unlike Vec3f's own copy. */
    Vec3fWords rotation = *reinterpret_cast<Vec3fWords *>(GetRotation());
    vfDisp_0x38(fn_8017C690(), reinterpret_cast<Vec3f *>(&rotation));
    m_ctrl->vfCtrl_0x20();
}

/* An inline function: GC/2.7 evaluates its arguments right to left, which is the order retail
 * loads MoveHeightOffset and MoveHeight in, ahead of the call. */
inline void BkChaos::fn_80168798(float y, float height, float offset) {
    m_maxY = offset + (y + height);
    m_minY = offset + (y - height);
}

void BkChaos::vfSet_0x20(UnkPlacement_800C9CD0 *placement) {
    TEnemySetBase::vfSet_0x20(placement);
    fn_800C9DBC(placement, &m_params, sizeof(m_params));
    fn_80168798(fn_8017C690()->y, m_params.MoveHeight, m_params.MoveHeightOffset);
    if (m_params.ShapeType == 0) {
        if (m_params.CombineStartTime > 0.0f) {
            m_state = 0;
            m_combineTimer = m_params.CombineStartTime;
        } else {
            m_state = 1;
        }
    } else {
        m_state = 2;
    }
    m_size = m_combined / 5.0f;
}

void BkChaos::vfStat_0x38() {
    m_status->vfStat_0x3C(false);
    m_status->vfStat_0x30(true);
}

void BkChaos::vfDisp_0x64() {
    void *loader = fn_800122D4();
    int slot = m_motionBase;
    void *model = fn_80012684(loader, slot, 0xB);
    void *motion = fn_80012608(loader, slot, 0xE);
    m_render = fn_802CDB08(slot, UnkMotionTable_80195CE8(lbl_804FD6FC, 3), model, motion);
    _stMtnPlayWork *work = fn_802CD420(m_render.get());
    if (work != 0) {
        fn_80415808(work, 0x1773, fn_802B112C, &m_size);
        fn_80415808(work, 0xFA0, fn_802B10C4, work);
        fn_80415808(work, 0x1776, fn_802B0DC8, this);
        fn_80415808(work, 0x1774, fn_802B0DC8, this);
    }
}

} // namespace BkChaos

/* Slot 0x10 of the status, its update: it takes the frame time, which Game/Enemy.h does not
 * declare, so it is defined under its symbol (as in EnemyStatusCommon.cpp). */
extern "C" void vfStat_0x10__17EnemyStatusCommonFv(EnemyStatusCommon *status, float dt);

extern "C" void vfStat_0x10__Q27BkChaos7BkChaosFv(BkChaos::BkChaos *self, float dt) {
    vfStat_0x10__17EnemyStatusCommonFv(&static_cast<EnemyStatusCommon &>(*self), dt);
    if (self->m_size > 0.0f) {
        fn_801A9540(&self->EnemyStatusCommon::field_0x8, 0x1F40);
        fn_801A95B4(&self->EnemyStatusCommon::field_0x8, 15.0f * self->m_size);
    } else {
        fn_801A9508(&self->EnemyStatusCommon::field_0x8, 0x1F40);
    }
    switch (self->m_state) {
    case 0:
        if ((self->m_combineTimer -= dt) < 0.0f) {
            self->fn_802AFA44();
        }
        break;
    case 1:
        if (self->m_sound.m_id != 0) {
            self->m_sound.fn_801D455C();
        }
        break;
    case 2:
        if (self->m_sound.m_id == 0) {
            self->m_sound = fn_8019A908(self, 0x6070, 1);
        }
        break;
    }
}

namespace BkChaos {

void BkChaos::vfDisp_0x08() {
    EnemyDispCommon::vfDisp_0x08();
    for (int i = 0; i < m_params.ChibiNum; i++) {
        new BkChibiChaos(this);
    }
}

void BkChaos::vfDisp_0x10(float dt) {
    fn_802AF7D4();
    EnemyDispCommon::vfDisp_0x10(dt);
    if (m_size > 0.2f) {
        if (m_effect.expired()) {
            m_effect = fn_801A1E48(GetPartMatrix(0x1F40), 0x2AB);
        }
    } else if (!m_effect.expired()) {
        m_effect.lock()->Stop();
        m_effect.reset();
    }
    if (field_0x300) {
        field_0x300 = 0;
        if (m_rollSound.m_id == 0) {
            m_rollSound = fn_8019A908(this, 0x6073, 1);
        }
    } else {
        m_rollSound.fn_801D455C();
    }
    m_attack.fn_802DC724();
    for (UnkChibiList_802AF998::iterator it = m_chibis.fn_802AFA08(); it != m_chibis.fn_802AF998();) {
        (*it++)->fn_802B14A4(dt);
    }
}

void BkChaos::vfDisp_0x40(EnemyMotionEventArg &arg) {
    EnemyDispCommon::vfDisp_0x40(arg);
    if (m_size > 0.0f && arg.m_type == 0xD000) {
        EnemyMotionEventArg::fn_8010B27C *data = arg.m_data;
        Vec3f left;
        fn_800091EC(&left, &(const Vec3f &)fn_800496F8(GetPartMatrix(0x177A)));
        Vec3f right;
        fn_800091EC(&right, &(const Vec3f &)fn_800496F8(GetPartMatrix(0x1784)));
        Vec3f center;
        fn_800091EC(&center, &(const Vec3f &)fn_8040CDA8(
                                 &(const Vec3f &)fn_8040CDD0(&left, &right), 0.5f));
        switch (data->value) {
        case 1: {
            field_0x2FC += 2;
            UnkSphere_80035CEC sphere(lbl_805E07A0, 10.0f * (0.5f * m_size));
            m_attack.fn_802DC764(EnemyAttack::UnkDesc_802B01B0(data->value, 1, EnemyAttack::UnkDesc_802B01B0::UnkShape_802B0200(0, &sphere),
                                           boost::weak_ptr<CharInfo>(fn_8017D014(this))),
                         reinterpret_cast<CharInfo *>(&center));
            break;
        }
        case 0: {
            field_0x300 = 1;
            /* Named: with the literals in the products GC/2.7 multiplies them the other way
             * round. */
            float halfHeight = 5.0f;
            float radius = 30.0f;
            UnkCylinder_80034854 cylinder(lbl_805E07A0, m_size * halfHeight, m_size * radius,
                                          Vec3f(90.0f * (lbl_805FAD38 / 180.0f), 0.0f, 0.0f), 0);
            m_attack.fn_802DC764(EnemyAttack::UnkDesc_802B01B0(data->value, 1, EnemyAttack::UnkDesc_802B01B0::UnkShape_802B0200(3, &cylinder),
                                           boost::weak_ptr<CharInfo>(fn_8017D014(this))),
                         reinterpret_cast<CharInfo *>(&center));
            break;
        }
        }
    }
}

bool BkChaos::vfDisp_0x44(int *command) {
    if (EnemyDispCommon::vfDisp_0x44(command)) {
        return true;
    }
    switch (*command) {
    case 0x1C:
        fn_8019AA40(this, 0x6072, 1);
        break;
    }
    return true;
}

void BkChaos::vfDisp_0x4C() {
    Mtx34f *matrix = GetPartMatrix(0x1388);
    if (matrix != 0) {
        fn_801A1ED8(matrix, 0x72);
    }
    matrix = GetPartMatrix(0x1F40);
    if (matrix != 0) {
        fn_801A1ED8(matrix, 0x1F3);
    }
    fn_8019AA40(this, 0x6007, 1);
}

/* A view of the chaos's primary vtable (not original): the status's slot 0x98 takes the attacker,
 * which Game/Enemy.h does not declare (see vfStat_0x98 below), and the chaos calls it through its
 * own copy of the slot, at 0x244 of the vtable at 0x18. The slots before it are placeholders. */
#define BK_CHAOS_SLOT(n) virtual void slot##n();
#define BK_CHAOS_SLOTS10(n)                                                                          BK_CHAOS_SLOT(n##0) BK_CHAOS_SLOT(n##1) BK_CHAOS_SLOT(n##2) BK_CHAOS_SLOT(n##3)                  BK_CHAOS_SLOT(n##4) BK_CHAOS_SLOT(n##5) BK_CHAOS_SLOT(n##6) BK_CHAOS_SLOT(n##7)                  BK_CHAOS_SLOT(n##8) BK_CHAOS_SLOT(n##9)
class BkChaosSlotView {
  public:
    /* 0x00 */ u8 field_0x0[0x18];
    /* 143 slots, 0x08 to 0x240. */
    BK_CHAOS_SLOTS10(0) BK_CHAOS_SLOTS10(1) BK_CHAOS_SLOTS10(2) BK_CHAOS_SLOTS10(3)
    BK_CHAOS_SLOTS10(4) BK_CHAOS_SLOTS10(5) BK_CHAOS_SLOTS10(6) BK_CHAOS_SLOTS10(7)
    BK_CHAOS_SLOTS10(8) BK_CHAOS_SLOTS10(9) BK_CHAOS_SLOTS10(10) BK_CHAOS_SLOTS10(11)
    BK_CHAOS_SLOTS10(12) BK_CHAOS_SLOTS10(13) BK_CHAOS_SLOT(140) BK_CHAOS_SLOT(141)
    BK_CHAOS_SLOT(142)
    /* 0x244 */ virtual void vfStat_0x98(const boost::shared_ptr<CharInfo> &attacker);
};

// fn_802AFD80: take hit
void BkChaos::fn_802AFD80(boost::shared_ptr<CharInfo> attacker) {
    field_0x7C -= fn_802AFD14();
    if (field_0x7C <= 0.0f) {
        field_0x76 = 1;
        if (attacker.get() != 0) {
            reinterpret_cast<BkChaosSlotView *>(this)->vfStat_0x98(attacker);
            if (fn_8021C958(attacker)) {
                EnemyStatusCommon::m_flags.Set(0xC);
            }
        }
    }
}

} // namespace BkChaos

/* Defined under its symbol over a const chaos (as GetViewport in Game/CameraScreenSet.cpp): only
 * for a const object does GC/2.7 read ChibiNum and m_hits above the prologue's stores, the way
 * retail does. */
extern "C" float fn_802AFD14__Q27BkChaos7BkChaosFv(const BkChaos::BkChaos *self) {
    int count = self->m_params.ChibiNum - self->m_hits;
    if (count > 0) {
        return const_cast<BkChaos::BkChaos *>(self)->vf_0xAC() / count;
    }
    return self->m_params.MaxLife;
}

namespace BkChaos {

float BkChaos::vfPara_0x6C() {
    return m_params.MaxLife;
}

int BkChaos::vfPara_0x48() {
    return 0;
}

int BkChaos::vfPara_0x4C() {
    return vfPara_0x48();
}

int BkChaos::vfPara_0x54() {
    return vfPara_0x48();
}

int BkChaos::vfPara_0x5C() const {
    return 1;
}

// fn_802AFC0C: is target near
bool BkChaos::fn_802AFC0C() {
    Vec3f target;
    fn_800091EC(&target, static_cast<Vec3f *>(m_enemy->m_ctrl->vfCtrl_0x10()));
    if (std::fabs(target.y) < 20.0f) {
        target.y = 0.0f;
        if (fn_8019B298(this, &target) < lbl_805F0484 * m_size) {
            return true;
        }
    }
    return false;
}

int BkChaos::vfPara_0x58() {
    return fn_802AFC0C() ? 2 : 3;
}

void BkChaos::vfStat_0x70(AttackCallbackParam &param) {
    EnemyStatusCommon::vfStat_0x70(param);
    if (field_0x76) {
        for (UnkChibiList_802AF998::iterator it = m_chibis.fn_802AFA08(); it != m_chibis.fn_802AF998(); ++it) {
            (*it)->m_state = 4;
        }
    } else {
        fn_802AFA44();
        fn_802AF8E0();
    }
}

int BkChaos::vf_0xB8() {
    return 0x61;
}

} // namespace BkChaos

/* Slot 0x98 of the status: it takes the attacker, which Game/Enemy.h does not declare, so it is
 * defined under its symbol (as vfStat_0x10 above). */
extern "C" void vfStat_0x98__17EnemyStatusCommonFv(EnemyStatusCommon *status,
                                                    const boost::shared_ptr<CharInfo> &attacker);

extern "C" void vfStat_0x98__Q27BkChaos7BkChaosFv(BkChaos::BkChaos *self,
                                                   boost::shared_ptr<CharInfo> &attacker) {
    if (attacker.get() != 0) {
        for (int i = 0; i < self->m_params.ChibiNum; i++) {
            vfStat_0x98__17EnemyStatusCommonFv(&static_cast<EnemyStatusCommon &>(*self), attacker);
        }
    }
}

namespace BkChaos {

// fn_802AFA44: gather
void BkChaos::fn_802AFA44() {
    m_state = 2;
    for (UnkChibiList_802AF998::iterator it = m_chibis.fn_802AFA08(); it != m_chibis.fn_802AF998(); ++it) {
        (*it)->m_flags |= 2;
    }
}

// fn_802AF8E0: release chibis
void BkChaos::fn_802AF8E0() {
    for (UnkChibiList_802AF998::iterator it = m_chibis.fn_802AFA08(); it != m_chibis.fn_802AF998(); ++it) {
        BkChibiChaos *chibi = *it;
        if (chibi->m_state == 3) {
            chibi->m_flags |= 1;
        }
    }
    fn_8019AA40(this, 0x606D, 1);
}

// fn_802AF888: get core position
Fn8040CopyVector3 BkChaos::fn_802AF888() {
    Mtx34f *matrix = fn_802CD560(m_render.get(), 0x1773);
    if (matrix != 0) {
        return ((MatrixTranslationFn)fn_800496F8)(matrix);
    }
    return Fn8040CopyVector3(lbl_805E07A0);
}

// fn_802AF7D4: update size
void BkChaos::fn_802AF7D4() {
    float size = m_combined / 5.0f;
    if (size >= m_size) {
        if ((m_size += 3.0f * fn_8017C3B0()) > size) {
            m_size = size;
        }
    } else if ((m_size -= 4.0f * fn_8017C3B0()) < size) {
        m_size = size;
    }
}

BkChaosTask::BkChaosTask(Task *parent, UnkPlacement_800C9CD0 *placement)
    : EnemyTemplate<BkChaos, BkChaosAI>(parent, placement) {
    m_enemy = this;
    m_name = lbl_805EBBB0;
}

BkChaosTask::~BkChaosTask() {}

} // namespace BkChaos

extern "C" const char *fn_802AF3E0(UnkLabelQuery_800CBC20 *query) {
    static const char *s_shapeTypes[2] = {"ShapeType : CHIBI", "ShapeType : OYA"};
    static int s_shapeType = 0;

    switch (query->index) {
    case 7:
        s_shapeType = query->value;
        return s_shapeTypes[query->value];
    case 11:
        if (s_shapeType == 0) {
            if (query->fvalue < 0.0f) {
                return "Not Combine !";
            }
            return query->params[query->index].label;
        }
        break;
    }
    return "";
}

namespace BkChaos {

void BkChaosTask::fn_802AF380() {
    void *loader = fn_800122D4();
    fn_8001299C(loader, 0x11, new ResourceOneFile("enemy/BkChaosData.one", false));
}

void BkChaosTask::fn_802AF358() {
    fn_800127F8(fn_800122D4(), 0x11);
}

void BkChaosTask::fn_802AF300(UnkPlacement_800C9CD0 *placement) {
    new BkChaosTask(fn_801EB304(fn_8001C4F8(), 0xE), placement);
}

} // namespace BkChaos

static GadgetParamDesc lbl_80555D78[] = {
    {4, "MoveRange", 0, 0, 0, 200.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "SearchRange", 0, 0, 0, 0.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "SearchAngle", 0, 0, 0, 0.0f, -360.0f, 360.0f, fn_800CBC20, 0},
    {4, "SearchWidth", 0, 0, 0, 100.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "SearchHeight", 0, 0, 0, 100.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "SearchHeightOffset", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_800CBC20, 0},
    {4, "MaxLife", 0, 0, 0, 20.0f, 1.0f, 65536.0f, fn_800CBC20, 0},
    {1, "ShapeType", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_802AF3E0, 0},
    {1, "ChibiNum", 2, 2, 0x10000, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {4, "MoveHeight", 0, 0, 0, 100.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "MoveHeightOffset", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_800CBC20, 0},
    {4, "CombineStartTime", 0, 0, 0, 1.0f, -65536.0f, 65536.0f, fn_802AF3E0, 0},
    {4, "CombineTime", 0, 0, 0, 1.0f, 0.1f, 65536.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_80555FA8 = {
    "BK_CHAOS", BkChaos::BkChaosTask::fn_802AF380, BkChaos::BkChaosTask::fn_802AF358,
    reinterpret_cast<void (*)(UnkPlacement_800C9CD0 *)>(BkChaos::BkChaosTask::fn_802AF300), 0, 0,
    0x92, 2, 0, 5, lbl_80555D78,
};

/* Not called anywhere: the linker strips it. Retail pools 0 and 0.5 ahead of the other float
 * constants in .sdata2; this function, emitted first, makes the compiler pool them there (as in
 * BkGiant.cpp; the name is a placeholder). */
static float UnkConstantUser(float x) {
    x *= 0.0f;
    x *= 0.5f;
    return x;
}

/* Not original: never called (the linker drops it). It uses sp_counted_base's vtable (through the
 * destructor, called explicitly) in the first function GC/2.7 generates, so that vtable's zeroed
 * copy comes after EnemyTemplate's in .data, where retail has it; first used by vfDisp_0x4C's
 * weak_ptr, it came ahead of it. */
void BkChaosCountedBaseOrder_(boost::detail::sp_counted_base *base) {
    base->boost::detail::sp_counted_base::~sp_counted_base();
}
