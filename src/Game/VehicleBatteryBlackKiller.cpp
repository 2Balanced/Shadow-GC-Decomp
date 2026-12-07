/* Vehicle::BatteryBlackKiller (class name from RTTI; vehicle type 11): the Black Arms' gun battery,
 * the same class as Vehicle::BatteryBlackKiller (Game/VehicleBatteryBlackKiller.cpp, which see) with its own
 * model (0xC4, whose two motions it starts at setup), a gun that fires once per press and pauses
 * for a second after each shot, a sight effect of its own, and a rider who leaves it with a jump
 * forward. File name from the class (prefixed like Game/VehicleWalker.cpp); member and function
 * names are inferred. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first). */
#include <string.h>
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Effect/System/EffectElement.h"
#include "Game/CameraModeUser.h"
/* StartJumpCommand with a direction (see Game/CharCommand.h). */
#define CHARCOMMAND_START_JUMP_DIRECTION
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
RwFrame *fn_804876E8(RwFrame *frame, const RwMatrix *matrix, int combine);
/* Turn a frame about its y and x axes (Game/VehicleBatteryArmy.cpp). */
void fn_800E9CEC(RwFrame *frame, float angle, int combine);
void fn_800E9C64(RwFrame *frame, float angle, int combine);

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
void fn_8016082C(GadgetModelInfo *model, int arg);

/* Matrices (see Game/GunLift.cpp). */
void fn_8040B6F8(Mtx34f *matrix);
void fn_8040E970(Vec3f *angles);
Mtx34f fn_800635A4(const RwMatrix *matrix);
Mtx34f fn_8040FFBC(const Mtx34f *matrix, const Vec3f *angles, int order);
Vec3f fn_8040B618(const Mtx34f *matrix, const Vec3f *direction);
Vec3f fn_8040CEE8(const Vec3f *vector); /* normalized */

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

/* The 32-bit flag word at 0x1C4 (struct name unknown; see Game/GunLift.cpp). */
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

    /* bit 0: the trigger is pressed, 1: the frames were found */
    u32 m_bits;
};

namespace Vehicle {

class BatteryBlackKiller : public TVehicleBase {
  public:
    BatteryBlackKiller(void *arg);
    virtual ~BatteryBlackKiller();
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

    void fn_800EC1A4();
    void fn_800EBB60();
    void fn_800EB8D8(AttackCallbackParam &param);
    float fn_800EB05C();
    void fn_800EAE80();
    void fn_800EAD78();
    void fn_800EAC3C();
    void fn_800EABA4(float dt);
    void fn_800EAB28(float dt);
    void fn_800EAA1C(CameraModeUser::UpdateEventArgs &args);

    /* 0x09C */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x0A4 */ RwFrame *m_frames[4]; /* the turret, the gun, the muzzle and the seat */
    /* 0x0B4 */ RwMatrix m_rest[4];   /* their matrices as loaded */
    /* 0x1B4 */ Vec3f m_angles;       /* x: the gun's pitch, y: the turret's yaw */
    /* 0x1C0 */ s32 m_state;
    /* 0x1C4 */ BatteryFlags m_flags;
    /* 0x1C8 */ float m_fireTimer;    /* the pause after a shot */
    /* 0x1CC */ float m_hitTimer;
    /* 0x1D0 */ RwFrame *m_eyeFrame;  /* frame 2020 */
    /* 0x1D4 */ boost::shared_ptr<CameraModeUser> m_camera;
    /* 0x1DC */ boost::weak_ptr<PJSCamera::ExternalCameraRequest> m_cameraRequest;
    /* 0x1E4 */ boost::weak_ptr<EffectElement> m_sight;
};
SIZE_ASSERT(BatteryBlackKiller, 0x1EC);

} // namespace Vehicle

using Vehicle::BatteryBlackKiller;

/* The kind's name (the static initializer stores it in the records at the end of the unit), and
 * the ids of the turret's, the gun's, the muzzle's and the seat's model frames. */
static const char *lbl_805E52D0 = "BatteryBlackKiller";
// lbl_804B8F74: frame ids
static const u32 lbl_804B8F74[4] = {2002, 2001, 2000, 2003};

BatteryBlackKiller::BatteryBlackKiller(void *arg)
    : TVehicleBase(arg), m_angles(0.0f, 0.0f, 0.0f), m_state(0), m_fireTimer(0.0f) {
    field_0x5C = 4;
    m_hitTimer = 0.0f;
    m_eyeFrame = 0;
}

BatteryBlackKiller::~BatteryBlackKiller() {
    if (!m_sight.expired()) {
        boost::shared_ptr<EffectElement> sight(m_sight.lock());
        sight->Retire();
        m_sight.reset();
    }
    fn_801CEAD4(&m_cameraRequest);
    fn_80009618(&m_camera);
}

void BatteryBlackKiller::vf_0x38() {
    m_flags.Clear();
    fn_801B6570(this, 10.0f);
    fn_801B6504(10.0f);
    memset(m_frames, 0, sizeof(m_frames));
    memset(m_rest, 0, sizeof(m_rest));
    fn_8040E970(&m_angles);
    m_model = fn_8015F9D8(0, 0xC4);
    m_model->fn_80162A68(0, 0);
    m_model->fn_80160C28(0);
    m_model->fn_8015FF60();
    fn_8016082C(m_model.get(), 0);
    m_model->fn_80160B18(0);
    m_model->fn_80160C28(1);
    fn_8016082C(m_model.get(), 1);
    m_model->fn_80160B18(1);
    m_model->fn_8015FF60();
    fn_800EBB60();
    void *loader = fn_800122D4();
    void *clump = fn_8001277C(loader, 0, 0xE9);
    fn_801B641C(clump);
    fn_801B64B8(this, fn_8001277C(loader, 0, 0xE8));
    fn_800EC1A4();
}

void BatteryBlackKiller::fn_800EC1A4() {
    boost::shared_ptr<CharaColliBase> collider(fn_801B6380(this));
    boost::weak_ptr<CharaColliAttack> attack(fn_800C4374(fn_80021B08(), collider));
    if (boost::shared_ptr<CharaColliAttack> collision = attack.lock()) {
        collision->field_0x54 = 0;
        collision->field_0x55 = 1;
        collision->m_attackCallback = AttackCallback(boost::bind(&BatteryBlackKiller::fn_800EB8D8, this, _1));
    }
}

void BatteryBlackKiller::vf_0x3C(CharCommand *command) {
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
        fn_801D53C4(fn_80053164(), 0x1016, 0, this, 2, 0, 2);
        command->Flags() |= 2;
        break;
    }
    case 0x15:
        switch (static_cast<ControlVehicleCommand *>(command)->m_action) {
        case 1:
            fn_800EAD78();
            command->Flags() |= 2;
            break;
        case 6:
            m_flags.Set(0);
            command->Flags() |= 2;
            break;
        case 7:
            command->Flags() |= 2;
            break;
        case 4:
            fn_800EAD78();
            command->Flags() |= 2;
            break;
        }
        break;
    }
}

void BatteryBlackKiller::fn_800EBB60() {
    if (!m_flags.Test(1) && m_model.get() != 0) {
        UnkFrameSearch_80169E8C search;
        for (int i = 0; i < 4; i++) {
            search.id = lbl_804B8F74[i];
            search.frame = 0;
            fn_8015FA78(m_model.get(), fn_80169E8C, &search);
            m_frames[i] = search.frame;
            m_rest[i] = search.frame->modelling;
        }
        search.id = 2020;
        search.frame = 0;
        fn_8015FA78(m_model.get(), fn_80169E8C, &search);
        m_eyeFrame = search.frame;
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

void BatteryBlackKiller::vf_0x30(const Vec3f *position, const Vec3f *rotation) {
    TVehicleBase::vf_0x30(position, rotation);
    if (m_model.get() != 0) {
        Mtx34f matrix;
        fn_8040B6F8(&matrix);
        fn_8040B59C(&matrix, position);
        fn_8040B848(&matrix, rotation->y);
        m_model->fn_801633DC(&matrix);
    }
}

void BatteryBlackKiller::vf_0x34(Vec3f *position, Vec3f *rotation) {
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

void BatteryBlackKiller::fn_800EB8D8(AttackCallbackParam &param) {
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
                    fn_8020642C(owner, 0x13);
                }
                param.m_result = 3;
            } else if (param.m_damage > 0.0f) {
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

void BatteryBlackKiller::vf_0x44(float dt) {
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
        fn_800EABA4(dt);
        break;
    case 2:
        fn_800EAB28(dt);
        break;
    }
    fn_800EBB60();
}

void BatteryBlackKiller::OnGetOn() {
    TVehicleBase::OnGetOn();
    m_camera = fn_80009704(0, 0);
    fn_800A673C(&m_camera.px->m_onUpdate,
                &(const CameraModeUser::UpdateCallback &)CameraModeUser::UpdateCallback(
                    boost::bind(&BatteryBlackKiller::fn_800EAA1C, this, _1)));
    m_cameraRequest = fn_801CED24(boost::shared_ptr<CameraMode>(m_camera), 0, 0, 0, 0, 0, 0);
    m_sight = fn_8015D794(this, 0x17B);
}

void BatteryBlackKiller::vf_0x4C() {
    TVehicleBase::vf_0x4C();
    if (!m_sight.expired()) {
        boost::shared_ptr<EffectElement> sight(m_sight.lock());
        sight->Retire();
        m_sight.reset();
    }
    fn_801CEAD4(&m_cameraRequest);
    fn_80009618(&m_camera);
}

float BatteryBlackKiller::fn_800EB05C() {
    if (m_frames[2] != 0) {
        RwMatrix *matrix = RwFrameGetLTM(m_frames[2]);
        RwV3d forward = {0.0f, 0.0f, 1.0f};
        fn_80482504(&forward, &forward, matrix);
        Weapon::UnkShotInfo_80051D10 shot(fn_801B66EC(), 0,
                              Vec3f(matrix->pos.x, matrix->pos.y, matrix->pos.z),
                              Vec3f(forward.x, forward.y, forward.z), Vec3f(0.0f, 0.0f, 0.0f));
        fn_80051C34(0x1D, &shot);
        fn_8005B84C(0x1D, &(const Mtx34f &)fn_800635A4(matrix));
        fn_80169BB0(fn_801B66EC(), 3);
    }
    return 1.0f;
}

void BatteryBlackKiller::fn_800EAE80() {
    if (m_frames[2] != 0) {
        RwMatrix *matrix = RwFrameGetLTM(m_frames[2]);
        RwV3d forward = {0.0f, 0.0f, 1.0f};
        fn_80482504(&forward, &forward, matrix);
        Weapon::UnkShotInfo_80051D10 shot(fn_801B66EC(), 0,
                              Vec3f(matrix->pos.x, matrix->pos.y, matrix->pos.z),
                              Vec3f(forward.x, forward.y, forward.z), Vec3f(0.0f, 0.0f, 0.0f));
        Weapon::Bullet::HitResult hit = fn_80051AF0(0x1D, &shot, 5.0f);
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

void BatteryBlackKiller::fn_800EAD78() {
    boost::shared_ptr<CharInfo> rider = fn_801B67C4().lock();
    if (rider.get() != 0) {
        Mtx34f matrix;
        fn_8040C148(&matrix, &(const Mtx34f &)fn_8040FFBC(&lbl_805E0720, &m_rotation, field_0x30));
        fn_8040B848(&matrix, m_angles.y);
        Vec3f direction;
        fn_800091EC(&direction, &(const Vec3f &)fn_8040CEE8(
                                    &(const Vec3f &)fn_8040B618(&matrix, &Vec3f(0.0f, 1.0f, 1.0f))));
        rider->vf_0x10(new Player::StartJumpCommand(direction, 4));
    }
}

void BatteryBlackKiller::fn_800EAC3C() {
    void *clump = fn_8001277C(fn_800122D4(), 0, 8);
    if (clump != 0) {
        boost::shared_ptr<TVehicleBase> self(fn_800E8CD4().lock());
        UnkDebrisParam_8015F0B8 debris((boost::shared_ptr<CharInfo>(self)));
        *reinterpret_cast<float *>(&debris.field_0x0[8]) += 10.0f;
        debris.model = (s32)clump;
        debris.scale = 1.3f;
        debris.field_0x54 = 1;
        debris.field_0x4C = 150;
        fn_8015D93C(&debris);
        fn_8015D794(&debris.field_0x0[4], 0xB9);
    }
}

void BatteryBlackKiller::fn_800EABA4(float dt) {
    if (m_fireTimer > 0.0f) {
        m_fireTimer -= dt;
        m_flags.Clear(0);
    } else if (m_flags.Test(0)) {
        m_fireTimer = fn_800EB05C();
    }
    if (fn_801B64F8(this) <= 0.0f) {
        fn_800EAD78();
        m_state = 2;
    }
}

void BatteryBlackKiller::fn_800EAB28(float dt) {
    fn_800EAC3C();
    Vec3f position;
    fn_800091EC(&position, &m_position);
    position.y += 20.0f;
    fn_80221BA8(&position, &m_rotation, &Vec3f(0.0f, 10.0f, 0.0f), 15, -1);
    fn_801B6944(this);
}

void BatteryBlackKiller::fn_800EAA1C(CameraModeUser::UpdateEventArgs &args) {
    if (m_camera.get() != 0) {
        RwMatrix *eyeMatrix = RwFrameGetLTM(m_eyeFrame);
        Vec3f eye(eyeMatrix->pos.x, eyeMatrix->pos.y, eyeMatrix->pos.z);
        fn_8000DB78(m_camera.get(), &eye);
        RwMatrix *matrix = RwFrameGetLTM(m_frames[2]);
        RwV3d forward = {0.0f, 0.0f, 1.0f};
        fn_80482504(&forward, &forward, matrix);
        forward.x = 55.0f * forward.x;
        forward.y = 55.0f * forward.y;
        forward.z = 55.0f * forward.z;
        forward.x += matrix->pos.x;
        forward.y += matrix->pos.y;
        forward.z += matrix->pos.z;
        Vec3f target(forward.x, forward.y, forward.z);
        fn_8000DB50(m_camera.get(), &target);
        fn_800EAE80();
    }
}

/* The battery: loading and dropping its files, creating one, the task record and the vehicle
 * table's entry (it refers to them by address). */

extern "C" void fn_800EA9CC(void) {
    fn_803A953C("%s::Initialize\n", lbl_805E52D0);
    fn_801B4850(11);
    fn_8006B50C(0xC4, 1);
    fn_8006B50C(8, 0);
}

extern "C" void fn_800EA99C(void) {
    fn_803A953C("%s::Finalize\n", lbl_805E52D0);
}

static TVehicleBase *Create(void *arg) {
    return new BatteryBlackKiller(arg);
}

GadgetClassDesc lbl_80524920 = {
    lbl_805E52D0, fn_800EA9CC, fn_800EA99C, 0, 0, 0x80, 0x0039, 4, 0, 0, 0,
};

UnkVehicleEntry lbl_805E52E4 = {lbl_805E52D0, Create};

bool BatteryBlackKiller::vf_0x58() {
    return false;
}

bool BatteryBlackKiller::vf_0x54() {
    return true;
}

bool BatteryBlackKiller::vf_0x50() {
    return true;
}
