/* Vehicle::UnkWalkerModel_8020E2E0 (declared in Game/WalkerModel.h; class name inferred from its state's): the
 * model and motion of the walker (Game/VehicleWalker.cpp). Its state, a Vehicle::WalkerModelImpl
 * (class name from the RTTI of its bound motion callback), owns the walker's motion object
 * (UnkMotion_8022F058, built from one of two motion tables by the walker's kind) and the effects
 * on the walker's frames, and runs a small state machine that picks the walking motion from the
 * walker's speed. Game/VehicleWalker.cpp calls the model's functions by their addresses, so they
 * keep those names. File name, member and function names are inferred. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first). */
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Effect/System/EffectElement.h"
#include "Game/CharInfo.h"
#include "Game/MathTypes.h"
#include "Game/UnkMotion_8022F058.h"
#include "Game/VehicleMotionEvent.h"
#include "Game/WalkerModel.h"
#include "boost/scoped_ptr.hpp"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

using Effect::System::EffectElement;

extern "C" {
/* Loads resource id (behaviour inferred; see Game/WeaponDarkHammer.cpp). */
void fn_8006B50C(int id, int arg1);

/* A 32-bit flag word: fn_80014E04 constructs it cleared, fn_80014E1C sets bit, fn_8006127C
 * clears bit and fn_80014E34 tests bit (see Game/BAMine.cpp). */
void fn_80014E04(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);

/* The motion's other functions (Game/UnkMotion_8022F058.cpp): sets and unsets its event callback,
 * and the motion playing. */
void fn_8022ED14(UnkMotion_8022F058 *motion, const Vehicle::MotionEventCallback &callback);
void fn_8022ECBC(UnkMotion_8022F058 *motion);
int fn_8022EF0C(UnkMotion_8022F058 *motion);

/* The vehicle's kind (see Game/VehicleWalker.cpp). */
s32 fn_801B6938(CharInfo *vehicle);

/* Launches an effect on a frame (see Game/DiablonPartsBody.cpp). */
boost::weak_ptr<EffectElement> fn_801D2C28(int arg0, const Mtx34f *matrix, int id, u32 *arg3);

/* The length of a vector (see Game/ArkCannon.cpp). */
float fn_8040CF50(const Vec3f *v);
}

/* Set while the game is paused (as in Game/CameraManagerUnit.cpp; meaning inferred). */
extern u8 lbl_805EE1DC;

/* The game state (struct name unknown; see Game/MissionManager.h). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x88];
    /* 0x088 */ u32 field_0x88; /* bit 0 tested before the motion resumes (meaning unknown) */
    /* 0x08C */ u8 field_0x8C[0x150 - 0x8C];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* The word at 0x60 of a character points at its frame time; the effects take the word after it
 * (as in Game/DiablonPartsBody.cpp). */
struct UnkCharTime {
    /* 0x0 */ float m_frameTime;
    /* 0x4 */ u32 field_0x4;
};

namespace Vehicle {

/* The motion tables: the walkers of kind 5 and the others (names inferred). */
static const BirdMotionFrames s_frames[] = {
    {0x99, 0x7B, 0x8A}, {0xA0, 0x82, 0x91}, {0x9E, 0x80, 0x8F}, {0x9F, 0x81, 0x90},
    {0x95, 0x77, 0x86}, {0x96, 0x78, 0x87}, {0x97, 0x79, 0x88}, {0x98, 0x7A, 0x89},
    {0x92, 0x74, 0x83}, {0x93, 0x75, 0x84}, {0x94, 0x76, 0x85}, {0x9A, 0x7C, 0x8B},
    {0x9B, 0x7D, 0x8C}, {0x9C, 0x7E, 0x8D}, {0x9D, 0x7F, 0x8E}, {0x99, 0x7B, 0x8A},
};

static const BirdMotionEntry s_motions[] = {
    {0x61, 8, 0},     {0x61, 0xF, 1},   {0x61, 0xD, 2},  {0x61, 0xE, 3},
    {0x61, 3, 0},     {0x61, 4, 6},     {0x61, 5, 6},    {0x61, 6, 0},
    {0x61, 0, 9},     {0x61, 1, 9},     {0x61, 2, 0},    {0x61, 9, 0xC},
    {0x61, 0xA, 0xC}, {0x61, 0xB, 0xD}, {0x61, 0xC, 0},  {0x61, 7, 0xF},
};

// lbl_804EE3B8: kind 5 sets
static const UnkBirdMotionSet_8022F2DC lbl_804EE3B8[] = {
    {-1, 0x2D, 0xA, s_motions, 16},
    {1, 0x2A, -1, 0, 0},
    {1, 0x2B, -1, 0, 0},
    {1, 0x2C, -1, 0, 0},
};

// lbl_804EE408: kind 5 ids
static const s32 lbl_804EE408[] = {1, 0xF, 0xE, 1, 0x17, 0x21};

// lbl_804EE420: kind 5 table
static const UnkBirdMotionTable_8022F058 lbl_804EE420 = {lbl_804EE3B8, 4, lbl_804EE408, 6, s_frames, 0x61, 100};

// lbl_804EE43C: other sets
static const UnkBirdMotionSet_8022F2DC lbl_804EE43C[] = {
    {-1, 0x1C, 6, s_motions, 16},
    {1, 0x1B, -1, 0, 0},
    {1, 0x19, -1, 0, 0},
    {1, 0x1A, -1, 0, 0},
};

// lbl_804EE48C: other ids
static const s32 lbl_804EE48C[] = {1, 0xF, 0xE, 1, 0x17, 0x21};

// lbl_804EE4A4: other table
static const UnkBirdMotionTable_8022F058 lbl_804EE4A4 = {lbl_804EE43C, 4, lbl_804EE48C, 6, s_frames, 0x61, 100};

/* The flag word at 0x18 (struct name unknown): bit 0: playing, 1: a pause or resume is requested,
 * 3: a step event came. */
struct WalkerModelFlags {
    WalkerModelFlags() {
        fn_80014E04(&m_bits);
    }

    u32 m_bits;
};

class WalkerModelImpl {
  public:
    WalkerModelImpl(CharInfo *owner);
    ~WalkerModelImpl();
    void fn_8020E5B0();
    void fn_8020E510();
    void fn_8020E488();
    void fn_8020E3EC();
    void fn_8020E698(MotionEventArgs &args);
    void fn_8020E6D0(float dt);
    void fn_8020EA14(float dt);
    void fn_8020ED30(float dt);
    void fn_8020EDDC(float dt);
    void fn_8020EEC0(float dt);
    void fn_8020EF88(int state);
    void fn_8020EFC8();
    void fn_8020F024(int state);
    void fn_8020F044(float dt);

    /* State 4 (name inferred from nothing better than its motion number). */
    void fn_8008F1AC() {
        switch (m_step) {
        case 0:
            fn_8022EF30(m_motion, 0xD, 30.0f);
            m_step++;
            break;
        }
    }
    void UpdateCrouchOutOfLine();

    void Pause() {
        if (fn_80014E34(&m_flags.m_bits, 0)) {
            fn_8022EC6C(m_motion);
            fn_8006127C(&m_flags.m_bits, 0);
        }
    }
    void Resume() {
        if (!fn_80014E34(&m_flags.m_bits, 0)) {
            fn_8022EC90(m_motion);
            fn_80014E1C(&m_flags.m_bits, 0);
        }
    }
    bool IsPauseRequested() {
        return fn_80014E34(&m_flags.m_bits, 1);
    }
    void fn_802C8F60() {
        fn_80014E1C(&m_flags.m_bits, 1);
    }
    const Mtx34f *GetFrame(int index) {
        return (const Mtx34f *)fn_8022EEE8(m_motion, index);
    }
    void SetPlacement(const Vec3f *position, const Vec3f *rotation) {
        if (m_motion) {
            fn_8022EF78(m_motion, position, rotation);
        }
    }
    int GetState() {
        return m_state;
    }

    /* 0x00 */ int m_state;
    /* 0x04 */ int m_step;
    /* 0x08 */ u8 field_0x8[0x14 - 0x8];
    /* 0x14 */ UnkMotion_8022F058 *m_motion;
    /* 0x18 */ WalkerModelFlags m_flags;
    /* 0x1C */ CharInfo *m_owner;
    /* 0x20 */ boost::weak_ptr<EffectElement> m_effect;
    /* 0x28 */ boost::weak_ptr<EffectElement> m_effects[2];
};
SIZE_ASSERT(WalkerModelImpl, 0x38);

/* The owner's frame time (name inferred); the effects take the word after it. */
inline UnkCharTime *GetTime(CharInfo *owner) {
    return reinterpret_cast<UnkCharTime *&>(owner->field_0x60);
}

/* Deletes the state (name inferred; see checked_delete below). */
inline void DeleteImpl(WalkerModelImpl *impl) {
    delete impl;
}

} // namespace Vehicle

/* Retail keeps boost::checked_delete<WalkerModelImpl> out of line and ~WalkerModelImpl at its own
 * place; this specialization calls an inline helper, which gives retail's code and order (as in
 * Game/BirdModelBase.cpp; see docs/research-notes.md). */
namespace boost {
template <>
inline void checked_delete<Vehicle::WalkerModelImpl>(Vehicle::WalkerModelImpl *x) {
    Vehicle::DeleteImpl(x);
}
} // namespace boost

namespace Vehicle {

WalkerModelImpl::WalkerModelImpl(CharInfo *owner) : m_motion(0), m_owner(owner) {
    fn_8020E5B0();
    fn_8020EF88(0);
}

WalkerModelImpl::~WalkerModelImpl() {
    fn_8020E510();
}

void WalkerModelImpl::fn_8020F044(float dt) {
    fn_8006127C(&m_flags.m_bits, 3);
    if (IsPauseRequested()) {
        if (lbl_805EE1DC != 0 || (lbl_8057D6A0.field_0x88 & 1) == 0) {
            Pause();
        } else {
            Resume();
        }
    }
    fn_8020EEC0(dt);
    if (m_motion) {
        fn_8022EF54(m_motion, dt);
    }
}

void WalkerModelImpl::fn_8020F024(int state) {
    fn_8020EF88(state);
}

void WalkerModelImpl::fn_8020EFC8() {
    fn_8006127C(&m_flags.m_bits, 1);
    Pause();
}

void WalkerModelImpl::fn_8020EF88(int state) {
    m_state = state;
    m_step = 0;
    fn_8020E3EC();
    fn_8022ECBC(m_motion);
}

void WalkerModelImpl::fn_8020EEC0(float dt) {
    switch (m_state) {
    case 0:
        fn_8020EDDC(dt);
        break;
    case 1:
        fn_8020ED30(dt);
        break;
    case 2:
        break;
    case 3:
        fn_8020EA14(dt);
        break;
    case 4:
        fn_8008F1AC();
        break;
    case 5:
        switch (m_step) {
        case 0:
            fn_8022EF30(m_motion, 0xE, 0.0f);
            m_step++;
            break;
        }
        break;
    case 6:
        fn_8020E6D0(dt);
        break;
    }
}

/* Picks the motion from the walker's speed: standing (0), walking (1) or running (2). */
// fn_8020EDDC: update walk
void WalkerModelImpl::fn_8020EDDC(float dt) {
    int motion = 0;
    float speed = fn_8040CF50(&m_owner->field_0x18);
    switch (m_step) {
    case 0:
        motion = 0;
        if (speed > 0.5f) {
            m_step = 1;
        }
        break;
    case 1:
        motion = 1;
        /* Retail's constant is 0x3DCCCCCC, one step below 0.1f. */
        if (speed < 0.099999994f) {
            m_step = 0;
        }
        if (speed > 50.0f) {
            m_step = 2;
        }
        break;
    case 2:
        motion = 2;
        if (speed < 30.0f) {
            m_step = 1;
        }
        break;
    }
    if (motion != fn_8022EF0C(m_motion)) {
        fn_8022EF30(m_motion, motion, 15.0f);
    }
}

// fn_8020ED30: update stop
void WalkerModelImpl::fn_8020ED30(float dt) {
    switch (m_step) {
    case 0:
        fn_8022EF30(m_motion, 4, 5.0f);
        m_step = 100;
        break;
    case 100:
        if (fn_8022EF0C(m_motion) != 4) {
            fn_8020EF88(0);
        }
        break;
    case 201:
        if (fn_8022EF0C(m_motion) != 7) {
            fn_8020EF88(0);
        }
        break;
    case 200:
        break;
    }
}

void WalkerModelImpl::fn_8020EA14(float dt) {
    switch (m_step) {
    case 0:
        fn_8022ED14(m_motion, MotionEventCallback(boost::bind(&WalkerModelImpl::fn_8020E698, this, _1)));
        fn_8022EF30(m_motion, 0xB, 5.0f);
        m_step++;
        break;
    case 1:
        if (fn_8022EF0C(m_motion) != 0xB) {
            m_step++;
        }
        break;
    case 2:
        break;
    }
}

/* Not called anywhere: the linker strips it from the game. The original pools state 4's float
 * literal between those of UpdateLeave and UpdateRide, which is what compiling an out-of-line
 * function that inlines it here does (as in Game/ElecSmallCube.cpp; inferred from the order of
 * the literals). */
void WalkerModelImpl::UpdateCrouchOutOfLine() {
    fn_8008F1AC();
}

// fn_8020E6D0: update leave
void WalkerModelImpl::fn_8020E6D0(float dt) {
    switch (m_step) {
    case 0:
        fn_8020E488();
        fn_8022EF30(m_motion, 0xF, 20.0f);
        m_step++;
        break;
    }
}

void WalkerModelImpl::fn_8020E698(MotionEventArgs &args) {
    switch (args.m_event) {
    case 0x5000:
        fn_80014E1C(&m_flags.m_bits, 3);
        break;
    }
}

void WalkerModelImpl::fn_8020E5B0() {
    if (m_motion) {
        fn_8020E510();
    }
    if (fn_801B6938(m_owner) == 5) {
        m_motion = new UnkMotion_8022F058(m_owner, 3, &lbl_804EE420);
    } else {
        m_motion = new UnkMotion_8022F058(m_owner, 3, &lbl_804EE4A4);
    }
    m_effect = fn_801D2C28(0, GetFrame(0), 0x243, &GetTime(m_owner)->field_0x4);
}

void WalkerModelImpl::fn_8020E510() {
    if (m_motion) {
        delete m_motion;
    }
    m_motion = 0;
    if (!m_effect.expired()) {
        m_effect.lock()->Stop();
        m_effect.reset();
    }
    fn_8020E3EC();
}

void WalkerModelImpl::fn_8020E488() {
    for (int i = 0; i < 2; i++) {
        m_effects[i] = fn_801D2C28(0, GetFrame(i + 4), 0x1E0, &GetTime(m_owner)->field_0x4);
    }
}

void WalkerModelImpl::fn_8020E3EC() {
    for (int i = 0; i < 2; i++) {
        if (!m_effects[i].expired()) {
            m_effects[i].lock()->Stop();
            m_effects[i].reset();
        }
    }
}

UnkWalkerModel_8020E2E0::UnkWalkerModel_8020E2E0(CharInfo *owner) : m_impl(new WalkerModelImpl(owner)) {}

UnkWalkerModel_8020E2E0::~UnkWalkerModel_8020E2E0() {}

} // namespace Vehicle

using Vehicle::UnkWalkerModel_8020E2E0;

extern "C" {

void fn_8020E2BC(UnkWalkerModel_8020E2E0 *model, int state) {
    model->m_impl->fn_8020F024(state);
}

int fn_8020E298(UnkWalkerModel_8020E2E0 *model) {
    return model->m_impl->GetState();
}

void fn_8020E274(UnkWalkerModel_8020E2E0 *model, float dt) {
    model->m_impl->fn_8020F044(dt);
}

void fn_8020E22C(UnkWalkerModel_8020E2E0 *model, const Vec3f *position, const Vec3f *rotation) {
    model->m_impl->SetPlacement(position, rotation);
}

const Mtx34f *fn_8020E1F4(UnkWalkerModel_8020E2E0 *model, int index) {
    return model->m_impl->GetFrame(index);
}

float fn_8020E1BC(const UnkWalkerModel_8020E2E0 *model) {
    return model->m_impl->m_motion ? fn_8022EEC4(model->m_impl->m_motion) : 0.0f;
}

void fn_8020E190(UnkWalkerModel_8020E2E0 *model) {
    model->m_impl->fn_802C8F60();
}

void fn_8020E16C(UnkWalkerModel_8020E2E0 *model) {
    model->m_impl->fn_8020EFC8();
}

bool fn_8020E140(UnkWalkerModel_8020E2E0 *model) {
    return model->m_impl->IsPauseRequested();
}

void fn_8020E0EC(UnkWalkerModel_8020E2E0 *model) {
    model->m_impl->Resume();
}

void fn_8020E090(UnkWalkerModel_8020E2E0 *model) {
    model->m_impl->Pause();
}

void fn_8020E068(UnkWalkerModel_8020E2E0 *model, void *fade) {
    fn_8022EC24(model->m_impl->m_motion, fade);
}

bool fn_8020E040(UnkWalkerModel_8020E2E0 *model) {
    return fn_8022EC48(model->m_impl->m_motion);
}

u32 *fn_8020E034(UnkWalkerModel_8020E2E0 *model) {
    return &model->m_impl->m_flags.m_bits;
}

/* Load the walkers' files (behaviour inferred; Game/VehicleWalker.cpp calls them). */
void fn_8020DFD0(void) {
    fn_8006B50C(0xA, 0);
    fn_8006B50C(0x2D, 0);
    fn_8006B50C(0x2A, 0);
    fn_8006B50C(0x2B, 0);
    fn_8006B50C(0x2C, 0);
    fn_8006B50C(0x61, 0);
}

void fn_8020DF48(void) {
    fn_8006B50C(0xA, 0);
    fn_8006B50C(6, 0);
    fn_8006B50C(5, 0);
    fn_8006B50C(0x1C, 0);
    fn_8006B50C(0x18, 0);
    fn_8006B50C(0x1B, 0);
    fn_8006B50C(0x19, 0);
    fn_8006B50C(0x1A, 0);
    fn_8006B50C(0x61, 0);
}
}
