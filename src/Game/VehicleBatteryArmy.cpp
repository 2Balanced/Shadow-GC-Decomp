/* Vehicle::BatteryArmy (class name from RTTI; vehicle type 10): a gun battery of the army that a
 * rider sits in, turns (command 1: the gun's pitch and the turret's yaw) and fires (command 0x15,
 * actions 6 and 7). It aims a sight along the gun, places the camera behind it, and is destroyed
 * when its life runs out (state 2: debris and an explosion). State 0 starts, 1 runs and 2 is
 * destroyed. Built from one model (0xC3) whose frames 2002, 2001, 2000 and 2003 are the turret,
 * the gun, the muzzle and the seat (meanings inferred). File name from the class (prefixed like
 * Game/VehicleWalker.cpp); member and function names are inferred. Game/VehicleBatteryBlackKiller.cpp
 * is the same class for the Black Arms. Definitions are in reverse address order (deferred inlining
 * emits functions last-defined first). */
#include <string.h>
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Effect/System/EffectElement.h"
#include "Game/CameraModeUser.h"
#include "Game/CharCommand.h"
#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliAttack.h"
#include "Game/ExternalCameraRequest.h"
#include "Game/GadgetDebris.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/MathConstants.h"
#include "Game/TVehicleBase.h"
#include "Game/Vibration.h"
#include "Game/WeaponBullet.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Effect::System::EffectElement;
using SonicteamUSA::System::Camera::CameraMode;
using SonicteamUSA::System::Camera::CameraModeUser;
using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;
using SonicteamUSA::System::CharaColli::CharaColliBase;
using Vehicle::TVehicleBase;

/* MSL's std::sin and std::cos for floats, which the game calls out of line (see
 * Game/BlackDoomCtrlUnit.cpp). */
namespace std {
float sin(float x);
float cos(float x);
} // namespace std

/* RenderWare's vector, matrix and frame, as far as this unit reads them. */
struct RwV3d {
    float x;
    float y;
    float z;
};

struct RwMatrix {
    /* 0x00 */ RwV3d right;
    /* 0x0C */ u32 flags;
    /* 0x10 */ RwV3d up;
    /* 0x1C */ u32 pad1;
    /* 0x20 */ RwV3d at;
    /* 0x2C */ u32 pad2;
    /* 0x30 */ RwV3d pos;
    /* 0x3C */ u32 pad3;
};
SIZE_ASSERT(RwMatrix, 0x40);

struct RwFrame {
    /* 0x00 */ u8 field_0x0[0x10];
    /* 0x10 */ RwMatrix modelling;
};

/* What fn_8015FA78 passes to fn_80169E8C: the id of the model frame to find, and the frame found
 * (as in Game/EggBalloon.cpp). */
struct UnkFrameSearch_80169E8C {
    UnkFrameSearch_80169E8C() : id(0), frame(0) {}

    /* 0x0 */ u32 id;
    /* 0x4 */ RwFrame *frame;
};
SIZE_ASSERT(UnkFrameSearch_80169E8C, 0x8);

/* A vehicle kind's entry in the vehicle table (see Game/GunLift.cpp). */
struct UnkVehicleEntry {
    const char *name;
    Vehicle::TVehicleBase *(*create)(void *arg);
};

/* The game state (struct name unknown; see Game/AdvTitle.cpp). */
struct UnkGameState_8057D6A0 {
    /* 0x00 */ u8 field_0x0[0x20];
    /* 0x20 */ float m_dt; /* (name inferred) */
};
extern UnkGameState_8057D6A0 lbl_8057D6A0;

class UnkCameraManager_80009548;
class UnkColliderManager_80021B08;
class UnkSound_80053164;

extern "C" {
RwMatrix *RwFrameGetLTM(RwFrame *frame);
/* out = in transformed by matrix (behaviour inferred). */
RwV3d *fn_80482504(RwV3d *out, const RwV3d *in, const RwMatrix *matrix);
/* Turns a matrix about an axis, given one minus the angle's cosine and its sine, and marks a
 * frame dirty (see Game/EggBalloon.cpp). */
RwMatrix *fn_8047ECD4(RwMatrix *matrix, const RwV3d *axis, float oneMinusCosine, float sine,
                      int combine);
RwFrame *fn_8048722C(RwFrame *frame);
RwFrame *fn_804876E8(RwFrame *frame, const RwMatrix *matrix, int combine);

/* The 32-bit flag word (see Game/GunLift.cpp). */
void fn_80014E04(u32 *flags);
void fn_80014E10(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);

/* Debug output and resource loading (see Game/VehicleWalker.cpp). */
void fn_803A953C(const char *format, ...);
void fn_8006B50C(int id, int arg1);
void fn_801B4850(int type);
void *fn_800122D4(void);
void *fn_8001277C(void *loader, int arg1, int id);

/* TVehicleBase's other functions (see Game/VehicleWalker.cpp): the vehicle's life (set, get and a
 * change of it), the end of the ride, a second model clump and its collider. */
void fn_801B6570(TVehicleBase *vehicle, float value);
float fn_801B64F8(TVehicleBase *vehicle);
void fn_801B6510(TVehicleBase *vehicle, float delta);
void fn_801B6944(TVehicleBase *vehicle);
void fn_801B64B8(TVehicleBase *vehicle, void *clump);
boost::shared_ptr<CharaColliBase> fn_801B6380(TVehicleBase *vehicle);

/* The model and its frames (see Game/EggBalloon.cpp). */
boost::shared_ptr<GadgetModelInfo> fn_8015F9D8(int arg0, int modelId);
void fn_8015FA78(GadgetModelInfo *model, void *(*callback)(void *part, void *data), void *data);
void *fn_80169E8C(void *part, void *data);
void fn_8016268C(GadgetModelInfo *model, float time);

/* Matrices (see Game/GunLift.cpp). */
void fn_8040B6F8(Mtx34f *matrix);
void fn_8040E970(Vec3f *angles);
Mtx34f fn_800635A4(const RwMatrix *matrix);

/* The collider manager and the attack collision of a collider (see Game/Monster.cpp). */
UnkColliderManager_80021B08 *fn_80021B08(void);
boost::weak_ptr<CharaColliAttack> fn_800C4374(UnkColliderManager_80021B08 *manager,
                                              boost::shared_ptr<CharaColliBase> collider);

/* Bullets (see Game/BAGunShip.cpp): what a shot would hit within range, firing it, and the
 * muzzle flash. */
Weapon::Bullet::HitResult fn_80051AF0(int type, const Weapon::UnkShotInfo_80051D10 *shot, float range);
void fn_80051C34(int type, const Weapon::UnkShotInfo_80051D10 *shot);
void fn_8005B84C(int type, const Mtx34f *matrix);

/* Rumble for a character (see Game/GadgetCollision.h). */
boost::weak_ptr<Vibration::RequestHandle> fn_80169BB0(const boost::weak_ptr<CharInfo> &target,
                                                      int pattern);

/* Effects (see Game/GunLift.cpp). */
boost::weak_ptr<EffectElement> fn_8015D794(const void *source, int id);
void fn_80425E4C(EffectElement *effect, const Vec3f *position);

/* Explosions and the reward for a kill (see Game/VehicleWalker.cpp and Game/BAGunShip.cpp). */
void fn_80221BA8(const Vec3f *position, const Vec3f *rotation, const Vec3f *velocity, int arg3,
                 int arg4);
int fn_8020642C(const boost::shared_ptr<CharInfo> &character, int message);

/* Sounds (see Game/BlockChange.cpp). */
UnkSound_80053164 *fn_80053164(void);
bool fn_801D53C4(UnkSound_80053164 *sound, int id, void *source, void *owner, int arg4, int arg5,
                 int arg6);

/* The camera mode (see Game/GunLift.cpp) and the camera's shake (see Game/BAGunShip.cpp). */
void fn_80009618(boost::shared_ptr<CameraModeUser> *camera);
void fn_8000DB78(CameraModeUser *mode, const Vec3f *eye);
void fn_8000DB50(CameraModeUser *mode, const Vec3f *target);
UnkCameraManager_80009548 *fn_80009548(void);
void fn_8000D8EC(UnkCameraManager_80009548 *manager, int arg1, int arg2, float strength);
}

/* Degrees to radians (see Game/GunLift.cpp). */
inline float fn_8000AB90(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* The 32-bit flag word at 0x1C8 (struct name unknown; see Game/GunLift.cpp). */
struct BatteryFlags {
    BatteryFlags() {
        fn_80014E04(&m_bits);
    }
    void Clear() {
        fn_80014E10(&m_bits);
    }
    void Set(int bit) {
        fn_80014E1C(&m_bits, bit);
    }
    void Clear(int bit) {
        fn_8006127C(&m_bits, bit);
    }
    bool Test(int bit) {
        return fn_80014E34(&m_bits, bit);
    }

    /* bit 0: firing, 1: the frames were found */
    u32 m_bits;
};

namespace Vehicle {

class BatteryArmy : public TVehicleBase {
  public:
    BatteryArmy(void *arg);
    virtual ~BatteryArmy();
    virtual void vf_0x30(const Vec3f *position, const Vec3f *rotation);
    virtual void vf_0x34(Vec3f *position, Vec3f *rotation);
    virtual void vf_0x38();
    virtual void vf_0x3C(CharCommand *command);
    virtual void vf_0x44(float dt);
    virtual void OnGetOn();
    virtual void vf_0x4C();
    virtual bool vf_0x50();
    virtual bool vf_0x54();
    virtual bool vf_0x58();

    void fn_800EA1D8();
    void fn_800E9A44();
    void fn_800E9804(AttackCallbackParam &param);
    float fn_800E8F60();
    void fn_800E8D84();
    void fn_800E8CF8();
    void fn_800E8B98();
    void fn_800E8AF4(float dt);
    void fn_800E8A78(float dt);
    void fn_800E8960(CameraModeUser::UpdateEventArgs &args);

    /* 0x09C */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x0A4 */ u32 field_0xA4;
    /* 0x0A8 */ RwFrame *m_frames[4]; /* the turret, the gun, the muzzle and the seat */
    /* 0x0B8 */ RwMatrix m_rest[4];   /* their matrices as loaded */
    /* 0x1B8 */ Vec3f m_angles;       /* x: the gun's pitch, y: the turret's yaw */
    /* 0x1C4 */ s32 m_state;
    /* 0x1C8 */ BatteryFlags m_flags;
    /* 0x1CC */ float m_fireTimer;
    /* 0x1D0 */ float m_hitTimer;
    /* 0x1D4 */ RwFrame *field_0x1D4; /* frame 2010 */
    /* 0x1D8 */ RwFrame *m_eyeFrame;  /* frame 2020 */
    /* 0x1DC */ boost::shared_ptr<CameraModeUser> m_camera;
    /* 0x1E4 */ boost::weak_ptr<PJSCamera::ExternalCameraRequest> m_cameraRequest;
    /* 0x1EC */ boost::weak_ptr<EffectElement> m_sight;
};
SIZE_ASSERT(BatteryArmy, 0x1F4);

} // namespace Vehicle

using Vehicle::BatteryArmy;

/* The axes the frame turns use (see fn_800E9C64 below). */
// lbl_804B8CE8: x axis
static const RwV3d lbl_804B8CE8 = {1.0f, 0.0f, 0.0f};
// lbl_804B8CF4: y axis
static const RwV3d lbl_804B8CF4 = {0.0f, 1.0f, 0.0f};

/* The kind's name (the static initializer stores it in the records at the end of the unit), and
 * the ids of the turret's, the gun's, the muzzle's and the seat's model frames. */
static const char *lbl_805E5298 = "BatteryArmy";
// lbl_804B8D0C: frame ids
static const u32 lbl_804B8D0C[4] = {2002, 2001, 2000, 2003};

BatteryArmy::BatteryArmy(void *arg)
    : TVehicleBase(arg), m_angles(0.0f, 0.0f, 0.0f), m_state(0), m_fireTimer(0.0f) {
    field_0x5C = 4;
    m_hitTimer = 0.0f;
    field_0x1D4 = 0;
    m_eyeFrame = 0;
}

BatteryArmy::~BatteryArmy() {
    if (!m_sight.expired()) {
        boost::shared_ptr<EffectElement> sight(m_sight.lock());
        sight->Retire();
        m_sight.reset();
    }
    fn_801CEAD4(&m_cameraRequest);
    fn_80009618(&m_camera);
    m_flags.Clear(0);
    m_fireTimer = 0.0f;
}

void BatteryArmy::vf_0x38() {
    fn_801B6570(this, 10.0f);
    fn_801B6504(10.0f);
    field_0xA4 = 0;
    memset(m_frames, 0, sizeof(m_frames));
    memset(m_rest, 0, sizeof(m_rest));
    fn_8040E970(&m_angles);
    m_flags.Clear();
    m_model = fn_8015F9D8(0, 0xC3);
    m_model->fn_80162A68(0, 0);
    fn_800E9A44();
    void *loader = fn_800122D4();
    void *clump = fn_8001277C(loader, 0, 0xEB);
    fn_801B641C(clump);
    fn_801B64B8(this, fn_8001277C(loader, 0, 0xEA));
    fn_800EA1D8();
}

void BatteryArmy::fn_800EA1D8() {
    boost::shared_ptr<CharaColliBase> collider(fn_801B6380(this));
    boost::weak_ptr<CharaColliAttack> attack(fn_800C4374(fn_80021B08(), collider));
    if (boost::shared_ptr<CharaColliAttack> collision = attack.lock()) {
        collision->field_0x54 = 0;
        collision->field_0x55 = 1;
        collision->m_attackCallback = AttackCallback(boost::bind(&BatteryArmy::fn_800E9804, this, _1));
    }
}

void BatteryArmy::vf_0x3C(CharCommand *command) {
    switch (command->TypeId()) {
    case 1: {
        AccelerateInputCommand *steer = static_cast<AccelerateInputCommand *>(command);
        float speed = 20.0f * lbl_8057D6A0.m_dt;
        m_angles.x += speed * fn_8000AB90(steer->m_direction.z);
        m_angles.y -= speed * fn_8000AB90(2.0f * steer->m_direction.x);
        float low = fn_8000AB90(-20.0f);
        float high = fn_8000AB90(60.0f);
        if (m_angles.x < low) {
            m_angles.x = low;
        } else if (m_angles.x > high) {
            m_angles.x = high;
        }
        fn_801D53C4(fn_80053164(), 0x1013, 0, this, 2, 0, 2);
        command->Flags() |= 2;
        break;
    }
    case 0x15:
        switch (static_cast<ControlVehicleCommand *>(command)->m_action) {
        case 1:
            fn_800E8CF8();
            command->Flags() |= 2;
            break;
        case 6:
            m_flags.Set(0);
            m_fireTimer = 0.0f;
            command->Flags() |= 2;
            break;
        case 7:
            m_flags.Clear(0);
            command->Flags() |= 2;
            break;
        case 4:
            fn_800E8CF8();
            command->Flags() |= 2;
            break;
        }
        break;
    }
}

/* Turns a matrix about an axis (name inferred; an inline function, as the saved-register layout
 * of its callers shows). */
inline void fn_8035FA00(RwMatrix *matrix, const RwV3d *axis, float angle, int combine) {
    float sine = std::sin(angle);
    float cosine = std::cos(angle);
    fn_8047ECD4(matrix, axis, 1.0f - cosine, sine, combine);
}

/* Turn a frame about its y and x axes (names unknown). Retail's copies here are the ones the game
 * links: Door, CircusPole, EggBalloon and others call them. */
extern "C" void fn_800E9CEC(RwFrame *frame, float angle, int combine) {
    fn_8035FA00(&frame->modelling, &lbl_804B8CF4, angle, combine);
    fn_8048722C(frame);
}

extern "C" void fn_800E9C64(RwFrame *frame, float angle, int combine) {
    fn_8035FA00(&frame->modelling, &lbl_804B8CE8, angle, combine);
    fn_8048722C(frame);
}

void BatteryArmy::fn_800E9A44() {
    if (!m_flags.Test(1) && m_model.get() != 0) {
        UnkFrameSearch_80169E8C search;
        for (int i = 0; i < 4; i++) {
            search.id = lbl_804B8D0C[i];
            search.frame = 0;
            fn_8015FA78(m_model.get(), fn_80169E8C, &search);
            m_frames[i] = search.frame;
            m_rest[i] = search.frame->modelling;
        }
        search.id = 2020;
        search.frame = 0;
        fn_8015FA78(m_model.get(), fn_80169E8C, &search);
        m_eyeFrame = search.frame;
        search.id = 2010;
        search.frame = 0;
        fn_8015FA78(m_model.get(), fn_80169E8C, &search);
        field_0x1D4 = search.frame;
        m_flags.Set(1);
    }
    if (m_model.get() != 0) {
        Mtx34f matrix;
        fn_8040B6F8(&matrix);
        fn_8040B59C(&matrix, &m_position);
        fn_8040B848(&matrix, m_rotation.y);
        m_model->fn_801633DC(&matrix);
    }
    if (m_frames[0] != 0) {
        fn_800E9CEC(m_frames[0], m_angles.y, 0);
        fn_804876E8(m_frames[0], &m_rest[0], 2);
    }
    if (m_frames[1] != 0) {
        fn_800E9C64(m_frames[1], m_angles.x, 0);
        fn_804876E8(m_frames[1], &m_rest[1], 2);
    }
}

void BatteryArmy::vf_0x30(const Vec3f *position, const Vec3f *rotation) {
    TVehicleBase::vf_0x30(position, rotation);
}

void BatteryArmy::vf_0x34(Vec3f *position, Vec3f *rotation) {
    if (position != 0) {
        RwMatrix *matrix = RwFrameGetLTM(m_frames[3]);
        position->x = matrix->pos.x;
        position->y = matrix->pos.y;
        position->z = matrix->pos.z;
    }
    if (rotation != 0) {
        rotation->y = m_angles.y;
    }
}

void BatteryArmy::fn_800E9804(AttackCallbackParam &param) {
    if (m_state == 1) {
        if (m_hitTimer > 0.0f) {
            param.m_result = 5;
            return;
        }
        if (boost::shared_ptr<CharaColliAttack> attacker = param.m_attacker.lock()) {
            if (attacker->m_flags & 0x12) {
                param.m_result = 5;
                return;
            }
            fn_801B6510(this, -param.m_damage);
            if (fn_801B64F8(this) <= 0.0f) {
                if (boost::shared_ptr<CharInfo> owner = attacker->m_owner.lock()) {
                    fn_8020642C(owner, 0x12);
                }
                param.m_result = 3;
            } else if (param.m_damage > 0.9f) {
                if (m_camera.get() != 0) {
                    fn_8000D8EC(fn_80009548(), 1, 0, 0.5f);
                }
                if (m_model.get() != 0) {
                    fn_8016268C(m_model.get(), 1.0f);
                }
                param.m_result = 1;
                m_hitTimer = 2.0f;
            } else {
                param.m_result = 5;
            }
            return;
        }
    }
    param.m_result = 5;
}

void BatteryArmy::vf_0x44(float dt) {
    if (m_hitTimer > 0.0f) {
        m_hitTimer -= dt;
        if (m_hitTimer <= 0.0f) {
            m_hitTimer = 0.0f;
        }
    }
    if (m_model.get() != 0) {
        m_model->fn_80162FB0(dt);
    }
    switch (m_state) {
    case 0:
        m_state = 1;
        break;
    case 1:
        fn_800E8AF4(dt);
        break;
    case 2:
        fn_800E8A78(dt);
        break;
    }
    fn_800E9A44();
}

void BatteryArmy::OnGetOn() {
    TVehicleBase::OnGetOn();
    m_camera = fn_80009704(0, 0);
    fn_800A673C(&m_camera.px->m_onUpdate,
                &(const CameraModeUser::UpdateCallback &)CameraModeUser::UpdateCallback(
                    boost::bind(&BatteryArmy::fn_800E8960, this, _1)));
    m_cameraRequest = fn_801CED24(boost::shared_ptr<CameraMode>(m_camera), 0, 0, 0, 0, 0, 0);
    m_sight = fn_8015D794(this, 0xCC);
    m_flags.Clear(0);
    m_fireTimer = 0.0f;
}

void BatteryArmy::vf_0x4C() {
    TVehicleBase::vf_0x4C();
    if (!m_sight.expired()) {
        boost::shared_ptr<EffectElement> sight(m_sight.lock());
        sight->Retire();
        m_sight.reset();
    }
    fn_801CEAD4(&m_cameraRequest);
    fn_80009618(&m_camera);
    m_flags.Clear(0);
    m_fireTimer = 0.0f;
}

float BatteryArmy::fn_800E8F60() {
    if (m_frames[2] != 0) {
        RwMatrix *matrix = RwFrameGetLTM(m_frames[2]);
        RwV3d forward = {0.0f, 0.0f, 1.0f};
        fn_80482504(&forward, &forward, matrix);
        Weapon::UnkShotInfo_80051D10 shot(fn_801B66EC(), 0,
                              Vec3f(matrix->pos.x, matrix->pos.y, matrix->pos.z),
                              Vec3f(forward.x, forward.y, forward.z), Vec3f(0.0f, 0.0f, 0.0f));
        fn_80051C34(0x1C, &shot);
        fn_8005B84C(0x1C, &(const Mtx34f &)fn_800635A4(matrix));
        fn_80169BB0(fn_801B66EC(), 2);
    }
    return 0.2f;
}

void BatteryArmy::fn_800E8D84() {
    if (m_frames[2] != 0) {
        RwMatrix *matrix = RwFrameGetLTM(m_frames[2]);
        RwV3d forward = {0.0f, 0.0f, 1.0f};
        fn_80482504(&forward, &forward, matrix);
        Weapon::UnkShotInfo_80051D10 shot(fn_801B66EC(), 0,
                              Vec3f(matrix->pos.x, matrix->pos.y, matrix->pos.z),
                              Vec3f(forward.x, forward.y, forward.z), Vec3f(0.0f, 0.0f, 0.0f));
        Weapon::Bullet::HitResult hit = fn_80051AF0(0x1C, &shot, 5.0f);
        if (hit.m_hit) {
            if (!m_sight.expired()) {
                boost::shared_ptr<EffectElement> sight(m_sight.lock());
                sight->Show();
                fn_80425E4C(sight.get(), (const Vec3f *)&hit.m_position);
            }
        } else if (!m_sight.expired()) {
            boost::shared_ptr<EffectElement> sight(m_sight.lock());
            sight->Hide();
        }
    }
}

void BatteryArmy::fn_800E8CF8() {
    boost::shared_ptr<CharInfo> rider = fn_801B67C4().lock();
    if (rider.get() != 0) {
        rider->vf_0x10(new Player::StartJumpCommand(4));
    }
}

void BatteryArmy::fn_800E8B98() {
    void *clump = fn_8001277C(fn_800122D4(), 0, 0xC);
    if (clump != 0) {
        boost::shared_ptr<TVehicleBase> self(fn_800E8CD4().lock());
        UnkDebrisParam_8015F0B8 debris((boost::shared_ptr<CharInfo>(self)));
        *reinterpret_cast<float *>(&debris.field_0x0[8]) += 12.0f;
        debris.model = (s32)clump;
        debris.scale = 1.3f;
        debris.field_0x54 = 1;
        debris.field_0x4C = 150;
        fn_8015D93C(&debris);
        fn_8015D794(&debris.field_0x0[4], 0xA9);
    }
}

void BatteryArmy::fn_800E8AF4(float dt) {
    if (m_flags.Test(0)) {
        m_fireTimer -= dt;
        if (m_fireTimer <= 0.0f) {
            m_fireTimer = fn_800E8F60();
        }
    }
    if (fn_801B64F8(this) <= 0.0f) {
        fn_800E8CF8();
        m_state = 2;
    }
}

void BatteryArmy::fn_800E8A78(float dt) {
    fn_800E8B98();
    Vec3f position;
    fn_800091EC(&position, &m_position);
    position.y += 20.0f;
    fn_80221BA8(&position, &m_rotation, &Vec3f(0.0f, 10.0f, 0.0f), 4, -1);
    fn_801B6944(this);
}

void BatteryArmy::fn_800E8960(CameraModeUser::UpdateEventArgs &args) {
    if (m_camera.get() != 0) {
        RwMatrix *eyeMatrix = RwFrameGetLTM(m_eyeFrame);
        Vec3f eye(eyeMatrix->pos.x, eyeMatrix->pos.y, eyeMatrix->pos.z);
        eye.y += 0.5f;
        fn_8000DB78(m_camera.get(), &eye);
        RwMatrix *matrix = RwFrameGetLTM(m_frames[2]);
        RwV3d forward = {0.0f, 0.0f, 1.0f};
        fn_80482504(&forward, &forward, matrix);
        forward.x = 200.0f * forward.x;
        forward.y = 200.0f * forward.y;
        forward.z = 200.0f * forward.z;
        forward.x += matrix->pos.x;
        forward.y += matrix->pos.y;
        forward.z += matrix->pos.z;
        Vec3f target(forward.x, forward.y, forward.z);
        fn_8000DB50(m_camera.get(), &target);
        fn_800E8D84();
    }
}

/* The battery: loading and dropping its files, creating one, the task record and the vehicle
 * table's entry (it refers to them by address). */

extern "C" void fn_800E8910(void) {
    fn_803A953C("%s::Initialize\n", lbl_805E5298);
    fn_801B4850(10);
    fn_8006B50C(0xC3, 1);
    fn_8006B50C(0xC, 0);
}

extern "C" void fn_800E88E0(void) {
    fn_803A953C("%s::Finalize\n", lbl_805E5298);
}

static TVehicleBase *Create(void *arg) {
    return new BatteryArmy(arg);
}

GadgetClassDesc lbl_80524840 = {
    lbl_805E5298, fn_800E8910, fn_800E88E0, 0, 0, 0x80, 0x0018, 4, 0, 0, 0,
};

UnkVehicleEntry lbl_805E52AC = {lbl_805E5298, Create};

bool BatteryArmy::vf_0x58() {
    return false;
}

bool BatteryArmy::vf_0x54() {
    return true;
}

bool BatteryArmy::vf_0x50() {
    return true;
}
