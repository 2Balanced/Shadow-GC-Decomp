/* Tornado (class name from RTTI): the TORNADO gadget, a whirlwind (TORNADO.BIN, motion
 * "TornadoMtn") with a cylinder of "CYLINDER_R" by "CYLINDER_Y". It registers a TornadoCharInfo with
 * the character list under its number, so that TORNADO_COLLI gadgets (Game/TornadoCollision.cpp) can
 * hand it the players that touch them. Each player it takes gets a TornadoTowing task, which carries
 * the player to the edge of the cylinder, round it and up at "TURN_SPEED" and "UP_SPEED" (turning
 * left or right as "TURN" says), then launches it at "LAUNCH_X"/"LAUNCH_Y" degrees and
 * "LAUNCH_SPEED", without control for "NO_CONTROL" seconds. The model always faces the camera.
 * File name from the class. Names marked "(name inferred)" are not original. Definitions are in
 * reverse address order (deferred inlining emits functions last-defined first).
 *
 * Matching since wave 48. What placed it: pi read as a const (Game/MathConstants.h rather than
 * Game/GadgetUtil.h), which orders the constant loads of DrawRange and ReadPlacement; the vector of
 * towing tasks through Game/PtrVector.h with PTRVECTOR_ERASE (vector<void *>'s erase, a template
 * member, comes out at the end of the unit); the command constructors inline under
 * CHARCOMMAND_TORNADO (Game/CharCommand.h); and the character list's accessor as an inline function
 * with its pointer a class static defined after it (the order of the .sbss guard and pointer). */
#define MSL_ALGORITHM_COPY
#define MSL_ALGORITHM_FIND
#define PTRVECTOR_ERASE
#define CHARCOMMAND_TORNADO
#include <algorithm>
#include <cmath>

#include "Game/CharCommand.h"
#include "Game/CharInfo.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharCommands.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetSound.h"
#include "Game/MathConstants.h"
#include "Game/GeometryLine.h"
#include "Game/Player.h"
#include "Game/PtrVector.h"
#include "Game/Task.h"
#include "Game/Tornado.h"
#include "Game/Vector3.h"
#include "Game/Vibration.h"
#include "Game/FileQueue.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

/* Four colour bytes built by an out-of-line constructor (see ElecBarrier.cpp). */
struct UnkColor_8040D2D8 {
    UnkColor_8040D2D8(u8 r, u8 g, u8 b, u8 a);

    /* 0x0 */ u8 r;
    /* 0x1 */ u8 g;
    /* 0x2 */ u8 b;
    /* 0x3 */ u8 a;
};

/* The character list (class name unknown; see CommonBomb.cpp, which defines its functions). */
class UnkCharManager_800DDF20 {
  public:
    UnkCharManager_800DDF20();
    ~UnkCharManager_800DDF20();

    /* 0x0000 */ u8 m_entries[0x2080];
};

class UnkCameraManager_80009548;

/* Where the character list's accessor keeps the list (name invented). */
struct UnkCharManagerHolder {
    static UnkCharManager_800DDF20 *s_instance;
};

extern "C" UnkCharManager_800DDF20 *fn_800DDF20(void);


extern "C" {
/* Scales a vector in place (see GadgetUtil.h). */
void fn_8040CE38(Vec3f *vector, float scale);
/* Loads a gadget model, and model helpers (see GoalRing.cpp). */
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
void fn_801607A8(GadgetModelInfo *model, const char *nodeName);
void fn_801609F8(GadgetModelInfo *model, const char *nodeName);
/* Adds and removes a character of the character list (see BKTank.cpp). */
void fn_801DCD8C(UnkCharManager_800DDF20 *manager, const boost::shared_ptr<CharInfo> &info);
void fn_801DCCF4(UnkCharManager_800DDF20 *manager, const boost::shared_ptr<CharInfo> &info);
/* Starts the looping sound soundId at charInfo's position for owner (see CandleStick.cpp). */
UnkSoundHandle_801D3DC8 fn_801D3E58(int soundId, GadgetCharInfo *charInfo, void *owner);
/* The camera manager, the position of a camera, and the camera shake (behaviour inferred). */
UnkCameraManager_80009548 *fn_80009548(void);
const Vector3 *fn_80010244(UnkCameraManager_80009548 *manager, int index);
void fn_8000D664(UnkCameraManager_80009548 *manager, int arg1, float arg2, float arg3, float arg4);
void fn_8000D534(UnkCameraManager_80009548 *manager, int arg1);
/* Starts a controller vibration and stops one (see GunLift.cpp). */
boost::weak_ptr<Vibration::RequestHandle> fn_8034DEE4(int pattern, int arg1);
void fn_8034DB60(boost::weak_ptr<Vibration::RequestHandle> *handle);
/* The pitch and yaw of a direction (see CameraModeMtnViewer.cpp). */
void fn_8003B9E8(const Vector3 *direction, float *pitch, float *yaw);
/* Vector helpers: a - b, a + b, the length, normalising in place and by value, turning about the
 * horizontal and vertical axes, scaling in place, += and the cross product. */
Vector3 fn_8040CDD0(const Vector3 *a, const Vector3 *b);
float fn_8040CE74(Vector3 *v);
Vector3 fn_8040CEE8(const Vector3 *v);
Vector3 fn_8040D118(const Vector3 *v, float angle);
Vector3 fn_8040D0AC(const Vector3 *v, float angle);
void fn_8040CFF8(Vector3 *vector, const Vector3 *value);
Vector3 fn_8040CFB8(const Vector3 &a, const Vector3 &b);
/* Draws a debug cylinder and a debug line (see ArkLaser.cpp). */
void fn_802E0C60(const Vec3f *center, const Vector3 &rotation, int axis, float halfHeight, float radius);
void fn_802E0AA0(const Sonicteam::System::Geometry::Line *line, const UnkColor_8040D2D8 *color, float width);
}

namespace std {
/* <cmath>'s float asin (the stand-in leaves it out). */
inline float asinf(float x) {
    return (float)::asin((double)x);
}

inline float asin(float x) {
    return asinf(x);
}
} // namespace std

/* a - b by value (fn_8040CD74 called as returning its result; see Game/AttackObject.cpp). */
inline Vector3 operator-(const Vector3 &a, const Vector3 &b) {
    return ((Vector3 (*)(const Vector3 *, const Vector3 *))fn_8040CD74)(&a, &b);
}

/* vector * scale by value, written out where retail calls fn_8040CDA8 itself (see Vector3.h). */
#define SCALED(vector, scale) (((Vector3 (*)(const Vector3 &, float))fn_8040CDA8)(vector, scale))

/* vector += value (name inferred; as in Game/CameraModeMtnViewer.cpp). */
inline void AddVector(Vector3 &vector, const Vector3 &value) {
    fn_8040CFF8(&vector, &value);
}

/* Degrees to radians (name inferred; as in Coaster.cpp). */
inline float fn_8000AB90(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* The parameters the owner supplies (names from the parameter table), converted when read. */
struct TornadoParams {
    /* 0x00 */ u32 turn;       /* TURN 0:L 1:R */
    /* 0x04 */ float turnSpeed; /* TURN_SPEED, times 10 */
    /* 0x08 */ float upSpeed;   /* UP_SPEED, times 10 */
    /* 0x0C */ float radius;    /* CYLINDER_R, times 10 */
    /* 0x10 */ float halfHeight; /* CYLINDER_Y, times 10, halved */
    /* 0x14 */ float offsetY;   /* CYLINDER_OFFSET_Y, times 10 */
    /* 0x18 */ float launchX;   /* LAUNCH_X, in radians */
    /* 0x1C */ float launchY;   /* LAUNCH_Y, in radians */
    /* 0x20 */ float launchSpeed; /* LAUNCH_SPEED, times 10 */
    /* 0x24 */ float noControl; /* NO_CONTROL, seconds */
};

class TornadoTowing;

class Tornado : public Gadget {
  public:
    Tornado(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~Tornado();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Method names are inferred. */
    /* Copies the owner's position, number and parameters. */
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    /* Places the model facing the camera. */
    void RebuildTransform();
    /* Takes chara unless it is already being carried; whether it did. */
    bool Add(boost::shared_ptr<CharInfo> chara);
    /* Forgets a towing task. */
    void Remove(TornadoTowing *towing);
    /* Draws the cylinder and the launch direction. */
    void DrawRange();

    static const char *s_taskName;

    /* Member names are inferred. */
    /* 0x30 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x38 */ boost::shared_ptr<TornadoCharInfo> m_chara;
    /* 0x40 */ std::vector<TornadoTowing *> m_towings;
    /* 0x4C */ TornadoParams m_params;
    /* 0x74 */ u8 m_number;
    /* 0x78 */ UnkSoundHandle_801D3DC8 m_sound;
    /* 0x94 */ u32 pad_0x94; /* the class size is a multiple of 8 */
};
SIZE_ASSERT(Tornado, 0x98);

/* TornadoTowing (class name from RTTI): carries one player round the tornado and launches it (member
 * names inferred). */
class TornadoTowing : public Task {
  public:
    TornadoTowing(Task *parent, Tornado *tornado, boost::shared_ptr<CharInfo> chara);
    virtual ~TornadoTowing();
    virtual void Tick(float dt);

    /* Method names are inferred. */
    /* Moves the player towards the cylinder; whether it got there. */
    bool Approach(boost::shared_ptr<CharInfo> chara, float dt);
    /* Moves the player round the cylinder and up; whether it reached the top. */
    bool fn_800DE914(boost::shared_ptr<CharInfo> chara, float dt);
    /* Moves the player round the top towards the axis; whether it got there. */
    bool fn_800DE7B0(boost::shared_ptr<CharInfo> chara, float dt);
    /* Launches the player. */
    void Launch(boost::shared_ptr<CharInfo> chara);

    static const char *s_taskName;

    /* 0x28 */ Tornado *m_tornado;
    /* 0x2C */ s32 m_state; /* 1 approaching, 2 circling, 3 rising, 4 launched */
    /* 0x30 */ boost::weak_ptr<CharInfo> m_chara;
    /* 0x38 */ Vector3 m_position;
    /* 0x44 */ Vector3 m_goal;
    /* 0x50 */ Vector3 m_direction;
    /* 0x5C */ Vector3 m_top;
    /* 0x68 */ u32 field_0x68;
    /* 0x6C */ boost::weak_ptr<Vibration::RequestHandle> m_vibration;
    /* 0x74 */ u32 pad_0x74;
};
SIZE_ASSERT(TornadoTowing, 0x78);

/* An inline call that keeps the character list's accessor out of line (deferred inlining is one
 * level deep), as the game has it. */
inline void CharManagerNop() {}

const char *TornadoTowing::s_taskName = "TornadoTowing";

const char *Tornado::s_taskName = "Tornado";

TornadoCharInfo::~TornadoCharInfo() {}

bool TornadoCharInfo::Catch(int id, boost::shared_ptr<CharInfo> info) {
    if (id == m_tornado->m_number) {
        m_tornado->Add(info);
        return true;
    }
    return false;
}

TornadoTowing::TornadoTowing(Task *parent, Tornado *tornado, boost::shared_ptr<CharInfo> chara)
    : Task(parent), m_tornado(tornado), m_state(0), m_chara(chara) {
    m_name = s_taskName;
    chara->PushCommand(new Player::IgnoreInputCommand(2, 0));
    chara->PushCommand(new Player::StreamCommand(true, 4));
    chara->PushCommand(new Player::InvincibleCommand(true, 4));
    m_position = AsVector3(chara->m_position);
    Vector3 self = m_position;
    Vector3 center = AsVector3(m_tornado->m_chara->m_position);
    self.y = 0.0f;
    center.y = 0.0f;
    Vector3 offset = center - self;
    float distance = fn_8040CF50(AsVec3f(offset));
    if (distance > m_tornado->m_params.radius) {
        float angle = std::asin(m_tornado->m_params.radius / distance);
        float cosine = std::cos(angle);
        distance = cosine * distance;
        Vector3 direction = fn_8040CEE8(&offset);
        if (m_tornado->m_params.turn != 0) {
            direction = fn_8040D0AC(&direction, angle);
        } else {
            direction = fn_8040D0AC(&direction, -angle);
        }
        direction = SCALED(direction, distance);
        m_goal = fn_8040CDD0(&m_position, &direction);
        m_goal.y = m_tornado->m_chara->m_position.y - m_tornado->m_params.halfHeight;
    } else if (0.0f != distance) {
        Vector3 side = m_tornado->m_params.turn != 0 ? fn_8040CFB8(Vector3(0.0f, 1.0f, 0.0f), offset)
                                                      : fn_8040CFB8(offset, Vector3(0.0f, 1.0f, 0.0f));
        fn_8040CE74(&side);
        fn_8040CE38(AsVec3f(side), m_tornado->m_params.radius);
        m_goal = fn_8040CDD0(&side, &AsVector3(m_tornado->m_chara->m_position));
        m_goal.y = m_tornado->m_chara->m_position.y - m_tornado->m_params.halfHeight;
    } else {
        Vector3 side = SCALED(Vector3(0.0f, 0.0f, 1.0f), m_tornado->m_params.radius);
        m_goal = fn_8040CDD0(&side, &AsVector3(m_tornado->m_chara->m_position));
        m_goal.y = m_tornado->m_chara->m_position.y - m_tornado->m_params.halfHeight;
    }
    m_direction = m_goal - m_position;
    fn_8040CE74(&m_direction);
    fn_8000D664(fn_80009548(), 0, -1.0f, 12.0f, 10.0f);
    if (chara->vf_0x24()) {
        m_vibration = fn_8034DEE4(7, -2);
    }
    m_state = 1;
}

TornadoTowing::~TornadoTowing() {
    if (m_state != 4) {
        boost::shared_ptr<CharInfo> chara = m_chara.lock();
        if (chara.get() != 0) {
            chara->PushCommand(new Player::IgnoreInputCommand(3, 0));
            chara->PushCommand(new Player::InvincibleCommand(false, 4));
        }
    }
    fn_8000D534(fn_80009548(), 0);
    fn_8034DB60(&m_vibration);
    m_tornado->Remove(this);
}

void TornadoTowing::Tick(float dt) {
    boost::shared_ptr<CharInfo> chara = m_chara.lock();
    if (chara.get() != 0) {
        switch (m_state) {
        case 1:
            if (Approach(chara, dt)) {
                m_state = 2;
            }
            break;
        case 2:
            if (fn_800DE914(chara, dt)) {
                m_state = 3;
            }
            break;
        case 3:
            if (fn_800DE7B0(chara, dt)) {
                Launch(chara);
                m_state = 4;
                m_flags |= 1;
            }
            break;
        }
    } else {
        m_flags |= 1;
    }
}

bool TornadoTowing::Approach(boost::shared_ptr<CharInfo> chara, float dt) {
    bool done = false;
    Vector3 offset = m_goal - m_position;
    float step = m_tornado->m_params.turnSpeed * dt;
    if (fn_8040CF50(AsVec3f(offset)) <= step) {
        step = fn_8040CF50(AsVec3f(offset));
        done = true;
    }
    AddVector(m_position, m_direction * step);
    chara->PushCommand(new SetPositionCommand(*AsVec3f(m_position), 4));
    return done;
}

// fn_800DE914: circle
bool TornadoTowing::fn_800DE914(boost::shared_ptr<CharInfo> chara, float dt) {
    bool done = false;
    float angle = dt * (m_tornado->m_params.turnSpeed / m_tornado->m_params.radius);
    Vector3 offset = m_position - AsVector3(m_tornado->m_chara->m_position);
    offset.y = 0.0f;
    if (m_tornado->m_params.turn == 0) {
        offset = fn_8040D0AC(&offset, angle);
    } else {
        offset = fn_8040D0AC(&offset, -angle);
    }
    AddVector(offset, reinterpret_cast<const Vector3 &>(m_tornado->m_chara->m_position));
    offset.y = m_position.y + m_tornado->m_params.upSpeed * dt;
    float top = m_tornado->m_params.halfHeight + m_tornado->m_chara->m_position.y;
    if (offset.y > top) {
        offset.y = top;
        m_top = AsVector3(m_tornado->m_chara->m_position);
        done = true;
        m_top.y += m_tornado->m_params.halfHeight;
    }
    m_position = offset;
    chara->PushCommand(new SetPositionCommand(*AsVec3f(m_position), 4));
    return done;
}

// fn_800DE7B0: rise
bool TornadoTowing::fn_800DE7B0(boost::shared_ptr<CharInfo> chara, float dt) {
    float step = m_tornado->m_params.turnSpeed * dt;
    float rise = m_tornado->m_params.upSpeed * dt;
    Vector3 offset = m_position - m_top;
    offset.y = 0.0f;
    float radius = fn_8040CF50(AsVec3f(offset)) - rise;
    if (radius <= step) {
        return true;
    }
    float angle = step / m_tornado->m_params.radius;
    fn_8040CE74(&offset);
    if (m_tornado->m_params.turn == 0) {
        offset = fn_8040D0AC(&offset, angle);
    } else {
        offset = fn_8040D0AC(&offset, -angle);
    }
    fn_8040CE38(AsVec3f(offset), radius);
    m_position = fn_8040CDD0(&m_top, &offset);
    chara->PushCommand(new SetPositionCommand(*AsVec3f(m_position), 4));
    return false;
}

void TornadoTowing::Launch(boost::shared_ptr<CharInfo> chara) {
    chara->PushCommand(new Player::IgnoreInputCommand(3, 0));
    chara->PushCommand(new Player::InvincibleCommand(false, 4));
    chara->PushCommand(new Player::IgnoreInputCommand(0, m_tornado->m_params.noControl));
    chara->PushCommand(new ClrVelocityCommand(4));
    chara->PushCommand(new SetPositionCommand(*AsVec3f(m_top), 4));
    chara->PushCommand(new SetAngleCommand(Vec3f(0.0f, m_tornado->m_params.launchY - lbl_805FAD38, 0.0f), 2, 4));
    Vector3 velocity(0.0f, 0.0f, 1.0f);
    velocity = fn_8040D118(&velocity, m_tornado->m_params.launchX);
    velocity = fn_8040D0AC(&velocity, m_tornado->m_params.launchY);
    fn_8040CE38(AsVec3f(velocity), m_tornado->m_params.launchSpeed);
    chara->PushCommand(new SetVelocityCommand(*AsVec3f(velocity), 4));
    chara->PushCommand(new Player::StreamCommand(false, 4));
}

extern "C" void fn_800DE434(void) {
    fn_8006B474("TORNADO.BIN", 1);
}

extern "C" void fn_800DE430(void) {}

void Tornado::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new Tornado(fn_801EB304(fn_8001C4F8(), 11), owner);
}

Tornado::Tornado(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = s_taskName;
    m_towings.clear();
    m_towings.reserve(2);
    m_chara = boost::shared_ptr<TornadoCharInfo>(new TornadoCharInfo(this));
    m_chara->SetGroup(4);
    fn_801DCD8C(fn_800DDF20(), boost::shared_ptr<CharInfo>(m_chara));
    ReadPlacement(owner);
    m_model = fn_8015F800(1, "TORNADO.BIN");
    m_model->fn_80162A68(0, 0);
    m_model->fn_80160BA0("TornadoMtn");
    fn_801607A8(m_model.get(), "TornadoMtn");
    m_model->fn_8015FF60();
    fn_801609F8(m_model.get(), "TornadoMtn");
    RebuildTransform();
    m_sound = fn_801D3E58(0x732E, m_chara.get(), this);
}

/* The character list (an inline function: Game/Tornado.cpp has the game's copy, which other units
 * call as fn_800DDF20). */
extern "C" inline UnkCharManager_800DDF20 *fn_800DDF20(void) {
    CharManagerNop();
    if (UnkCharManagerHolder::s_instance == 0) {
        static UnkCharManager_800DDF20 s_manager;
        UnkCharManagerHolder::s_instance = &s_manager;
    }
    return UnkCharManagerHolder::s_instance;
}

UnkCharManager_800DDF20 *UnkCharManagerHolder::s_instance;

Tornado::~Tornado() {
    m_sound.fn_801D455C();
    fn_801DCCF4(fn_800DDF20(), boost::shared_ptr<CharInfo>(m_chara));
}

void Tornado::Behave(float dt) {
    RebuildTransform();
    if (m_model.get() != 0) {
        m_model->fn_80162FB0(dt);
    }
}

void Tornado::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    ReadPlacement(owner);
    RebuildTransform();
    DrawRange();
    if (m_model.get() != 0) {
        m_model->fn_80162EF4();
    }
}

bool Tornado::Add(boost::shared_ptr<CharInfo> chara) {
    for (TornadoTowing **it = m_towings.begin(); it != m_towings.end(); ++it) {
        boost::shared_ptr<CharInfo> other = (*it)->m_chara.lock();
        if (other == chara) {
            return false;
        }
    }
    m_towings.push_back(new TornadoTowing(this, this, chara));
    return true;
}

void Tornado::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9E60(owner, &m_number);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_params.turnSpeed = 10.0f * m_params.turnSpeed;
    m_params.upSpeed = 10.0f * m_params.upSpeed;
    m_params.radius = 10.0f * m_params.radius;
    m_params.halfHeight = 0.5f * (10.0f * m_params.halfHeight);
    m_params.offsetY = 10.0f * m_params.offsetY;
    m_params.launchX = fn_8000AB90(m_params.launchX);
    m_params.launchY = fn_8000AB90(m_params.launchY);
    m_params.launchSpeed = 10.0f * m_params.launchSpeed;
    m_chara->m_position.y += m_params.offsetY;
}

void Tornado::RebuildTransform() {
    if (m_model.get() != 0) {
        Mtx34f matrix;
        Vector3 position = AsVector3(m_chara->m_position);
        position.y -= m_params.offsetY;
        const Vector3 *camera = fn_80010244(fn_80009548(), 0);
        Vector3 toCamera = *camera - position;
        Vector3 angles(0.0f, 0.0f, 0.0f);
        toCamera.y = 0.0f;
        fn_8040CE74(&toCamera);
        fn_8003B9E8(&toCamera, &angles.x, &angles.y);
        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, AsVec3f(position));
        fn_8040B848(&matrix, angles.y + lbl_805FAD38);
        m_model->fn_801633DC(&matrix);
    }
}

void Tornado::Remove(TornadoTowing *towing) {
    TornadoTowing **it = std::find(m_towings.begin(), m_towings.end(), towing);
    if (it != m_towings.end()) {
        m_towings.erase(it);
    }
}

void Tornado::DrawRange() {
    fn_802E0C60(&m_chara->m_position, Vector3(90.0f * (lbl_805FAD38 / 180.0f), 0.0f, 0.0f), 0,
                m_params.halfHeight, m_params.radius);
    Sonicteam::System::Geometry::Line line;
    Vector3 direction(0.0f, 0.0f, 1.0f);
    AsVector3(line.m_start) = AsVector3(m_chara->m_position);
    line.m_start.y += m_params.halfHeight;
    direction = fn_8040D118(&direction, m_params.launchX);
    direction = fn_8040D0AC(&direction, m_params.launchY);
    fn_8040CE38(AsVec3f(direction), 0.1f * m_params.launchSpeed);
    AsVector3(line.m_end) = fn_8040CDD0(&AsVector3(line.m_start), &direction);
    fn_802E0AA0(&line, &UnkColor_8040D2D8(0xFF, 0xFF, 0x00, 0x00), 5.0f);
}

static GadgetParamDesc lbl_80523C50[] = {
    {2, "TURN 0:L 1:R", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {4, "TURN_SPEED m/s", 0, 0, 0, 50.0f, 0.1f, 65536.0f, fn_800CBC20, 0},
    {4, "UP_SPEED m/s", 0, 0, 0, 20.0f, 0.1f, 65536.0f, fn_800CBC20, 0},
    {4, "CYLINDER_R m", 0, 0, 0, 20.0f, 1.0f, 65536.0f, fn_800CBC20, 0},
    {4, "CYLINDER_Y m", 0, 0, 0, 40.0f, 1.0f, 65536.0f, fn_800CBC20, 0},
    {4, "CYLINDER_OFFSET_Y m", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_800CBC20, 0},
    {4, "LAUNCH_X deg", 0, 0, 0, -30.0f, -180.0f, 180.0f, fn_800CBC20, 0},
    {4, "LAUNCH_Y deg", 0, 0, 0, 0.0f, -180.0f, 180.0f, fn_800CBC20, 0},
    {4, "LAUNCH_SPEED m/s", 0, 0, 0, 100.0f, 0.1f, 65536.0f, fn_800CBC20, 0},
    {4, "NO_CONTROL sec", 0, 0, 0, 3.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_80523E08 = {
    "TORNADO", fn_800DE434, fn_800DE430, Tornado::Instantiate, 0, 0, 0x834, 1, 0, 10, lbl_80523C50,
};
