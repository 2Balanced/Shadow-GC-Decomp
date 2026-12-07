/* PowerDeviceCage (class name from RTTI; its s_taskName is "PowerDeviceCage"): the POWER DEVICE
 * CAGE gadget, a power device inside a cage (POWERDEVICECAGE.BIN, model variant "MODEL 0:Out
 * 1:In"). While it is out (state 0) it hums and keeps a positioned object (a sound source,
 * probably) 58 units above itself; a character touching it moves it in (state 1): the "CoreMtn"
 * motion plays, particles start, the camera shakes, the switch whose id the owner supplies turns
 * on and the first entry of the manager at fn_8006D6A8 counts one. Its in state lives in a
 * PowerDeviceCageSetState (class name from RTTI) kept by the owner record, so it survives the
 * gadget being recreated. File name inferred from the class. Names marked "(name inferred)" are
 * not original. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first). */
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliAttack.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetCollision.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetParticle.h"
#include "Game/GadgetSound.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetUtil.h"
#include "Game/Mission.h"
#include "Game/SetAdapterState.h"
#include "Game/UnkSwitchBank_800CB69C.h"
#include "Game/FileQueue.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

/* The orphan RTTI base lists that start this unit's .data (see docs/matching-gadgets.md). */
#include "Game/TNumEdit.h"

#include "Game/CharaColliBaseCharInfo.h"

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;

/* The positioned object fn_802B4254 creates (see ElecBomb.cpp; it may be a sound source). */
class GiMissionTarget;

class UnkPlayerManager_8006D6A8;
class UnkCameraManager_80009548;

extern "C" {
/* A 32-bit flag word: fn_8000AAEC constructs one from a value, fn_80014E1C sets bit,
 * fn_8006127C clears bit and fn_80014E34 tests bit (behaviour from their bodies). */
u32 *fn_8000AAEC(u32 *flags, u32 value);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);

/* Calls callback with user for each character in the collision event (see EnergyCore.cpp). */
void fn_8015AA84(ColliDetectArgs &args,
                 void (*callback)(boost::shared_ptr<CharInfo> hit, void *user), void *user);

/* Sets callback as the attack callback of an attack collision (see BreakRoad.cpp). */
void fn_80096B64(CharaColliAttack *attack, int arg1, const AttackCallback &callback);
/* A test on the attack (meaning unknown; see CandleStick.cpp). */
bool fn_8015D4E4(AttackCallbackParam &param);

/* GadgetModelInfo helpers (behaviour inferred; see GoalRing.cpp, DefenseSystem.cpp, Meteor.cpp
 * and BAShield.cpp). */
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
void fn_801607A8(GadgetModelInfo *model, const char *nodeName);
void fn_801609F8(GadgetModelInfo *model, const char *nodeName);
void fn_8016082C(GadgetModelInfo *model, int arg1);
int fn_80162424(GadgetModelInfo *model, int id);
boost::weak_ptr<CharaColliAttack> fn_80161334(GadgetModelInfo *model, const char *node);
void fn_8015FA78(GadgetModelInfo *model, void *(*callback)(void *part, void *data), void *data);
void *fn_80169D00(void *part, void *data);

/* Particle controller helpers (behaviour inferred; see BAShield.cpp). */
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_80167010(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);

/* Starts the looping sound soundId at charInfo's position for owner, and plays sound id at a
 * character info (behaviour inferred; see CandleStick.cpp). */
UnkSoundHandle_801D3DC8 fn_801D3E58(int soundId, GadgetCharInfo *charInfo, void *owner);
void fn_801D54F4(void *manager, int id, GadgetCharInfo *charInfo, int arg3, int arg4);

/* The positioned object (see ElecBomb.cpp and ChaoHolder.cpp). */
boost::shared_ptr<GiMissionTarget> fn_802B4254(int kind, int arg1);
void fn_802B4498(GiMissionTarget *sound, float range);
void fn_802B4510(GiMissionTarget *sound, u8 flag);
void fn_802B44C8(GiMissionTarget *sound, const Vec3f *position);
void fn_800CC978(boost::shared_ptr<GiMissionTarget> *sound);
/* fn_8040CDD0 called as returning a + b by value (it stores the result through its first
 * argument). */
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);

/* The camera manager and a camera shake (see CityBombBig.cpp). */
UnkCameraManager_80009548 *fn_80009548(void);
void fn_8000D664(UnkCameraManager_80009548 *manager, int arg1, float arg2, float arg3, float arg4);

/* The manager and its entry by index (see ElecBomb.cpp). */
UnkPlayerManager_8006D6A8 *fn_8006D6A8(void);
boost::weak_ptr<Mission::Mission> fn_800740E4(UnkPlayerManager_8006D6A8 *manager, int index);
/* Turns switch id on (behaviour inferred; see UnkSwitchBank_800CB69C.h). */
void fn_8016907C(UnkSwitchBank_800CB69C *manager, int id, int arg2);
/* Tells the owner the gadget changed (behaviour unknown; see ChaoHolder.cpp). */
void fn_800C985C(UnkPlacement_800C9CD0 *owner);
}

/* A length (name inferred). As a call it is not a constant expression, so the constants below are
 * stored by the static initializer, as in retail (as in GiantLantern.cpp). */
inline float Span(float length) {
    return length;
}

/* How high above the device the positioned object sits, and its range (names inferred). */
// lbl_805EE774: sound height
static const float lbl_805EE774 = Span(58.0f);
// lbl_805EE778: sound range
static const float lbl_805EE778 = Span(200.0f);

/* A 32-bit flag word (class name unknown). */
struct PowerDeviceCageFlags {
    PowerDeviceCageFlags(u32 value) {
        fn_8000AAEC(&m_bits, value);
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

/* PowerDeviceCageSetState (class name from RTTI): the device's state that the owner record keeps
 * (member names inferred). */
class PowerDeviceCageSetState : public SetAdapterState {
  public:
    PowerDeviceCageSetState() : m_in(0) {}

    /* 0x4 */ u8 m_in; /* the device was moved in */
};
SIZE_ASSERT(PowerDeviceCageSetState, 0x8);

/* The parameters the owner supplies (names from the parameter table). */
struct PowerDeviceCageParams {
    /* 0x0 */ u32 model; /* 0 out, 1 in */
};

class PowerDeviceCage : public Gadget {
  public:
    PowerDeviceCage(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~PowerDeviceCage();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Method names are inferred. */
    /* Copies the owner's position, rotation, parameters and switch id. */
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    /* Places the model at the character info, turned about the Y axis. */
    void RebuildTransform();
    /* Starts and stops what state shows. */
    void EnterState(int state);
    void fn_800D2510(int state);
    /* The model's collision callback, and the callback of its attack collision. */
    void OnColliDetect(ColliDetectArgs &args);
    void OnAttack(AttackCallbackParam &param);

    static const char *s_taskName;

    /* Member names are inferred. */
    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x40 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_particle;
    /* 0x48 */ boost::shared_ptr<GiMissionTarget> m_sound;
    /* 0x50 */ s32 m_state; /* 0 out, 1 in */
    /* 0x54 */ PowerDeviceCageFlags m_flags; /* bit 0 touched */
    /* 0x58 */ PowerDeviceCageParams m_params;
    /* 0x5C */ u8 m_switchId;
    /* 0x60 */ UnkSoundHandle_801D3DC8 m_outSound;
    /* 0x7C */ UnkSoundHandle_801D3DC8 m_inSound;
};
SIZE_ASSERT(PowerDeviceCage, 0x98);

const char *PowerDeviceCage::s_taskName = "PowerDeviceCage";

/* The collision callback: marks the device touched (name inferred). */
static void HitCharacter(boost::shared_ptr<CharInfo> hit, void *user) {
    PowerDeviceCage *self = static_cast<PowerDeviceCage *>(user);

    if (self != 0) {
        self->m_flags.Set(0);
    }
}

extern "C" void fn_800D345C(void) {
    fn_8006B474("POWERDEVICECAGE.BIN", 1);
}

extern "C" void fn_800D3458(void) {}

void PowerDeviceCage::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new PowerDeviceCage(fn_801EB304(fn_8001C4F8(), 11), owner);
}

PowerDeviceCage::PowerDeviceCage(Task *parent, UnkPlacement_800C9CD0 *owner)
    : Gadget(parent, owner), m_state(0), m_flags(0) {
    m_name = s_taskName;
    m_chara = fn_8015CD90(0x2B, 4);
    ReadPlacement(owner);
    m_model = fn_8015F800(1, "POWERDEVICECAGE.BIN");
    m_model->fn_80162A68(m_params.model, 0);
    fn_80162424(m_model.get(), 0);
    fn_80162424(m_model.get(), 1);
    m_model->fn_80161F08("AllColli", m_chara);
    fn_800D0B64(m_model->field_0x4, boost::bind(&PowerDeviceCage::OnColliDetect, this, _1));
    {
        boost::shared_ptr<CharaColliAttack> attack = fn_80161334(m_model.get(), "AllColli").lock();
        if (attack.get() != 0) {
            fn_80096B64(attack.get(), 1, boost::bind(&PowerDeviceCage::OnAttack, this, _1));
        }
    }
    RebuildTransform();
    if (owner->m_adapterState == 0) {
        fn_800C9930(owner, new PowerDeviceCageSetState);
    }
    if (static_cast<PowerDeviceCageSetState *>(owner->m_adapterState)->m_in) {
        m_state = 1;
    } else {
        m_state = 0;
    }
    EnterState(m_state);
    RebuildTransform();
}

PowerDeviceCage::~PowerDeviceCage() {
    m_outSound.fn_801D455C();
    m_inSound.fn_801D455C();
}

void PowerDeviceCage::Behave(float dt) {
    switch (m_state) {
    case 0:
        if (m_flags.Test(0)) {
            fn_800D2510(m_state);
            m_state = 1;
            EnterState(m_state);
            fn_8000D664(fn_80009548(), 0, 4.0f, 1.0f, 20.0f);
            static_cast<PowerDeviceCageSetState *>(m_owner->m_adapterState)->m_in = 1;
            fn_800C985C(m_owner);
            fn_8016907C(fn_800CB69C(), m_switchId, 1);
            {
                boost::shared_ptr<Mission::Mission> player = fn_800740E4(fn_8006D6A8(), 0).lock();
                if (player.get() != 0) {
                    player->AddCount(1, 0);
                }
            }
            m_flags.Reset(0);
        }
        break;
    case 1:
        break;
    }
    RebuildTransform();
    m_model->fn_80162FB0(dt);
    if (m_particle.get() != 0) {
        fn_8016761C(m_particle.get(), dt);
    }
}

void PowerDeviceCage::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    PowerDeviceCageParams old = m_params;

    ReadPlacement(owner);
    if (m_params.model != old.model) {
        m_model->fn_80162804();
        m_model->fn_80162A68(m_params.model, 0);
        fn_800D2510(m_state);
        EnterState(m_state);
    }
    RebuildTransform();
    m_model->fn_8016108C();
    m_model->fn_80162EF4();
}

// fn_800D2510: leave state
void PowerDeviceCage::fn_800D2510(int state) {
    switch (state) {
    case 1:
        m_model->fn_801604FC();
        m_particle.reset();
        m_inSound.fn_801D455C();
        break;
    case 0:
        m_outSound.fn_801D455C();
        break;
    }
}

void PowerDeviceCage::EnterState(int state) {
    switch (state) {
    case 1: {
        m_model->fn_80160BA0("CoreMtn");
        fn_801607A8(m_model.get(), "CoreMtn");
        m_model->fn_8015FF60();
        fn_801609F8(m_model.get(), "CoreMtn");
        m_model->fn_80160C28(m_params.model);
        fn_8016082C(m_model.get(), m_params.model);
        m_model->fn_8015FF60();
        m_model->fn_80160B18(m_params.model);
        m_particle = fn_80166AF4();
        {
            UnkParticleAttach_80169D00 ref;
            ref.ctrl = m_particle;
            fn_8015FA78(m_model.get(), fn_80169D00, &ref);
            fn_80167010(m_particle.get(), 0);
        }
        m_inSound = fn_801D3E58(0x733A, m_chara.get(), this);
        fn_800CC978(&m_sound);
        break;
    }
    case 0: {
        m_outSound = fn_801D3E58(0x7338, m_chara.get(), this);
        m_sound = fn_802B4254(0, 0);
        fn_802B4498(m_sound.get(), lbl_805EE778);
        fn_802B4510(m_sound.get(), 1);
        Vec3f offset(0.0f, lbl_805EE774, 0.0f);
        fn_802B44C8(m_sound.px, &(const Vec3f &)fn_8040CDD0(&offset, &m_chara->m_position));
        break;
    }
    }
}

void PowerDeviceCage::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    fn_800C9E60(owner, &m_switchId);
}

void PowerDeviceCage::RebuildTransform() {
    if (m_model.get() != 0) {
        Mtx34f matrix;

        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara->m_position);
        fn_8040B848(&matrix, m_chara->m_rotation.y);
        m_model->fn_801633DC(&matrix);
    }
}

void PowerDeviceCage::OnColliDetect(ColliDetectArgs &args) {
    if (m_state == 0) {
        fn_8015AA84(args, HitCharacter, this);
    }
}

void PowerDeviceCage::OnAttack(AttackCallbackParam &param) {
    if (fn_8015D4E4(param)) {
        boost::shared_ptr<CharaColliAttack> attacker = param.m_attacker.lock();
        if (attacker.get() != 0 && !(attacker->m_flags & 2)) {
            fn_801D54F4(fn_80053164(), 0x733C, m_chara.get(), 0, 1);
        }
    }
    param.m_result = 5;
}

static GadgetParamDesc lbl_80523040[] = {
    {2, "MODEL 0:Out 1:In", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_80523090 = {
    "POWER_DEVICE_CAGE", fn_800D345C, fn_800D3458, PowerDeviceCage::Instantiate, 0, 0, 0x839, 1, 0,
    10, lbl_80523040,
};
