/* RainEffect (class name from RTTI): the RainEffect gadget, a box-shaped area in which it rains.
 * While the camera is inside the box the rain model (RAINEFFECT.BIN) is shown in front of the
 * camera, scaled to the screen, with the sound of rain and, every three to six seconds, one of two
 * thunderclaps. File name from the class; member and method names are inferred. Definitions are
 * in reverse address order (deferred inlining emits functions last-defined first). */
#define MSL_LIST_ACCESSORS
#include <list>

#include "Game/CameraManagerUnit.h"
#include "Game/CharaColli.h"
#include "Game/CharInfo.h"
#include "Game/Gadget.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetSound.h"
#include "Game/MathTypes.h"
#include "Game/Random.h"
#include "Game/ScreenHolder.h"
#include "Game/StageCameraList.h"
#include "Game/Vector3.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

using SonicteamUSA::System::Camera::CameraManagerUnit;
using SonicteamUSA::System::CharaColli::CharaColliBase;

/* The camera manager (class name unknown; see Game/CameraManagerUnit.h). */
class UnkCameraManager_80009548;

/* A sphere for the collision queries (see Game/SetCameraArea.cpp). */
struct UnkSphere_80021C04 {
    /* 0x00 */ float center[3];
    /* 0x0C */ float radius;
};

/* The character info shared by objects without an owner (see Game/DefenseWall.cpp). */
extern boost::shared_ptr<CharInfo> lbl_805EE698;
/* A vector constant read by the collision setup (meaning unknown; see Game/DefenseWall.cpp). */
extern Vec3f lbl_805E07B8;
/* The cache of the stage tasks' accessor (defined in Game/PlayerControlBukuu.cpp). */
extern UnkStageTasks_800D51EC *lbl_805EE558;

extern "C" {
/* The camera manager, the camera unit of a screen, and the positions of a screen's camera and of
 * the point it looks at (see Game/AdjustLinerLocal.cpp and Game/BDHologram.cpp). */
UnkCameraManager_80009548 *fn_80009548(void);
boost::shared_ptr<CameraManagerUnit> fn_8000D0F0(UnkCameraManager_80009548 *manager, int index);
const Vec3f *fn_80010244(UnkCameraManager_80009548 *manager, int index);
const Vec3f *fn_800101F8(UnkCameraManager_80009548 *manager, int index);
/* The screen (see Game/ScreenHolder.h). */
UnkScreenHolder_8000DCC0 *fn_8000DCC0(void);
/* Matrix and vector helpers: a matrix's translation read and written, a vector normalised in place
 * (returns the former length) and scaled in place, a + b. */
void fn_8040FAA0(Vec3f *translation, const Mtx34f *matrix);
void fn_8040FA20(Mtx34f *matrix, const Vec3f *translation);
float fn_8040CE74(Vec3f *v);
void fn_8040CE38(Vec3f *v, float scale);
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);
/* A sphere, the collision manager, whether a collider meets the sphere, and a box collider (see
 * Game/SetCameraArea.cpp and Game/DefenseWall.cpp). */
void fn_80021C04(UnkSphere_80021C04 *sphere, const Vec3f *center, float radius);
void *fn_80021B08(void);
bool fn_800C5878(void *manager, const UnkSphere_80021C04 *sphere,
                 const boost::weak_ptr<CharaColliBase> &collider, int arg3);
boost::shared_ptr<CharaColliBase>
fn_800C7D04(void *manager, const Vec3f &position, const Vec3f &size, const Vec3f &rotation,
            int arg4, int arg5, int arg6, int arg7, const boost::weak_ptr<CharInfo> &owner,
            const Vec3f &offset, const Vec3f &arg10, int arg11);
/* Loads a gadget model, shows it and hides it (see Game/GadgetUtil.h). */
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
void fn_8016271C(GadgetModelInfo *model);
void fn_80162790(GadgetModelInfo *model);
/* Starts a looping sound for owner; plays a sound once (see Game/GadgetUtil.h). */
UnkSoundHandle_801D3DC8 fn_801D3EF0(int id, void *owner);
void *fn_80053164(void);
void fn_801D560C(void *manager, int soundId, int arg2, int arg3);
/* Loads a gadget file (see Game/CandleStick.cpp). */
void fn_8006B474(const char *fileName, int arg1);
}

/* fn_8040CD74 returns a - b by value (as in Game/AudioChannel.cpp). */
typedef Vector3 (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);
extern "C" void fn_8040CD74(Vec3f *out, const Vec3f *lhs, const Vec3f *rhs);

/* The stage tasks, a function-local static object, and its accessor, which caches the object's
 * address (see Game/StageCameraList.h). */
inline UnkStageTasks_800D51EC &StageTasksObject() {
    static UnkStageTasks_800D51EC s_tasks;
    return s_tasks;
}

extern "C" inline UnkStageTasks_800D51EC *fn_800D51EC(void) {
    if (lbl_805EE558 == 0) {
        lbl_805EE558 = &StageTasksObject();
    }
    return lbl_805EE558;
}

/* The world matrix of a screen's camera. */
extern "C" inline const Mtx34f *fn_800D4E3C(UnkCameraManager_80009548 *manager, int index) {
    CameraManagerUnit *unit = fn_8000D0F0(manager, index).get();
    return &unit->m_worldMtx.value;
}

/* The size of the box (name from the parameter table). */
struct RainEffectParams {
    /* 0x0 */ float width;  /* COLLI_WIDTH */
    /* 0x4 */ float height; /* COLLI_HEIGHT */
    /* 0x8 */ float depth;  /* COLLI_DEPTH */
};

class RainEffect : public Gadget {
  public:
    RainEffect(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~RainEffect();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Copies the owner's position, rotation and parameters. */
    void LoadFromOwner(UnkPlacement_800C9CD0 *owner);
    /* Places and sizes the collider. */
    void UpdateCollider();
    /* Puts the model in front of the camera. */
    void RebuildTransform();

    static const char *s_taskName;

    /* 0x30 */ Vec3f m_position;
    /* 0x3C */ Vec3f m_rotation;
    /* 0x48 */ boost::shared_ptr<CharaColliBase> m_collider;
    /* 0x50 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x58 */ s32 m_raining;
    /* 0x5C */ RainEffectParams m_params;
    /* 0x68 */ float m_thunderTimer;
    /* 0x6C */ UnkSoundHandle_801D3DC8 m_sound;
};
SIZE_ASSERT(RainEffect, 0x88);

const char *RainEffect::s_taskName = "RainEffect";

/* The two thunderclaps. */
// lbl_805F31F8: thunder sounds
static const u16 lbl_805F31F8[2] = {0x7340, 0x7341};

RainEffect::RainEffect(Task *parent, UnkPlacement_800C9CD0 *owner)
    : Gadget(parent, owner), m_rotation(0.0f, 0.0f, 0.0f), m_raining(0) {
    m_name = s_taskName;
    m_model = fn_8015F800(1, "RAINEFFECT.BIN");
    m_model->fn_80162A68(0, 0);
    fn_80162790(m_model.get());
    LoadFromOwner(owner);
    Vec3f size(m_params.width, m_params.height, m_params.depth);
    m_collider = fn_800C7D04(fn_80021B08(), m_position, size, m_rotation, 0, 0, 0xE, 0,
                             lbl_805EE698, lbl_805E07A0, lbl_805E07B8, 0);
}

RainEffect::~RainEffect() {
    m_sound.fn_801D455C();
}

extern "C" void fn_800D525C(void) {
    fn_8006B474("RAINEFFECT.BIN", 1);
}

extern "C" void fn_800D5258(void) {}

void RainEffect::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new RainEffect(fn_800D51EC()->m_postTask, owner);
}

void RainEffect::Behave(float dt) {
    UnkSphere_80021C04 sphere;

    fn_80021C04(&sphere, fn_80010244(fn_80009548(), 0), 0.0f);
    if (fn_800C5878(fn_80021B08(), &sphere, m_collider, 0)) {
        if (m_raining == 0) {
            fn_8016271C(m_model.get());
            m_sound = fn_801D3EF0(0x733E, this);
            m_thunderTimer = fn_8040EC80(3.0f, 6.0f);
            m_raining = 1;
        } else {
            m_thunderTimer -= dt;
            if (m_thunderTimer < 0.0f) {
                int sound = lbl_805F31F8[fn_8040EA90(2)];
                fn_801D560C(fn_80053164(), sound, 0, 0);
                m_thunderTimer = fn_8040EC80(3.0f, 6.0f);
            }
        }
    } else if (m_raining == 1) {
        fn_80162790(m_model.get());
        m_sound.fn_801D455C();
        m_raining = 0;
    }
    if (m_raining == 1) {
        RebuildTransform();
    }
    m_model->fn_80162FB0(dt);
}

void RainEffect::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    LoadFromOwner(owner);
    UpdateCollider();
    RebuildTransform();
    m_collider->Reset();
    m_model->fn_80162EF4();
}

void RainEffect::LoadFromOwner(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_position);
    fn_800C9ED4(owner, &m_rotation);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_params.width = 0.5f * (10.0f * m_params.width);
    m_params.height = 0.5f * (10.0f * m_params.height);
    m_params.depth = 0.5f * (10.0f * m_params.depth);
}

void RainEffect::UpdateCollider() {
    m_collider->SetCharInfo((CharInfo *)&m_position);
    m_collider->SetRotation(&m_rotation);
    m_collider->SetSize(m_params.width, m_params.height, m_params.depth, -2);
}

void RainEffect::RebuildTransform() {
    /* How far in front of the camera the model is put, and how much larger than the screen it is
     * drawn. */
    float distance = 1.1f;
    Mtx34f matrix;

    fn_8040C148(&matrix, fn_800D4E3C(fn_80009548(), 0));
    Vec3f eye;
    fn_8040FAA0(&eye, &matrix);
    Vector3 direction = ((VectorSubtractFn)fn_8040CD74)(fn_800101F8(fn_80009548(), 0), &eye);
    fn_8040CE74(AsVec3f(direction));
    fn_8040CE38(AsVec3f(direction), distance);
    fn_8040FA20(&matrix, &(const Vec3f &)fn_8040CDD0(&eye, AsVec3f(direction)));
    UnkScreen_8000DCC0 *camera = fn_8000DCC0()->m_camera;
    fn_8040B720(&matrix, 2.0f * (camera->m_viewWindow.x * distance),
                2.0f * (camera->m_viewWindow.y * distance), 1.0f);
    m_model->fn_801633DC(&matrix);
}

static GadgetParamDesc lbl_80523238[] = {
    {4, "COLLI_WIDTH m", 0, 0, 0, 20.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "COLLI_HEIGHT m", 0, 0, 0, 20.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "COLLI_DEPTH m", 0, 0, 0, 20.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_805232D8 = {
    "RainEffect", fn_800D525C, fn_800D5258, RainEffect::Instantiate, 0, 0, 0x106D, 1, 0, 10, lbl_80523238,
};
