/* PowerDeviceNaked (class name from RTTI; its s_taskName is "PowerDeviceNaked"): the POWER DEVICE
 * NAKED gadget, an exposed power device (POWERDEVICENAKED.BIN, model variant "MODEL 0:Out 1:In",
 * and the same file again as its core). Attacks wear its health (12) down: each hit makes the core
 * blink for half a second, and the core's two material colours and its particles change with every
 * quarter of health lost. When the health runs out it breaks: debris flies, the camera shakes, the
 * switch whose id the owner supplies turns on and the third entry of the manager at fn_8006D6A8
 * counts one. While it stands it hums and keeps a target and a positioned object (a sound source,
 * probably) above itself. Its health and broken state live in a PowerDeviceNakedSetState (class
 * name from RTTI) kept by the owner record, so they survive the gadget being recreated. File name
 * inferred from the class. Names marked "(name inferred)" are not original. Definitions are in
 * reverse address order (deferred inlining emits functions last-defined first). */
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliAttack.h"
#include "Game/DebugDisp.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetDebris.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetParticle.h"
#include "Game/GadgetSound.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetUtil.h"
#include "Game/Mission.h"
#include "Game/SetAdapterState.h"
#include "Game/TGi.h"
#include "Game/UnkSwitchBank_800CB69C.h"
#include "Game/Vector3.h"
#include "Game/FileQueue.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;

/* The positioned object fn_802B4254 creates (see ElecBomb.cpp; it may be a sound source). */
class GiMissionTarget;

class UnkPlayerManager_8006D6A8;
class UnkCameraManager_80009548;

/* Target (class name from RTTI): a point characters aim at. Bit 0 of the flag word makes it
 * active (names inferred, as in BAGunShip.cpp). */
class Target {
  public:
    void TurnOn() {
        m_flags |= 1;
    }
    void TurnOff() {
        m_flags &= ~1;
    }
    /* Moves the target to position (name inferred). */
    void fn_800CCE38(const Vec3f *position);

    /* 0x00 */ u8 field_0x0[0x30];
    /* 0x30 */ u32 m_flags;
};

/* The material animation fn_80162298 returns (see Meteor.cpp). */
struct UnkMaterialAnim_801621F0 {
    /* 0x0 */ u8 field_0x0[0x8];
    /* 0x8 */ UnkColor_8040D2D8 color;
};

extern "C" {
/* A 32-bit flag word: fn_8000AAEC constructs one from a value, fn_80014E1C sets bit,
 * fn_8006127C clears bit and fn_80014E34 tests bit (behaviour from their bodies). */
u32 *fn_8000AAEC(u32 *flags, u32 value);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);

/* Sets callback as the attack callback of an attack collision (see BreakRoad.cpp). */
void fn_80096B64(CharaColliAttack *attack, int arg1, const AttackCallback &callback);
/* A test on the attack (meaning unknown; see CandleStick.cpp). */
bool fn_8015D4E4(AttackCallbackParam &param);
/* The attacker's character, and a reward for it (see ArkCannon.cpp). */
boost::shared_ptr<CharInfo> fn_8015D570(AttackCallbackParam &param);
void fn_8020642C(const boost::shared_ptr<CharInfo> &attacker, int reward);

/* GadgetModelInfo helpers (behaviour inferred; see DefenseSystem.cpp, Meteor.cpp, BASwitch.cpp
 * and BAShield.cpp). */
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
void fn_8016082C(GadgetModelInfo *model, int arg1);
int fn_80162424(GadgetModelInfo *model, int id);
boost::weak_ptr<CharaColliAttack> fn_80161334(GadgetModelInfo *model, const char *node);
UnkMaterialAnim_801621F0 *fn_80162298(GadgetModelInfo *model, int id);
void fn_801629D8(GadgetModelInfo *model, const char *name, int arg2);
void fn_8016271C(GadgetModelInfo *model);
void fn_80162790(GadgetModelInfo *model);
void fn_8015FA78(GadgetModelInfo *model, void *(*callback)(void *part, void *data), void *data);
void *fn_80169D00(void *part, void *data);

/* Particle controller helpers (behaviour inferred; see BAShield.cpp and Meteor.cpp). */
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_80166F88(GadgetParticle::GadgetParticleCtrl *ctrl);
void fn_80167010(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);

/* Starts the looping sound soundId at charInfo's position for owner, and plays sound id at a
 * character info (behaviour inferred; see CandleStick.cpp). */
UnkSoundHandle_801D3DC8 fn_801D3E58(int soundId, GadgetCharInfo *charInfo, void *owner);
void fn_801D54F4(void *manager, int id, GadgetCharInfo *charInfo, int arg3, int arg4);

/* Creates a target with the given flags (see BalloonGenerator.cpp). */
boost::shared_ptr<Target> fn_801E72DC(int flags);

/* The positioned object (see ElecBomb.cpp and ChaoHolder.cpp). */
boost::shared_ptr<GiMissionTarget> fn_802B4254(int kind, int arg1);
void fn_802B4498(GiMissionTarget *sound, float range);
void fn_802B4510(GiMissionTarget *sound, u8 flag);
void fn_802B44C8(GiMissionTarget *sound, const Vec3f *position);
void fn_800CC978(boost::shared_ptr<GiMissionTarget> *sound);
/* fn_8040CDD0 called as returning a + b by value (it stores the result through its first
 * argument). */
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);

/* The debris models (see ArkCannon.cpp). */
void *fn_800122D4(void);
s32 fn_80012700(void *manager, int arg1, const char *fileName);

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

/* How high above the device its target sits (name inferred). */
// lbl_805EE79C: target height
static const float lbl_805EE79C = Span(35.0f);

/* The core's two material colours for each damage level (names inferred). */
// lbl_8057D808: core colors
static UnkColor_8040D2D8 lbl_8057D808[4] = {
    UnkColor_8040D2D8(0xFF, 0x13, 0xFF, 0x68),
    UnkColor_8040D2D8(0xFF, 0xFF, 0xFC, 0x00),
    UnkColor_8040D2D8(0xFF, 0xFF, 0x71, 0x00),
    UnkColor_8040D2D8(0xFF, 0xFF, 0x00, 0x00),
};
// lbl_8057D818: glow colors
static UnkColor_8040D2D8 lbl_8057D818[4] = {
    UnkColor_8040D2D8(0xFF, 0x08, 0x79, 0x32),
    UnkColor_8040D2D8(0xFF, 0x7E, 0x76, 0x05),
    UnkColor_8040D2D8(0xFF, 0x7E, 0x3B, 0x00),
    UnkColor_8040D2D8(0xFF, 0x7E, 0x03, 0x00),
};

/* How high above the device the positioned object sits, and its range (names inferred). */
// lbl_805EE7A0: sound height
static const float lbl_805EE7A0 = Span(54.0f);
// lbl_805EE7A4: sound range
static const float lbl_805EE7A4 = Span(200.0f);

/* The particle effect for each damage level (name inferred). */
// lbl_804B7198: particle ids
static const int lbl_804B7198[4] = {0, 1, 2, 3};

/* The damage level of health: 0 above three quarters, 3 below a quarter (name inferred). */
inline u32 DamageLevel(float health) {
    float ratio = health / 12.0f;

    if (ratio < 0.25f) {
        return 3;
    }
    if (ratio < 0.5f) {
        return 2;
    }
    if (ratio < 0.75f) {
        return 1;
    }
    return 0;
}

/* A 32-bit flag word (class name unknown). */
struct PowerDeviceNakedFlags {
    PowerDeviceNakedFlags(u32 value) {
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

/* PowerDeviceNakedSetState (class name from RTTI): the device's state that the owner record keeps
 * (member names inferred). */
class PowerDeviceNakedSetState : public SetAdapterState {
  public:
    PowerDeviceNakedSetState() : m_health(12.0f), m_broken(false) {}

    /* 0x4 */ float m_health;
    /* 0x8 */ bool m_broken;
};
SIZE_ASSERT(PowerDeviceNakedSetState, 0xC);

/* The parameters the owner supplies (names from the parameter table). */
struct PowerDeviceNakedParams {
    /* 0x0 */ u32 model; /* 0 out, 1 in */
};

class PowerDeviceNaked : public Gadget {
  public:
    PowerDeviceNaked(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~PowerDeviceNaked();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Method names are inferred. */
    /* Copies the owner's position, rotation, parameters and switch id. */
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    /* Places the models, the target and the positioned object at the character info. */
    void RebuildTransform();
    /* Starts what state shows (0 standing, 1 broken). */
    void EnterState(int state);
    /* Shows the damage level in the core's colours and particles. */
    void fn_800D3904();
    /* The callback of the core's attack collision. */
    void OnAttack(AttackCallbackParam &param);

    static const char *s_taskName;

    /* Member names are inferred. */
    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ boost::shared_ptr<Target> m_target;
    /* 0x40 */ boost::shared_ptr<GiMissionTarget> m_sound;
    /* 0x48 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x50 */ boost::shared_ptr<GadgetModelInfo> m_core;
    /* 0x58 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_particle;
    /* 0x60 */ float m_blinkTime;
    /* 0x64 */ s32 m_state; /* 0 standing, 1 broken */
    /* 0x68 */ PowerDeviceNakedFlags m_flags; /* bit 0 broken now, 1 blinking, 2 level changed */
    /* 0x6C */ PowerDeviceNakedParams m_params;
    /* 0x70 */ u8 m_switchId;
    /* 0x74 */ UnkSoundHandle_801D3DC8 m_loopSound;
};
SIZE_ASSERT(PowerDeviceNaked, 0x90);

const char *PowerDeviceNaked::s_taskName = "PowerDeviceNaked";

extern "C" void fn_800D49B8(void) {
    fn_8006B474("POWERDEVICENAKED.BIN", 1);
}

extern "C" void fn_800D49B4(void) {}

void PowerDeviceNaked::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new PowerDeviceNaked(fn_801EB304(fn_8001C4F8(), 11), owner);
}

PowerDeviceNaked::PowerDeviceNaked(Task *parent, UnkPlacement_800C9CD0 *owner)
    : Gadget(parent, owner), m_blinkTime(0.0f), m_state(0), m_flags(0) {
    m_name = s_taskName;
    m_chara = fn_8015CD90(0x32, 4);
    m_chara->field_0x30 = 1;
    if (owner->m_adapterState == 0) {
        fn_800C9930(m_owner, new PowerDeviceNakedSetState);
    }
    ReadPlacement(owner);
    m_model = fn_8015F800(1, "POWERDEVICENAKED.BIN");
    m_core = fn_8015F800(1, "POWERDEVICENAKED.BIN");
    m_model->fn_80162A68(m_params.model, 0);
    fn_801629D8(m_core.get(), "Core", 0);
    m_model->fn_80161F08("BaseColli", m_chara);
    m_target = fn_801E72DC(0x2800);
    if (static_cast<PowerDeviceNakedSetState *>(owner->m_adapterState)->m_broken) {
        m_state = 1;
    } else {
        m_state = 0;
    }
    EnterState(m_state);
}

PowerDeviceNaked::~PowerDeviceNaked() {
    m_loopSound.fn_801D455C();
}

void PowerDeviceNaked::Behave(float dt) {
    switch (m_state) {
    case 0:
        if (m_flags.Test(0)) {
            fn_801D54F4(fn_80053164(), 0x733B, m_chara.get(), 0, 1);
            {
                UnkDebrisParam_8015F0B8 debris(m_chara, 0);
                debris.model = fn_80012700(fn_800122D4(), 1, "CN0402POWERDIVICEBRK.DFF");
                debris.field_0x40 = m_chara->m_position.y;
                debris.scale = 1.5f;
                debris.field_0x4A = 0;
                debris.field_0x54 = 1;
                fn_8015D93C(&debris);
            }
            fn_8000D664(fn_80009548(), 0, 4.0f, 1.0f, 20.0f);
            m_state = 1;
            EnterState(m_state);
            {
                PowerDeviceNakedSetState *state =
                    dynamic_cast<PowerDeviceNakedSetState *>(m_owner->m_adapterState);
                state->m_broken = true;
            }
            fn_800C985C(m_owner);
            fn_8016907C(fn_800CB69C(), m_switchId, 1);
            {
                boost::shared_ptr<Mission::Mission> player = fn_800740E4(fn_8006D6A8(), 2).lock();
                if (player.get() != 0) {
                    player->AddCount(1, 0);
                }
            }
            m_flags.Reset(0);
        }
        if (m_flags.Test(1)) {
            m_blinkTime -= dt;
            if (m_blinkTime < 0.0f) {
                fn_8016271C(m_core.get());
                m_flags.Reset(1);
            } else if (lbl_8057D6A0.m_frame & 2) {
                fn_80162790(m_core.get());
            } else {
                fn_8016271C(m_core.get());
            }
        }
        if (m_flags.Test(2)) {
            fn_800D3904();
            m_flags.Reset(2);
        }
        break;
    case 1:
        break;
    }
    RebuildTransform();
    m_model->fn_80162FB0(dt);
    m_core->fn_80162FB0(dt);
    if (m_particle.get() != 0) {
        fn_8016761C(m_particle.get(), dt);
    }
}

void PowerDeviceNaked::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    PowerDeviceNakedParams old = m_params;

    ReadPlacement(owner);
    if (m_params.model != old.model) {
        m_model->fn_80162804();
        m_model->fn_80162A68(m_params.model, 0);
    }
    RebuildTransform();
    m_model->fn_8016108C();
    m_core->fn_8016108C();
    m_model->fn_80162EF4();
    m_core->fn_80162EF4();
}

void PowerDeviceNaked::EnterState(int state) {
    switch (state) {
    case 0: {
        fn_80162424(m_core.get(), 0);
        fn_80162424(m_core.get(), 1);
        m_core->fn_80160C28(0);
        fn_8016082C(m_core.get(), 0);
        m_core->fn_8015FF60();
        m_core->fn_80161F08("CoreColli", m_chara);
        {
            boost::shared_ptr<CharaColliAttack> attack =
                fn_80161334(m_core.get(), "CoreColli").lock();
            if (attack.get() != 0) {
                fn_80096B64(attack.get(), 1, boost::bind(&PowerDeviceNaked::OnAttack, this, _1));
            }
        }
        m_core->fn_80160B18(0);
        m_target->TurnOn();
        m_sound = fn_802B4254(2, 0);
        fn_802B4498(m_sound.get(), lbl_805EE7A4);
        fn_802B4510(m_sound.get(), 1);
        RebuildTransform();
        m_loopSound = fn_801D3E58(0x7339, m_chara.get(), this);
        m_particle = fn_80166AF4();
        {
            UnkParticleAttach_80169D00 ref;
            ref.ctrl = m_particle;
            fn_8015FA78(m_core.get(), fn_80169D00, &ref);
        }
        fn_800D3904();
        break;
    }
    case 1:
        fn_80162790(m_core.get());
        if (m_particle.get() != 0) {
            fn_80166F88(m_particle.get());
        }
        m_core->fn_80161880();
        m_core->fn_801604FC();
        m_loopSound.fn_801D455C();
        m_target->TurnOff();
        fn_800CC978(&m_sound);
        RebuildTransform();
        break;
    }
}

void PowerDeviceNaked::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    fn_800C9E60(owner, &m_switchId);
}

void PowerDeviceNaked::RebuildTransform() {
    if (m_model.get() != 0 && m_core.get() != 0) {
        Mtx34f matrix;

        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara->m_position);
        fn_8040B848(&matrix, m_chara->m_rotation.y);
        m_model->fn_801633DC(&matrix);
        m_core->fn_801633DC(&matrix);
        Vector3 position(AsVector3(m_chara->m_position));
        position.y += lbl_805EE79C;
        m_target->fn_800CCE38(AsVec3f(position));
        if (m_sound.get() != 0) {
            Vec3f offset(0.0f, lbl_805EE7A0, 0.0f);
            fn_802B44C8(m_sound.px, &(const Vec3f &)fn_8040CDD0(&offset, &m_chara->m_position));
        }
    }
}

// fn_800D3904: show damage
void PowerDeviceNaked::fn_800D3904() {
    PowerDeviceNakedSetState *state =
        dynamic_cast<PowerDeviceNakedSetState *>(m_owner->m_adapterState);
    int level = DamageLevel(state->m_health);
    UnkMaterialAnim_801621F0 *anim;

    anim = fn_80162298(m_core.get(), 0);
    if (anim != 0) {
        anim->color = lbl_8057D808[level];
    }
    anim = fn_80162298(m_core.get(), 1);
    if (anim != 0) {
        anim->color = lbl_8057D818[level];
    }
    if (m_particle.get() != 0) {
        fn_80166F88(m_particle.get());
        fn_80167010(m_particle.get(), lbl_804B7198[level]);
    }
}

void PowerDeviceNaked::OnAttack(AttackCallbackParam &param) {
    if (m_state == 0 && !m_flags.Test(0) && fn_8015D4E4(param)) {
        boost::shared_ptr<CharaColliAttack> attacker = param.m_attacker.lock();
        if (attacker.get() != 0 && !(attacker->m_flags & 2)) {
            PowerDeviceNakedSetState *state =
                dynamic_cast<PowerDeviceNakedSetState *>(m_owner->m_adapterState);
            state->m_health -= param.m_damage;
            param.m_result = 1;
            if (state->m_health < 0.0001f) {
                param.m_result = 3;
                m_flags.Set(0);
                m_flags.Reset(1);
                boost::shared_ptr<CharInfo> hitter = fn_8015D570(param);
                if (hitter.get() != 0) {
                    fn_8020642C(hitter, 0x42);
                }
            } else {
                if (DamageLevel(state->m_health + param.m_damage) !=
                    DamageLevel(state->m_health)) {
                    m_flags.Set(2);
                }
                m_flags.Set(1);
                m_blinkTime = 0.5f;
            }
            return;
        }
    }
    param.m_result = 5;
}

static GadgetParamDesc lbl_80523178[] = {
    {2, "MODEL 0:Out 1:In", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_805231C8 = {
    "POWER_DEVICE_NAKED", fn_800D49B8, fn_800D49B4, PowerDeviceNaked::Instantiate, 0, 0, 0x106C, 1,
    0, 10, lbl_80523178,
};
