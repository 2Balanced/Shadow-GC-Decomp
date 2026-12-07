/* Player::Npc::Tails::MotionImpl (class name from RTTI; bases Task, Player::PlayerMotion and
 * Player::Npc::NpcMotion): the motion of the Tails NPC. It has the shape of Sonic's
 * (Game/NpcSonicMotion.cpp) plus the tail (Player::Npc::Tails::Tail, Game/NpcTailsTail.cpp): once
 * the NPC's model resource is ready it loads the motion, a model part, the hands and the tail, then
 * each frame places the motion on the NPC, keeps the part on it and moves the NPC by the motion's
 * root. Each motion of a table brings two step callbacks and a state of the tail: the run picks its
 * speed's motion and tail state, the finish and the landing wait for the player and the ground, and
 * the others wait for the player before going on. The file name and all function and member names are inferred.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined first). */
#include "Game/CharaColliBaseCharInfo.h"
#include "Game/DevilDoomCtrlUnit.h"
#include "Game/MathTypes.h"
#include "Game/Npc.h"
#include "Game/NpcHand.h"
#include "Game/NpcMotion.h"
#include "Game/NpcPartModel.h"
#include "Game/PlayerWeaponBase.h"
#include "boost/shared_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

extern "C" {
/* PlayerMotion's own functions (behaviour inferred). */
void fn_800A9F9C(Player::PlayerMotion *motion, float frame);
float fn_800AA064(Player::PlayerMotion *motion);
void fn_800AA3A4(Player::PlayerMotion *motion);
void fn_800A9EA0(Player::PlayerMotion *motion);
void *fn_800AA584(Player::PlayerMotion *motion);
/* Whether the player may start a motion (behaviour inferred). */
bool fn_800A9E1C(const boost::shared_ptr<Player::PlayerBase> &player);

/* The resource loader (see Game/BossMotion.cpp). */
void *fn_800122D4(void);
void *fn_80012684(void *loader, void *resource, int index);
s32 fn_80012608(void *loader, void *resource, int index);

/* Motions (see Game/BossMotion.cpp). */
_stMtnPlayWork *fn_8041B908(void *data, int arg1);
void fn_8041B884(_stMtnPlayWork *work);
void *fn_80415E70(_stMtnPlayWork *work, int id);
void fn_80415EA4(_stMtnPlayWork *work);

/* A flag word (see Game/GadgetModelInfo.h). */
void fn_80014E10(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);

/* The part: placed on a matrix, or on the motion; shown and hidden (behaviour inferred). */
void fn_80015954(UnkClumpUpdater_80015A7C *part, const Mtx34f *matrix);
void fn_800159AC(UnkClumpUpdater_80015A7C *part);
void fn_80038F94(RpClump *clump);
void fn_80038FC0(RpClump *clump);
void fn_8006CAE4(Player::UnkClumpList_8006CAE4 *list, RpClump *const *clump);

/* The NPC: the offset of its model, an update and its shadow (behaviour inferred). */
Vec3f fn_8007378C(Player::Npc::Npc *npc);
void fn_80079860(Player::Npc::Npc *npc);
void fn_803563D0(void *shadow, float arg1);

/* Tests a bit of a bit array (Game/NpcSonicMotion.cpp). */
bool fn_8006CD78(const u32 *bits, int bit);
}

/* Passes a returned value on by address (as in Game/ArkCannon.cpp's casts). */
inline const Vec3f &Ref(const Vec3f &vector) {
    return vector;
}

inline const Mtx34f &RefM(const Mtx34f &matrix) {
    return matrix;
}

namespace Player {
namespace Npc {
namespace Tails {

/* The tail (Game/NpcTailsTail.cpp; only what the motion calls is declared here). */
class Tail : public Task {
  public:
    Tail(Task *parent, const boost::shared_ptr<Npc> &npc, void *arg);
    virtual ~Tail();
    void fn_8032CDD8(s32 arg);
    void fn_8032CD90(int state);
    void fn_8032CD60();
    void fn_8032CD30();

    /* 0x28 */ u32 field_0x28;
    /* 0x2C */ u32 pad_0x2C;
};
SIZE_ASSERT(Tail, 0x30);

class MotionImpl;

/* What a motion runs before and after the motion is placed each frame (struct name unknown). */
struct MotionSteps {
    void (MotionImpl::*m_before)();
    void (MotionImpl::*m_after)();
};

/* A motion of the table (struct name unknown): the motion's number, its index in the model's
 * motions, the index it switches to once the player allows (-1: none), the hands' pose, the tail's
 * state and its steps. */
struct MotionEntry {
    /* 0x00 */ s32 m_motion;
    /* 0x04 */ s32 m_index;
    /* 0x08 */ s32 m_nextIndex;
    /* 0x0C */ s32 m_handPose;
    /* 0x10 */ s32 m_tailState;
    /* 0x14 */ const MotionSteps *m_steps;
};

class MotionImpl : public NpcMotion {
  public:
    MotionImpl(Task *parent, const boost::shared_ptr<Npc> &npc)
        : NpcMotion(parent, npc), m_state(0), m_part(0), m_hand(0), m_tail(0) {
        m_before = 0;
        m_after = 0;
    }
    virtual ~MotionImpl();
    virtual void Tick(float dt);
    virtual void vf_0x10(int motion, float blendTime);
    virtual void vf_0x14(UnkClumpList_8006CAE4 *list);
    virtual void vf_0x3C();
    virtual void vf_0x40();
    virtual void vf_0x44();

    static NpcMotion *fn_80212E0C(Task *parent, const boost::shared_ptr<Npc> &npc);

    /* The run's speed and how far it is into its speed's motion (the words at 0x438 and 0x448;
     * names inferred). */
    float &RunSpeed() {
        return *reinterpret_cast<float *>(&field_0x438);
    }
    float &RunBlend() {
        return *reinterpret_cast<float *>(&field_0x444[4]);
    }

    /* NpcMotion::BindNodes as an inline of the class (retail expands it in Load; as an inline its
     * locals take the registers retail gives them). */
    void BindNodesInline(const int *nodes) {
        if (m_work) {
            for (int i = 0; i < 14; i++) {
                const Mtx34f *matrix;
                u8 valid = 1;
                switch (nodes[i]) {
                case -1:
                    matrix = &m_bodyMatrix;
                    break;
                case -2:
                    matrix = &m_baseMatrix;
                    break;
                default:
                    matrix = (const Mtx34f *)fn_80415E70(m_work, nodes[i]);
                    if (!matrix) {
                        valid = 0;
                    }
                    break;
                }
                m_nodes[i].m_matrix = matrix;
                m_nodes[i].m_valid = valid;
            }
        }
    }

    void fn_802135CC(float dt);
    void fn_80213570();
    void fn_80213494();
    void fn_80213328();
    void fn_80213274();
    void fn_80213198();

    /* 0x460 */ s32 m_state; /* 0: waiting for the model resource, 1: running */
    /* 0x464 */ UnkClumpUpdater_80015A7C *m_part;
    /* 0x468 */ NpcHand *m_hand;
    /* 0x46C */ Tail *m_tail;
    /* 0x470 */ void (MotionImpl::*m_before)();
    /* 0x47C */ void (MotionImpl::*m_after)();
};
SIZE_ASSERT(MotionImpl, 0x488);

/* The model's hands and the skeleton nodes. */
static const int lbl_804EEFBC[4] = {4, 6, 5, 7};
static const int lbl_804EEFCC[14] = {-1, -2, 0x1E, 0x18, 0x18, 0x1C, 0x1C, 0x2C, 0x2B, 0x30, 0x2F, 0x28, 0x190, -1};

static MotionSteps lbl_80544AE4 = {&MotionImpl::fn_80213570, &MotionImpl::fn_80213494};
static MotionSteps lbl_80544B08 = {&MotionImpl::fn_80213328, 0};
static MotionSteps lbl_80544B2C = {0, &MotionImpl::fn_80213274};
static MotionSteps lbl_80544B50 = {0, &MotionImpl::fn_80213198};

static const MotionEntry lbl_804EF004[] = {
    {0, 0xA, -1, 0, 0, &lbl_80544AE4},
    {1, -1, -1, 0, 0x10, &lbl_80544B08},
    {9, 2, 3, 0, 2, &lbl_80544AE4},
    {5, 0xC, -1, 1, 0xA, &lbl_80544AE4},
    {6, 9, -1, 0, 9, &lbl_80544AE4},
    {0xC, 0xD, -1, 0, 0xB, &lbl_80544B2C},
    {3, 0xF, -1, 0, 0xD, &lbl_80544AE4},
    {4, 0x10, -1, 0, 0xE, &lbl_80544AE4},
    {0x26, 9, -1, 1, 9, &lbl_80544AE4},
    {0xB, 8, -1, 1, 8, &lbl_80544AE4},
    {0x29, 5, -1, 1, 5, &lbl_80544B50},
    {0x1E, 1, -1, 0, 1, &lbl_80544AE4},
    {0x2E, 0x11, -1, 0, 0xF, &lbl_80544AE4},
    {0x30, 0, 0, 0, 0, 0},
};

/* The run's motions by speed: the motion and the one blended with it; and the tail's states. */
static const int lbl_804EF154[4][2] = {{0xA, 0x16}, {0x16, 0x13}, {0x13, 0x12}, {0x12, 0x14}};
// lbl_804EF174: run tail states
static const int lbl_804EF174[4] = {0x10, 0x11, 0x12, 0x13};

/* The table's entry of motion (the first if it has none; name inferred). */
inline const MotionEntry *fn_80367148(int motion) {
    for (const MotionEntry *entry = lbl_804EF004; entry->m_motion < 0x30; entry++) {
        if (entry->m_motion == motion) {
            return entry;
        }
    }
    return lbl_804EF004;
}

MotionImpl::~MotionImpl() {
    fn_801FCFD4(m_part);
    m_part = 0;
    if (m_work) {
        fn_8041B884(m_work);
    }
    m_work = 0;
}

void MotionImpl::Tick(float dt) {
    PlayerMotion::Tick(dt);
    switch (m_state) {
    case 0:
        if (fn_801FD3F0()) {
            m_state = 1;
        }
        break;
    case 1:
        fn_802135CC(dt);
        break;
    }
}

void MotionImpl::vf_0x10(int motion, float blendTime) {
    if (m_motionId != motion) {
        m_prevMotionId = m_motionId;
        m_motionId = motion;
        m_blendTime = blendTime;
        m_speed = 1.0f;
        const MotionEntry *entry = fn_80367148(m_motionId);
        int index = entry->m_index;
        if (index >= 0) {
            m_nextMotion = index + (m_motionBase - 1);
            m_nextMotionArg = -1;
        }
        m_before = entry->m_steps->m_before;
        m_after = entry->m_steps->m_after;
        m_step = 0;
        fn_80014E10(&reinterpret_cast<UnkNpcMotionFields_801FD130 *>(m_npc.get())->m_motionFlags);
        if (m_hand) {
            m_hand->fn_80070CAC(entry->m_handPose);
        }
        if (m_tail) {
            m_tail->fn_8032CD90(entry->m_tailState);
        }
    }
}

void MotionImpl::vf_0x14(UnkClumpList_8006CAE4 *list) {
    if (fn_80014E34(&m_flags, 2)) {
        RpClump *clump = *reinterpret_cast<RpClump **>(m_part);
        fn_8006CAE4(list, &clump);
        if (m_hand) {
            m_hand->fn_80070CD0(list);
        }
        if (m_tail) {
            m_tail->fn_8032CDD8(reinterpret_cast<s32>(list));
        }
    }
}

void MotionImpl::fn_802135CC(float dt) {
    fn_8006127C(&m_flags, 2);
    fn_801FD4AC();
    if (m_npc.get()->vf_0x3C()) {
        return;
    }
    if (m_work) {
        Vec3f offset;
        fn_800091EC(&offset, &Ref(fn_8007378C(m_npc.get())));
        if (m_before) {
            (this->*m_before)();
        }
        fn_801FD1C4(offset);
        fn_80415EA4(m_work);
        fn_80014E1C(&m_flags, 2);
        if (fn_80073908(m_npc.get()) < 1.0f) {
            Mtx34f matrix;
            fn_8040C148(&matrix, &RefM(fn_80073844(fn_8006CA70(&m_npc))));
            if (m_part) {
                fn_80015954(m_part, &matrix);
            }
        } else {
            if (m_part) {
                fn_800159AC(m_part);
            }
        }
        fn_800A9EA0(this);
        fn_801FD130(offset);
        if (m_after) {
            (this->*m_after)();
        }
    }
    fn_80079860(m_npc.get());
    if (!m_npc.get()->vf_0x3C()) {
        fn_803563D0(reinterpret_cast<UnkNpcMotionFields_801FD130 *>(m_npc.get())->m_shadow, 4.0f);
    }
}

void MotionImpl::fn_80213570() {
    switch (m_step) {
    case 0:
        if (m_playingMotion == m_nextMotion) {
            fn_800A9F9C(this, 0.0f);
        }
        m_step++;
        break;
    }
}

void MotionImpl::fn_80213494() {
    switch (m_step) {
    case 1:
        const MotionEntry *entry = fn_80367148(m_motionId);
        if (entry->m_nextIndex >= 0) {
            if (fn_800A9E1C(m_npc)) {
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

void MotionImpl::fn_80213328() {
    float speed = RunSpeed();
    int step;
    if (speed < 1.0f) {
        RunBlend() = speed;
        step = 1;
        m_speed = 1.0f;
    } else if (speed < 2.0f) {
        RunBlend() = speed - 1.0f;
        step = 2;
        m_speed = 1.0f;
    } else if (speed < 3.0f) {
        RunBlend() = speed - 2.0f;
        step = 3;
        m_speed = 1.0f;
    } else {
        RunBlend() = speed - 3.0f;
        RunBlend() = RunBlend() < 1.0f ? RunBlend() : 1.0f;
        step = 4;
        m_speed = 1.0f;
    }
    int a;
    int b;
    if (step > 0) {
        a = lbl_804EF154[step - 1][0];
        b = lbl_804EF154[step - 1][1];
    }
    m_nextMotion = a + (m_motionBase - 1);
    m_nextMotionArg = b + (m_motionBase - 1);
    if (m_step != step) {
        if (m_step > 0) {
            m_blendTime = 0.0f;
            float frame = fn_800AA064(this);
            fn_800AA3A4(this);
            fn_800A9F9C(this, frame);
        }
        m_step = step;
        if (m_step > 0) {
            m_tail->fn_8032CD90(lbl_804EF174[m_step - 1]);
        }
    }
}

void MotionImpl::fn_80213274() {
    switch (m_step) {
    case 0:
        if (m_playingMotion == m_nextMotion && fn_800A9E1C(m_npc)) {
            fn_8006127C(&reinterpret_cast<UnkNpcMotionFields_801FD130 *>(m_npc.get())->m_motionFlags, 3);
            m_nextMotion = m_motionBase + 0xD;
            m_nextMotionArg = -1;
            m_blendTime = 0.0f;
            m_speed = 1.0f;
            m_step++;
        }
        break;
    }
}

void MotionImpl::fn_80213198() {
    switch (m_step) {
    case 0:
        if (fn_800A9E1C(m_npc)) {
            fn_8006127C(&reinterpret_cast<UnkNpcMotionFields_801FD130 *>(m_npc.get())->m_motionFlags, 3);
            m_nextMotion = m_motionBase + 5;
            m_step++;
        }
        break;
    case 1:
        fn_8006127C(&reinterpret_cast<UnkNpcMotionFields_801FD130 *>(m_npc.get())->m_motionFlags, 3);
        if (fn_8006CD78(m_npc.get()->m_stateBits, 2)) {
            m_nextMotion = m_motionBase + 6;
            m_step++;
        }
        break;
    }
}

void MotionImpl::vf_0x3C() {
    if (fn_80014E34(&m_flags, 3)) {
        fn_8006127C(&m_flags, 3);
        if (m_part) {
            fn_80038F94(*reinterpret_cast<RpClump **>(m_part));
        }
        if (m_hand) {
            m_hand->fn_80070C64();
        }
        if (m_tail) {
            m_tail->fn_8032CD60();
        }
    }
}

void MotionImpl::vf_0x40() {
    if (!fn_80014E34(&m_flags, 3)) {
        fn_80014E1C(&m_flags, 3);
        if (m_part) {
            fn_80038FC0(*reinterpret_cast<RpClump **>(m_part));
        }
        if (m_hand) {
            m_hand->fn_80070C40();
        }
        if (m_tail) {
            m_tail->fn_8032CD30();
        }
    }
}

void MotionImpl::vf_0x44() {
    void *loader = fn_800122D4();
    void *model = fn_80078C4C(m_npc.get());
    void *data = fn_80012684(loader, model, 9);
    m_motionBase = fn_80012608(loader, model, 0xB);
    m_work = fn_8041B908(data, 2);
    m_part = fn_801FD030(m_npc, m_work, model, 2);
    BindNodesInline(lbl_804EEFCC);
    m_hand = new NpcHand(this, m_npc);
    m_hand->fn_80070C88(model, lbl_804EEFBC, 2, fn_800AA584(this));
    m_tail = new Tail(this, m_npc, fn_800AA584(this));
}

NpcMotion *MotionImpl::fn_80212E0C(Task *parent, const boost::shared_ptr<Npc> &npc) {
    return new MotionImpl(parent, npc);
}

} // namespace Tails
} // namespace Npc
} // namespace Player
