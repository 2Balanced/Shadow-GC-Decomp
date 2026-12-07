/* Player::Shadow::ShadowMotion (class name from RTTI; bases Task and Player::PlayerMotion): the
 * motion of Shadow. Once the player's model resource is ready it loads the motion, the model,
 * the hands (Player::Shadow::MotionHand), the eyes (Player::Shadow::MotionEye) and the extra
 * models (Player::Shadow::MotionSub), hooks its callbacks on the skeleton's nodes (the head, the
 * held object, the arms and the inverse-kinematics slots), then each frame places the motion on
 * the player and moves the player by the motion's root. Each motion of a table brings two step
 * callbacks that pick the motion to play. The file name comes from the class; function, member
 * and helper names are inferred. Definitions are in reverse address order (deferred inlining
 * emits functions last-defined first). */
#define MSL_RUNTIME_ERROR_STRING
#define PLAYER_MOTION_MEMBERS
#define PLAYER_MOTION_HAND_MATRIX
#define PLAYER_MOTION_SLOT_ARGS
#define PLAYER_OBJECT_MEMBERS
#define PLAYER_PICKUP_SLOT
#define PLAYER_TARGET_BOOL_SLOT_10
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Game/CharaColliBaseCharInfo.h"
#include "Game/DevilDoomCtrlUnit.h"
#include "Game/MathTypes.h"
#include "Game/Player.h"
#include "Game/PlayerShadowMotionEye.h"
#include "Game/PlayerShadowMotionFiles.h"
#include "Game/PlayerShadowMotionSub.h"
#include "Game/PlayerWeaponBase.h"
#include "Game/Quaternion.h"
#include "Game/Task.h"
#include "Game/UnkMatrix_800B1304.h"
#include "boost/scoped_ptr.hpp"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

using boost::shared_ptr;
using Player::PlayerBase;

struct RpClump;
struct _stMtnPlayWork;
class PickupCharInfo;

/* The game has one shared copy of std::swap for boost::function's any_pointer (0x80019164), which
 * function1::swap calls (see Game/PlayerMotionEvent.h). */
namespace std {
void swap(boost::detail::function::any_pointer &a, boost::detail::function::any_pointer &b);
}

extern "C" {
/* PlayerMotion's own functions (see Game/NpcSonicMotion.cpp; behaviour inferred). */
bool fn_800A9E1C(const boost::shared_ptr<PlayerBase> &player);
void fn_800A9E48(Player::PlayerMotion *motion);
void fn_800A9EA0(Player::PlayerMotion *motion);
float fn_800A9EF8(Player::PlayerMotion *motion);
void fn_800A9F9C(Player::PlayerMotion *motion, float frame);
float fn_800AA064(Player::PlayerMotion *motion);
void fn_800AA0D4(Player::PlayerMotion *motion);
void fn_800AA404(Player::PlayerMotion *motion);
UnkClumpFade_80027D5C *fn_800AA584(Player::PlayerMotion *motion);
int fn_80093C60(const boost::shared_ptr<PlayerBase> *player, const Vec3f *direction);

/* The resource loader and its files (see Game/PlayerShadowMotionHand.cpp). */
void *fn_800122D4(void);
s32 fn_80012408(void *loader, s32 model);
void *fn_80012684(void *loader, s32 file, s32 index);
s32 fn_80012608(void *loader, s32 file, s32 index);
RpClump *fn_8001277C(void *loader, s32 file, s32 index);
s32 fn_80078C4C(PlayerBase *player);

/* Motions (see Game/PlayerShadowMotionHand.cpp). */
_stMtnPlayWork *fn_8041B908(void *data, int arg1);
void fn_8041B884(_stMtnPlayWork *work);
void fn_80415EA4(_stMtnPlayWork *work);
Mtx34f *fn_80415E70(_stMtnPlayWork *work, int node);
void fn_80416E20(_stMtnPlayWork *work, int arg1, float frame);
void fn_80416DC8(_stMtnPlayWork *work, int arg1, float dt);
void fn_80415E34(_stMtnPlayWork *work, Vec3f *position);
void fn_80415BDC(_stMtnPlayWork *work, const Vec3f *delta);
void fn_8041734C(_stMtnPlayWork *work, const void *node);
/* Hooks a callback on a node of a motion; the callback gets the node and data (behaviour
 * inferred). */
void fn_80415808(_stMtnPlayWork *work, int node, void (*callback)(void *), void *data);

/* Clumps (see Game/PlayerShadowMotionHand.cpp). */
RpClump *fn_80457090(RpClump *clump);
void fn_80457468(RpClump *clump);
void *fn_8046256C(RpClump *clump);
void fn_804623EC(void *world, RpClump *clump);
void fn_804622FC(void *world, RpClump *clump);
void fn_80038198(RpClump *clump, UnkClumpFade_80027D5C *fade);
void *fn_80169364(RpClump *clump);
int fn_80169350(void *frame);
void fn_800159AC(UnkClumpUpdater_80015A7C *updater);
void fn_80038F94(RpClump *clump);
void fn_80038FC0(RpClump *clump);
void fn_8006CAE4(Player::UnkClumpList_8006CAE4 *list, RpClump *const *clump);

/* Flag words and the player's state bits. */
void fn_80014E10(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_8006CD78(const u32 *bits, int bit);
void fn_80076CA8(u32 *bits, int bit);

/* The player: its front and up, an update, its shadow, and a point in its frame (behaviour
 * inferred). */
Vec3f fn_80079698(PlayerBase *player);
Vec3f fn_800796DC(PlayerBase *player);
void fn_80079860(PlayerBase *player);
void fn_803563D0(void *shadow, float arg1);
Vec3f fn_80079628(PlayerBase *player, const Vec3f *offset);
/* The weapon type's reach (behaviour inferred). */
float fn_8005B904(int type);
/* Places a carried object (see Game/PlayerBehaviorPickupObject.cpp). */
void fn_801E41C4(PickupCharInfo *object, const Mtx34f *matrix);

/* A node's matrix, read and written (behaviour inferred). */
void fn_80016370(Mtx34f *matrix, void *node);
void fn_800163F4(void *node, const Mtx34f *matrix);
/* Two-bone inverse kinematics of the arms, and the head's turn (behaviour inferred). */
void fn_80015DBC(Mtx34f *upper, Mtx34f *lower, Mtx34f *hand, const Vec3f *target, const Mtx34f *pole,
                 float arg1, float arg2, float arg3);
void fn_80015B60(Mtx34f *upper, Mtx34f *lower, Mtx34f *hand, const Vec3f *target, const Mtx34f *pole,
                 float arg1, float arg2, float arg3);
void fn_80015DE0(Mtx34f *upper, Mtx34f *lower, float arg1, float arg2, const Vec3f *target, void *node);
/* Arc cosine; a clamp; a random value in [0, 1) (see Game/PlayerTargetBase.cpp). */
float fn_80015D68(float value);
const float &fn_80070460(const float &value, const float &low, const float &high);
float fn_8040EE90(void);

/* Vectors. */
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);
Vec3f fn_8040CEE8(const Vec3f *v);
float fn_8040CE74(Vec3f *v);
void fn_8040CE60(Vec3f *v);
float fn_8040CF90(const Vec3f *a, const Vec3f *b);
Vec3f fn_8040CFB8(const Vec3f *a, const Vec3f *b);
void fn_8040CFF8(Vec3f *vector, const Vec3f *value);
Vec3f fn_8040D0AC(const Vec3f *v, float angle);
Vec3f fn_8040D118(const Vec3f *v, float angle);
Vec3f fn_80016284(const Vec3f *v);
void fn_8040F990(Vec3f *along, Vec3f *across, const Vec3f *vector, const Vec3f *normal);
Vec3f fn_8040F364(const Vec3f *forward, const Vec3f *up);
UnkVec2f_8000A9E8 fn_8040F760(const Vec3f *direction);
void fn_8040E988(UnkVec2f_8000A9E8 *angles);

/* Matrices and quaternions. */
Vec3f fn_8040B67C(const Mtx34f *matrix, const Vec3f *point);
Vec3f fn_8040FB08(const Mtx34f *matrix);
void fn_8040FA20(Mtx34f *matrix, const Vec3f *translation);
void fn_8040BAC4(Mtx34f *matrix, const Mtx34f *other);
Mtx34f fn_8040BEF8(const Mtx34f *matrix);
Mtx34f fn_8040EFA4(const Mtx34f *a, const Mtx34f *b, float t);
Mtx34f fn_80049778(const Vec3f *axis, float angle);
Mtx34f fn_8001E044(const Mtx34f *a, const Mtx34f *b);
Mtx34f fn_8040B228(const UnkQuatf_801B1DD4 *rotation);
void fn_8040B8C0(Mtx34f *matrix, const UnkQuatf_801B1DD4 *rotation);
UnkQuatf_801B1DD4 fn_8040C55C(const Mtx34f *matrix);
UnkQuatf_801B1DD4 fn_8040C3EC(const UnkQuatf_801B1DD4 *from, const UnkQuatf_801B1DD4 *to, float t);
void fn_8040C908(UnkQuatf_801B1DD4 *q);
void fn_8007A34C(UnkQuatf_801B1DD4 *rotation, const UnkQuatf_801B1DD4 *value);
}

namespace std {
float fabs(float x);
}

/* fn_8040CD74 and fn_8040B034 called as returning their result by value. */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);
typedef Mtx34f (*TranslationFn)(const Vec3f *offset);

/* Passes a returned value on by address (as in Game/NpcSonicMotion.cpp). */
inline const Vec3f &Ref(const Vec3f &vector) {
    return vector;
}

inline const Mtx34f &RefM(const Mtx34f &matrix) {
    return matrix;
}

inline const UnkQuatf_801B1DD4 &RefQ(const UnkQuatf_801B1DD4 &q) {
    return q;
}

/* fn_8040B228 called with the matrix to fill. */
typedef void (*QuatToMatrixFn)(Mtx34f *matrix, const UnkQuatf_801B1DD4 *rotation);

extern const float lbl_805FAD38; /* pi */

/* A node of a motion as fn_800163F4 fills it (struct name unknown; see
 * Game/PlayerShadowMotionHand.cpp). */
struct UnkMotionNodeMtx_800163F4 {
    /* 0x00 */ u8 field_0x0[0x30];
};

/* The fields of a player the motion reads (names inferred). */
struct UnkShadowFields_800B10CC {
    const Mtx34f *Matrix() const {
        return &m_matrix;
    }

    /* 0x000 */ Vec3f m_position;
    /* 0x00C */ Vec3f m_rotation;
    /* 0x018 */ Vec3f m_front;
    /* 0x024 */ u8 field_0x24[0xB4 - 0x24];
    /* 0x0B4 */ u32 m_motionFlags;
    /* 0x0B8 */ u8 field_0xB8[0xC4 - 0xB8];
    /* 0x0C4 */ Vec3f m_velocity;
    /* 0x0D0 */ u8 field_0xD0[0xF4 - 0xD0];
    /* 0x0F4 */ Vec3f m_up;
    /* 0x100 */ u8 field_0x100[0x198 - 0x100];
    /* 0x198 */ Mtx34f m_matrix;
    /* 0x1C8 */ Vec3f m_normal;
};

/* The player's shadow (struct name unknown): whether it is on, and its height. */
struct UnkShadow_800B3538 {
    /* 0x00 */ u8 field_0x0[0x20];
    /* 0x20 */ float m_height;
    /* 0x24 */ u8 m_on;
};

#define Fields(player) reinterpret_cast<UnkShadowFields_800B10CC *>(player)

inline UnkShadow_800B3538 *ShadowOf(PlayerBase *player) {
    return *reinterpret_cast<UnkShadow_800B3538 **>(reinterpret_cast<u8 *>(player) + 0x278);
}

/* The player's matrix and kind (names inferred). */
/* Matrix copy and product through inline wrappers (names inferred): an operator-> in their
 * arguments is called out of line, as retail does. */
inline void CopyMatrix(Mtx34f &to, const Mtx34f &from) {
    fn_8040C148(&to, &from);
}

inline void MultiplyMatrix(Mtx34f &to, const Mtx34f &by) {
    fn_8040BAC4(&to, &by);
}

inline s32 KindOf(PlayerBase *player) {
    return player->m_kind;
}

/* The stage (class name unknown; see Game/BulletManagerTask.cpp). */
struct UnkWorldEntry_8051D208 {
    /* 0x00 */ u8 field_0x0[0x10];
    /* 0x10 */ void *m_world;
    /* 0x14 */ u8 field_0x14[0x18 - 0x14];
};
extern UnkWorldEntry_8051D208 lbl_8051D208[];

class UnkStage_8003A840 {
  public:
    UnkWorldEntry_8051D208 *GetAreas() {
        return lbl_8051D208;
    }
    void *fn_800593D0(int area) {
        return GetAreas()[area].m_world;
    }
};

extern "C" UnkStage_8003A840 *fn_8003A840(void);

/* Puts clump in world (name inferred; as in Game/NpcMotion.cpp). */
inline void SetClumpWorld(RpClump *clump, void *world) {
    void *current = fn_8046256C(clump);
    if (current != world) {
        if (current != 0) {
            fn_804623EC(current, clump);
        }
        fn_804622FC(world, clump);
    }
}

/* What MotionHand's SetMotion gets (see Game/PlayerShadowMotionHand.cpp). */
struct UnkHandMotion_800B07FC {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ s32 m_left;
    /* 0x8 */ s32 m_right;
};

inline const Vec3f &RefAim(const Player::AimPosition &position) {
    return reinterpret_cast<const Vec3f &>(position);
}

namespace Player {
namespace Shadow {

class UnkMotionHandImpl_800B007C;

/* MotionHand (Game/PlayerShadowMotionHand.cpp). */
class MotionHand : public Task {
  public:
    MotionHand(Task *parent, const shared_ptr<PlayerBase> &player, const UnkMotionFiles_800ADE78 &files);
    virtual ~MotionHand();
    virtual void Tick(float dt);

    void fn_800AFFF0();
    void fn_800B0014();
    void fn_800B0038(_stMtnPlayWork **left, _stMtnPlayWork **right);
    Mtx34f *fn_800B0084(int node);
    void fn_800B00F0(float time);
    void SetMotion(const UnkHandMotion_800B07FC *motion, float blendTime);
    void fn_800B0148(int pose, float blend);
    void fn_800B019C(int slot);
    void fn_800B01C0(UnkClumpList_8006CAE4 *list);
    void fn_800B01E4();

    /* 0x28 */ boost::scoped_ptr<UnkMotionHandImpl_800B007C> m_impl;
    /* 0x2C */ u32 pad_0x2C; /* the class size is a multiple of 8 */
};

class ShadowMotion;

/* What a node callback gets (struct name unknown): the node's frame and the motion. */
struct UnkNodeArgs_800B10CC {
    /* 0x0 */ void *m_frame;
    /* 0x4 */ ShadowMotion *m_motion;
};

/* The callback of an inverse-kinematics slot (class name unknown; as
 * UnkMotionEventCallback_8007B470 in Game/PlayerMotionEvent.h). */
class UnkIKCallback_800B4D30 {
  public:
    UnkIKCallback_800B4D30 &operator=(const IKCallback &f) {
        m_function = f;
        return *this;
    }
    UnkIKCallback_800B4D30 &fn_800B4F0C() {
        m_function.clear();
        return *this;
    }
    bool fn_800B27D0() const {
        return !m_function.empty();
    }
    bool fn_800B27B0() const {
        return fn_800B27D0();
    }
    void fn_800B2784(IKEventArgs &args) {
        if (!m_function.empty()) {
            m_function(args);
        }
    }

    /* 0x0 */ IKCallback m_function;
};

/* An inverse-kinematics slot (struct name unknown): the arm's three bones, the matrix the hand is
 * held at, the callback that places the target, whether the matrix or the callback is used, and
 * the weight. */
struct UnkIKSlot_800B1264 {
    /* Defined at the end of the file, where retail emits them. */
    UnkIKSlot_800B1264();
    ~UnkIKSlot_800B1264();

    /* 0x00 */ UnkMatrix_800B1304 m_bones[3];
    /* 0x90 */ Mtx34f m_matrix;
    /* 0xC0 */ UnkIKCallback_800B4D30 m_callback;
    /* 0xCC */ u8 m_active;
    /* 0xD0 */ float m_weight;
};

/* The head's rotation (struct name unknown). */
struct UnkHeadTurn_800B1308 {
    /* Defined ahead of Update, at the end of the file, where retail emits it. */
    UnkHeadTurn_800B1308();
    void SetIdentity() {
        fn_8040C908(&m_rotation);
    }
    void fn_800B1308(UnkNodeArgs_800B10CC *args, float dt);

    /* 0x0 */ UnkQuatf_801B1DD4 m_rotation;
};

/* What a motion runs before and after the motion is placed each frame (struct name unknown). */
typedef void (ShadowMotion::*StepFunc)();

struct MotionSteps {
    StepFunc m_before;
    StepFunc m_after;
};

/* A motion of the table (struct name unknown): its index in the model's motions (-1: none), the
 * index it switches to once the player allows (-1: none), the hands' pose and its steps. */
struct MotionEntry {
    /* 0x0 */ s32 m_index;
    /* 0x4 */ s32 m_nextIndex;
    /* 0x8 */ s32 m_handPose;
    /* 0xC */ const MotionSteps *m_steps;
};

class ShadowMotion : public PlayerMotion {
  public:
    ShadowMotion(Task *parent, const shared_ptr<PlayerBase> &player, const UnkMotionFiles_800ADE78 *files);
    virtual ~ShadowMotion();
    virtual void Tick(float dt);
    virtual void vf_0x10(int motion, float blendTime);
    virtual void vf_0x14(UnkClumpList_8006CAE4 *list);
    virtual void vf_0x18(int pose);
    virtual void vf_0x1C(const UnkHandMotion_800B07FC *motion, float blendTime);
    virtual void vf_0x20(int slot);
    virtual void vf_0x24(int slot, const Mtx34f *matrix);
    virtual void vf_0x28(int slot, const IKCallback &callback);
    virtual void vf_0x2C(int slot, float weight);
    virtual float vf_0x30(int slot);
    virtual void vf_0x34(_stMtnPlayWork **left, _stMtnPlayWork **right);
    virtual int vf_0x38();
    virtual void vf_0x3C();
    virtual void vf_0x40();

    /* The run's speed and how far it is into its speed's motion (the words at 0x438 and 0x448). */
    float &RunSpeed() {
        return *reinterpret_cast<float *>(&field_0x438);
    }
    float &RunBlend() {
        return *reinterpret_cast<float *>(&field_0x444[4]);
    }

    void fn_800B4B44();
    void fn_800B4804(float dt);
    void fn_800B4754();
    void fn_800B44B4();
    void fn_800B442C();
    void fn_800B4328();
    void fn_800B42A8(IKEventArgs &args);
    void fn_800B4088();

    void fn_800B3D40();
    void fn_800B3CA4();
    void fn_800B3AAC();
    void fn_800B38C8();
    void fn_800B36F8();
    void fn_800B3624();
    void fn_800B3538();
    void fn_800B34E0();
    void fn_800B33D8();
    void fn_800B334C();
    void fn_800B32B4();
    void fn_800B31E0();
    void fn_800B30F8();
    void fn_800B2F48();
    void fn_800B2EA4();
    void fn_800B2E28();
    void fn_800B2D38();
    void fn_800B2C70();
    void fn_800B2C0C();
    void fn_800B2B48();
    void fn_800B2B44();
    void fn_800B2A84();
    void fn_800B2A18();
    void fn_800B2844();
    void fn_800B2814();
    void fn_800B27E4();

    /* 0x458 */ s32 m_state; /* 0: waiting for the model resource, 1: running */
    /* 0x45C */ UnkClumpUpdater_80015A7C *m_part;
    /* 0x460 */ StepFunc m_before;
    /* 0x46C */ StepFunc m_after;
    /* 0x478 */ float m_dt;
    /* 0x47C */ UnkHeadTurn_800B1308 m_head;
    /* 0x48C */ u8 m_moved;
    /* 0x490 */ UnkIKSlot_800B1264 m_ik[4];
    /* 0x7E0 */ MotionHand *m_hand;
    /* 0x7E4 */ MotionEye *m_eye;
    /* 0x7E8 */ MotionSub *m_sub;
    /* 0x7EC */ UnkMotionFiles_800ADE78 m_files;
    /* 0x864 */ u32 pad_0x864; /* the class size is a multiple of 8 */
};
SIZE_ASSERT(ShadowMotion, 0x868);

/* The height below which the player stops falling (name inferred) and the point the aim callback
 * starts from. */
inline float DynamicFloat(float value) {
    return value;
}

// lbl_805EE5E4: land height
static const float lbl_805EE5E4 = DynamicFloat(40.0f);
static const Vec3f lbl_80576928(1.4375f, 3.0f, 0.28125f);

/* The motions' steps. */
// lbl_80521ED4: default
static MotionSteps lbl_80521ED4 = {&ShadowMotion::fn_800B3D40, &ShadowMotion::fn_800B3CA4};
// lbl_80521EF8: 3 aac
static MotionSteps lbl_80521EF8 = {&ShadowMotion::fn_800B3AAC, 0};
// lbl_80521F1C: 38 c 8
static MotionSteps lbl_80521F1C = {&ShadowMotion::fn_800B38C8, 0};
// lbl_80521F40: 36 f 8
static MotionSteps lbl_80521F40 = {&ShadowMotion::fn_800B36F8, 0};
// lbl_80521F64: 3624
static MotionSteps lbl_80521F64 = {&ShadowMotion::fn_800B3624, 0};
// lbl_80521F88: 3538
static MotionSteps lbl_80521F88 = {&ShadowMotion::fn_800B3538, 0};
// lbl_80521FAC: 34 e 0
static MotionSteps lbl_80521FAC = {&ShadowMotion::fn_800B34E0, 0};
// lbl_80521FD0: 33 d 8
static MotionSteps lbl_80521FD0 = {&ShadowMotion::fn_800B33D8, 0};
// lbl_80522000: 334 c
static MotionSteps lbl_80522000 = {&ShadowMotion::fn_800B334C, &ShadowMotion::fn_800B32B4};
// lbl_80522024: 31 e 0
static MotionSteps lbl_80522024 = {&ShadowMotion::fn_800B31E0, 0};
// lbl_80522048: 30 f 8
static MotionSteps lbl_80522048 = {&ShadowMotion::fn_800B30F8, 0};
// lbl_8052206C: 2 f 48
static MotionSteps lbl_8052206C = {&ShadowMotion::fn_800B2F48, 0};
// lbl_80522090: 2 ea 4
static MotionSteps lbl_80522090 = {&ShadowMotion::fn_800B2EA4, 0};
// lbl_805220B4: 2 e 28
static MotionSteps lbl_805220B4 = {&ShadowMotion::fn_800B2E28, 0};
// lbl_805220D8: 2 d 38
static MotionSteps lbl_805220D8 = {&ShadowMotion::fn_800B2D38, 0};
// lbl_805220FC: 2 c 70
static MotionSteps lbl_805220FC = {&ShadowMotion::fn_800B2C70, 0};
// lbl_80522120: 2 c 0 c
static MotionSteps lbl_80522120 = {&ShadowMotion::fn_800B2C0C, 0};
// lbl_80522144: 2 b 48
static MotionSteps lbl_80522144 = {&ShadowMotion::fn_800B2B48, 0};
// lbl_80522174: 2 a 84
static MotionSteps lbl_80522174 = {&ShadowMotion::fn_800B2B44, &ShadowMotion::fn_800B2A84};
// lbl_80522198: 2 a 18
static MotionSteps lbl_80522198 = {&ShadowMotion::fn_800B2A18, 0};
// lbl_805221BC: 2844
static MotionSteps lbl_805221BC = {&ShadowMotion::fn_800B2844, 0};
// lbl_805221E0: 2814
static MotionSteps lbl_805221E0 = {&ShadowMotion::fn_800B2814, 0};
// lbl_80522204: 27 e 4
static MotionSteps lbl_80522204 = {&ShadowMotion::fn_800B27E4, 0};
// lbl_8052221C: none
static MotionSteps lbl_8052221C = {0, 0};

/* The skeleton's nodes by character kind (-1: the model's matrix, -2: the character's). */
static const int lbl_804B37FC[3][14] = {
    {-1, -2, 0x1E, 0x18, 0x35, 0x1C, 0x49, 0x2C, 0x2B, 0x30, 0x2F, 0x28, -1, -1},
    {-1, -2, 0x1E, 0x18, 0x18, 0x1C, 0x1C, 0x2C, 0x2B, 0x30, 0x2F, 0x28, 0x2329, 0x2332},
    {-1, -2, 0x1E, 0x18, 0x18, 0x1C, 0x1C, 0x2C, 0x2B, 0x30, 0x2F, 0x28, 0x2329, -1},
};

static const MotionEntry lbl_804B38A4[48] = {
    {-1, -1, 0x2, &lbl_80521EF8},
    {-1, -1, 0x1, &lbl_80521F1C},
    {-1, -1, 0x1, &lbl_80521F40},
    {-1, -1, 0x0, &lbl_80521F88},
    {-1, -1, 0x0, &lbl_80521FAC},
    {-1, -1, 0x0, &lbl_80521F64},
    {0x53, -1, 0x0, &lbl_80521ED4},
    {-1, -1, 0x0, &lbl_80521FD0},
    {0x2A, -1, 0x0, &lbl_80521ED4},
    {0x3C, -1, 0x0, &lbl_80521ED4},
    {0x3B, -1, 0x0, &lbl_80521ED4},
    {0x49, -1, 0x0, &lbl_80521ED4},
    {-1, -1, 0x1, &lbl_80522000},
    {0x2C, 0x37, 0x6, &lbl_80521ED4},
    {-1, -1, 0x6, &lbl_80522024},
    {-1, -1, 0x8, &lbl_80522048},
    {0x98, 0x53, 0x0, &lbl_80521ED4},
    {0x9C, 0x9B, 0x0, &lbl_80521ED4},
    {0x9A, 0x99, 0x0, &lbl_80521ED4},
    {0x9E, -1, 0x0, &lbl_80521ED4},
    {0x9D, -1, 0x0, &lbl_80521ED4},
    {-1, -1, 0x0, &lbl_8052206C},
    {-1, -1, 0x0, &lbl_80522090},
    {0x65, -1, 0x0, &lbl_80521ED4},
    {-1, -1, 0x0, &lbl_805220B4},
    {0x84, -1, 0x0, &lbl_80521ED4},
    {0x42, -1, 0x0, &lbl_80521ED4},
    {0x41, -1, 0x0, &lbl_80521ED4},
    {-1, -1, 0xA, &lbl_805220D8},
    {-1, -1, 0x0, &lbl_805220FC},
    {0x29, -1, 0x4, &lbl_80521ED4},
    {0x2B, -1, 0x0, &lbl_80521ED4},
    {-1, -1, 0x0, &lbl_80522120},
    {0x73, -1, 0x0, &lbl_80521ED4},
    {0x74, -1, 0x0, &lbl_80521ED4},
    {0x78, -1, 0x0, &lbl_80522144},
    {0x26, -1, 0xB, &lbl_80521ED4},
    {0x27, 0x28, 0xC, &lbl_80521ED4},
    {0x53, -1, 0x0, &lbl_80521ED4},
    {0x51, -1, 0x0, &lbl_80521ED4},
    {0x39, -1, 0x6, &lbl_80521ED4},
    {0x43, -1, 0x0, &lbl_80522174},
    {-1, -1, 0x0, &lbl_80522198},
    {-1, -1, 0x0, &lbl_805221BC},
    {-1, -1, 0x0, &lbl_805221E0},
    {-1, -1, 0x0, &lbl_80522204},
    {-1, -1, 0x0, &lbl_8052221C},
    {-1, -1, 0x0, &lbl_8052221C},
};

/* The idle motions picked at random. */
// lbl_805F2CB0: idle motions
static const int lbl_805F2CB0[2] = {0x7F, 0x80};

ShadowMotion::ShadowMotion(Task *parent, const shared_ptr<PlayerBase> &player, const UnkMotionFiles_800ADE78 *files)
    : PlayerMotion(parent, player), m_state(0), m_files(*files) {
    m_part = 0;
    m_before = 0;
    m_after = 0;
    m_hand = 0;
    m_eye = 0;
    m_sub = 0;
}

ShadowMotion::~ShadowMotion() {
    fn_800B442C();
}

void ShadowMotion::Tick(float dt) {
    m_dt = dt;
    fn_800B4754();
    PlayerMotion::Tick(m_dt);
    if (fn_8006CD78(m_player.get()->m_stateBits, 0x1E) && fn_8006CD78(m_player.get()->m_stateBits, 0x3D)) {
        fn_800B4088();
    } else {
        vf_0x20(0);
    }
    switch (m_state) {
    case 0:
        fn_800B4B44();
        break;
    case 1:
        fn_800B4804(m_dt);
        break;
    }
}

void ShadowMotion::vf_0x10(int motion, float blendTime) {
    if (!fn_8006CD78(m_player.get()->m_stateBits, 0x26) && m_motionId != motion) {
        m_prevMotionId = m_motionId;
        m_motionId = motion;
        m_blendTime = blendTime;
        m_speed = 1.0f;
        const MotionEntry *entry = &lbl_804B38A4[m_motionId];
        if (entry->m_index >= 0) {
            m_nextMotion = m_motionBase - 1 + entry->m_index;
            m_nextMotionArg = -1;
        }
        m_before = entry->m_steps->m_before;
        m_after = entry->m_steps->m_after;
        m_step = 0;
        fn_80014E10(&Fields(m_player.get())->m_motionFlags);
        if (m_hand) {
            m_hand->fn_800B0148(entry->m_handPose, m_blendTime);
        }
    }
}

void ShadowMotion::vf_0x14(UnkClumpList_8006CAE4 *list) {
    if (fn_80014E34(&m_flags.m_bits, 2)) {
        RpClump *clump = *reinterpret_cast<RpClump **>(m_part);
        fn_8006CAE4(list, &clump);
        m_hand->fn_800B01C0(list);
        m_eye->fn_800B5C0C(list);
        if (m_sub) {
            m_sub->fn_8034F704(list);
        }
    }
}

void ShadowMotion::vf_0x3C() {
    if (fn_80014E34(&m_flags.m_bits, 3)) {
        fn_8006127C(&m_flags.m_bits, 3);
        if (m_part) {
            fn_80038F94(*reinterpret_cast<RpClump **>(m_part));
        }
        if (m_hand) {
            m_hand->fn_800B0014();
        }
        if (m_eye) {
            m_eye->fn_800B5BE8();
        }
        if (m_sub) {
            m_sub->fn_8034F6E0();
        }
        if (m_player.get()->m_weapon) {
            m_player.get()->m_weapon->fn_8023AF34();
        }
    }
}

void ShadowMotion::vf_0x40() {
    if (!fn_80014E34(&m_flags.m_bits, 3)) {
        fn_80014E1C(&m_flags.m_bits, 3);
        if (m_part) {
            fn_80038FC0(*reinterpret_cast<RpClump **>(m_part));
        }
        if (m_hand) {
            m_hand->fn_800AFFF0();
        }
        if (m_eye) {
            m_eye->fn_800B5BC4();
        }
        if (m_sub) {
            m_sub->fn_8034F66C();
        }
        if (m_player.get()->m_weapon) {
            m_player.get()->m_weapon->fn_8023AF6C();
        }
    }
}

void ShadowMotion::vf_0x18(int pose) {
    if (m_hand) {
        m_hand->fn_800B019C(pose);
    }
}

void ShadowMotion::vf_0x1C(const UnkHandMotion_800B07FC *motion, float blendTime) {
    vf_0x10(0x2F, blendTime);
    m_blendTime = blendTime;
    m_nextMotion = motion->field_0x0;
    if (m_hand) {
        m_hand->SetMotion(motion, blendTime);
    }
}

void ShadowMotion::vf_0x20(int slot) {
    if (m_ik[slot].m_active) {
        m_ik[slot].m_active = 0;
        m_ik[slot].m_callback.fn_800B4F0C();
        m_ik[slot].m_weight = 0.0f;
    }
}

void ShadowMotion::vf_0x24(int slot, const Mtx34f *matrix) {
    m_ik[slot].m_active = 1;
    fn_8040C148(&m_ik[slot].m_matrix, matrix);
    m_ik[slot].m_callback.fn_800B4F0C();
    m_ik[slot].m_weight = 1.0f;
}

void ShadowMotion::vf_0x28(int slot, const IKCallback &callback) {
    m_ik[slot].m_active = 1;
    m_ik[slot].m_callback = callback;
    m_ik[slot].m_weight = 1.0f;
}

void ShadowMotion::vf_0x2C(int slot, float weight) {
    m_ik[slot].m_weight = weight;
}

float ShadowMotion::vf_0x30(int slot) {
    return m_ik[slot].m_weight;
}

void ShadowMotion::vf_0x34(_stMtnPlayWork **left, _stMtnPlayWork **right) {
    if (m_hand) {
        m_hand->fn_800B0038(left, right);
    }
}

int ShadowMotion::vf_0x38() {
    if (m_eye) {
        return m_eye->fn_800B5B90();
    }
    return 0;
}

void ShadowMotion::fn_800B4B44() {
    void *loader = fn_800122D4();
    s32 model = fn_80078C4C(m_player.get());
    if (fn_80012408(loader, model) == 3) {
        fn_800B44B4();
        m_hand = new MotionHand(this, m_player, m_files);
        m_eye = new MotionEye(this, m_player, m_files);
        m_sub = MotionSub::fn_8034F890(this, m_player);
        fn_800B4328();
        m_state = 1;
        fn_80076CA8(m_player.get()->m_stateBits, 0x47);
        fn_80076CA8(m_player.get()->m_stateBits, 0x46);
        int motion = m_motionId;
        if (motion != 0x30) {
            m_motionId = 0x30;
            vf_0x10(motion, 0.0f);
        }
    }
}

void ShadowMotion::fn_800B4804(float dt) {
    fn_8006127C(&m_flags.m_bits, 2);
    if (m_work) {
        CopyMatrix(m_baseMatrix, Fields(m_player.operator->())->m_matrix);
        fn_8040B848(&m_baseMatrix, Fields(m_player.get())->m_rotation.y);
        fn_8040B884(&m_baseMatrix, Fields(m_player.get())->m_rotation.x);
        fn_8040B80C(&m_baseMatrix, Fields(m_player.get())->m_rotation.z);
        fn_8040C148(&m_bodyMatrix, &m_baseMatrix);
        Vec3f offset;
        fn_800091D0(&offset, &Ref(fn_8040B67C(&m_baseMatrix, &Vec3f(0.0f, -5.0f, 0.0f))));
        m_moved = 1;
        if (m_before) {
            (this->*m_before)();
        }
        Vec3f root;
        fn_80415E34(m_work, &root);
        fn_800091D0(&root, &Ref(((VectorSubtractFn)fn_8040CD74)(
                               &Ref(fn_8040CDD0(&Fields(m_player.get())->m_position, &offset)), &root)));
        fn_80415BDC(m_work, &root);
        UnkMotionNodeMtx_800163F4 node;
        fn_800163F4(&node, &m_baseMatrix);
        fn_8041734C(m_work, &node);
        Vec3f top;
        fn_800091D0(&top, &Ref(fn_8040B67C(&m_bodyMatrix, &Vec3f(0.0f, 1.1999999f, -1.5999999f))));
        fn_8040FA20(&m_bodyMatrix, &Ref(fn_8040CDD0(&Fields(m_player.get())->m_position, &top)));
        fn_8040FA20(&m_baseMatrix, &Fields(m_player.get())->m_position);
        fn_800AA404(this);
        if (m_startFrame >= 0.0f) {
            fn_80416E20(m_work, 0, m_startFrame);
            m_hand->fn_800B00F0(m_startFrame);
            m_startFrame = -1.0f;
            m_frameTime = 0.0f;
        } else {
            m_frameTime = fn_800A9EF8(this);
        }
        fn_80416DC8(m_work, 0, m_frameTime);
        fn_80415EA4(m_work);
        if (m_part) {
            fn_800159AC(m_part);
        }
        fn_800A9EA0(this);
        fn_80014E1C(&m_flags.m_bits, 2);
        if (m_moved) {
            Vec3f moved;
            fn_80415E34(m_work, &moved);
            UnkShadowFields_800B10CC *player = Fields(m_player.get());
            fn_800091D0(&Fields(m_player.get())->m_velocity,
                        &Ref(((VectorSubtractFn)fn_8040CD74)(
                            &Ref(((VectorSubtractFn)fn_8040CD74)(&moved, &offset)), &player->m_position)));
            fn_800091D0(&Fields(m_player.get())->m_position,
                        &Ref(((VectorSubtractFn)fn_8040CD74)(&moved, &offset)));
        } else {
            fn_8040CE60(&Fields(m_player.get())->m_velocity);
        }
        fn_800AA0D4(this);
        if (m_after) {
            (this->*m_after)();
        }
    }
    m_hand->fn_800B01E4();
    m_eye->fn_800B5C30();
    if (m_sub) {
        m_sub->fn_8034F728();
    }
    fn_800A9E48(this);
    fn_80079860(m_player.get());
    if (!fn_8006CD78(m_player.get()->m_stateBits, 0x27) && !fn_8006CD78(m_player.get()->m_stateBits, 0x28)) {
        fn_803563D0(ShadowOf(m_player.get()), 4.0f);
    }
}

void ShadowMotion::fn_800B4754() {
    bool shown = true;
    if (m_player.get()->vf_0x3C()) {
        shown = false;
    }
    if (fn_8006CD78(m_player.get()->m_stateBits, 0x18)) {
        if (++m_blinkCount & 1) {
            shown = false;
        }
    }
    if (shown) {
        vf_0x3C();
    } else {
        vf_0x40();
    }
}

/* The node callbacks (see LoadMotion). */
static void fn_800B1808(void *data);
static void fn_800B1838(void *data);
static void fn_800B1B1C(void *data);
static void fn_800B1F44(void *data);
static void fn_800B1F68(void *data);
static void fn_800B1F8C(void *data);
static void fn_800B1ED8(void *data);
static void fn_800B1EFC(void *data);
static void fn_800B1F20(void *data);
static void fn_800B1728(void *data);
static void fn_800B1760(void *data);
static void fn_800B1798(void *data);
static void fn_800B1648(void *data);
static void fn_800B1680(void *data);
static void fn_800B16B8(void *data);

void ShadowMotion::fn_800B44B4() {
    void *loader = fn_800122D4();
    fn_80078C4C(m_player.get());
    void *data = fn_80012684(loader, m_files.m_common2.m_file, m_files.m_common2.m_index);
    m_motionBase = fn_80012608(loader, m_files.m_common1.m_file, m_files.m_common1.m_index);
    RpClump *clump = fn_8001277C(loader, m_files.m_main.m_file, m_files.m_main.m_index);
    if (clump) {
        clump = fn_80457090(clump);
        UnkStage_8003A840 *stage = fn_8003A840();
        int area = fn_80169350(fn_80169364(clump));
        SetClumpWorld(clump, stage->fn_800593D0(area));
        fn_80038198(clump, fn_800AA584(this));
    }
    m_work = fn_8041B908(data, 2);
    if (m_work) {
        if (clump) {
            m_part = new UnkClumpUpdater_80015A7C(clump, m_work);
        }
        fn_80415808(m_work, 0x19, fn_800B1F8C, this);
        fn_80415808(m_work, 0x1A, fn_800B1F68, this);
        fn_80415808(m_work, 0x1B, fn_800B1F44, this);
        fn_80415808(m_work, 0x1C, fn_800B1B1C, this);
        fn_80415808(m_work, 0x15, fn_800B1F20, this);
        fn_80415808(m_work, 0x16, fn_800B1EFC, this);
        fn_80415808(m_work, 0x17, fn_800B1ED8, this);
        fn_80415808(m_work, 0x18, fn_800B1838, this);
        fn_80415808(m_work, 0x1E, fn_800B1808, this);
        fn_80415808(m_work, 0x29, fn_800B1798, this);
        fn_80415808(m_work, 0x2A, fn_800B1760, this);
        fn_80415808(m_work, 0x2B, fn_800B1728, this);
        fn_80415808(m_work, 0x2D, fn_800B16B8, this);
        fn_80415808(m_work, 0x2E, fn_800B1680, this);
        fn_80415808(m_work, 0x2F, fn_800B1648, this);
    }
}

void ShadowMotion::fn_800B442C() {
    RpClump *clump = 0;
    if (m_part) {
        clump = *reinterpret_cast<RpClump **>(m_part);
        delete m_part;
    }
    if (m_work) {
        fn_8041B884(m_work);
    }
    if (clump) {
        void *world = fn_8046256C(clump);
        if (world) {
            fn_804623EC(world, clump);
        }
        fn_80457468(clump);
    }
    m_part = 0;
    m_work = 0;
}

void ShadowMotion::fn_800B4328() {
    if (m_work) {
        int set;
        switch (KindOf(m_player.operator->())) {
        case 0xE:
        case 0xF:
            set = 0;
            break;
        case 0x10:
        case 0x11:
            set = 1;
            break;
        default:
            set = 2;
            break;
        }
        const int *nodes = lbl_804B37FC[set];
        for (int i = 0; i < 14; i++) {
            int id = nodes[i];
            u8 valid = 1;
            const Mtx34f *matrix;
            switch (id) {
            case -1:
                matrix = &m_bodyMatrix;
                break;
            case -2:
                matrix = &m_baseMatrix;
                break;
            default:
                matrix = fn_80415E70(m_work, id);
                if (matrix == 0) {
                    matrix = m_hand->fn_800B0084(id);
                    valid = 0;
                }
                break;
            }
            m_nodes[i].m_matrix = matrix;
            m_nodes[i].m_valid = valid;
        }
    }
}

void ShadowMotion::fn_800B42A8(IKEventArgs &args) {
    Mtx34f matrix;
    fn_80016370(&matrix, args.m_node->m_frame);
    Vec3f target;
    fn_800091D0(&target, &Ref(fn_80079628(m_player.get(), &lbl_80576928)));
    fn_8040CFF8(&target, &Ref(fn_8040FB08(&matrix)));
    fn_800091D0(args.m_target, &target);
}

// fn_800B4088: install ik
void ShadowMotion::fn_800B4088() {
    vf_0x28(0, IKCallback(boost::bind(&ShadowMotion::fn_800B42A8, this, _1)));
}

void ShadowMotion::fn_800B3D40() {
    switch (m_step) {
    case 0:
        if (m_playingMotion == m_nextMotion) {
            fn_800A9F9C(this, 0.0f);
        }
        m_step++;
        break;
    }
}

void ShadowMotion::fn_800B3CA4() {
    switch (m_step) {
    case 1:
        const MotionEntry *entry = &lbl_804B38A4[m_motionId];
        if (entry->m_nextIndex >= 0) {
            if (fn_800A9E1C(m_player)) {
                m_nextMotion = entry->m_nextIndex + (m_motionBase - 1);
                m_nextMotionArg = -1;
                m_step++;
            }
        } else {
            m_step++;
        }
        break;
    }
}

// fn_800B3AAC: stand
void ShadowMotion::fn_800B3AAC() {
    switch (m_step) {
    case 0:
        if ((u32)m_playingMotion == m_motionBase + 0x4A || (u32)m_playingMotion == m_motionBase + 0x4B) {
            m_step = 2;
            break;
        }
    case 1: {
        int motion = 0x67;
        if (fn_8006CD78(m_player.get()->m_stateBits, 0x1F)) {
            switch (m_player.get()->m_weapon->fn_8023B178()) {
            case 5:
                motion = 0x69;
                break;
            default:
                motion = 0x6B;
                break;
            }
        }
        m_nextMotion = m_motionBase - 1 + motion;
        m_step = 3;
        break;
    }
    case 2:
        if (fn_800A9E1C(m_player)) {
            m_step = 1;
        }
    case 3:
        if (m_player.get()->m_weapon && m_player.get()->m_weapon->fn_8023AEDC()) {
            if (fn_8005B904(m_player.get()->m_weapon->vf_0x1C()) > 0.7f) {
                m_nextMotion = m_motionBase + 0x4A;
            } else {
                m_nextMotion = m_motionBase + 0x4B;
            }
            if (m_step == 2) {
                fn_800A9F9C(this, 0.0f);
            }
            m_step = 2;
        }
        break;
    }
    if (RunSpeed() < 0.0f) {
        if (RunSpeed() < -1.5f) {
            m_nextMotion = m_motionBase + 0x69;
        } else {
            m_nextMotion = m_motionBase + 0x67;
            if (m_hand) {
                m_hand->fn_800B0148(3, 0.0f);
            }
        }
        RunSpeed() = 0.0f;
        m_step = 2;
    }
    m_nextMotionArg = -1;
    m_moved = 0;
}

/* The run's motions by speed, without and with a weapon: the motion and the one blended with it.
 * Defined here, behind InstallIK: retail's .rodata has the type name of InstallIK's bind object
 * ahead of the table. */
static const int lbl_804B3C60[2][4][2] = {
    {{0x67, 0x93}, {0x93, 0x88}, {0x88, 0x91}, {0x91, 0x66}},
    {{0x85, 0x87}, {0x87, 0x88}, {0x88, 0x88}, {0x88, 0x88}},
};

void ShadowMotion::fn_800B38C8() {
    int armed = fn_8006CD78(m_player.get()->m_stateBits, 0x1E) ? 1 : 0;
    float speed = RunSpeed();
    int a;
    int b;
    int step;
    int pose;
    if (speed < 1.0f) {
        RunBlend() = speed;
        step = 1;
        m_speed = 1.0f;
        a = lbl_804B3C60[armed][0][0];
        b = lbl_804B3C60[armed][0][1];
        pose = 1;
    } else if (speed < 2.0f) {
        RunBlend() = speed - 1.0f;
        step = 2;
        pose = 1;
        a = lbl_804B3C60[armed][1][0];
        m_speed = 1.0f;
        b = lbl_804B3C60[armed][1][1];
    } else if (speed < 3.0f) {
        RunBlend() = speed - 2.0f;
        step = 3;
        pose = 0;
        a = lbl_804B3C60[armed][2][0];
        m_speed = 1.0f;
        b = lbl_804B3C60[armed][2][1];
    } else {
        RunBlend() = speed - 3.0f;
        a = lbl_804B3C60[armed][3][0];
        b = lbl_804B3C60[armed][3][1];
        RunBlend() = RunBlend() < 1.0f ? RunBlend() : 1.0f;
        step = 4;
        m_speed = 1.0f;
        pose = 0;
    }
    m_nextMotion = m_motionBase - 1 + a;
    if (b >= 0) {
        m_nextMotionArg = m_motionBase - 1 + b;
    } else {
        RunBlend() = 0.0f;
        m_nextMotionArg = -1;
    }
    if (m_step != step) {
        if (m_step > 0) {
            m_blendTime = 0.0f;
            float frame = fn_800AA064(this);
            fn_800AA404(this);
            fn_800A9F9C(this, frame);
        }
        if (m_hand) {
            m_hand->fn_800B0148(pose, 10.0f);
        }
        m_step = step;
    }
}

/* The two ids are declared ahead of base - 1, which gives them r3 and r4 as in retail (scratch
 * registers go to the locals in declaration order). */
void ShadowMotion::fn_800B36F8() {
    Vec3f front;
    fn_800091EC(&front, &Ref(fn_800796DC(m_player.get())));
    Vec3f facing;
    fn_800091EC(&facing, &Ref(fn_8040CEE8(&Fields(m_player.get())->m_front)));
    Vec3f side;
    fn_800091EC(&side, &Ref(fn_8040CEE8(&Ref(fn_8040CFB8(&Fields(m_player.get())->m_normal, &facing)))));
    float dot = fn_8040CF90(&front, &facing);
    int a;
    int b;
    if (dot > 0.0f) {
        a = 0x88;
        RunBlend() = 1.0f - dot;
        if (fn_8040CF90(&front, &side) > 0.0f) {
            b = 0x8F;
        } else {
            b = 0x8D;
        }
    } else if (dot > -0.5f) {
        if (fn_8040CF90(&front, &side) > 0.0f) {
            a = 0x8C;
            b = 0x8F;
        } else {
            a = 0x8B;
            b = 0x8D;
        }
        RunBlend() = 2.0f * (0.5f + dot);
    } else {
        a = 0x8A;
        if (fn_8040CF90(&front, &side) > 0.0f) {
            b = 0x8C;
        } else {
            b = 0x8B;
        }
        RunBlend() = 2.0f * (1.0f + dot);
    }
    int next;
    int nextArg;
    int base = m_motionBase - 1;
    m_speed = RunSpeed();
    next = a + base;
    nextArg = b + base;
    if (m_nextMotion != next || m_nextMotionArg != nextArg) {
        m_nextMotion = next;
        m_nextMotionArg = nextArg;
        float frame = fn_800AA064(this);
        fn_800AA404(this);
        fn_800A9F9C(this, frame);
    }
}

// fn_800B3624: start walk
void ShadowMotion::fn_800B3624() {
    switch (m_step) {
    case 0: {
        if (fn_8006CD78(m_player.get()->m_stateBits, 0x1E)) {
            m_nextMotion = m_motionBase + 0x7A;
            m_nextMotionArg = -1;
        } else {
            m_nextMotion = m_motionBase + 0x6D;
            m_nextMotionArg = m_motionBase + 0x75;
        }
        Vec3f front;
        fn_800091EC(&front, &Ref(fn_800796DC(m_player.get())));
        RunBlend() = fn_8040CF90(&front, &Fields(m_player.get())->m_front) / 700.0f;
        if (RunBlend() > 1.0f) {
            RunBlend() = 1.0f;
        }
        m_step++;
        break;
    }
    }
}

void ShadowMotion::fn_800B3538() {
    switch (m_step) {
    case 0:
        if ((u32)m_nextMotion == m_motionBase + 0x70) {
            m_step = 100;
            break;
        }
    case 1: {
        UnkShadow_800B3538 *shadow = ShadowOf(m_player.get());
        if (!shadow->m_on || shadow->m_height >= lbl_805EE5E4) {
            m_nextMotion = m_motionBase + 0x71;
            m_step = 500;
        } else {
            m_nextMotion = m_motionBase + 0x6B;
        }
        break;
    }
    case 100:
        if (fn_800A9E1C(m_player)) {
            m_step = 1;
        }
        break;
    case 500:
        break;
    }
    m_nextMotionArg = -1;
}

void ShadowMotion::fn_800B34E0() {
    switch (m_step) {
    case 0:
        if ((u32)m_playingMotion != m_motionBase + 0x28) {
            if ((u32)m_playingMotion == m_motionBase + 0x71) {
                m_nextMotion = m_motionBase + 0x74;
            } else {
                m_nextMotion = m_motionBase + 0x6C;
            }
        }
        m_nextMotionArg = -1;
        m_step++;
        break;
    }
}

void ShadowMotion::fn_800B33D8() {
    switch (m_step) {
    case 0: {
        Vec3f direction;
        UnkShadowFields_800B10CC *player = Fields(m_player.get());
        fn_8040F990(0, &direction, &player->m_front, &player->m_up);
        fn_8040CE74(&direction);
        switch (fn_80093C60(&m_player, &direction)) {
        case 0:
        case 3:
            m_nextMotion = m_motionBase + 0x6F;
            break;
        case 1:
            m_nextMotion = m_motionBase + 0x8F;
            break;
        case 2:
            m_nextMotion = m_motionBase + 0x8D;
            break;
        }
        m_nextMotionArg = -1;
        m_step++;
        break;
    }
    case 1:
        if (fn_800A9E1C(m_player)) {
            m_nextMotion = m_motionBase + 0x6B;
            m_blendTime = 10.0f;
            m_step++;
        }
        break;
    }
}

// fn_800B334C: step 800 b 334 c
void ShadowMotion::fn_800B334C() {
    switch (m_step) {
    case 0:
        if ((u32)m_nextMotion == m_motionBase + 0x70) {
            m_step = 2;
            break;
        }
        if ((u32)m_nextMotion == m_motionBase + 0x6D && (u32)m_nextMotionArg == m_motionBase + 0x75) {
            m_nextMotion = m_motionBase + 0x6E;
            m_nextMotionArg = m_motionBase + 0x76;
        } else {
            m_nextMotion = m_motionBase + 0x6E;
            m_nextMotionArg = -1;
        }
        m_blendTime = 0.0f;
        m_speed = 1.0f;
        m_step = 1;
        break;
    }
}

// fn_800B32B4: step 800 b 32 b 4
void ShadowMotion::fn_800B32B4() {
    switch (m_step) {
    case 1:
        if (m_playingMotion == m_nextMotion && fn_800A9E1C(m_player)) {
            fn_8006127C(&Fields(m_player.get())->m_motionFlags, 3);
            m_nextMotion = m_motionBase + 0x70;
            m_nextMotionArg = -1;
            m_blendTime = 0.0f;
            m_speed = 1.0f;
            m_step++;
        }
        break;
    }
}

// fn_800B31E0: step 800 b 31 e 0
void ShadowMotion::fn_800B31E0() {
    int motion = -1;
    switch (m_step) {
    case 0:
        motion = (u32)m_nextMotion == m_motionBase + 0x38 ? 0x37 : 0x2C;
        m_step++;
        break;
    case 1:
        if (fn_800A9E1C(m_player)) {
            motion = 0x37;
        }
        if (RunSpeed() > 0.0f) {
            motion = 0x3A;
        } else if (RunSpeed() < 0.0f) {
            motion = 0x38;
        }
        break;
    }
    if (motion >= 0) {
        m_nextMotion = m_motionBase - 1 + motion;
    }
    m_nextMotionArg = -1;
    RunSpeed() = 0.0f;
}

// fn_800B30F8: step 800 b 30 f 8
void ShadowMotion::fn_800B30F8() {
    int motion = -1;
    switch (m_step) {
    case 0:
        motion = 0x30;
        m_step++;
        break;
    case 1:
        if (fn_800A9E1C(m_player)) {
            motion = 0x35;
        }
        if (RunSpeed() > 0.0f) {
            motion = 0x36;
        } else if (RunSpeed() < 0.0f) {
            motion = 0x33;
            m_step = 100;
        }
        break;
    case 100:
        if (!(RunSpeed() < 0.0f)) {
            motion = 0x34;
            m_step = 1;
        }
        break;
    }
    if (motion >= 0) {
        m_nextMotion = m_motionBase - 1 + motion;
    }
    m_nextMotionArg = -1;
    RunSpeed() = 0.0f;
}

// fn_800B2F48: step 800 b 2 f 48
void ShadowMotion::fn_800B2F48() {
    int motion = -1;
    switch (m_step) {
    case 0:
        if (RunSpeed() < 0.0f) {
            if (m_prevMotionId == 0x20 || m_prevMotionId == 0x17) {
                m_step = 300;
            } else {
                m_step = 301;
                motion = 0x5D;
            }
        } else {
            if (m_prevMotionId == 0x20 || m_prevMotionId == 0x17) {
                m_step = 100;
            } else {
                m_step = 101;
                motion = 0x63;
            }
        }
        break;
    case 100:
        motion = 0x54;
    case 101:
        if (fn_800A9E1C(m_player)) {
            m_step = 100;
        }
        if (RunSpeed() < 0.0f) {
            m_step = 200;
        }
        break;
    case 200:
        m_blendTime = 0.0f;
        m_step = 301;
        motion = 0x61;
        break;
    case 300:
        motion = 0x58;
    case 301:
        if (fn_800A9E1C(m_player)) {
            m_step = 300;
        }
        if (RunSpeed() > 0.0f) {
            m_step = 400;
        }
        break;
    case 400:
        m_blendTime = 0.0f;
        m_step = 101;
        motion = 0x62;
        break;
    }
    if (motion > 0) {
        m_nextMotion = m_motionBase - 1 + motion;
    }
    m_nextMotionArg = -1;
}

/* The id is the motion plus (base - 1), written before the step's increment: any other grouping
 * or order moves the motion out of r5 or swaps the sum's operands (probes/
 * Game_PlayerShadowMotion_R2.py). */
// fn_800B2EA4: step 800 b 2 ea 4
void ShadowMotion::fn_800B2EA4() {
    int next = m_nextMotion;
    switch (m_step) {
    case 0: {
        int motion = RunSpeed() > 0.0f ? 0x90 : 0x8E;
        next = motion + (m_motionBase - 1);
        m_step++;
        break;
    }
    case 1:
        if (fn_800A9E1C(m_player)) {
            m_step = 200;
        }
        break;
    }
    m_nextMotion = next;
    m_nextMotionArg = -1;
}

// fn_800B2E28: step 800 b 2 e 28
void ShadowMotion::fn_800B2E28() {
    switch (m_step) {
    case 0: {
        int motion = fn_8006CD78(m_player.get()->m_stateBits, 2) ? 0x86 : 0x7C;
        m_nextMotion = m_motionBase - 1 + motion;
        m_nextMotionArg = -1;
        m_step++;
        break;
    }
    }
}

// fn_800B2D38: step 800 b 2 d 38
void ShadowMotion::fn_800B2D38() {
    int motion = -1;
    switch (m_step) {
    case 0:
        motion = 0x4F;
        m_step++;
        break;
    case 1:
        if (fn_800A9E1C(m_player)) {
            motion = 0x4D;
            m_step++;
        }
        break;
    case 2:
        fn_8006127C(&Fields(m_player.get())->m_motionFlags, 3);
        if (RunSpeed() != 0.0f) {
            motion = RunSpeed() > 0.0f ? 0x50 : 0x4E;
            m_step++;
        }
        break;
    }
    if (motion >= 0) {
        m_nextMotion = m_motionBase - 1 + motion;
        m_nextMotionArg = -1;
    }
    RunSpeed() = 0.0f;
}

void ShadowMotion::fn_800B2C70() {
    int next = m_nextMotion;
    switch (m_step) {
    case 0:
        next = m_motionBase - 1 + lbl_805F2CB0[(int)(100.0f * fn_8040EE90()) & 1];
        fn_800A9F9C(this, 0.0f);
        m_step++;
        break;
    case 1:
        if (fn_800A9E1C(m_player)) {
            next = m_motionBase + 0x6B;
            m_blendTime = 20.0f;
            m_step = 200;
        }
        break;
    }
    m_nextMotion = next;
    m_nextMotionArg = -1;
}

// fn_800B2C0C: step 800 b 2 c 0 c
void ShadowMotion::fn_800B2C0C() {
    switch (m_step) {
    case 0:
        if ((u32)m_nextMotion == m_motionBase + 0x5C || (u32)m_nextMotion == m_motionBase + 0x57 || (u32)m_nextMotion == m_motionBase + 0x59) {
            m_nextMotion = m_motionBase + 0x59;
        } else {
            m_nextMotion = m_motionBase + 0x55;
        }
        m_nextMotionArg = -1;
        m_step++;
        break;
    }
}

// fn_800B2B48: step 800 b 2 b 48
void ShadowMotion::fn_800B2B48() {
    m_nextMotionArg = -1;
    switch (m_step) {
    case 0:
        m_nextMotion = m_motionBase + 0x77;
        fn_800A9F9C(this, 0.0f);
        m_step++;
        break;
    case 1:
        if (fn_800A9E1C(m_player)) {
            m_nextMotion = m_motionBase + 0x78;
            m_step++;
        }
    case 2:
        if (RunSpeed() != 0.0f) {
            m_step = 0;
        }
        break;
    }
    RunSpeed() = 0.0f;
}

// fn_800B2B44: step 800 b 2 b 44
void ShadowMotion::fn_800B2B44() {}

void ShadowMotion::fn_800B2A84() {
    switch (m_step) {
    case 0:
        if (fn_800A9E1C(m_player)) {
            fn_8006127C(&Fields(m_player.get())->m_motionFlags, 3);
            m_nextMotion = m_motionBase + 0x43;
            m_step++;
        }
        break;
    case 1:
        fn_8006127C(&Fields(m_player.get())->m_motionFlags, 3);
        if (fn_8006CD78(m_player.get()->m_stateBits, 2)) {
            m_nextMotion = m_motionBase + 0x44;
            m_step++;
        }
        break;
    }
}

// fn_800B2A18: step 800 b 2 a 18
void ShadowMotion::fn_800B2A18() {
    if (fn_8006CD78(m_player.get()->m_stateBits, 2)) {
        m_nextMotion = m_motionBase + 0x81;
        m_nextMotionArg = -1;
    } else {
        m_nextMotion = m_motionBase + 0x82;
        m_nextMotionArg = -1;
    }
}

// fn_800B2844: step 800 b 2844
void ShadowMotion::fn_800B2844() {
    Vec3f across;
    UnkShadowFields_800B10CC *player = Fields(m_player.get());
    fn_8040F990(0, &across, &player->m_front, &player->m_normal);
    float length = fn_8040CF50(&across);
    if (length <= 15.0f) {
        m_step = 0;
    } else {
        m_step = 1;
    }
    if (m_step == 0) {
        m_blendTime = 30.0f;
        m_nextMotion = field_0x3E4 + 0xC;
        m_nextMotionArg = -1;
    } else {
        fn_8040CE74(&across);
        Vec3f front;
        fn_800091EC(&front, &Ref(fn_800796DC(m_player.get())));
        Vec3f side;
        fn_800091EC(&side, &Ref(fn_8040CEE8(&Ref(fn_8040CFB8(&Fields(m_player.get())->m_normal, &across)))));
        float dot = fn_8040CF90(&front, &across);
        RunBlend() = 1.0f - std::fabs(dot);
        int a;
        if (dot > 0.0f) {
            if (length <= 100.0f) {
                a = 0xE;
            } else {
                a = 0x12;
            }
        } else {
            a = 0xF;
        }
        int b;
        if (fn_8040CF90(&front, &side) > 0.0f) {
            b = 0x11;
        } else {
            b = 0x10;
        }
        int next = a + (field_0x3E4 - 1);
        int nextArg = b + (field_0x3E4 - 1);
        if (m_nextMotion != next || m_nextMotionArg != nextArg) {
            m_blendTime = 30.0f;
            m_nextMotion = next;
            m_nextMotionArg = nextArg;
            float frame = fn_800AA064(this);
            fn_800AA404(this);
            fn_800A9F9C(this, frame);
        }
    }
}

// fn_800B2814: step 800 b 2814
void ShadowMotion::fn_800B2814() {
    switch (m_step) {
    case 0:
        m_nextMotion = field_0x3E4 + 0xA;
        m_nextMotionArg = -1;
        m_step++;
        break;
    }
}

// fn_800B27E4: step 800 b 27 e 4
void ShadowMotion::fn_800B27E4() {
    switch (m_step) {
    case 0:
        m_nextMotion = field_0x3E4 + 0xB;
        m_nextMotionArg = -1;
        m_step++;
        break;
    }
}

/* Aims an arm's hand at a point (names inferred): the slot's matrix or callback gives the point,
 * otherwise the aim's target. */
// fn_800B23B0: hand ik
static void fn_800B23B0(UnkNodeArgs_800B10CC *args, int side) {
    ShadowMotion *motion = args->m_motion;
    UnkIKSlot_800B1264 *slot = &motion->m_ik[side];
    if (slot->m_weight != 0.0f) {
        if (slot->m_active) {
            Vec3f target;
            if (slot->m_callback.fn_800B27B0()) {
                IKEventArgs event;
                event.m_node = reinterpret_cast<UnkIKNode *>(args);
                event.m_target = &target;
                slot->m_callback.fn_800B2784(event);
            } else {
                fn_800091D0(&target, &Ref(fn_8040FB08(&slot->m_matrix)));
            }
            if (side == 1) {
                Mtx34f pole;
                fn_8040C148(&pole, &RefM(((TranslationFn)fn_8040B034)(
                                       &Ref(fn_8040FB08(reinterpret_cast<Mtx34f *>(args->m_frame))))));
                MultiplyMatrix(pole, Fields(motion->m_player.operator->())->m_matrix);
                fn_8040B80C(&pole, Fields(motion->m_player.get())->m_rotation.z);
                fn_8040B884(&pole, Fields(motion->m_player.get())->m_rotation.x);
                fn_8040B848(&pole, Fields(motion->m_player.get())->m_rotation.y);
                fn_8040B80C(&pole, -40.0f * (lbl_805FAD38 / 180.0f));
                fn_80015DBC(&slot->m_bones[0], &slot->m_bones[1], &slot->m_bones[2], &target, &pole, 1.4f,
                            0.5f, 1.35103f);
            } else {
                Mtx34f pole;
                fn_8040C148(&pole, &RefM(((TranslationFn)fn_8040B034)(
                                       &Ref(fn_8040FB08(reinterpret_cast<Mtx34f *>(args->m_frame))))));
                MultiplyMatrix(pole, Fields(motion->m_player.operator->())->m_matrix);
                fn_8040B80C(&pole, Fields(motion->m_player.get())->m_rotation.z);
                fn_8040B884(&pole, Fields(motion->m_player.get())->m_rotation.x);
                fn_8040B848(&pole, Fields(motion->m_player.get())->m_rotation.y);
                fn_8040B848(&pole, 90.0f * (lbl_805FAD38 / 180.0f));
                fn_80015B60(&slot->m_bones[0], &slot->m_bones[1], &slot->m_bones[2], &target, &pole, 1.4f,
                            0.5f, 1.35103f);
                Mtx34f scale;
                fn_8040C148(&scale, &lbl_805E0720);
                fn_8040B720(&scale, 1.0f, 1.0f, 1.2f * slot->m_weight);
                fn_8040BAC4(&slot->m_bones[2], &scale);
            }
            Mtx34f matrix;
            fn_80016370(&matrix, args->m_frame);
            Mtx34f blended;
            fn_8040C148(&blended, &RefM(fn_8040EFA4(&matrix, &slot->m_bones[0], slot->m_weight)));
            fn_800163F4(args->m_frame, &blended);
        } else {
            Mtx34f matrix;
            fn_80016370(&matrix, args->m_frame);
            Vec3f target;
            fn_800091EC(&target, &RefAim(motion->m_player.get()->m_target->vf_0x20()));
            Vec3f position;
            fn_800091EC(&position, &Ref(fn_8040FB08(&matrix)));
            fn_8040FA20(&matrix, &Vec3f(0.0f, 0.0f, 0.0f));
            Vec3f front;
            fn_800091EC(&front, &Ref(fn_8040B67C(&matrix, &Vec3f(0.0f, 0.0f, 1.0f))));
            Vec3f to;
            fn_800091D0(&to, &Ref(((VectorSubtractFn)fn_8040CD74)(&target, &position)));
            fn_8040CE74(&to);
            float dot = fn_8040CF90(&front, &to);
            if (dot < 0.99995f) {
                float angle = slot->m_weight * fn_80015D68(dot);
                Vec3f axis;
                fn_800091EC(&axis, &Ref(fn_8040CEE8(&Ref(fn_8040CFB8(&front, &to)))));
                fn_8040C148(&matrix, &RefM(fn_8001E044(&RefM(fn_80049778(&Ref(fn_8040CEE8(&axis)), angle)), &matrix)));
            }
            fn_8040FA20(&matrix, &position);
            fn_800163F4(args->m_frame, &matrix);
        }
    }
}

/* Turns a forearm towards the aim's target, or places it from the slot's bones. */
// fn_800B21A8: forearm ik
static void fn_800B21A8(UnkNodeArgs_800B10CC *args, int side) {
    ShadowMotion *motion = args->m_motion;
    UnkIKSlot_800B1264 *slot = &motion->m_ik[side];
    if (slot->m_weight != 0.0f) {
        if (slot->m_active) {
            Mtx34f matrix;
            fn_80016370(&matrix, args->m_frame);
            Mtx34f blended;
            fn_8040C148(&blended, &RefM(fn_8040EFA4(&matrix, &slot->m_bones[1], slot->m_weight)));
            fn_800163F4(args->m_frame, &blended);
        } else {
            Mtx34f matrix;
            fn_80016370(&matrix, args->m_frame);
            Vec3f target;
            fn_800091EC(&target, &RefAim(motion->m_player.get()->m_target->vf_0x20()));
            Vec3f position;
            fn_800091EC(&position, &Ref(fn_8040FB08(&matrix)));
            fn_8040FA20(&matrix, &Vec3f(0.0f, 0.0f, 0.0f));
            Vec3f front;
            fn_800091EC(&front, &Ref(fn_8040B67C(&matrix, &Vec3f(0.0f, 0.0f, 1.0f))));
            if (slot->m_weight > 0.0f) {
                Vec3f to;
                fn_800091D0(&to, &Ref(((VectorSubtractFn)fn_8040CD74)(&target, &position)));
                fn_8040CE74(&to);
                float dot = fn_8040CF90(&front, &to);
                if (dot < 0.99995f) {
                    float angle = slot->m_weight * fn_80015D68(dot);
                    Vec3f axis;
                    fn_800091EC(&axis, &Ref(fn_8040CEE8(&Ref(fn_8040CFB8(&front, &to)))));
                    fn_8040C148(&matrix, &RefM(fn_8001E044(&RefM(fn_80049778(&Ref(fn_8040CEE8(&axis)), angle)), &matrix)));
                }
            }
            fn_8040FA20(&matrix, &position);
            fn_800163F4(args->m_frame, &matrix);
        }
    }
}

/* Turns an upper arm towards the aim's target, or places it from the slot's bones. */
// fn_800B1FB0: arm ik
static void fn_800B1FB0(UnkNodeArgs_800B10CC *args, int side) {
    UnkIKSlot_800B1264 *slot = &args->m_motion->m_ik[side];
    if (slot->m_weight != 0.0f) {
        if (slot->m_active) {
            Mtx34f matrix;
            fn_80016370(&matrix, args->m_frame);
            Mtx34f blended;
            fn_8040C148(&blended, &RefM(fn_8040EFA4(&matrix, &slot->m_bones[2], slot->m_weight)));
            fn_800163F4(args->m_frame, &blended);
        } else {
            Vec3f target;
            fn_800091EC(&target, &RefAim(args->m_motion->m_player.get()->m_target->vf_0x20()));
            Mtx34f matrix;
            fn_80016370(&matrix, args->m_frame);
            Vec3f position;
            fn_800091EC(&position, &Ref(fn_8040FB08(&matrix)));
            fn_8040FA20(&matrix, &Vec3f(0.0f, 0.0f, 0.0f));
            Vec3f front;
            fn_800091EC(&front, &Ref(fn_8040B67C(&matrix, &Vec3f(0.0f, 0.0f, 1.0f))));
            Vec3f to;
            fn_800091D0(&to, &Ref(((VectorSubtractFn)fn_8040CD74)(&target, &position)));
            fn_8040CE74(&to);
            float dot = fn_8040CF90(&front, &to);
            if (dot < 0.99995f) {
                float angle = slot->m_weight * fn_80015D68(dot);
                Vec3f axis;
                fn_800091EC(&axis, &Ref(fn_8040CEE8(&Ref(fn_8040CFB8(&front, &to)))));
                fn_8040C148(&matrix, &RefM(fn_8001E044(&RefM(fn_80049778(&Ref(fn_8040CEE8(&axis)), angle)), &matrix)));
            }
            fn_8040FA20(&matrix, &position);
            fn_800163F4(args->m_frame, &matrix);
        }
    }
}

// fn_800B1F8C: right hand callback
static void fn_800B1F8C(void *data) {
    fn_800B23B0(static_cast<UnkNodeArgs_800B10CC *>(data), 1);
}

// fn_800B1F68: right forearm callback
static void fn_800B1F68(void *data) {
    fn_800B21A8(static_cast<UnkNodeArgs_800B10CC *>(data), 1);
}

// fn_800B1F44: right arm callback
static void fn_800B1F44(void *data) {
    fn_800B1FB0(static_cast<UnkNodeArgs_800B10CC *>(data), 1);
}

// fn_800B1F20: left hand callback
static void fn_800B1F20(void *data) {
    fn_800B23B0(static_cast<UnkNodeArgs_800B10CC *>(data), 0);
}

// fn_800B1EFC: left forearm callback
static void fn_800B1EFC(void *data) {
    fn_800B21A8(static_cast<UnkNodeArgs_800B10CC *>(data), 0);
}

// fn_800B1ED8: left arm callback
static void fn_800B1ED8(void *data) {
    fn_800B1FB0(static_cast<UnkNodeArgs_800B10CC *>(data), 0);
}

/* Blends a matrix's rotation towards another's (names inferred). It returns the matrix by value
 * (the callers pass the hidden result first). */
typedef Mtx34f (*BlendRotationFn)(const Mtx34f *from, const Mtx34f *to, float t);

// fn_800B1D34: blend rotation
static void fn_800B1D34(Mtx34f *out, const Mtx34f *from, const Mtx34f *to, float t) {
    if (t >= 1.0f) {
        fn_8040C148(out, to);
    } else {
        Mtx34f rotation;
        UnkQuatf_801B1DD4 start;
        UnkQuatf_801B1DD4 end;
        Vec3f front;
        Vec3f up;
        fn_8007A34C(&end, &RefQ(fn_8040C55C(to)));
        fn_800091D0(&up, &Ref(fn_8040B67C(from, &Vec3f(0.0f, 1.0f, 0.0f))));
        fn_800091D0(&front, &Ref(fn_8040B67C(from, &Vec3f(0.0f, 0.0f, -1.0f))));
        Vec3f angles = fn_8040F364(&(const Vec3f &)fn_8040CEE8(&front), &(const Vec3f &)fn_8040CEE8(&up));
        fn_8040C148(&rotation, &lbl_805E0720);
        fn_8040B848(&rotation, angles.y);
        fn_8040B884(&rotation, angles.x);
        fn_8040B80C(&rotation, angles.z);
        fn_8007A34C(&start, &RefQ(fn_8040C55C(&rotation)));
        ((QuatToMatrixFn)fn_8040B228)(out, &RefQ(fn_8040C3EC(&start, &end, t)));
    }
}

/* Faces the aim with the arm that holds a gun (node 0x1C). */
// fn_800B1B1C: aim callback
static void fn_800B1B1C(void *data) {
    UnkNodeArgs_800B10CC *args = static_cast<UnkNodeArgs_800B10CC *>(data);
    ShadowMotion *motion = args->m_motion;
    if (fn_8006CD78(motion->m_player.get()->m_stateBits, 0x1F)) {
        Mtx34f matrix;
        fn_80016370(&matrix, args->m_frame);
        Vec3f position;
        fn_800091EC(&position, &Ref(fn_8040FB08(&matrix)));
        fn_8040FA20(&matrix, &lbl_805E07A0);
        if (motion->m_ik[1].m_weight > 0.0f) {
            Vec3f up;
            Vec3f front;
            Vec3f side;
            Vec3f target;
            fn_800091EC(&target, &RefAim(motion->m_player.get()->m_target->vf_0x20()));
            fn_800091D0(&front, &Ref(fn_8040CEE8(&Ref(((VectorSubtractFn)fn_8040CD74)(&position, &target)))));
            fn_800091D0(&up, &Ref(fn_80016284(
                                  &Ref(motion->m_player.get()->m_target->vf_0x2C(Vec3f(0.0f, 1.0f, 0.0f))))));
            fn_800091D0(&side, &Ref(fn_8040CFB8(&up, &front)));
            fn_800091D0(&up, &Ref(fn_8040CEE8(&Ref(fn_8040CFB8(&front, &side)))));
            Vec3f angles = fn_8040F364(&front, &up);
            Mtx34f rotation;
            fn_8040B6F8(&rotation);
            fn_8040B848(&rotation, angles.y);
            fn_8040B884(&rotation, angles.x);
            fn_8040B80C(&rotation, angles.z);
            fn_8040C148(&matrix, &RefM(((BlendRotationFn)fn_800B1D34)(&matrix, &rotation, motion->m_ik[1].m_weight)));
        }
        fn_8040FA20(&matrix, &position);
        fn_800163F4(args->m_frame, &matrix);
    }
}

/* Places the object the player holds (node 0x18). */
// fn_800B1838: hold callback
static void fn_800B1838(void *data) {
    UnkNodeArgs_800B10CC *args = static_cast<UnkNodeArgs_800B10CC *>(data);
    ShadowMotion *motion = args->m_motion;
    if (fn_8006CD78(motion->m_player.get()->m_stateBits, 0x1E)) {
        if (motion->m_player.get()->vf_0x4C().expired()) {
            return;
        }
        Mtx34f matrix;
        fn_80016370(&matrix, args->m_frame);
        Vec3f position;
        fn_800091EC(&position, &Ref(fn_8040FB08(&matrix)));
        fn_8040FA20(&matrix, &Vec3f(0.0f, 0.0f, 0.0f));
        if (motion->m_ik[0].m_weight > 0.0f) {
            Vec3f front;
            fn_800091D0(&front, &Ref(fn_80016284(&Ref(fn_80079698(motion->m_player.get())))));
            Vec3f up;
            fn_800091D0(&up, &Ref(fn_800796DC(motion->m_player.get())));
            Vec3f side;
            fn_800091D0(&side, &Ref(fn_8040CFB8(&front, &up)));
            fn_800091D0(&front, &Ref(fn_8040CEE8(&Ref(fn_8040CFB8(&up, &side)))));
            Vec3f angles = fn_8040F364(&up, &front);
            Mtx34f rotation;
            fn_8040B6F8(&rotation);
            fn_8040B848(&rotation, angles.y);
            fn_8040B884(&rotation, angles.x);
            fn_8040B80C(&rotation, angles.z);
            fn_8040C148(&matrix, &RefM(((BlendRotationFn)fn_800B1D34)(&matrix, &rotation, motion->m_ik[0].m_weight)));
        }
        fn_8040FA20(&matrix, &position);
        fn_800163F4(args->m_frame, &matrix);
        shared_ptr<PickupCharInfo> object = motion->m_player.get()->vf_0x4C().lock();
        Vec3f front;
        fn_800091D0(&front, &Ref(fn_80079698(motion->m_player.get())));
        Vec3f up;
        fn_800091D0(&up, &Ref(fn_800796DC(motion->m_player.get())));
        Vec3f angles = fn_8040F364(&up, &front);
        Mtx34f placed;
        fn_8040C148(&placed, &RefM(((TranslationFn)fn_8040B034)(&position)));
        fn_8040B848(&placed, angles.y);
        fn_8040B884(&placed, angles.x);
        fn_8040B80C(&placed, angles.z);
        fn_801E41C4(object.get(), &placed);
    }
}

/* Turns the head (node 0x1E). */
// fn_800B1808: head callback
static void fn_800B1808(void *data) {
    UnkNodeArgs_800B10CC *args = static_cast<UnkNodeArgs_800B10CC *>(data);
    args->m_motion->m_head.fn_800B1308(args, args->m_motion->m_dt);
}

/* The bones of slots 2 and 3, which carry an object in both hands (names inferred). */
// fn_800B1798: slot 2 arm callback
static void fn_800B1798(void *data) {
    UnkNodeArgs_800B10CC *args = static_cast<UnkNodeArgs_800B10CC *>(data);
    UnkIKSlot_800B1264 *slot = &args->m_motion->m_ik[2];
    if (slot->m_active) {
        fn_80015DE0(&slot->m_bones[0], &slot->m_bones[1], 1.6750001f, 2.525f, &Ref(fn_8040FB08(&slot->m_matrix)),
                    args->m_frame);
        fn_800163F4(args->m_frame, &slot->m_bones[0]);
    }
}

// fn_800B1760: slot 2 forearm callback
static void fn_800B1760(void *data) {
    UnkNodeArgs_800B10CC *args = static_cast<UnkNodeArgs_800B10CC *>(data);
    if (args->m_motion->m_ik[2].m_active) {
        fn_800163F4(args->m_frame, &args->m_motion->m_ik[2].m_bones[1]);
    }
}

// fn_800B1728: slot 2 hand callback
static void fn_800B1728(void *data) {
    UnkNodeArgs_800B10CC *args = static_cast<UnkNodeArgs_800B10CC *>(data);
    if (args->m_motion->m_ik[2].m_active) {
        fn_800163F4(args->m_frame, &args->m_motion->m_ik[2].m_matrix);
    }
}

// fn_800B16B8: slot 3 arm callback
static void fn_800B16B8(void *data) {
    UnkNodeArgs_800B10CC *args = static_cast<UnkNodeArgs_800B10CC *>(data);
    UnkIKSlot_800B1264 *slot = &args->m_motion->m_ik[3];
    if (slot->m_active) {
        fn_80015DE0(&slot->m_bones[0], &slot->m_bones[1], 1.6750001f, 2.525f, &Ref(fn_8040FB08(&slot->m_matrix)),
                    args->m_frame);
        fn_800163F4(args->m_frame, &slot->m_bones[0]);
    }
}

// fn_800B1680: slot 3 forearm callback
static void fn_800B1680(void *data) {
    UnkNodeArgs_800B10CC *args = static_cast<UnkNodeArgs_800B10CC *>(data);
    if (args->m_motion->m_ik[3].m_active) {
        fn_800163F4(args->m_frame, &args->m_motion->m_ik[3].m_bones[1]);
    }
}

// fn_800B1648: slot 3 hand callback
static void fn_800B1648(void *data) {
    UnkNodeArgs_800B10CC *args = static_cast<UnkNodeArgs_800B10CC *>(data);
    if (args->m_motion->m_ik[3].m_active) {
        fn_800163F4(args->m_frame, &args->m_motion->m_ik[3].m_matrix);
    }
}

/* Not called anywhere: the linker strips it from the game. Retail pools the constant 1 between
 * Update's 0.5 and Slot3ArmCallback's bone lengths, so a function that is not in the game (or
 * code the compiler folded away) used it at this point of the file; what it was is not known
 * (as in Helicopter.cpp and ElecSmallCube.cpp; see docs/research-notes.md). */
float UnusedOne() {
    return 1.0f;
}

UnkHeadTurn_800B1308::UnkHeadTurn_800B1308() {
    SetIdentity();
}

void UnkHeadTurn_800B1308::fn_800B1308(UnkNodeArgs_800B10CC *args, float dt) {
    ShadowMotion *motion = args->m_motion;
    UnkVec2f_8000A9E8 angles(0.0f, 0.0f);
    Mtx34f matrix;
    fn_80016370(&matrix, args->m_frame);
    UnkQuatf_801B1DD4 goal;
    float speed;
    if (fn_80014E34(&motion->m_flags.m_bits, 1) && motion->m_player.get()->m_target->vf_0x10()) {
        Vec3f local;
        Vec3f direction;
        Vec3f target;
        fn_800091D0(&target, &RefAim(motion->m_player.get()->m_target->vf_0x1C()));
        fn_800091D0(&local, &Ref(fn_8040B67C(&RefM(fn_8040BEF8(&matrix)), &target)));
        fn_800091D0(&direction, &Ref(fn_8040CEE8(&local)));
        UnkVec2f_8000A9E8 turn = fn_8040F760(&direction);
        angles.x = turn.x;
        angles.y = turn.y;
        angles.x = fn_80070460(angles.x, -40.0f * (lbl_805FAD38 / 180.0f), 45.0f * (lbl_805FAD38 / 180.0f));
        angles.y = fn_80070460(angles.y, -45.0f * (lbl_805FAD38 / 180.0f), 45.0f * (lbl_805FAD38 / 180.0f));
        Mtx34f rotation;
        fn_8040B6F8(&rotation);
        fn_8040B848(&rotation, angles.y);
        fn_8040B884(&rotation, angles.x);
        fn_8007A34C(&goal, &RefQ(fn_8040C55C(&rotation)));
        speed = 200.0f * (lbl_805FAD38 / 180.0f);
    } else {
        fn_8040E988(&angles);
        fn_8040C908(&goal);
        speed = 400.0f * (lbl_805FAD38 / 180.0f);
    }
    Vec3f front;
    fn_800091EC(&front, &Ref(fn_8040B67C(&RefM(fn_8040B228(&m_rotation)), &Vec3f(0.0f, 0.0f, -1.0f))));
    Vec3f aim(0.0f, 0.0f, -1.0f);
    fn_800091D0(&aim, &Ref(fn_8040D118(&aim, angles.x)));
    fn_800091D0(&aim, &Ref(fn_8040D0AC(&aim, angles.y)));
    float angle = fn_80015D68(fn_8040CF90(&front, &aim));
    speed *= dt;
    float t;
    if (angle >= speed) {
        t = speed / angle;
        if (t >= 0.5f) {
            t = 0.5f;
        }
    } else {
        t = 0.5f;
    }
    fn_8007A34C(&m_rotation, &RefQ(fn_8040C3EC(&m_rotation, &goal, t)));
    fn_8040B8C0(&matrix, &m_rotation);
    fn_800163F4(args->m_frame, &matrix);
}

/* The slot's constructor and destructor come out between UnkHeadTurn's Update and fn_800B10CC
 * in retail, each followed by the inline functions it calls: they are defined here, out of line,
 * and not in the struct, where GC/2.7 would emit them behind ShadowMotion's constructor and
 * destructor. */
UnkIKSlot_800B1264::UnkIKSlot_800B1264() : m_active(0), m_weight(0.0f) {}

UnkIKSlot_800B1264::~UnkIKSlot_800B1264() {}

} // namespace Shadow
} // namespace Player

/* Creates Shadow's motion (Game/PlayerShadow.cpp calls it by its address). */
extern "C" void fn_800B10CC(Task *parent, const shared_ptr<PlayerBase> &player, const UnkMotionFiles_800ADE78 *files) {
    new Player::Shadow::ShadowMotion(parent, player, files);
}
