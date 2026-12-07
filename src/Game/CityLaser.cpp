/* CityLaserHolder (class name from RTTI; its type name is "CityLaser"): the CityLaser gadget, a
 * laser emplacement (CITYLASER.BIN) of a city stage. The gadget holds a CityLaser (class name from
 * the RTTI of its shared_ptr control block), which waits until a player comes within
 * "RANGE_LENGTH (m)", counts down "TIMER (sec)", then either plays its warm-up motion first
 * ("0:NORMAL") or fires at once ("1:RENDITION"): it turns its stage switch on, shakes the camera
 * and sweeps a vertical beam collider that sets off an explosion at everything it touches (in
 * RENDITION mode, not at players), until its firing motion ends and the gadget finishes. File name
 * from the type name. Names marked "(name inferred)" are not original. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first).
 *
 * Matching (wave 50). SetState's last scheduling residue was closed in wave 49 by the const
 * s_beamRadius (docs/research-notes.md, 'The instruction scheduler'). The link needed three more
 * things, all about where the weak instances come out: ~CityLaser defined out of line between the
 * constructor and Update, with the checked_delete specialization below (as in EnergyCore.cpp);
 * MSL_VECTOR_DESTROY_ALL_LATE + MSL_VECTOR_DESTROY_ALL_FIRST with <vector_impl> at the end, which
 * puts destroy_all after reserve (as in BasicMessage.cpp); and the end iterator of the erase bound
 * first (const reference, which keeps retail's registers), so vector::end is referenced before
 * vector::begin and comes out after it (as in StageCameraPostProcess.cpp). */
#define MSL_ALGORITHM_COPY
#define MSL_ALGORITHM_REMOVE_IF
#define MSL_VECTOR_DESTROY_ALL_LATE
#define MSL_VECTOR_DESTROY_ALL_FIRST
#define MSL_VECTOR_ERASE
#define MSL_VECTOR_MIDDLE
#include <algorithm>
#include <vector>

#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetCollision.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetParticle.h"
#include "Game/GadgetUtil.h"
#include "Game/UnkSwitchBank_800CB69C.h"
#include "Game/Vector3.h"
#include "Game/FileQueue.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using SonicteamUSA::System::CharaColli::CharaColliBase;

/* Four colour bytes built by an out-of-line constructor (see ElecBarrier.cpp). */
struct UnkColor_8040D2D8 {
    UnkColor_8040D2D8(u8 r, u8 g, u8 b, u8 a);

    /* 0x0 */ u8 r;
    /* 0x1 */ u8 g;
    /* 0x2 */ u8 b;
    /* 0x3 */ u8 a;
};

/* A debug line segment set up by fn_80020A20 (0x18 bytes; contents unknown). */
struct UnkDebugLine_80020A20 {
    u8 field_0x0[0x18];
};

/* A node of a collider's contact list and an iterator over the list (see BirdBase.cpp). */
struct UnkColliContactNode_800587A0;

struct UnkColliContactIter_8001EDFC {
    UnkColliContactIter_8001EDFC(UnkColliContactNode_800587A0 *node) : m_node(node) {}

    UnkColliContactNode_800587A0 *m_node;
};

class UnkColliderManager_80021B08;
/* A motion being played (see ElecRollHexa.cpp). */
struct _stMtnPlayWork;

extern "C" {
/* Loads a gadget model, and its motion helpers (see GoalRing.cpp and ElecRollHexa.cpp). */
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
void fn_80160670(GadgetModelInfo *model, int motion);
boost::weak_ptr<_stMtnPlayWork> fn_801602B4(GadgetModelInfo *model, int index);
int fn_80416F28(_stMtnPlayWork *work, int arg1, int arg2, int arg3);
/* The collider manager, a capsule collider, its removal, and the character info of a collider (see
 * ArkLaser.cpp and BlockChange.cpp). */
UnkColliderManager_80021B08 *fn_80021B08(void);
boost::shared_ptr<CharaColliBase> fn_800C7A84(UnkColliderManager_80021B08 *manager,
                                              const boost::weak_ptr<CharInfo> &charInfo, int flags,
                                              int arg3, u16 arg4, const Vec3f *offset,
                                              const Vec3f *rotation, float height, float radius,
                                              int arg9);
void fn_800C78B0(UnkColliderManager_80021B08 *manager, boost::shared_ptr<CharaColliBase> *collider);
boost::weak_ptr<CharInfo> fn_800C4568(UnkColliderManager_80021B08 *manager,
                                      const boost::weak_ptr<CharaColliBase> &collider);
/* The contact list (see BlockChange.cpp). */
UnkColliContactNode_800587A0 *fn_8001EE04(UnkColliContacts_8001EE04 *contacts);
UnkColliContactNode_800587A0 *fn_8001EDEC(UnkColliContacts_8001EE04 *contacts);
UnkColliContactIter_8001EDFC fn_80027374(UnkColliContactIter_8001EDFC *it, int);
boost::weak_ptr<CharaColliBase> fn_800587A0(UnkColliContactNode_800587A0 *node);
/* The player of a number (see ElecAccessPanel.cpp), and the current player's number. */
boost::weak_ptr<CharInfo> fn_800A8B74(UnkCharaList_80074194 *list, int id);
extern s32 lbl_805EE588;
/* Particle controller helpers (see DefenseShield.cpp). */
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_80166F88(GadgetParticle::GadgetParticleCtrl *ctrl);
void fn_80167010(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);
void fn_8015FA78(GadgetModelInfo *model, void *(*callback)(void *part, void *data), void *data);
void *fn_80169D00(void *part, void *data);
/* Plays sound id at the character info (see CandleStick.cpp), turns a stage switch on (see
 * GunLift.cpp), shakes the camera (see Tornado.cpp) and sets off an explosion of a kind at a
 * position (behaviour inferred). */
void fn_801D54F4(void *manager, int id, GadgetCharInfo *charInfo, int arg3, int arg4);
void fn_801690D0(UnkSwitchBank_800CB69C *bank, int which, int on);
class UnkCameraManager_80009548;
UnkCameraManager_80009548 *fn_80009548(void);
void fn_8000D664(UnkCameraManager_80009548 *manager, int arg1, float arg2, float arg3, float arg4);
void fn_801DD0BC(const Vec3f *position, int arg1, float arg2, int kind);
/* Takes the gadget out of the stage (behaviour inferred; see ElecRollHexa.cpp). */
void fn_8015A794(Gadget *gadget);
/* Vector helpers: zeroing, a - b, a + b, the length, normalising, scaling, += and the point of a
 * segment nearest a point. */
void fn_8040E970(Vec3f *angles);
Vector3 fn_8040CDD0(const Vec3f *a, const Vector3 *b);
float fn_8040CE74(Vector3 *v);
void fn_8040CFF8(Vector3 *vector, const Vector3 *value);
Vector3 fn_8040FC3C(const UnkDebugLine_80020A20 *segment, const Vector3 *point);
/* Debug draws: a circle and a cylinder (behaviour inferred). */
void fn_802E0E84(const Vec3f *at, const UnkColor_8040D2D8 *color, float size);
void fn_802E0B7C(const Vector3 *center, const Vector3 *rotation, const UnkColor_8040D2D8 *color,
                 int axis, float halfHeight, float radius);
}

/* a - b by value (fn_8040CD74 called as returning its result; see Game/AttackObject.cpp). */
inline Vector3 Subtract(const Vec3f *a, const Vec3f *b) {
    return ((Vector3 (*)(const Vec3f *, const Vec3f *))fn_8040CD74)(a, b);
}

/* Degrees to radians (name inferred; as in Coaster.cpp). */
inline float fn_8000AB90(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* position + offset (name inferred). */
inline Vector3 AddVectors(const Vec3f &position, const Vector3 &offset) {
    return fn_8040CDD0(&position, &offset);
}

/* A value (name inferred). As a call it is not a constant expression, so the sizes below are
 * stored by a static initializer, as in retail (as in VehicleArrow.cpp). */
inline float DynamicFloat(float value) {
    return value;
}

/* The beam's sizes (names inferred). */
// lbl_805EE858: beam top
static float lbl_805EE858 = DynamicFloat(1000.0f);
// lbl_805EE85C: push distance
static float lbl_805EE85C = DynamicFloat(10.0f);
// lbl_805EE860: beam length
static float lbl_805EE860 = DynamicFloat(500.0f);
// lbl_805EE864: beam radius
static const float lbl_805EE864 = DynamicFloat(10.0f); /* const: SetState's load then waits on no store (wave 49 schedtrace) */

/* What each mode sets off (struct name invented): the explosion's kind, and whether the laser
 * shows its particles while it fires. */
struct CityLaserMode {
    /* 0x0 */ s32 explosion;
    /* 0x4 */ bool particles;
};

static const CityLaserMode lbl_804B8290[2] = {{7, true}, {6, false}};

/* The parameters the owner supplies (names from the parameter table). */
struct CityLaserParams {
    /* 0x0 */ s32 mode;    /* 0:NORMAL 1:RENDITION */
    /* 0x4 */ float length; /* RANGE_LENGTH, times 10 once read */
    /* 0x8 */ float timer;  /* TIMER, seconds */
};

class CityLaserHolder;

/* Is the collider gone (name inferred)? */
// fn_800E19F0: is expired
static bool fn_800E19F0(boost::weak_ptr<CharaColliBase> collider) {
    return collider.expired();
}

/* CityLaser (class name from the RTTI of its shared_ptr control block; member names inferred). */
class CityLaser {
  public:
    CityLaser(CityLaserHolder *holder, UnkPlacement_800C9CD0 *owner);
    ~CityLaser();

    /* Method names are inferred. */
    /* Waits, counts down and fires. */
    void fn_800E10AC(float dt);
    /* Copies the owner's position and switch id again. */
    void fn_800E1050(UnkPlacement_800C9CD0 *owner);
    /* Leaves the current state and enters state: 1 counting down, 2 warming up, 3 firing, 4 done. */
    void fn_800E0C3C(int state);
    /* Places the model. */
    void fn_800E0BEC();
    /* Draws the range and the beam. */
    void fn_800E0A84();

    /* Sets off the mode's explosion at position. */
    void Explode(const Vec3f &position) {
        fn_801DD0BC(&position, 1, 1.0f, m_mode->explosion);
    }

    /* 0x00 */ CityLaserHolder *m_holder;
    /* 0x04 */ const CityLaserMode *m_mode;
    /* 0x08 */ s32 m_state;
    /* 0x0C */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x14 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x1C */ boost::shared_ptr<CharaColliBase> m_collider;
    /* 0x24 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_particle;
    /* 0x2C */ std::vector<boost::weak_ptr<CharaColliBase> > m_hits;
    /* 0x38 */ float m_timer;
    /* 0x3C */ u8 m_switchId;
};
SIZE_ASSERT(CityLaser, 0x40);

/* Deletes a laser (name inferred; see checked_delete below). */
inline void DeleteCityLaser(CityLaser *laser) {
    delete laser;
}

/* Retail keeps boost::checked_delete<CityLaser> out of line and ~CityLaser at its own place, behind
 * Update's instances; this specialization calls an inline helper, which gives retail's code and
 * order (as in EnergyCore.cpp and Rocket.cpp; see docs/research-notes.md). */
namespace boost {
template<> inline void checked_delete<CityLaser>(CityLaser *x) {
    DeleteCityLaser(x);
}
} // namespace boost

class CityLaserHolder : public Gadget {
  public:
    CityLaserHolder(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~CityLaserHolder();
    virtual void vf_0x10(float dt);
    virtual void vf_0x18(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11, with its laser (name inferred). */
    static void fn_800E091C(UnkPlacement_800C9CD0 *owner);

    /* Method names are inferred. */
    /* Copies the owner's parameters. */
    void fn_800E0590(UnkPlacement_800C9CD0 *owner);
    /* Creates a new laser. */
    void fn_800E05D8(UnkPlacement_800C9CD0 *owner);

    static const char *lbl_805E5130;

    /* 0x30 */ boost::shared_ptr<CityLaser> m_laser;
    /* 0x38 */ CityLaserParams m_params;
    /* 0x44 */ u32 pad_0x44; /* the class size is a multiple of 8 */
};
SIZE_ASSERT(CityLaserHolder, 0x48);

const char *CityLaserHolder::lbl_805E5130 = "CityLaserHolder";

CityLaser::CityLaser(CityLaserHolder *holder, UnkPlacement_800C9CD0 *owner)
    : m_holder(holder), m_mode(&lbl_804B8290[m_holder->m_params.mode]), m_state(0) {
    m_timer = 0.0f;
    m_collider.reset();
    m_hits.clear();
    m_hits.reserve(8);
    m_chara = fn_8015CD90(0x51, 4);
    fn_8040E970(&m_chara->m_rotation);
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9E60(owner, &m_switchId);
    m_model = fn_8015F800(1, "CITYLASER.BIN");
}

CityLaser::~CityLaser() {}

void CityLaser::fn_800E10AC(float dt) {
    switch (m_state) {
    case 0: {
        boost::shared_ptr<CharInfo> player = fn_800A8B74(fn_80074194(), lbl_805EE588).lock();
        if (player.get() != 0) {
            Vector3 offset = Subtract(&player->m_position, &m_chara->m_position);
            if (fn_8040CF50(AsVec3f(offset)) < m_holder->m_params.length) {
                fn_800E0C3C(1);
            }
        }
        break;
    }
    case 1:
        m_timer -= dt;
        if (m_timer < 0.0f) {
            if (m_holder->m_params.mode == 0) {
                fn_800E0C3C(2);
            } else {
                fn_800E0C3C(3);
            }
        }
        break;
    case 2: {
        boost::shared_ptr<_stMtnPlayWork> work = fn_801602B4(m_model.get(), 0).lock();
        if (work.get() != 0 && fn_80416F28(work.get(), 0, 3, 1) != 0) {
            fn_800E0C3C(3);
        }
        break;
    }
    case 3: {
        boost::shared_ptr<_stMtnPlayWork> work = fn_801602B4(m_model.get(), 1).lock();
        if (work.get() != 0) {
            if (fn_80416F28(work.get(), 0, 3, 1) != 0) {
                fn_800E0C3C(4);
            } else {
                UnkColliContacts_8001EE04 *contacts;
                if (m_collider.get() != 0) {
                    contacts = reinterpret_cast<UnkColliContacts_8001EE04 *>(
                        reinterpret_cast<u8 *>(m_collider.get()) + 0xC);
                    if (contacts != 0) {
                        boost::weak_ptr<CharaColliBase> *const &last = m_hits.end();
                        m_hits.erase(std::remove_if(m_hits.begin(), m_hits.end(), fn_800E19F0), last);
                        UnkDebugLine_80020A20 beam;
                        ((void *(*)(void *, const Vec3f &, const Vec3f *))fn_80020A20)(
                            &beam,
                            Vec3f(m_chara->m_position.x, lbl_805EE858 + m_chara->m_position.y,
                                  m_chara->m_position.z),
                            &m_chara->m_position);
                        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts));
                             it.m_node != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {
                            boost::shared_ptr<CharaColliBase> hit = fn_800587A0(it.m_node).lock();
                            if (hit.get() != 0) {
                                boost::weak_ptr<CharaColliBase> *known = m_hits.begin();
                                for (; known != m_hits.end(); ++known) {
                                    boost::shared_ptr<CharaColliBase> other = known->lock();
                                    if (other.get() != 0 && other == hit) {
                                        break;
                                    }
                                }
                                if (known == m_hits.end()) {
                                    m_hits.push_back(boost::weak_ptr<CharaColliBase>(hit));
                                    bool player = false;
                                    if (m_holder->m_params.mode == 1) {
                                        boost::shared_ptr<CharInfo> owner =
                                            fn_800C4568(fn_80021B08(), boost::weak_ptr<CharaColliBase>(hit)).lock();
                                        if (owner.get() != 0 && owner->fn_802380AC() == 1) {
                                            player = true;
                                        }
                                    }
                                    if (!player) {
                                        const Vector3 *center = reinterpret_cast<const Vector3 *>(hit->vf_0x14());
                                        Vector3 nearest = fn_8040FC3C(&beam, center);
                                        Vector3 push = Subtract(AsVec3f(*center), AsVec3f(nearest));
                                        if (fn_8040CF50(AsVec3f(push)) > lbl_805EE85C) {
                                            fn_8040CE74(&push);
                                            fn_8040CE38(AsVec3f(push), lbl_805EE85C);
                                        }
                                        fn_8040CFF8(&nearest, &push);
                                        fn_801DD0BC(AsVec3f(nearest), 1, 1.0f, m_mode->explosion);
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        break;
    }
    }
    m_model->fn_80162FB0(dt);
    if (m_particle.get() != 0) {
        fn_8016761C(m_particle.get(), dt);
    }
}

void CityLaser::fn_800E1050(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9E60(owner, &m_switchId);
    fn_800E0BEC();
    fn_800E0A84();
    m_model->fn_80162EF4();
}

void CityLaser::fn_800E0C3C(int state) {
    switch (m_state) {
    case 2:
        if (m_particle.get() != 0) {
            fn_80166F88(m_particle.get());
            m_particle.reset();
        }
        fn_80160670(m_model.get(), 0);
        m_model->fn_80162804();
        break;
    case 3:
        if (m_particle.get() != 0) {
            fn_80166F88(m_particle.get());
            m_particle.reset();
        }
        fn_80160670(m_model.get(), 1);
        m_model->fn_80162804();
        fn_800C78B0(fn_80021B08(), &m_collider);
        m_hits.clear();
        break;
    }

    switch (state) {
    case 1:
        m_timer = m_holder->m_params.timer;
        break;
    case 2: {
        m_model->fn_80162A68(0, 0);
        m_model->fn_80160C28(0);
        m_model->fn_80160B18(0);
        fn_800E0BEC();
        m_particle = fn_80166AF4();
        {
            UnkParticleAttach_80169D00 attach;
            attach.ctrl = m_particle;
            fn_8015FA78(m_model.get(), fn_80169D00, &attach);
            fn_80167010(m_particle.get(), -1);
        }
        fn_801D54F4(fn_80053164(), 0x7131, m_chara.get(), 0, 1);
        fn_801D54F4(fn_80053164(), 0x7132, m_chara.get(), 0, 1);
        break;
    }
    case 3: {
        m_model->fn_80162A68(1, 0);
        m_model->fn_80160C28(1);
        m_model->fn_80160B18(1);
        float halfLength = 0.5f * lbl_805EE860;
        Vector3 offset(0.0f, halfLength, 0.0f);
        Vector3 rotation(fn_8000AB90(90.0f), 0.0f, 0.0f);
        m_collider = fn_800C7A84(fn_80021B08(), m_chara, 0x40000, 15, 0, AsVec3f(offset),
                                 AsVec3f(rotation), halfLength, lbl_805EE864, 0);
        fn_801690D0(fn_800CB69C(), m_switchId, 1);
        Explode(m_chara->m_position);
        fn_800E0BEC();
        if (m_mode->particles) {
            m_particle = fn_80166AF4();
            UnkParticleAttach_80169D00 attach;
            attach.ctrl = m_particle;
            fn_8015FA78(m_model.get(), fn_80169D00, &attach);
            fn_80167010(m_particle.get(), -1);
        }
        fn_8000D664(fn_80009548(), 0, 0.3f, 1.24f, 10.0f);
        fn_801D54F4(fn_80053164(), 0x7133, m_chara.get(), 0, 1);
        fn_801D54F4(fn_80053164(), 0x7134, m_chara.get(), 0, 1);
        break;
    }
    }
    m_state = state;
}

void CityLaser::fn_800E0BEC() {
    Mtx34f matrix;

    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_chara->m_position);
    m_model->fn_801633DC(&matrix);
}

void CityLaser::fn_800E0A84() {
    fn_802E0E84(&m_chara->m_position, reinterpret_cast<const UnkColor_8040D2D8 *>(&lbl_805F06D8),
                m_holder->m_params.length);
    fn_802E0E84(&m_chara->m_position, &UnkColor_8040D2D8(0xC0, 0xFF, 0xFF, 0x00), 50.0f);
    {
        float halfLength = 0.5f * lbl_805EE860;
        Vector3 offset(0.0f, halfLength, 0.0f);
        Vector3 rotation(fn_8000AB90(90.0f), 0.0f, 0.0f);
        fn_802E0B7C(&AddVectors(m_chara->m_position, offset), &rotation,
                    &UnkColor_8040D2D8(0xC0, 0xFF, 0xFF, 0x00), 0, halfLength, lbl_805EE864);
    }
    {
        float halfTop = 0.5f * lbl_805EE858;
        Vector3 offset(0.0f, halfTop, 0.0f);
        Vector3 rotation(fn_8000AB90(90.0f), 0.0f, 0.0f);
        fn_802E0B7C(&AddVectors(m_chara->m_position, offset), &rotation,
                    &UnkColor_8040D2D8(0x80, 0x00, 0x00, 0xFF), 0, halfTop, lbl_805EE85C);
    }
}

CityLaserHolder::CityLaserHolder(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = lbl_805E5130;
    fn_800E0590(owner);
}

CityLaserHolder::~CityLaserHolder() {}

extern "C" void fn_800E0984(void) {
    fn_8006B474("CITYLASER.BIN", 1);
}

extern "C" void fn_800E0980(void) {}

void CityLaserHolder::fn_800E091C(UnkPlacement_800C9CD0 *owner) {
    CityLaserHolder *holder = new CityLaserHolder(fn_801EB304(fn_8001C4F8(), 11), owner);
    holder->fn_800E05D8(owner);
}

void CityLaserHolder::vf_0x10(float dt) {
    if (m_laser.get() != 0) {
        m_laser->fn_800E10AC(dt);
        if (m_laser->m_state == 4) {
            fn_8015A794(this);
            m_flags |= 1;
        }
    }
}

void CityLaserHolder::vf_0x18(UnkPlacement_800C9CD0 *owner) {
    CityLaserParams previous = m_params;
    fn_800E0590(owner);
    if (previous.mode != m_params.mode) {
        fn_800E05D8(owner);
    }
    if (m_laser.get() != 0) {
        m_laser->fn_800E1050(owner);
    }
}

// fn_800E05D8: create laser
void CityLaserHolder::fn_800E05D8(UnkPlacement_800C9CD0 *owner) {
    m_laser = boost::shared_ptr<CityLaser>(new CityLaser(this, owner));
}

void CityLaserHolder::fn_800E0590(UnkPlacement_800C9CD0 *owner) {
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_params.length = 10.0f * m_params.length;
}

static GadgetParamDesc lbl_80524000[] = {
    {1, "0:NORMAL 1:RENDITION", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {4, "RANGE_LENGTH (m)", 0, 0, 0, 20.0f, 0.1f, 200.0f, fn_800CBC20, 0},
    {4, "TIMER (sec)", 0, 0, 0, 2.0f, 0.0f, 20.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_805240A0 = {
    "CityLaser", fn_800E0984, fn_800E0980, CityLaserHolder::fn_800E091C, 0, 0, 0x3EA, 1, 0, 10,
    lbl_80524000,
};

#include <vector_impl>
