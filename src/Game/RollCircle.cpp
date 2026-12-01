/* RollCircle (class name from RTTI): the ROLL_CIRCLE gadget, "OBJ_NUM" rolling objects
 * (ROLLCIRCLE.BIN; "MODEL 0:Big 1:Sml 2:Head") spaced evenly on a circle of "RADIUS m" that turns
 * about the gadget at "CIRCLE_SPD deg/sec" while the objects spin at "OBJ_ANGSPD_X/Y/Z deg/sec".
 * Each object is a RollCircleObj (class name from the RTTI of its shared_ptr control block) with a
 * character info, a model, a target and an attack collision of its own, kept in a std::list. Attacks
 * wear the objects down; the health of each lives in a RollCircleSetState (class name from RTTI)
 * kept by the owner record, so broken objects stay broken when the gadget is made anew. Once every
 * object is broken the gadget ends. File name from the class. Names marked "(name inferred)" are
 * not original. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first). */
#define MSL_LIST_ACCESSORS
#define MSL_NEW_INLINE_BAD_ALLOC
#include <list>

#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Game/CharInfo.h"
#include "Game/CharaColliAttack.h"
#include "Game/FileQueue.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/MathConstants.h"
#include "Game/MathTypes.h"
#include "Game/SetAdapterState.h"
#include "Game/Target.h"
#include "Game/Vector3.h"
#include "boost/detail/sp_counted_base_impl.hpp"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* The orphan RTTI base lists that start this unit's .data (see docs/matching-gadgets.md). */
#include "Game/TNumEdit.h"

#include "Game/CharaColliBaseCharInfo.h"

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;

/* The parameters of a debris spawn (layout as in Game/CandleStick.cpp). */
struct UnkDebrisParam_8015F0B8 {
    UnkDebrisParam_8015F0B8(const boost::shared_ptr<CharInfo> &info, int index);

    /* 0x00 */ u8 field_0x0[0x34];
    /* 0x34 */ float scale;
    /* 0x38 */ u8 field_0x38[0x44 - 0x38];
    /* 0x44 */ s32 model;
    /* 0x48 */ u8 field_0x48[0x4A - 0x48];
    /* 0x4A */ u8 field_0x4A;
    /* 0x4B */ u8 field_0x4B;
    /* 0x4C */ s32 field_0x4C;
    /* 0x50 */ u8 field_0x50[0x54 - 0x50];
    /* 0x54 */ u8 field_0x54;
    /* 0x55 */ u8 field_0x55[0x5C - 0x55];
};
SIZE_ASSERT(UnkDebrisParam_8015F0B8, 0x5C);

/* The game state; its frame rate is at 0x18 (see Game/Enemy.h). */
extern u8 lbl_8057D6A0[0x150];

extern "C" {
/* Builds the character info of a gadget type and loads a gadget model (see Game/GadgetUtil.h). */
boost::shared_ptr<GadgetCharInfo> fn_8015CD90(int arg0, int arg1);
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
/* Attaches a character info to the collision of a model variant, and returns the attack of a
 * variant's collision (see Game/CandleStick.cpp). */
bool fn_80161FC8(GadgetModelInfo *model, int variant, const boost::weak_ptr<CharInfo> &info);
boost::weak_ptr<CharaColliAttack> fn_80161428(GadgetModelInfo *model, int variant);
/* Sets the attack callback, and the two hit callbacks, of an attack collision (see
 * Game/BreakRoad.cpp and Game/ArkLaser.cpp). */
void fn_80096B64(CharaColliAttack *attack, int arg1, const AttackCallback &callback);
void fn_80054DD0(CharaColliAttack *attack, int arg1, int arg2, float arg3, const AttackCallback &onHit,
                 const AttackCallback &onEnd);
/* A target for a character info (see Game/ArkCannon.cpp). */
boost::shared_ptr<Target> fn_801E7128(const boost::weak_ptr<CharInfo> &owner, int flags);
/* The attacker, and the reward for breaking the object (see Game/CandleStick.cpp). */
boost::shared_ptr<CharInfo> fn_8015D570(AttackCallbackParam &param);
void fn_8020642C(const boost::shared_ptr<CharInfo> &attacker, int reward);
/* The file loader and a file of it, and the debris launch (see Game/CandleStick.cpp). */
void *fn_800122D4(void);
s32 fn_80012700(void *manager, int arg1, const char *fileName);
void fn_8015D93C(UnkDebrisParam_8015F0B8 *param);
/* Plays sound id at the character info's position (see Game/CandleStick.cpp). */
void *fn_80053164(void);
void fn_801D54F4(void *manager, int id, GadgetCharInfo *charInfo, int arg3, int arg4);
/* Tells the owner record that its object is gone (see Game/BreakObj.cpp). */
void fn_800C9B34(UnkPlacement_800C9CD0 *owner);
/* Vector helpers: v turned about Y, about Z and about X, a + b, v set to zero, angles wrapped
 * (behaviour inferred), v scaled, normalised (returns the former length) and its length. */
Vec3f fn_8040D0AC(const Vec3f *v, float angle);
Vec3f fn_8040D044(const Vec3f *v, float angle);
Vec3f fn_8040D118(const Vec3f *v, float angle);
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);
void fn_8040CE60(Vec3f *v);
void fn_8040E970(Vec3f *v);
void fn_8040CE38(Vec3f *v, float scale);
float fn_8040CE74(Vec3f *v);
}

/* The vector routines as returning the game's vector class (as in Game/Vector3.h). */
typedef Vector3 (*VectorTurnFn)(const Vec3f *v, float angle);
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* The numbers of the objects broken this frame (class name unknown): a std::vector of 4-byte
 * values whose instances an earlier unit emits (MSL's vector<void *> under a typed wrapper, as
 * fn_800CE1F0 shows); this unit calls them by address. */
struct UnkIndexVector_800CC35C;

extern "C" {
void fn_800CE48C(UnkIndexVector_800CC35C *vector);
void fn_800CD7FC(UnkIndexVector_800CC35C *vector, short flag);
void fn_800CE1F0(UnkIndexVector_800CC35C *vector, u32 count);
void fn_800CC35C(UnkIndexVector_800CC35C *vector, const u32 &value);
bool fn_800CC494(UnkIndexVector_800CC35C *vector);
u32 *fn_800CC454(UnkIndexVector_800CC35C *vector);
u32 *fn_800CC414(UnkIndexVector_800CC35C *vector);
void fn_800CD640(UnkIndexVector_800CC35C *vector);
}

struct UnkIndexVector_800CC35C {
    UnkIndexVector_800CC35C() {
        fn_800CE48C(this);
    }

    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ u32 m_size;
    /* 0x8 */ u32 *m_data;
};

/* Converts degrees to radians (name inferred; as in Game/ElecFootingRotate.cpp). */
inline float DegToRad(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* Copies value into vector through the game's out-of-line assignment (as in
 * Game/ElecFootingRotate.cpp). */
inline void AssignVector(Vec3f &vector, const Vec3f &value) {
    fn_800091D0(&vector, &value);
}

/* The velocity an attack gives (see Game/ArkLaser.cpp). */
#define VELOCITY(param) reinterpret_cast<Vec3f *>((param).field_0x8 + (0x34 - 0x8))

class RollCircle;

/* The parameters (names from the parameter table). */
struct RollCircleParams {
    /* 0x00 */ u32 model;        /* MODEL 0:Big 1:Sml 2:Head */
    /* 0x04 */ u32 objNum;       /* OBJ_NUM */
    /* 0x08 */ float radius;     /* read in m, kept in units of 10 cm (inferred) */
    /* 0x0C */ float circleSpeed; /* read in degrees a second, kept in radians */
    /* 0x10 */ float objAngleSpeedX; /* OBJ_ANGSPD_X/Y/Z deg/sec, kept in radians */
    /* 0x14 */ float objAngleSpeedY;
    /* 0x18 */ float objAngleSpeedZ;
};
SIZE_ASSERT(RollCircleParams, 0x1C);

/* RollCircleSetState (class name from RTTI): the health of each object, kept by the owner record
 * (member names inferred). */
class RollCircleSetState : public SetAdapterState {
  public:
    RollCircleSetState(u32 count);
    virtual ~RollCircleSetState();

    /* 0x4 */ float *m_health;
};
SIZE_ASSERT(RollCircleSetState, 0x8);

/* One rolling object (class name from RTTI; member names inferred). */
class RollCircleObj {
  public:
    RollCircleObj(UnkPlacement_800C9CD0 *owner, RollCircle *parent, u32 index);
    ~RollCircleObj();

    /* Names inferred. */
    void Update(float dt);
    void Reload();
    void UpdatePosition();
    void UpdateMatrix();
    /* Breaks into debris. */
    void Break();
    /* The callbacks of the object's attack collision. */
    void OnHit(AttackCallbackParam &param);
    void OnHitEnd(AttackCallbackParam &param);
    void OnAttack(AttackCallbackParam &param);

    /* 0x00 */ u32 m_index;
    /* 0x04 */ RollCircle *m_parent;
    /* 0x08 */ float m_offset; /* the object's angle on the circle */
    /* 0x0C */ UnkPlacement_800C9CD0 *m_owner;
    /* 0x10 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x18 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x20 */ boost::shared_ptr<Target> m_target;
};
SIZE_ASSERT(RollCircleObj, 0x28);

/* Deletes an object (name inferred; see checked_delete below). */
inline void DeleteObj(RollCircleObj *obj) {
    delete obj;
}

/* Retail keeps boost::checked_delete<RollCircleObj> out of line and the object's destructor at its
 * own place; this specialization calls an inline helper, which gives retail's code and order (as
 * in Game/ElecFootingRotate.cpp). */
namespace boost {
template <> inline void checked_delete<RollCircleObj>(RollCircleObj *x) {
    DeleteObj(x);
}
} // namespace boost

class RollCircle : public Gadget {
  public:
    RollCircle(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~RollCircle();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Method names are inferred. */
    /* Copies the owner's position, rotation and parameters. */
    void LoadFromOwner(UnkPlacement_800C9CD0 *owner);
    /* Gives every object its full health again. */
    void ResetState();
    /* Makes the objects that are not broken anew. */
    void CreateObjs();
    /* Whether object index was broken this frame, and records that it was. */
    bool IsBroken(u32 index);
    void AddBroken(u32 index);
    /* Breaks the objects broken this frame, and ends the gadget when none is left. */
    void RemoveBroken();
    /* Breaks object index and takes it off the list. */
    void BreakObj(u32 index);

    static const char *s_taskName;

    /* 0x30 */ Vec3f m_position;
    /* 0x3C */ Vec3f m_rotation;
    /* 0x48 */ Vector3 m_offset; /* the first object's place on the circle */
    /* 0x54 */ Vec3f m_objAngle;
    /* 0x60 */ RollCircleParams m_params;
    /* 0x7C */ std::list<boost::shared_ptr<RollCircleObj> > m_objs;
    /* 0x88 */ UnkIndexVector_800CC35C m_broken;
    /* 0x94 */ u32 pad_0x94; /* the class size is a multiple of 8 */
};
SIZE_ASSERT(RollCircle, 0x98);

/* The debris model of each model (name inferred). */
static const char *s_debrisFiles[] = {
    "CN0201ROLLCIRCLEBIGBRK.DFF",
    "CN0201ROLLCIRCLESMLBRK.DFF",
    "CN0000ROLLOBJECTHEADBRK.DFF",
};

/* The health of an object of each model (name inferred). */
static const float s_objHealth[] = {4.0f, 2.0f, 2.0f};

RollCircleSetState::RollCircleSetState(u32 count) {
    m_health = new float[count];
}

RollCircleSetState::~RollCircleSetState() {
    delete[] m_health;
    m_health = 0;
}

RollCircleObj::RollCircleObj(UnkPlacement_800C9CD0 *owner, RollCircle *parent, u32 index)
    : m_index(index), m_parent(parent), m_owner(owner) {
    m_offset = index * (360.0f * (lbl_805FAD38 / 180.0f) / m_parent->m_params.objNum);
    m_chara = fn_8015CD90(0x2C, 4);
    m_chara.get()->field_0x30 = 1;
    m_model = fn_8015F800(1, "ROLLCIRCLE.BIN");
    m_model->fn_80162A68(m_parent->m_params.model, 0);
    fn_80161FC8(m_model.get(), m_parent->m_params.model, m_chara);
    {
        boost::shared_ptr<CharaColliAttack> attack(
            fn_80161428(m_model.get(), m_parent->m_params.model).lock());
        if (attack.get() != 0) {
            fn_80096B64(attack.get(), 4, boost::bind(&RollCircleObj::OnAttack, this, _1));
            fn_80054DD0(attack.get(), 4, 1, 1.0f, boost::bind(&RollCircleObj::OnHit, this, _1),
                        boost::bind(&RollCircleObj::OnHitEnd, this, _1));
        }
    }
    m_target = fn_801E7128(m_chara, 0x2800);
    m_target->Activate();
    UpdatePosition();
    UpdateMatrix();
}

RollCircleObj::~RollCircleObj() {}

void RollCircleObj::Update(float dt) {
    UpdatePosition();
    UpdateMatrix();
    m_model->fn_80162FB0(dt);
}

void RollCircleObj::Reload() {
    UpdatePosition();
    UpdateMatrix();
    m_model->fn_80162EF4();
    m_model->fn_8016108C();
}

void RollCircleObj::UpdatePosition() {
    Vec3f offset;
    Vec3f previous;
    fn_800091EC(&offset, &(const Vec3f &)fn_8040D0AC(AsVec3f(m_parent->m_offset), m_offset));
    AssignVector(offset, fn_8040D044(&offset, m_parent->m_rotation.z));
    AssignVector(offset, fn_8040D118(&offset, m_parent->m_rotation.x));
    fn_800091EC(&previous, &m_chara.px->m_position);
    AssignVector(m_chara.px->m_position, fn_8040CDD0(&m_parent->m_position, &offset));
    m_chara->m_rotation = m_parent->m_objAngle;
    AssignVector(m_chara.px->field_0x18,
                 ((VectorSubtractFn)fn_8040CD74)(&m_chara.px->m_position, &previous));
}

void RollCircleObj::UpdateMatrix() {
    if (m_model.get() != 0) {
        Mtx34f matrix;
        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara.get()->m_position);
        fn_8040B80C(&matrix, m_chara.get()->m_rotation.z);
        fn_8040B884(&matrix, m_chara.get()->m_rotation.x);
        fn_8040B848(&matrix, m_chara.get()->m_rotation.y);
        m_model->fn_801633DC(&matrix);
    }
    if (m_target.get() != 0) {
        m_target.get()->fn_800CCE38(&m_chara.get()->m_position);
    }
}

void RollCircleObj::Break() {
    UnkDebrisParam_8015F0B8 debris(m_chara, 0);
    debris.model = fn_80012700(fn_800122D4(), 1, s_debrisFiles[m_parent->m_params.model]);
    debris.scale = 1.0f;
    debris.field_0x4A = 0;
    debris.field_0x54 = 1;
    fn_8015D93C(&debris);
    fn_801D54F4(fn_80053164(), 0x7330, m_chara.get(), 0, 1);
}

void RollCircleObj::OnHit(AttackCallbackParam &param) {
    fn_800091D0(VELOCITY(param), &m_chara.px->field_0x18);
    fn_8040CE38(VELOCITY(param), 1.0f / *reinterpret_cast<float *>(lbl_8057D6A0 + 0x18));
    *reinterpret_cast<float *>(param.field_0x8 + (0x4C - 0x8)) = fn_8040CF50(VELOCITY(param));
    fn_8040CE74(VELOCITY(param));
    param.m_damage = 1.0f;
}

void RollCircleObj::OnHitEnd(AttackCallbackParam &param) {
    if (param.m_result & 1) {
        if (!m_parent->IsBroken(m_index)) {
            m_parent->AddBroken(m_index);
        }
    }
}

void RollCircleObj::OnAttack(AttackCallbackParam &param) {
    float *health = dynamic_cast<RollCircleSetState *>(m_owner->m_adapterState)->m_health;
    health[m_index] -= param.m_damage;
    if (health[m_index] < 0.0001f) {
        if (!m_parent->IsBroken(m_index)) {
            {
                boost::shared_ptr<CharInfo> attacker(fn_8015D570(param));
                if (attacker.get() != 0) {
                    fn_8020642C(attacker, 0x3F);
                }
            }
            m_parent->AddBroken(m_index);
        }
        param.m_result = 3;
    } else {
        param.m_result = 1;
    }
}

const char *RollCircle::s_taskName = "RollCircle";

extern "C" void fn_800D6050(void) {
    fn_8006B474("ROLLCIRCLE.BIN", 1);
}

extern "C" void fn_800D604C(void) {}

void RollCircle::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new RollCircle(fn_801EB304(fn_8001C4F8(), 11), owner);
}

RollCircle::RollCircle(Task *parent, UnkPlacement_800C9CD0 *owner)
    : Gadget(parent, owner), m_rotation(0.0f, 0.0f, 0.0f), m_objAngle(0.0f, 0.0f, 0.0f) {
    m_name = s_taskName;
    m_objs.clear();
    fn_800CD640(&m_broken);
    LoadFromOwner(owner);
    if (owner->m_adapterState == 0) {
        ResetState();
    }
    CreateObjs();
}

/* The vector is destroyed by a direct call to its destructor (retail calls the earlier unit's
 * out-of-line copy before the list's destructor). */
RollCircle::~RollCircle() {
    fn_800CD7FC(&m_broken, -1);
}

void RollCircle::Behave(float dt) {
    RemoveBroken();
    m_offset = ((VectorTurnFn)fn_8040D0AC)(AsVec3f(m_offset), m_params.circleSpeed * dt);
    m_objAngle.x += m_params.objAngleSpeedX * dt;
    m_objAngle.y += m_params.objAngleSpeedY * dt;
    m_objAngle.z += m_params.objAngleSpeedZ * dt;
    for (std::list<boost::shared_ptr<RollCircleObj> >::iterator it = m_objs.begin();
         it != m_objs.end(); it++) {
        it->get()->Update(dt);
    }
}

void RollCircle::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    u32 model = m_params.model;
    u32 objNum = m_params.objNum;
    LoadFromOwner(owner);
    if (objNum != m_params.objNum || model != m_params.model) {
        ResetState();
        CreateObjs();
    }
    for (std::list<boost::shared_ptr<RollCircleObj> >::iterator it = m_objs.begin();
         it != m_objs.end(); it++) {
        it->get()->Reload();
    }
}

void RollCircle::LoadFromOwner(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_position);
    fn_800C9ED4(owner, &m_rotation);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_params.radius = 10.0f * m_params.radius;
    m_params.circleSpeed = DegToRad(m_params.circleSpeed);
    m_params.objAngleSpeedX = DegToRad(m_params.objAngleSpeedX);
    m_params.objAngleSpeedY = DegToRad(m_params.objAngleSpeedY);
    m_params.objAngleSpeedZ = DegToRad(m_params.objAngleSpeedZ);
    fn_800CE1F0(&m_broken, m_params.objNum);
    fn_8040CE60(AsVec3f(m_offset));
    m_offset.z -= m_params.radius;
    m_offset = ((VectorTurnFn)fn_8040D0AC)(AsVec3f(m_offset), m_rotation.y);
    fn_8040E970(&m_objAngle);
}

void RollCircle::ResetState() {
    if (m_params.objNum != 0) {
        if (m_owner->m_adapterState != 0) {
            fn_800C9894(m_owner);
        }
        RollCircleSetState *state = new RollCircleSetState(m_params.objNum);
        float *health = state->m_health;
        fn_800C9930(m_owner, state);
        for (u32 i = 0; i < m_params.objNum; i++) {
            health[i] = s_objHealth[m_params.model];
        }
    }
}

void RollCircle::CreateObjs() {
    float *health = dynamic_cast<RollCircleSetState *>(m_owner->m_adapterState)->m_health;
    m_objs.clear();
    for (u32 i = 0; i < m_params.objNum; i++) {
        if (!(health[i] < 0.0001f)) {
            m_objs.push_back(boost::shared_ptr<RollCircleObj>(new RollCircleObj(m_owner, this, i)));
        }
    }
}

bool RollCircle::IsBroken(u32 index) {
    if (!fn_800CC494(&m_broken)) {
        for (u32 *it = fn_800CC454(&m_broken); it != fn_800CC414(&m_broken); it++) {
            if (*it == index) {
                return true;
            }
        }
    }
    return false;
}

void RollCircle::AddBroken(u32 index) {
    fn_800CC35C(&m_broken, index);
}

void RollCircle::RemoveBroken() {
    if (!fn_800CC494(&m_broken)) {
        for (u32 *it = fn_800CC454(&m_broken); it != fn_800CC414(&m_broken); it++) {
            BreakObj(*it);
        }
        fn_800CD640(&m_broken);
        if (m_objs.empty()) {
            fn_800C9B34(m_owner);
            m_flags |= 1;
        }
    }
}

void RollCircle::BreakObj(u32 index) {
    std::list<boost::shared_ptr<RollCircleObj> >::iterator it;
    for (it = m_objs.begin(); it != m_objs.end(); it++) {
        if (it->get()->m_index == index) {
            it->get()->Break();
            break;
        }
    }
    if (it != m_objs.end()) {
        m_objs.erase(it);
    }
}

static GadgetParamDesc lbl_805233AC[] = {
    {2, "MODEL 0:Big 1:Sml 2:Head", 0, 0, 2, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {2, "OBJ_NUM", 4, 1, 0x20, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {4, "RADIUS m", 0, 0, 0, 20.0f, 1.0f, 65536.0f, fn_800CBC20, 0},
    {4, "CIRCLE_SPD deg/sec", 0, 0, 0, 0.0f, -1080.0f, 1080.0f, fn_800CBC20, 0},
    {4, "OBJ_ANGSPD_X deg/sec", 0, 0, 0, 0.0f, -1080.0f, 1080.0f, fn_800CBC20, 0},
    {4, "OBJ_ANGSPD_Y deg/sec", 0, 0, 0, 0.0f, -1080.0f, 1080.0f, fn_800CBC20, 0},
    {4, "OBJ_ANGSPD_Z deg/sec", 0, 0, 0, 0.0f, -1080.0f, 1080.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_805234EC = {
    "ROLL_CIRCLE", fn_800D6050, fn_800D604C, RollCircle::Instantiate, 0, 0, 0x836, 1, 0, 0x14, lbl_805233AC,
};
