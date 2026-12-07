/* Balloon (classes Balloon::Balloon and Balloon::VacuumBalloon from RTTI): the BALLOON gadget, a
 * balloon (model 0xC2) that holds an item (the "item" parameter: Ring5, Ring10, Ring20, Barrier,
 * Heatbarrier, Magnetbarrier, Unbeaten or Blank). By its "type" it floats along the X/Y/Z offset
 * once over "sec" seconds (straight), back and forth along it (roundtrip), or round a circle of
 * "radius" (circle). A character that touches or attacks it receives the item; a vacuum pulls it
 * in as a VacuumBalloon, which shrinks as it comes and hands the item to the vacuum's owner. File
 * name inferred from the namespace. Names marked "(name inferred)" are not original. Definitions
 * are in reverse address order (deferred inlining emits functions last-defined first). */

/* Keeps the dead copy of bad_alloc's vtable in .data, as retail has it (see <new>). */
#define MSL_NEW_INLINE_BAD_ALLOC

#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Effect/System/EffectElement.h"
#include "Game/CharCommand.h"
#include "Game/CharCommandUnit.h"
#include "Game/CharInfo.h"
#include "Game/CharaColliAttack.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetCollision.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetUtil.h"
#include "Game/VacuumObject.h"
#include "Game/Vector3.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

/* The orphan RTTI base lists that start this unit's .data (see docs/matching-gadgets.md). */
#include "Game/TNumEdit.h"
/* After TNumEdit.h: the order of the casts sets the order of the RTTI base lists in .data. */
#include "Game/CharaColliBaseCharInfo.h"

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;

/* boost/shared_ptr.hpp only declares shared_ptr::reset, which the game has out of line (boost
 * 1.32's definition; as in BossCtrl.cpp). This unit has the first copy of the model's. */
namespace boost {
template <> inline void shared_ptr<GadgetModelInfo>::reset() {
    this_type().swap(*this);
}
} // namespace boost

/* Target (class name from RTTI): a point other objects can aim at (see Spring.cpp). */
class Target {
  public:
    /* Moves the target to position (name inferred). */
    void fn_800CCE38(const Vec3f *position);
};

/* The float overload of std::cos, out of line in the game (as in Game/BAMine.cpp). */
namespace std {
float cos(float x);
} // namespace std

/* Degrees to radians (out of line in the game; see ArkLaser.cpp). */
float fn_8000AB90(float degrees);

/* fn_8040CD74 called as returning a - b by value (it stores the result through its first
 * argument; see ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

extern "C" {
/* Gives the character info a command handler unless it has one (behaviour inferred). */
void fn_8015CF7C(GadgetCharInfo *charInfo);
/* The attack collision of a model node (behaviour inferred). */
boost::weak_ptr<CharaColliAttack> fn_80161334(GadgetModelInfo *model, const char *nodeName);
/* Creates a target for owner, and removes a gadget's target (behaviour inferred; the flags are
 * unknown). */
boost::shared_ptr<Target> fn_801E7128(const boost::weak_ptr<CharInfo> &owner, int flags);
void fn_801E7108(boost::shared_ptr<Target> *target);
/* Gives target the item id (behaviour inferred; see SetItem.cpp). */
void fn_8015F6EC(boost::shared_ptr<CharInfo> target, int id, int arg2, int arg3);
/* Launches effect id at position (behaviour inferred). */
boost::weak_ptr<Effect::System::EffectElement> fn_8015D794(const Vec3f *position, int id);
/* Calls callback for each character the collision detected (behaviour inferred). */
void fn_8015AA84(ColliDetectArgs &args, void (*callback)(boost::shared_ptr<CharInfo> hit, void *user),
                 void *user);
/* The character that pulls a vacuum object in (behaviour inferred). */
boost::weak_ptr<CharInfo> fn_80238058(VacuumObject *object);
/* Clamps value to [low, high] (behaviour inferred; see CameraModeGeneral.cpp). */
const float &fn_80070460(const float &value, const float &low, const float &high);
/* Marks the gadget finished (behaviour inferred). */
void fn_8015A794(Gadget *gadget);
/* Draws a debug cylinder (behaviour inferred; see BalloonGenerator.cpp). */
void fn_802E0C60(const Vec3f *position, const Vec3f *rotation, int arg2, float halfHeight,
                 float radius);
/* Vector helpers (behaviour from their bodies): a + b, |v|, v normalised, v += value. */
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);
float fn_8040CF50(const Vec3f *v);
Vec3f fn_8040CEE8(const Vec3f *v);
void fn_8040CFF8(Vec3f *result, const Vec3f *value);
}

namespace Balloon {

/* What the hit functions pass to GiveItem (name inferred; as in SetItem.cpp). */
struct UnkBalloonHitContext_800E67B0 {
    UnkBalloonHitContext_800E67B0() : m_item(0), m_given(false) {}

    /* 0x00 */ Vector3 m_position;
    /* 0x0C */ int m_item;
    /* 0x10 */ bool m_given;
};

/* The balloon's model while a vacuum pulls it in (class name from RTTI; names inferred). */
class VacuumBalloon : public VacuumObject {
  public:
    VacuumBalloon(VacuumCommand &command, boost::shared_ptr<GadgetModelInfo> model, int item);
    virtual ~VacuumBalloon();
    virtual void Tick(float dt);
    virtual void fn_80238180();

    /* Starts a VacuumBalloon for the model and item at position and rotation, and a task for it
     * (name inferred). */
    static void fn_800E63E8(VacuumCommand &command, boost::shared_ptr<GadgetModelInfo> model, int item,
                      const Vec3f &position, const Vec3f &rotation);

    /* 0x08 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x10 */ int m_item;
};

/* The parameters the owner supplies (names from the parameter table). */
struct BalloonParams {
    /* 0x00 */ s32 type; /* 0 straight, 1 roundtrip, 2 circle */
    /* 0x04 */ s32 item;
    /* 0x08 */ float sec;
    /* 0x0C */ float radius;
    /* 0x10 */ float x;
    /* 0x14 */ float y;
    /* 0x18 */ float z;
};
SIZE_ASSERT(BalloonParams, 0x1C);

class Balloon : public Gadget {
  public:
    Balloon(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~Balloon();
    virtual void vf_0x10(float dt);
    virtual void vf_0x18(UnkPlacement_800C9CD0 *owner);

    /* Creates the balloon under task layer 11 (name inferred). */
    static void fn_800E6A6C(UnkPlacement_800C9CD0 *owner);

    /* Method names are inferred. */
    /* The command unit's callback: a vacuum pulls the balloon in. */
    void fn_800E6AF0(CharCommand &command);
    /* Places the model at the character info's translation, turned about the Y axis, and the
     * target with it. */
    void fn_800E6BE8();
    /* Copies the owner's position, rotation and parameters. */
    void fn_800E6C68(UnkPlacement_800C9CD0 *owner);
    /* The attack callback of the model's collision. */
    void fn_800E6CC8(AttackCallbackParam &param);
    /* The model collision's callback. */
    void fn_800E6E7C(ColliDetectArgs &args);

    static const char *lbl_805E5228;

    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x40 */ boost::shared_ptr<Target> m_target;
    /* 0x48 */ BalloonParams m_params;
    /* 0x64 */ s32 m_state; /* 0 start, 1 straight, 2 roundtrip, 3 circle, 4 done */
    /* 0x68 */ Vector3 m_velocity;
    /* 0x74 */ float m_time;
    /* 0x78 */ float m_angularSpeed; /* degrees a second */
    /* 0x7C */ u32 pad_0x7C;           /* the class size is a multiple of 8 */
};

} // namespace Balloon

SIZE_ASSERT(Balloon::UnkBalloonHitContext_800E67B0, 0x14);
SIZE_ASSERT(Balloon::VacuumBalloon, 0x14);
SIZE_ASSERT(Balloon::Balloon, 0x80);

/* How small the balloon gets as a vacuum pulls it in (name inferred). */
static const float lbl_805EE89C = lbl_805F72B0 / 15.0f;

namespace Balloon {

const char *Balloon::lbl_805E5228 = "Balloon";

/* Gives hit the context's item unless it was already given (name inferred; as in SetItem.cpp). */
static void fn_800E8438(boost::shared_ptr<CharInfo> hit, void *user) {
    UnkBalloonHitContext_800E67B0 *context = static_cast<UnkBalloonHitContext_800E67B0 *>(user);

    if (!context->m_given) {
        static const int s_items[8] = {0, 0, 0, 1, 2, 3, 4, 9};
        int count = 1;

        if (context->m_item == 0) {
            count = 5;
        } else if (context->m_item == 1) {
            count = 10;
        } else if (context->m_item == 2) {
            count = 20;
        }
        fn_8015F6EC(hit, s_items[context->m_item], count, 1);
        fn_8015D794(AsVec3f(context->m_position), 0xA9);
        fn_801D560C(fn_80053164(), 0xE01D, 0, 0);
        context->m_given = true;
    }
}

Balloon::Balloon(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = lbl_805E5228;
    m_chara = fn_8015CD90(8, 4);
    fn_8015CF7C(m_chara.get());
    fn_800729B0(&m_chara->m_commandUnit->m_callback,
                &(const CharCommandCallback &)CharCommandCallback(
                    boost::bind(&Balloon::fn_800E6AF0, this, _1)));
    m_model = fn_8015F9D8(0, 0xC2);
    m_model->fn_80162A68(0, 0);
    m_model->fn_80161F08("col", m_chara);
    fn_800D0B64(m_model->field_0x4, boost::bind(&Balloon::fn_800E6E7C, this, _1));
    boost::weak_ptr<CharaColliAttack> attack = fn_80161334(m_model.get(), "col");
    if (boost::shared_ptr<CharaColliAttack> collision = attack.lock()) {
        collision->field_0x54 = 0;
        collision->field_0x55 = 1;
        collision->m_attackCallback = AttackCallback(boost::bind(&Balloon::fn_800E6CC8, this, _1));
    }
    m_target = fn_801E7128(m_chara, 0x880);
    fn_800E6C68(m_owner);
    fn_800E6BE8();
    m_state = 0;
}

Balloon::~Balloon() {
    fn_801E7108(&m_target);
}

void Balloon::vf_0x10(float dt) {
    if (m_model.get() != 0) {
        m_model->fn_80162FB0(dt);
    }

    switch (m_state) {
    case 0:
        if (m_params.type == 0) {
            Vector3 velocity(m_params.x, m_params.y, m_params.z);
            m_velocity = velocity;
            float speed = fn_8040CF50(AsVec3f(m_velocity));
            if (m_params.sec != 0.0f) {
                speed /= m_params.sec;
            }
            m_velocity = AsVector3(fn_8040CEE8(AsVec3f(m_velocity)));
            fn_8040CE38(AsVec3f(m_velocity), speed);
            m_state = 1;
            m_time = 0.0f;
        } else if (m_params.type == 1) {
            float speed = 0.0f;
            if (m_params.sec != 0.0f) {
                speed = 360.0f / m_params.sec;
            }
            m_angularSpeed = speed;
            m_state = 2;
            m_time = 0.0f;
        } else {
            float speed = 0.0f;
            if (m_params.sec != 0.0f) {
                speed = 360.0f / m_params.sec;
            }
            m_angularSpeed = speed;
            m_state = 3;
            m_time = 0.0f;
        }
        break;
    case 1:
        m_time += dt;
        if (m_time > m_params.sec) {
            m_state = 4;
        } else {
            Vector3 offset(m_velocity);
            fn_8040CE38(AsVec3f(offset), m_time);
            Vec3f origin;
            fn_800C9F14(m_owner, &origin);
            AsVector3(m_chara->m_position) = AsVector3(fn_8040CDD0(&origin, AsVec3f(offset)));
        }
        break;
    case 2: {
        m_time += dt;
        if (m_time > m_params.sec) {
            m_time = 0.0f;
        }
        float angle = m_angularSpeed * m_time;
        Vector3 end(m_params.x, m_params.y, m_params.z);
        Vec3f origin;
        fn_800C9F14(m_owner, &origin);
        fn_8040CFF8(AsVec3f(end), &origin);
        Vector3 delta(AsVector3(((VectorSubtractFn)fn_8040CD74)(AsVec3f(end), &origin)));
        float half = 0.5f * fn_8040CF50(AsVec3f(delta));
        delta = AsVector3(fn_8040CEE8(AsVec3f(delta)));
        fn_8040CE38(AsVec3f(delta), half - half * std::cos(fn_8000AB90(angle)));
        AsVector3(m_chara->m_position) = AsVector3(fn_8040CDD0(AsVec3f(delta), &origin));
        break;
    }
    case 3: {
        m_time += dt;
        if (m_time > m_params.sec) {
            m_time = 0.0f;
        }
        float angle = m_angularSpeed * m_time;
        Vector3 offset(0.0f, 0.0f, m_params.radius);
        Vec3f origin;
        fn_800C9F14(m_owner, &origin);
        Mtx34f matrix;
        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &origin);
        fn_8040B848(&matrix, angle * (lbl_805FAD38 / 180.0f));
        Vector3 &position = AsVector3(m_chara->m_position);
        position = AsVector3(fn_8040B67C(&matrix, AsVec3f(offset)));
        break;
    }
    case 4:
        fn_8015A794(this);
        m_flags |= 1;
        break;
    }

    fn_800E6BE8();
}

void Balloon::vf_0x18(UnkPlacement_800C9CD0 *owner) {
    fn_800E6C68(owner);
    fn_800E6BE8();
    if (m_model.get() != 0) {
        m_model->fn_8016108C();
        if (m_params.type == 2) {
            Vector3 rotation(0.0f, 0.0f, 0.0f);
            rotation.x = 90.0f * (lbl_805FAD38 / 180.0f);
            fn_802E0C60(&m_chara->m_position, AsVec3f(rotation), 0, 5.0f, m_params.radius);
        } else {
            u8 segment[0x18];
            Vector3 start(AsVector3(m_chara->m_position));
            Vector3 end(m_params.x, m_params.y, m_params.z);
            fn_8040CFF8(AsVec3f(end), AsVec3f(start));
            fn_802E0B58(fn_80020A20(segment, AsVec3f(start), AsVec3f(end)), &lbl_805F06D8);
        }
    }
}

void Balloon::fn_800E6E7C(ColliDetectArgs &args) {
    UnkBalloonHitContext_800E67B0 context;

    context.m_position = AsVector3(m_chara->m_position);
    context.m_item = m_params.item;
    fn_8015AA84(args, fn_800E8438, &context);
    if (context.m_given) {
        m_state = 4;
    }
}

void Balloon::fn_800E6CC8(AttackCallbackParam &param) {
    if (m_state == 1 || m_state == 2 || m_state == 3) {
        if (boost::shared_ptr<CharaColliAttack> collision = param.m_attacker.lock()) {
            if ((collision->m_flags & 0x240) == 0) {
                param.m_result = 5;
                return;
            }
        }
        param.m_result = 3;
        {
            boost::weak_ptr<CharaColliAttack> attack = param.m_attacker;
            if (boost::shared_ptr<CharaColliAttack> collision = attack.lock()) {
                if (boost::shared_ptr<CharInfo> attacker = collision->m_owner.lock()) {
                    UnkBalloonHitContext_800E67B0 context;

                    context.m_position = AsVector3(m_chara->m_position);
                    context.m_item = m_params.item;
                    fn_800E8438(attacker, &context);
                }
            }
        }
        m_state = 4;
    } else {
        param.m_result = 5;
    }
}

void Balloon::fn_800E6C68(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_state = 0;
}

void Balloon::fn_800E6BE8() {
    if (m_model.get() != 0) {
        Mtx34f matrix;

        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara->m_position);
        fn_8040B848(&matrix, m_chara->m_rotation.y);
        m_model->fn_801633DC(&matrix);
    }
    if (m_target.get() != 0) {
        m_target->fn_800CCE38(&m_chara->m_position);
    }
}

void Balloon::fn_800E6AF0(CharCommand &command) {
    switch (command.TypeId()) {
    case 0x14: { /* VacuumCommand */
        VacuumCommand &vacuum = static_cast<VacuumCommand &>(command);
        if (m_model.get() != 0) {
            m_model->fn_80161880();
            VacuumBalloon::fn_800E63E8(vacuum, m_model, m_params.item, m_chara->m_position,
                                 m_chara->m_rotation);
            m_model.reset();
        }
        m_state = 4;
        break;
    }
    }
}

} // namespace Balloon

extern "C" void fn_800E6AC8(void) {
    fn_8006B50C(0xC2, 1);
}

extern "C" void fn_800E6AC4(void) {}

void Balloon::Balloon::fn_800E6A6C(UnkPlacement_800C9CD0 *owner) {
    Task *parent = fn_801EB304(fn_8001C4F8(), 11);
    new Balloon(parent, owner);
}

/* The fields of the cursor that the label callback reads (layout from its accesses). */
struct BalloonParamCursor {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ int index; /* the parameter */
    /* 0x8 */ int value;
};

/* The first value of the type the labels follow (name inferred). As a call it is not a constant
 * expression, so the type below gets a guarded initialiser, as in retail. */
inline int FirstType() {
    return 0;
}

/* The labels of the parameters: the type and item names, and for the radius and offset whether
 * the type uses them. */
extern "C" const char *fn_800E6990(UnkLabelQuery_800CBC20 *cursor) {
    static int s_type = FirstType();
    static const char *s_types[3] = {"straight", "roundtrip", "circle"};
    static const char *s_items[8] = {"item : Ring5",       "item : Ring10",        "item : Ring20",
                                     "item : Barrier",     "item : Heatbarrier",   "item : Magnetbarrier",
                                     "item : Unbeaten",    "item : Blank"};
    static const char *s_radius[3] = {"Not Used", "Not Used", "radius"};
    static const char *s_x[3] = {"X", "X", "Not Used"};
    static const char *s_y[3] = {"Y", "Y", "Not Used"};
    static const char *s_z[3] = {"Z", "Z", "Not Used"};
    const BalloonParamCursor *fields = (const BalloonParamCursor *)cursor;

    if (fields->index == 0) {
        int type = fields->value;
        s_type = type;
        return s_types[type];
    }
    if (fields->index == 1) {
        return s_items[fields->value];
    }
    if (fields->index == 3) {
        return s_radius[s_type];
    }
    if (fields->index == 4) {
        return s_x[s_type];
    }
    if (fields->index == 5) {
        return s_y[s_type];
    }
    if (fields->index == 6) {
        return s_z[s_type];
    }
    return 0;
}

namespace Balloon {

VacuumBalloon::VacuumBalloon(VacuumCommand &command, boost::shared_ptr<GadgetModelInfo> model,
                             int item)
    : VacuumObject(fn_80237EDC(&command), command), m_item(item) {
    m_model = model;
}

void VacuumBalloon::Tick(float dt) {
    VacuumObject::Tick(dt);
    if (m_model.get() != 0) {
        Vector3 position(AsVector3(fn_802382B0(this)));
        Vec3f rotation = fn_80238248(this);
        float progress = fn_8023800C();
        progress = fn_80070460(progress, 0.0f, 1.0f);
        float scale = 1.0f - (1.0f - lbl_805EE89C) * progress;
        Mtx34f matrix;

        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, AsVec3f(position));
        fn_8040B848(&matrix, rotation.y);
        fn_8040B884(&matrix, rotation.x);
        fn_8040B80C(&matrix, rotation.z);
        fn_8040B720(&matrix, scale, scale, scale);
        m_model->fn_801633DC(&matrix);
        m_model->fn_80162FB0(dt);
    }
}

void VacuumBalloon::fn_80238180() {
    boost::shared_ptr<CharInfo> character = fn_80238058(this).lock();
    if (character.get() != 0) {
        UnkBalloonHitContext_800E67B0 context;

        context.m_position = AsVector3(fn_802382B0(this));
        context.m_item = m_item;
        context.m_given = false;
        fn_800E8438(character, &context);
    }
}

void VacuumBalloon::fn_800E63E8(VacuumCommand &command, boost::shared_ptr<GadgetModelInfo> model, int item,
                          const Vec3f &position, const Vec3f &rotation) {
    VacuumBalloon *balloon = new VacuumBalloon(command, model, item);
    boost::shared_ptr<VacuumObject> object = boost::shared_ptr<VacuumObject>(balloon);
    object->fn_802382E0(position);
    object->fn_80238268(rotation);
    new VacuumObjectTask(object);
}

VacuumBalloon::~VacuumBalloon() {}

} // namespace Balloon

static GadgetParamDesc lbl_805245C8[] = {
    {1, "type", 0, 0, 2, 0.0f, 0.0f, 0.0f, fn_800E6990, 0},
    {1, "item", 0, 0, 7, 0.0f, 0.0f, 0.0f, fn_800E6990, 0},
    {4, "sec", 0, 0, 0, 0.0f, 0.0f, 3600.0f, fn_800CBC20, 0},
    {4, "radius", 0, 0, 0, 0.0f, 0.0f, 65536.0f, fn_800E6990, 0},
    {4, "X", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_800E6990, 0},
    {4, "Y", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_800E6990, 0},
    {4, "Z", 0, 0, 0, 0.0f, -65536.0f, 65536.0f, fn_800E6990, 0},
    {0},
};

GadgetClassDesc lbl_80524708 = {
    "BALLOON", fn_800E6AC8, fn_800E6AC4, Balloon::Balloon::fn_800E6A6C, 0, 0, 0x13, 1, 0, 10,
    lbl_805245C8,
};
