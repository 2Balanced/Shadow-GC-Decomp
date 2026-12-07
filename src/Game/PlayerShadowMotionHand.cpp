/* Player::Shadow::MotionHand (class name from RTTI): the task that shows Shadow's hand models
 * (SHADOW_HAND_*.DFF) over his own hands while he holds a weapon. Its implementation (class name
 * unknown) loads the hand models of the motion files (Game/PlayerShadowMotionFiles.h) with an
 * animation each, keeps four slots of a left and a right hand, follows the player's hand nodes
 * and plays the hands' poses. ShadowMotion (Game/PlayerShadowMotion.cpp) calls the task's
 * functions. File name from the class; other names are inferred. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first).
 *
 * Matching (34/34) since wave 54 (Load, see the wave 54 note below). Wave 41 matched five: GetNodeMatrix (the helper's node parameter unsigned,
 * which puts the copy of node after the counter's copy, as retail has it), Update (copy propagation
 * off: the motion is loaded into r3 and copied after the null test), SetSlot (the same, and the
 * two zero times assigned one by one, which stores them as floats), SetMotion (both motions read
 * into u16 locals first, right before left, and the loop in the inline RestartHands, which copies
 * the zeroed counter) and Hand::Attach (the clump put in its world through the inline
 * SetClumpWorld, whose parameters take the first saved registers). Load (10 rows) has retail's
 * code with the second loop's hand set up through the inline SetupHand (which reads the
 * animation before the clump) and the counter declared first; GC/2.7 still gives the loader r31
 * and the first loop's address r29 where retail has r29 and r23
 * (probes/Game_PlayerShadowMotionHand_W41d.py, _W41f.py and _W41g.py: declaration orders, a shared
 * counter, block scopes, the loops in inline helpers, which GC/2.7 does not inline, and copy
 * propagation off). Wave 43 (probes/Game_PlayerShadowMotionHand_W43.py): the nine optimizer
 * pragmas alone and in every pair, and named copies of the loader and the first loop's clump and
 * animation slot with and without copy propagation (_W43b.py), and opt_pointer_analysis on (alone
 * and with each pass off), float_constants, pool_strings, readonly_strings and ppc_opt_bclr_bcctr
 * (_W43c.py), leave Load at its 10 rows or more. UpdatePose matches since wave 40: the hand's
 * motion id is narrowed to u16 by a cast with the base, less one, added first (`m_motionBase - 1 +
 * motion`). Wave 47 (agent g2, tools/alloctrace.py and a what-if replay of its colouring,
 * probes/Game_PlayerShadowMotionHand_W47g2.py over variants in build/t): Load's loader, counter
 * and the first loop's address (this + i * 4, a strength-reduced temporary) all live through the
 * loop with 30 neighbours; retail's r29/r30/r23 is the colouring with the address pushed in the
 * first pass (28 neighbours when it is reached) and the loader and counter in the second, loader
 * declared first. The bone index in a local (`s32 bone = s_handModels[i].m_bone;`) takes one off
 * (it is pushed ahead of the address); the second must come from a value numbered between the
 * counter and the address, or the address numbered above m_files.m_set1[i]'s (the replay gives
 * retail's registers for either). A pointer to m_files.m_set1[i] declared ahead of the loader
 * does it (registers exact, 4 rows) but folds the 40 into the induction (addi r3,r21,40). Not
 * enough: the player, its motion, the clump, the index, the zero and the bone id in locals, at the
 * top or in the loop, const or cast; inline helpers for the id, the anim load or the clear; the
 * hand model through a pointer or reference; casts of the index; each optimizer pragma. */
/* Wave 49 (agent g2, colsim on build/t variants, probes/Game_PlayerShadowMotionHand_W49.py): with
 * the loader declared ahead of the counter (loader v37, counter v36) colsim --want needs exactly
 * one more change: the first loop's address (this + i * 4, v45) numbered above 57 (it is made by
 * the loop optimizer before code generation, retail's apparently during it) or two of its four
 * coalesced neighbours fewer (the motion pointer, the reloaded clump, the file index and
 * fn_800AA584's result). Not found: with the loader first (13 rows) the bone index, the motion,
 * its fade, the clump and the file index in locals, int/s32/u16 counters, the array slots through
 * pointers or a reference, and each optimizer pragma give 13 rows or more; a pointer to the file
 * entry (plus, reference, array base, whole m_files) gives 14 with the 40 folded in. */
/* Wave 52 (agent G4, probes/Game_PlayerShadowMotionHand_W52G4.py): the outer counter reused by the
 * second loop nest (a split web) gives 11 to 19 rows; the optimizer pragmas with the loader first,
 * 13 or more. `m_player.get()` costs one @N number (retail's "lte.bon" is @794, ours @795), but
 * written without it the rows stay at 10. */
/* Wave 53 (agent G3, probes/Game_PlayerShadowMotionHand_W53G3.py, autowant/colsim after each step):
 * with the loader declared ahead of the counter (13 rows), the last store indexed as
 * m_anims[(int)i] leaves the first loop's address out of the common subexpression there and every
 * register becomes retail's (r29/r30/r23); only that store's code differs (addi + stwx, 2 rows), so
 * the address must stay live to the end with one coalesced neighbour fewer, or be numbered among
 * the back end's temporaries (56.5..83.5). The address as a pointer local
 * (`UnkMotionHandImpl_800B007C *s = (UnkMotionHandImpl_800B007C *)((u32 *)this + i);`, s->m_anims[0]) gives loader and
 * counter exactly and 7 rows (s numbered 36 as a local, 49 through an inline's result); the loop
 * body as an inline holding s is not expanded (43 rows). Casts on the other accesses, the bone
 * index or the bone id in locals change nothing. */
/* Wave 54 (agent G2, probes/Game_PlayerShadowMotionHand_W54G2.py, autowant/colsim after each step):
 * Load matches. The first loop's body is the inline LoadModel, which GC/2.7 expands once it calls
 * no other inline (the player is read through shared_ptr's public px instead of operator->), so
 * the slot address s is an expansion local; an expansion's locals are numbered upwards in
 * declaration order, and retail's registers need s numbered above one other surviving local of
 * the expansion. The bone index declared ahead of s but assigned where retail reads it does that
 * without moving any code (a hand-model pointer declared the same way matches too; one declared
 * with its initialiser, or the player read into a local, hoists the load to the top of the loop). */
#define PLAYER_MOTION_MEMBERS
#include "boost/scoped_ptr.hpp"
#include "Game/DebugDispShape.h"
#include "Game/DevilDoomCtrlUnit.h"
#include "Game/MathTypes.h"
#include "Game/Player.h"
#include "Game/PlayerShadowMotionFiles.h"
#include "Game/PlayerWeaponBase.h"
#include "Game/Task.h"
#include "boost/shared_ptr.hpp"
#include "size_assert.h"

using boost::shared_ptr;
using Player::PlayerBase;

struct RpClump;
struct _stMtnPlayWork;

extern "C" {
/* The model loader and its files (behaviour inferred; see Game/NpcMotion.cpp). */
void *fn_800122D4(void);
int fn_80012608(void *loader, s32 file, s32 index);
RpClump *fn_8001277C(void *loader, s32 file, s32 index);
s32 fn_80078C4C(PlayerBase *player);
/* The id of a bone file name, and the animation of an id (behaviour inferred). */
u32 fn_80410630(const char *name);
_stMtnPlayWork *fn_8041B908(u32 id, int arg1);
void fn_8041B884(_stMtnPlayWork *work);
/* Clump helpers: clone, destroy, the world it is in, remove from and add to a world, and the
 * colour fade of the player's motion (see Game/NpcMotion.cpp). */
RpClump *fn_80457090(RpClump *clump);
void fn_80457468(RpClump *clump);
void *fn_8046256C(RpClump *clump);
void fn_804623EC(void *world, RpClump *clump);
void fn_804622FC(void *world, RpClump *clump);
UnkClumpFade_80027D5C *fn_800AA584(Player::PlayerMotion *motion);
void fn_80038198(RpClump *clump, UnkClumpFade_80027D5C *fade);
/* The world of the clump's area (behaviour inferred). */
void *fn_80169364(RpClump *clump);
int fn_80169350(void *frame);
void fn_8003A840(int area);
/* The motion's node of an index (Game/PlayerMotion.cpp). */
Player::UnkMotionNode_800AA760 *fn_800AA760(Player::PlayerMotion *motion, int index);
void fn_8006CAE4(Player::UnkClumpList_8006CAE4 *list, RpClump *const *clump);
/* Motion work helpers (see Game/NpcMotion.cpp). */
void fn_804165D8(_stMtnPlayWork *work, int arg1, int arg2, int arg3);
void fn_80416148(_stMtnPlayWork *work, int arg1, float arg2);
void fn_80417568(_stMtnPlayWork *work, u16 motion);
int fn_80416F28(_stMtnPlayWork *work, int arg1, int arg2, int arg3);
Mtx34f *fn_80415E70(_stMtnPlayWork *work, int node);
void fn_80416E20(_stMtnPlayWork *work, int arg1, float frame);
void fn_80415E34(_stMtnPlayWork *work, Vec3f *position);
void fn_80415BDC(_stMtnPlayWork *work, const Vec3f *delta);
void fn_800163F4(void *node, const Mtx34f *matrix);
void fn_8041734C(_stMtnPlayWork *work, const void *node);
void fn_80416DC8(_stMtnPlayWork *work, int arg1, float dt);
void fn_80415EA4(_stMtnPlayWork *work);
void fn_800159AC(UnkClumpUpdater_80015A7C *updater);
}

/* The areas' worlds (struct unknown; the world at 0x10 of each 0x18-byte entry). */
struct UnkArea_8051D208 {
    /* 0x00 */ u8 field_0x0[0x10];
    /* 0x10 */ void *m_world;
    /* 0x14 */ u8 field_0x14[0x18 - 0x14];
};
extern UnkArea_8051D208 lbl_8051D208[];
extern const float lbl_805FAD38; /* pi */

/* A node of a motion as fn_800163F4 fills it (struct name unknown). */
struct UnkMotionNodeMtx_800163F4 {
    /* 0x00 */ u8 field_0x0[0x30];
};

/* The hand models and the bone file each one's animation reads (-1: none). */
struct UnkHandModel_804B36A0 {
    const char *m_name;
    s32 m_bone;
};

// lbl_804B36A0: hand models
static const UnkHandModel_804B36A0 lbl_804B36A0[5] = {
    {"SHADOW_HAND_L.DFF", 0}, {"SHADOW_HAND_R.DFF", 1}, {"SHADOW_HAND_GUN.DFF", -1},
    {"SHADOW_HAND_SWORD.DFF", -1}, {"SHADOW_HAND_BAR.DFF", -1},
};

/* The hand poses: the motion of each hand (-1: none) and the pose that follows. */
struct UnkHandPose_804B36C8 {
    s32 m_motion[2];
    s32 m_next;
};

// lbl_804B36C8: poses
static const UnkHandPose_804B36C8 lbl_804B36C8[15] = {
    {{-1, -1}, 0},   {{0x10, 0x22}, 1}, {{0x11, 0x23}, 2}, {{0x12, 0x24}, 2},  {{0x04, 0x16}, 0},
    {{0x0C, 0x1E}, 5}, {{0x05, 0x17}, 5}, {{0x0A, 0x1C}, 7}, {{0x06, 0x18}, 7}, {{0x0E, 0x20}, 9},
    {{0x0F, 0x21}, 9}, {{0x01, 0x13}, 0}, {{0x02, 0x14}, 0xD}, {{0x03, 0x15}, 0xD},
    {{0x12, 0x24}, 0xE},
};

/* The hand models of the four slots' left and right hands. */
// lbl_804B377C: slot models
static const s32 lbl_804B377C[4][2] = {{0, 1}, {2, 1}, {3, 1}, {4, 1}};

/* What MotionHand's slot 0x14 gets (struct name unknown): the motions of the two hands. */
struct UnkHandMotion_800B07FC {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ s32 m_left;
    /* 0x8 */ s32 m_right;
};

namespace Player {
namespace Shadow {

/* MotionHand's implementation (class name unknown). */
class UnkMotionHandImpl_800B007C {
  public:
    /* A hand: its clump, its animation and what keeps the clump in step (names inferred). */
    struct Hand {
        Hand() : m_updater(0), m_clump(0), m_anim(0) {}
        ~Hand() {}

        void fn_800B105C();
        bool fn_800B0EAC(int index, const UnkMotionNode_800AA760 *node, const float *time);
        void fn_800B0E74(UnkClumpList_8006CAE4 *list);
        void fn_800B0DE4();
        void fn_80365958() {
            if (m_clump != 0) {
                void *world = fn_8046256C(m_clump);
                if (world != 0) {
                    fn_804623EC(world, m_clump);
                }
            }
        }

        /* 0x0 */ UnkClumpUpdater_80015A7C *m_updater;
        /* 0x4 */ RpClump *m_clump;
        /* 0x8 */ _stMtnPlayWork *m_anim;
    };

    UnkMotionHandImpl_800B007C(const shared_ptr<PlayerBase> &player, const UnkMotionFiles_800ADE78 &files);
    ~UnkMotionHandImpl_800B007C();

    void fn_800B0A7C();
    void fn_800B0A1C(UnkClumpList_8006CAE4 *list);
    void fn_800B08D4(int slot);
    void SetMotion(const UnkHandMotion_800B07FC *motion);
    void fn_800B07B8();
    void fn_800B0740();
    void fn_800B05F4();
    void fn_800B0420();
    void fn_800B0358();

    // fn_800B0038: get anims
    void fn_800B0038(_stMtnPlayWork **left, _stMtnPlayWork **right) {
        *left = m_anims[0];
        *right = m_anims[1];
    }
    void SetTime(float time) {
        m_time = time;
    }
    void SetPose(int pose, float blend) {
        if (m_request != pose) {
            m_request = pose;
            m_pose = pose;
            m_blend = blend;
        }
    }

    /* 0x000 */ shared_ptr<PlayerBase> m_player;
    /* 0x008 */ s32 m_pose;
    /* 0x00C */ s32 m_request;
    /* 0x010 */ s32 m_shownPose;
    /* 0x014 */ float m_time;
    /* 0x018 */ float m_blend;
    /* 0x01C */ s32 m_motionBase;
    /* 0x020 */ UnkMotionFiles_800ADE78 m_files;
    /* 0x098 */ Hand *m_current;
    /* 0x09C */ Hand m_hands[4][2];
    /* 0x0FC */ RpClump *m_clumps[5];
    /* 0x110 */ _stMtnPlayWork *m_anims[5];
};
SIZE_ASSERT(UnkMotionHandImpl_800B007C, 0x124);

/* Deletes an implementation (name inferred; see checked_delete below). */
inline void DeleteImpl(UnkMotionHandImpl_800B007C *impl) {
    delete impl;
}

} // namespace Shadow
} // namespace Player

/* Retail keeps boost::checked_delete<UnkMotionHandImpl_800B007C> out of line (0x800B02C0); this specialization
 * calls an inline helper, which gives retail's code and order (see docs/research-notes.md and
 * Game/Rocket.cpp). */
namespace boost {
template<> inline void checked_delete<Player::Shadow::UnkMotionHandImpl_800B007C>(Player::Shadow::UnkMotionHandImpl_800B007C *x) {
    Player::Shadow::DeleteImpl(x);
}
} // namespace boost

namespace Player {
namespace Shadow {

void UnkMotionHandImpl_800B007C::Hand::fn_800B105C() {
    if (m_clump != 0) {
        void *world = fn_8046256C(m_clump);
        if (world != 0) {
            fn_804623EC(world, m_clump);
        }
    }
    m_clump = 0;
    m_anim = 0;
    if (m_updater != 0) {
        delete m_updater;
        m_updater = 0;
    }
}

bool UnkMotionHandImpl_800B007C::Hand::fn_800B0EAC(int index, const UnkMotionNode_800AA760 *node, const float *time) {
    if (m_updater == 0) {
        if (m_clump != 0) {
            RwFrame *frame = m_clump->frame;
            Mtx34f matrix;
            fn_8040C148(&matrix, node->m_matrix);
            fn_8040B80C(&matrix, 180.0f * (lbl_805FAD38 / 180.0f));
            frame->modelling = fn_800591F0(&matrix);
            fn_8048722C(frame);
        }
    } else if (node->m_matrix != 0) {
        Mtx34f matrix;
        fn_8040C148(&matrix, node->m_matrix);
        Vec3f position;
        fn_80415E34(m_anim, &position);
        Vec3f delta;
        fn_8040CD74(&delta, &node->m_position, &position);
        fn_800091D0(&position, &delta);
        fn_80415BDC(m_anim, &position);
        UnkMotionNodeMtx_800163F4 nodeMatrix;
        fn_800163F4(&nodeMatrix, &matrix);
        fn_8041734C(m_anim, &nodeMatrix);
        fn_80416DC8(m_anim, 0, time[1]);
        fn_80415EA4(m_anim);
        fn_800159AC(m_updater);
        if (fn_80416F28(m_anim, 0, 3, 1) != 0) {
            return true;
        }
    }
    return false;
}

void UnkMotionHandImpl_800B007C::Hand::fn_800B0E74(UnkClumpList_8006CAE4 *list) {
    if (m_clump != 0) {
        fn_8006CAE4(list, &m_clump);
    }
}

/* Puts clump in world (name inferred; as in Game/BossCtrlUnit.cpp). */
inline void SetClumpWorld(RpClump *clump, void *world) {
    void *current = fn_8046256C(clump);
    if (current != world) {
        if (current != 0) {
            fn_804623EC(current, clump);
        }
        fn_804622FC(world, clump);
    }
}

void UnkMotionHandImpl_800B007C::Hand::fn_800B0DE4() {
    if (m_clump != 0) {
        int area = fn_80169350(fn_80169364(m_clump));
        fn_8003A840(area);
        void *world = lbl_8051D208[area].m_world;
        if (world != 0) {
            SetClumpWorld(m_clump, world);
        }
    }
}

UnkMotionHandImpl_800B007C::UnkMotionHandImpl_800B007C(const shared_ptr<PlayerBase> &player, const UnkMotionFiles_800ADE78 &files)
    : m_player(player), m_time(-1.0f), m_blend(0.0f), m_motionBase(0), m_files(files), m_current(0) {
    for (int i = 0; i < 5; i++) {
        m_anims[i] = 0;
        m_clumps[i] = 0;
    }
    fn_800B0420();
    fn_800B08D4(0);
    m_request = 0xF;
    m_shownPose = 0xF;
    SetPose(0, 0.0f);
}

UnkMotionHandImpl_800B007C::~UnkMotionHandImpl_800B007C() {
    fn_800B0358();
}

/* Copy propagation off: retail loads the player's motion into r3 and copies it to a saved register
 * after the null test (wave 41). */
#pragma opt_propagation off
void UnkMotionHandImpl_800B007C::fn_800B0A7C() {
    if (m_current != 0 && m_player->m_motion != 0) {
        PlayerMotion *motion = m_player->m_motion;
        bool done = false;
        const UnkMotionNode_800AA760 *nodes[2];
        nodes[0] = fn_800AA760(motion, 5);
        nodes[1] = fn_800AA760(motion, 3);
        fn_800B05F4();
        for (int i = 0; i < 2; i++) {
            Hand *hand = &m_current[i];
            if (m_time >= 0.0f) {
                fn_80416E20(hand->m_anim, 0, m_time);
            }
            done |= hand->fn_800B0EAC(i, nodes[i], *reinterpret_cast<float **>(m_player->field_0x60));
        }
        m_time = -1.0f;
        if (done) {
            m_pose = lbl_804B36C8[m_shownPose].m_next;
        }
    }
}
#pragma opt_propagation reset

void UnkMotionHandImpl_800B007C::fn_800B0A1C(UnkClumpList_8006CAE4 *list) {
    if (m_current != 0) {
        for (int i = 0; i < 2; i++) {
            m_current[i].fn_800B0E74(list);
        }
    }
}

/* Copy propagation off and the two times assigned one by one (wave 41): retail stores them as
 * floats and copies the player's motion to a saved register after the null test. */
#pragma opt_propagation off
void UnkMotionHandImpl_800B007C::fn_800B08D4(int slot) {
    Hand *hands = m_hands[slot];
    if (m_current != hands) {
        if (m_current != 0) {
            m_current[0].fn_80365958();
            m_current[1].fn_80365958();
        }
        m_current = hands;
        if (m_current != 0) {
            m_current[0].fn_800B0DE4();
            m_current[1].fn_800B0DE4();
            if (m_player->m_motion != 0) {
                PlayerMotion *motion = m_player->m_motion;
                float time[2];
                time[0] = 0.0f;
                time[1] = 0.0f;
                const UnkMotionNode_800AA760 *nodes[2];
                nodes[0] = fn_800AA760(motion, 5);
                nodes[1] = fn_800AA760(motion, 3);
                for (int i = 0; i < 2; i++) {
                    m_current[i].fn_800B0EAC(i, nodes[i], time);
                }
            }
        }
        if (m_player->vf_0x3C()) {
            fn_800B0740();
        }
    }
}
#pragma opt_propagation reset

/* Restarts the current pose of both hands of slot 0 (name inferred). Retail's loop copies the
 * zeroed counter into the offset, as GC/2.7 does only for a loop in an inline function
 * (wave 41). */
inline void RestartHands(UnkMotionHandImpl_800B007C *impl) {
    for (int i = 0; i < 2; i++) {
        UnkMotionHandImpl_800B007C::Hand *hand = &impl->m_hands[0][i];
        if (hand->m_anim != 0) {
            fn_80416F28(hand->m_anim, 0, 0, 0);
            fn_80416F28(hand->m_anim, 0, 1, 0);
        }
    }
}

/* The two motions are read first, right before left (wave 41). */
void UnkMotionHandImpl_800B007C::SetMotion(const UnkHandMotion_800B07FC *motion) {
    u16 right = motion->m_right;
    u16 left = motion->m_left;
    m_pose = 0xE;
    m_request = 0xE;
    m_shownPose = m_pose;
    fn_80417568(m_hands[0][0].m_anim, left);
    fn_80417568(m_hands[0][1].m_anim, right);
    fn_80416F28(m_hands[0][0].m_anim, 0, 0xB, 0);
    fn_80416F28(m_hands[0][1].m_anim, 0, 0xB, 0);
    RestartHands(this);
}

void UnkMotionHandImpl_800B007C::fn_800B07B8() {
    if (m_current != 0) {
        m_current[0].fn_800B0DE4();
        m_current[1].fn_800B0DE4();
    }
}

void UnkMotionHandImpl_800B007C::fn_800B0740() {
    if (m_current != 0) {
        m_current[0].fn_80365958();
        m_current[1].fn_80365958();
    }
}

// fn_800B05F4: update pose
void UnkMotionHandImpl_800B007C::fn_800B05F4() {
    if (m_shownPose != m_pose) {
        for (int i = 0; i < 2; i++) {
            Hand *hand = &m_hands[0][i];
            if (hand->m_anim != 0) {
                if (m_blend > 1.0f) {
                    fn_804165D8(hand->m_anim, 0, -1, -1);
                    fn_80416148(hand->m_anim, 0, m_blend);
                }
                s32 motion = lbl_804B36C8[m_pose].m_motion[i];
                fn_80417568(hand->m_anim, motion < 0 ? (u16)0xFFFF : (u16)(m_motionBase - 1 + motion));
                fn_80416F28(hand->m_anim, 0, 0, 0);
                fn_80416F28(hand->m_anim, 0, 0xB, 0);
                if (m_pose == lbl_804B36C8[m_pose].m_next) {
                    fn_80416F28(hand->m_anim, 0, 1, 0);
                }
            }
        }
        m_shownPose = m_pose;
        m_blend = 0.0f;
    }
}

/* Gives hand its clump and animation and the updater that keeps them in step (name inferred). */
inline void SetupHand(UnkMotionHandImpl_800B007C::Hand *hand, RpClump *clump, _stMtnPlayWork *anim) {
    hand->m_clump = clump;
    hand->m_anim = anim;
    if (hand->m_clump != 0 && hand->m_anim != 0) {
        hand->m_updater = new UnkClumpUpdater_80015A7C(hand->m_clump, hand->m_anim);
    } else {
        hand->m_updater = 0;
    }
}

/* Loads hand model i of the files with its animation (name inferred). s is the model's slot: its
 * clump and animation are s->m_clumps[0] and s->m_anims[0]; bone is the bone file index of the
 * model's animation, declared ahead of s for the register order (see the wave 54 note). */
inline void LoadModel(UnkMotionHandImpl_800B007C *self, u32 i, void *loader, u32 *bones) {
    s32 bone;
    UnkMotionHandImpl_800B007C *s = (UnkMotionHandImpl_800B007C *)((u32 *)self + i);
    s->m_anims[0] = 0;
    if (self->m_files.m_set1[i].m_index >= 0) {
        s->m_clumps[0] = fn_8001277C(loader, self->m_files.m_set1[i].m_file, self->m_files.m_set1[i].m_index);
    }
    if (s->m_clumps[0] != 0) {
        s->m_clumps[0] = fn_80457090(s->m_clumps[0]);
        if (self->m_player.px->m_motion != 0) {
            fn_80038198(s->m_clumps[0], fn_800AA584(self->m_player.px->m_motion));
        }
        bone = lbl_804B36A0[i].m_bone;
        if (bone >= 0) {
            s->m_anims[0] = fn_8041B908(bones[bone], 1);
        }
    }
}

void UnkMotionHandImpl_800B007C::fn_800B0420() {
    void *loader = fn_800122D4();
    u32 i;
    fn_80078C4C(m_player.get());
    u32 bones[2];
    bones[0] = fn_80410630("lte.bon");
    bones[1] = fn_80410630("rte.bon");
    m_motionBase = fn_80012608(loader, m_files.m_common1.m_file, m_files.m_common1.m_index);
    for (i = 0; i < 5; i++) {
        LoadModel(this, i, loader, bones);
    }
    for (int slot = 0; slot < 4; slot++) {
        for (int i = 0; i < 2; i++) {
            Hand *hand = &m_hands[slot][i];
            s32 model = lbl_804B377C[slot][i];
            SetupHand(hand, m_clumps[model], m_anims[model]);
        }
    }
}

void UnkMotionHandImpl_800B007C::fn_800B0358() {
    for (int slot = 0; slot < 4; slot++) {
        for (int i = 0; i < 2; i++) {
            m_hands[slot][i].fn_800B105C();
        }
    }
    for (u32 i = 0; i < 5; i++) {
        fn_8041B884(m_anims[i]);
        m_anims[i] = 0;
        if (m_clumps[i] != 0) {
            void *world = fn_8046256C(m_clumps[i]);
            if (world != 0) {
                fn_804623EC(world, m_clumps[i]);
            }
            fn_80457468(m_clumps[i]);
            m_clumps[i] = 0;
        }
    }
    m_current = 0;
}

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
};
SIZE_ASSERT(MotionHand, 0x2C);

MotionHand::MotionHand(Task *parent, const shared_ptr<PlayerBase> &player, const UnkMotionFiles_800ADE78 &files)
    : Task(parent), m_impl(new UnkMotionHandImpl_800B007C(player, files)) {
    m_name = "MotionHand";
}

MotionHand::~MotionHand() {}

void MotionHand::Tick(float dt) {}

void MotionHand::fn_800B01E4() {
    m_impl->fn_800B0A7C();
}

void MotionHand::fn_800B01C0(UnkClumpList_8006CAE4 *list) {
    m_impl->fn_800B0A1C(list);
}

void MotionHand::fn_800B019C(int slot) {
    m_impl->fn_800B08D4(slot);
}

void MotionHand::fn_800B0148(int pose, float blend) {
    m_impl->SetPose(pose, blend);
}

void MotionHand::SetMotion(const UnkHandMotion_800B07FC *motion, float blendTime) {
    m_impl->SetMotion(motion);
}

void MotionHand::fn_800B00F0(float time) {
    m_impl->SetTime(time);
}

inline Mtx34f *FindNodeMatrix(UnkMotionHandImpl_800B007C *impl, u32 node) {
    for (u32 i = 0; i < 5; i++) {
        if (impl->m_anims[i] != 0) {
            Mtx34f *matrix = fn_80415E70(impl->m_anims[i], node);
            if (matrix != 0) {
                return matrix;
            }
        }
    }
    return 0;
}

Mtx34f *MotionHand::fn_800B0084(int node) {
    return FindNodeMatrix(m_impl.get(), node);
}

void MotionHand::fn_800B0038(_stMtnPlayWork **left, _stMtnPlayWork **right) {
    m_impl->fn_800B0038(left, right);
}

void MotionHand::fn_800B0014() {
    m_impl->fn_800B07B8();
}

void MotionHand::fn_800AFFF0() {
    m_impl->fn_800B0740();
}

} // namespace Shadow
} // namespace Player
