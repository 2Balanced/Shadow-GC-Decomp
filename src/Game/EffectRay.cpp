/* Effect::System::EffectRay (class name from RTTI): the portable part of the ray element. It emits
 * rays (Effect::System::EffectRayExecUnit) as Game/EffectParticle.cpp's element emits particles,
 * ages, moves and frees them, and runs both its own command list and each ray's (the width,
 * length, top and last alpha and colour commands are this unit's; their constructors are inline
 * and their destructors and vtables come out here). File name from the class; member names are
 * inferred. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first).
 *
 * Matching since wave 42 (all 16 functions since wave 41: probes/Game_EffectRay_W41f.py, _W41g.py,
 * _W41h.py, _W41i.py).
 * - The unit is built without pooled data (cflags_effect_nopool, as Game/EffectParticle.cpp):
 *   retail addresses each float constant with its own lis.
 * - The constructor takes the description as a pointer to non-const (the wave 40 constructor
 *   lever: only then do the description loads stay behind the stores before them, as in retail),
 *   so EffectRayRW3's constructor casts. Its symbol name in symbols.txt changed with it.
 * - Generate: the shape and the description are declared first, ahead of the count (saved
 *   registers go to locals in declaration order: shape r30, desc r29, count r28, i r27); the
 *   spread, angle and size floats are declared at the top of the function (or of the loop) and
 *   shared by the cases, which gives the cases retail's float registers (case 1 keeps a spread of
 *   its own; EffectParticle's Generate needs them ahead of its speed, so they stand at the top of
 *   both functions); the half
 *   spread is `spread / 2.0f`; the height's 0.0f is assigned between the sine and the cosine; and
 *   the radius pick is a conditional expression, which loads the radius straight into its result's
 *   register. Its conversions share their stack slots as retail's without further change.
 * - Retail's exception tables are not in its code order: EffectRayExecUnit's operator delete has
 *   its code last in the unit and its extab record right behind Generate's. The records are in
 *   the order GC/2.7 generates the functions in (the inline operator delete right behind
 *   Generate, the first function whose exception table names it); only the copy's code was put
 *   after the unit's own functions, as the linker does with a function in a code section of its
 *   own (docs/research-notes.md, "Exception records out of step with the code"). GC/2.7 writes
 *   the code right behind the record, so tools/tailcode.py moves it to the end of .text after the
 *   compile (configure.py, post-compile).
 * - .data and .rodata (wave 42): GC/2.7 writes a unit's weak vtables, with their RTTI, ahead of its
 *   strong ones, in the order the functions first need them. Retail has the width, length, top and
 *   last commands' vtables first (each command's RTTI name ahead of EffCmdSingleExec's or its
 *   colour/alpha base's) and EffectRayExecUnit's last. So the six destructors are inline (the top
 *   and last ones through EFFECT_RAY_COMMANDS in Effect/System/EffectCommandExec.h): their weak
 *   vtables come out in EffectRayExecUnit::ParseCommands' order, ahead of EffectRayExecUnit's,
 *   and the destructors after the unit's own functions. The same macro declares the generation
 *   quantity and friction commands' destructors, so that this unit refers to the particle unit's
 *   vtables (retail links those) instead of writing weak copies whose RTTI would come first and
 *   put EffCmdSingleExec's name ahead of the width command's.
 * Move matched in wave 39 as Game/EffectParticle.cpp's did: the last loop has a pointer of its own,
 * declared third. */
#define EFFECT_ELEMENT_POLYMORPHIC
#define EFFECT_ELEMENT_FULL
#define EFFECT_SYSTEM_FULL
#define EFFECT_RAY_COMMANDS

#include "Effect/System/EffectCommandExec.h"
#include "Effect/System/EffectDesc.h"
#include "Effect/System/EffectPool.h"
#include "Effect/System/EffectRay.h"
#include "Game/MathTypes.h"

/* The float overloads of <cmath>, out of line elsewhere in the game (sin__3stdFf, cos__3stdFf). */
namespace std {
float sin(float x);
float cos(float x);
} // namespace std

extern "C" {
Vec3f fn_800091A4(const Vec3f *vector, float scale);             /* vector * scale */
void fn_8040CFF8(Vec3f *vector, const Vec3f *value);             /* vector += value */
void fn_8040CE38(Vec3f *vector, float scale);                    /* vector *= scale */
Vec3f fn_8040B67C(const Mtx34f *matrix, const Vec3f *point);     /* matrix * point */
Vec3f fn_8040B618(const Mtx34f *matrix, const Vec3f *direction); /* matrix * direction */
}

namespace Effect {
namespace System {

/* The shape rays are emitted from (as a particle element's; layout from Generate). */
struct UnkRayShape_804298D4 {
    /* 0x00 */ s32 m_type; /* 0: ring, 1: sphere, 2: box, other: the element's position */
    /* 0x04 */ u32 m_flags;
    /* 0x08 */ float m_radius;
    /* 0x0C */ float m_spread;
    /* 0x10 */ float m_angle;
    /* 0x14 */ float m_height;
};

/* A ray element's description (layout from the constructor, Generate and Move). */
struct UnkRayDesc_804298D4 {
    /* 0x00 */ u8 field_0x0[0x2C];
    /* 0x2C */ u32 m_rayFlags;
    /* 0x30 */ float m_speed;
    /* 0x34 */ float m_speedRange; /* added times a random factor */
    /* 0x38 */ float m_lifetime;
    /* 0x3C */ float m_length;
    /* 0x40 */ float m_width;
    /* 0x44 */ float m_friction;
    /* 0x48 */ u32 m_kindFlags;
    /* 0x4C */ u8 field_0x4C[0x50 - 0x4C];
    /* 0x50 */ u8 m_alpha;
    /* 0x51 */ u8 m_red;
    /* 0x52 */ u8 m_green;
    /* 0x53 */ u8 m_blue;
    /* 0x54 */ const u8 *m_rayCommands; /* each ray's command list */
    /* 0x58 */ u32 m_flags;
    /* 0x5C */ s16 m_count;        /* the most rays at once */
    /* 0x5E */ s16 m_commandCount; /* executors that can run at once; 0 to count them */
    /* 0x60 */ float m_duration;
    /* 0x64 */ const u8 *m_commands; /* the element's command list */
    /* 0x68 */ float m_rate;
    /* 0x6C */ const UnkRayShape_804298D4 *m_shape;
};

} // namespace System
} // namespace Effect

/* The effect system's seventh virtual returns a random float, 0 <= result < 1 (EffectSystemUSA's
 * override calls fn_8040EE90, Game/Random.h), while Effect/System/EffectSystem.h declares that
 * slot as Flush(void *). This view of the class's virtuals (not a class of its own; it is never
 * defined or instantiated) lets the unit call it as the game does. */
class UnkEffectSystemView_8042A5D0 {
  public:
    virtual void *Initialize(void *heap, u32 size) = 0;
    virtual void *Finalize() = 0;
    virtual void *Allocate(u32 size) = 0;
    virtual void Free(void *memory) = 0;
    virtual void fn_800287A0(void *memory, char value, u32 size) = 0;
    virtual void fn_80028774(void *to, const void *from, u32 size) = 0;
    virtual float Random() = 0;
};

inline float RandomFloat() {
    return reinterpret_cast<UnkEffectSystemView_8042A5D0 *>(Effect::System::fn_8042A5D0())
        ->Random();
}

/* dst = src through the game's out-of-line Vec3f assignment. */
inline void AssignVector(Vec3f &dst, const Vec3f &src) {
    fn_800091D0(&dst, &src);
}

namespace Effect {
namespace System {

/* The six command classes' destructors are inline (the top and last ones through
 * EFFECT_RAY_COMMANDS in Effect/System/EffectCommandExec.h, where Game/EffectLocus.cpp, which also
 * uses them, sees them declared): their vtables come out here as weak ones, which GC/2.7 writes
 * ahead of EffectRayExecUnit's, and their destructors after the unit's last function. */
class EffCmdWidthExec : public EffCmdSingleExec {
  public:
    EffCmdWidthExec(const u8 *data, u32 *state, float *target)
        : EffCmdSingleExec(data, state, target) {}
    virtual ~EffCmdWidthExec() {}
};

class EffCmdLengthExec : public EffCmdSingleExec {
  public:
    EffCmdLengthExec(const u8 *data, u32 *state, float *target)
        : EffCmdSingleExec(data, state, target) {}
    virtual ~EffCmdLengthExec() {}
};

EffectRayExecUnit::EffectRayExecUnit(const UnkRayDesc_804298D4 *desc,
                                     UnkEffectPool_8042A344 *pool)
    : m_state(0), m_age(0.0f), m_length(desc->m_length), m_width(desc->m_width), m_prev(0),
      m_next(0), m_cursor(0), m_commandHead(0), m_commandTail(0), m_pool(pool) {
    m_color[0] = (desc->m_red & 0xFF) << 22;
    m_color[1] = (desc->m_green & 0xFF) << 22;
    m_color[2] = (desc->m_blue & 0xFF) << 22;
    m_color[3] = (desc->m_alpha & 0xFF) << 22;
    m_topColor[0] = m_topColor[1] = m_topColor[2] = m_topColor[3] = 0xFF << 22;
    m_lastColor[0] = m_lastColor[1] = m_lastColor[2] = m_lastColor[3] = 0xFF << 22;
}

EffectRayExecUnit::~EffectRayExecUnit() {
    EffectCommandExec *exec = m_commandHead;
    EffectCommandExec *next;
    UnkEffectPool_8042A344 *previous = fn_8042A5D0()->fn_8042A5C0(m_pool);
    while (exec != 0) {
        next = exec->m_next;
        delete exec;
        exec = next;
    }
    fn_8042A5D0()->fn_8042A5C0(previous);
}

void EffectRayExecUnit::fn_80429B48() {
    while (m_cursor != 0) {
        if (m_commandTail != 0 && dynamic_cast<EffCmdWaitExec *>(m_commandTail) != 0) {
            return;
        }
        EffectCommandExec *exec = 0;
        u32 length = 0;
        switch (m_cursor[0]) {
        case 3:
            exec = new EffCmd3DPosExec(m_cursor, &m_state, &m_start);
            length = 0x24;
            break;
        case 8:
            exec = new EffCmd3DVelExec(m_cursor, &m_state, &m_velocity);
            length = 0x24;
            break;
        case 0xB:
            exec = new EffCmdMatColorExec(m_cursor, &m_state, reinterpret_cast<u32 *>(m_color));
            length = 0x14;
            break;
        case 0xC:
            exec = new EffCmdMatAlphaExec(m_cursor, &m_state, reinterpret_cast<u32 *>(&m_color[3]));
            length = 0x10;
            break;
        case 0x16:
            exec = new EffCmdTopColorExec(m_cursor, &m_state, reinterpret_cast<u32 *>(m_topColor));
            length = 0x14;
            break;
        case 0x17:
            exec = new EffCmdTopAlphaExec(m_cursor, &m_state, reinterpret_cast<u32 *>(&m_topColor[3]));
            length = 0x10;
            break;
        case 0x18:
            exec = new EffCmdLastColorExec(m_cursor, &m_state, reinterpret_cast<u32 *>(m_lastColor));
            length = 0x14;
            break;
        case 0x19:
            exec = new EffCmdLastAlphaExec(m_cursor, &m_state, reinterpret_cast<u32 *>(&m_lastColor[3]));
            length = 0x10;
            break;
        case 0xD:
            exec = new EffCmdWaitExec(m_cursor, &m_state, m_commandTail);
            length = 8;
            break;
        case 0xE:
            exec = new EffCmdLoopStartExec(m_cursor, &m_state);
            length = 8;
            break;
        case 0xF: {
            const u8 *jump = 0;
            exec = new EffCmdLoopEndExec(m_cursor, &m_state, m_commandTail, &jump);
            if (jump != 0) {
                m_cursor = jump;
                length = 8;
            } else {
                length = 4;
            }
            break;
        }
        case 0x10:
            exec = new EffCmdCallbackExec(m_cursor, &m_state);
            length = 8;
            break;
        case 0x1A:
            exec = new EffCmdLengthExec(m_cursor, &m_state, &m_length);
            length = 0x14;
            break;
        case 0x1B:
            exec = new EffCmdWidthExec(m_cursor, &m_state, &m_width);
            length = 0x14;
            break;
        }
        if (exec != 0) {
            if (m_commandTail != 0) {
                m_commandTail->m_next = exec;
                exec->m_prev = m_commandTail;
                m_commandTail = exec;
            } else {
                m_commandTail = exec;
                m_commandHead = exec;
            }
        } else {
            m_state |= 1;
            return;
        }
        if (m_cursor[1] != 0 && length != 0) {
            m_cursor += length;
        } else {
            m_cursor = 0;
        }
    }
}

EffectRay::EffectRay(UnkEffectDesc_801D0AFC *desc, EffectLaunchInfo *info,
                     EffectManager *manager)
    : EffectElement(desc, info, manager), m_head(0), m_tail(0), m_request(0), m_config(0),
      m_activeCount(0), m_friction(0.0f), m_cursor(0), m_commandHead(0), m_commandTail(0), m_commandPool(0),
      m_unitPool(0) {
    m_size -= sizeof(EffectElement);
    m_size += sizeof(EffectRay);
    if (!(m_flags & 1)) {
        return;
    }
    const UnkRayDesc_804298D4 *params = reinterpret_cast<const UnkRayDesc_804298D4 *>(desc);
    m_unitCount = params->m_count;
    m_rate = params->m_rate;
    m_config |= params->m_flags;
    m_config |= params->m_rayFlags;
    m_config |= params->m_kindFlags;
    if (params->m_shape != 0) {
        m_config |= params->m_shape->m_flags;
    }
    if (m_config & 0x400) {
        m_friction = params->m_friction;
    }
    m_unitPool = new UnkEffectPool_8042A344(0x80, m_unitCount);
    if (m_unitPool == 0 || (m_unitCount != 0 && m_unitPool->GetSize() == 0)) {
        m_flags &= ~1;
        return;
    }
    m_size += m_unitPool->GetSize() + sizeof(UnkEffectPool_8042A344);
    s32 commandCount = params->m_commandCount;
    if (commandCount == 0) {
        commandCount = m_unitCount * EffectCommandExec::fn_804220CC(params->m_rayCommands);
        commandCount += EffectCommandExec::fn_804220CC(params->m_commands);
    }
    m_commandPool = new UnkEffectPool_8042A344(0x30, commandCount);
    if (m_commandPool == 0 || (commandCount != 0 && m_commandPool->GetSize() == 0)) {
        m_flags &= ~1;
        return;
    }
    m_size += m_commandPool->GetSize() + sizeof(UnkEffectPool_8042A344);
    m_cursor = params->m_commands;
}

EffectRay::~EffectRay() {
    fn_8042A5D0()->fn_8042A5C0(m_unitPool);
    EffectRayExecUnit *ray = m_head;
    while (ray != 0) {
        EffectRayExecUnit *next = ray->m_next;
        delete ray;
        ray = next;
    }
    m_head = 0;
    m_tail = 0;
    EffectCommandExec *exec = m_commandHead;
    fn_8042A5D0()->fn_8042A5C0(m_commandPool);
    while (exec != 0) {
        EffectCommandExec *next = exec->m_next;
        delete exec;
        exec = next;
    }
    if (m_unitPool != 0) {
        delete m_unitPool;
    }
    if (m_commandPool != 0) {
        delete m_commandPool;
    }
}

void EffectRay::fn_804293B4() {
    while (m_cursor != 0) {
        if (m_commandTail != 0 && dynamic_cast<EffCmdWaitExec *>(m_commandTail) != 0) {
            return;
        }
        EffectCommandExec *exec;
        u32 length;
        switch (m_cursor[0]) {
        case 2:
            exec = new EffCmdGlareSWExec(m_cursor, &m_request);
            length = 8;
            break;
        case 3:
            exec = new EffCmd3DPosExec(m_cursor, &m_request, &m_offset);
            length = 0x24;
            break;
        case 4:
            exec = new EffCmd3DRotExec(m_cursor, &m_request, &m_angles);
            length = 0x24;
            break;
        case 6:
            exec = new EffCmd3DSclExec(m_cursor, &m_request, &m_scale);
            length = 0x24;
            break;
        case 8:
            exec = new EffCmd3DVelExec(m_cursor, &m_request, &m_offsetSpeed);
            length = 0x24;
            break;
        case 0xA:
            exec = new EffCmdFrictionExec(m_cursor, &m_request, &m_friction);
            length = 0x14;
            break;
        case 0xD:
            exec = new EffCmdWaitExec(m_cursor, &m_request, m_commandTail);
            length = 8;
            break;
        case 0xE:
            exec = new EffCmdLoopStartExec(m_cursor, &m_request);
            length = 8;
            m_loopDepth++;
            if (m_skipLoops != 0 || (m_flags & 0x10)) {
                m_skipLoops++;
            }
            break;
        case 0xF: {
            const u8 *jump = 0;
            if (m_skipLoops != 0 || (m_flags & 0x10)) {
                exec = new EffCmdLoopEndExec(m_cursor, &m_request, m_commandTail, 0);
                if (m_skipLoops != 0) {
                    m_skipLoops--;
                }
            } else {
                exec = new EffCmdLoopEndExec(m_cursor, &m_request, m_commandTail, &jump);
            }
            if (jump != 0) {
                m_cursor = jump;
                length = 8;
            } else {
                m_loopDepth--;
                length = 4;
            }
            break;
        }
        case 0x10:
            exec = new EffCmdCallbackExec(m_cursor, &m_request);
            length = 8;
            break;
        case 0x14:
            exec = new EffCmdGenQuantityExec(m_cursor, &m_request, &m_rate);
            length = 0x14;
            break;
        case 0x13:
            exec = new EffCmdRequestStopExec(m_cursor, &m_request, this);
            length = 4;
            break;
        default:
            return;
        }
        if (exec != 0) {
            if (m_commandTail != 0) {
                m_commandTail->m_next = exec;
                exec->m_prev = m_commandTail;
                m_commandTail = exec;
            } else {
                m_commandTail = exec;
                m_commandHead = exec;
            }
        } else {
            m_request |= 1;
            return;
        }
        if (m_cursor[1] != 0 && length != 0) {
            m_cursor += length;
        } else {
            m_cursor = 0;
        }
    }
}

void EffectRay::fn_80428DFC(float dt) {
    const UnkRayShape_804298D4 *shape;
    const UnkRayDesc_804298D4 *desc;
    float spread;
    float angle;
    float size;
    int count = 0;
    float quantity = m_rate * dt;
    desc = reinterpret_cast<const UnkRayDesc_804298D4 *>(m_desc);
    if (quantity < 1.0f) {
        if (RandomFloat() < quantity) {
            count = 1;
        }
    } else {
        count = (int)quantity;
    }
    if (count <= 0) {
        return;
    }
    for (int i = 0; i < count; i++) {
        if (m_unitCount == m_activeCount) {
            return;
        }
        fn_8042A5D0()->fn_8042A5C0(m_unitPool);
        EffectRayExecUnit *ray = new EffectRayExecUnit(
            reinterpret_cast<const UnkRayDesc_804298D4 *>(m_desc), m_commandPool);
        if (ray == 0) {
            return;
        }
        m_activeCount++;
        if (m_tail != 0) {
            m_tail->m_next = ray;
            ray->m_prev = m_tail;
            m_tail = ray;
        } else {
            m_tail = ray;
            m_head = ray;
        }
        float velocity = desc->m_speedRange * RandomFloat() + desc->m_speed;
        shape = desc->m_shape;
        switch (shape->m_type) {
        default: {
            AssignVector(ray->m_start, m_lastPosition);
            Vec3f up;
            up.y = velocity;
            AssignVector(ray->m_velocity, up);
            break;
        }
        case 0: {
            spread = shape->m_spread;
            if ((m_config & 0x40) && count > 1) {
                if (spread > 359.9999f) {
                    angle = spread * ((float)i / (float)count);
                } else {
                    angle = spread * ((float)i / (float)(count - 1));
                }
                angle -= spread / 2.0f;
            } else {
                angle = spread * RandomFloat() - shape->m_spread / 2.0f;
            }
            float radius = 0.0f;
            float tilt = 0.0f;
            if (shape->m_radius > 0.0001f) {
                float r = (m_config & 0x80) ? shape->m_radius : shape->m_radius * RandomFloat();
                radius = r;
                tilt = shape->m_angle * (r / shape->m_radius);
            }
            float s = std::sin(angle);
            float height = 0.0f;
            float c = std::cos(angle);
            if (shape->m_height > 0.0001f) {
                height = shape->m_height * RandomFloat();
            }
            ray->m_start.x = s * radius;
            ray->m_start.y = height;
            ray->m_start.z = c * radius;
            float ts = std::sin(tilt);
            float tc = std::cos(tilt);
            ray->m_velocity.x = s * (ts * velocity);
            ray->m_velocity.y = tc * velocity;
            ray->m_velocity.z = c * (ts * velocity);
            break;
        }
        case 1: {
            float spread = shape->m_spread;
            angle = spread * RandomFloat() - shape->m_spread;
            float radius = 0.0f;
            if (shape->m_radius > 0.0001f) {
                if (m_config & 0x80) {
                    radius = shape->m_radius;
                } else {
                    radius = shape->m_radius * RandomFloat();
                }
            }
            float tilt = shape->m_angle * RandomFloat();
            float ts = std::sin(tilt);
            float tc = std::cos(tilt);
            float x = ts * std::sin(angle);
            float z = ts * std::cos(angle);
            ray->m_start.x = x * radius;
            ray->m_start.y = tc * radius;
            ray->m_start.z = z * radius;
            ray->m_velocity.x = x * velocity;
            ray->m_velocity.y = tc * velocity;
            ray->m_velocity.z = z * velocity;
            if (m_config & 0x20) {
                ray->m_velocity.x = -ray->m_velocity.x;
                ray->m_velocity.y = -ray->m_velocity.y;
                ray->m_velocity.z = -ray->m_velocity.z;
            }
            break;
        }
        case 2: {
            size = shape->m_radius;
            ray->m_start.x = size * RandomFloat() - 0.5f * size;
            size = shape->m_spread;
            ray->m_start.y = size * RandomFloat() - 0.5f * size;
            size = shape->m_angle;
            ray->m_start.z = size * RandomFloat() - 0.5f * size;
            ray->m_velocity.x = 0.0f;
            ray->m_velocity.y = velocity;
            ray->m_velocity.z = 0.0f;
            break;
        }
        }
        if (!(m_config & 0x800)) {
            AssignVector(ray->m_start, fn_8040B67C(&m_worldMatrix, &ray->m_start));
            AssignVector(ray->m_velocity, fn_8040B618(&m_worldMatrix, &ray->m_velocity));
        }
        AssignVector(ray->m_end, ray->m_start);
        ray->m_cursor = desc->m_rayCommands;
    }
}

void EffectRay::fn_80428B20(float dt) {
    const UnkRayDesc_804298D4 *desc = reinterpret_cast<const UnkRayDesc_804298D4 *>(m_desc);
    if (!(m_config & 0x100)) {
        float lifetime = 0.0001f + desc->m_lifetime;
        for (EffectRayExecUnit *ray = m_head; ray != 0; ray = ray->m_next) {
            if (m_flags & 2) {
                ray->m_age += dt;
            }
            if (ray->m_age > lifetime) {
                ray->m_state |= 1;
            }
        }
    }
    EffectCommandExec *next;
    EffectCommandExec *exec;
    EffectRayExecUnit *moving;
    EffectRayExecUnit *current;
    EffectRayExecUnit *ray = m_head;
    fn_8042A5D0()->fn_8042A5C0(m_commandPool);
    while (ray != 0) {
        if (!(ray->m_state & 1)) {
            ray->fn_80429B48();
            if (!(ray->m_state & 1)) {
                exec = ray->m_commandHead;
                while (exec != 0) {
                    if (!exec->vf_0x0C(dt)) {
                        if (exec->m_prev != 0) {
                            exec->m_prev->m_next = exec->m_next;
                        }
                        if (exec->m_next != 0) {
                            exec->m_next->m_prev = exec->m_prev;
                        }
                        if (exec == ray->m_commandHead) {
                            ray->m_commandHead = exec->m_next;
                        }
                        if (exec == ray->m_commandTail) {
                            ray->m_commandTail = exec->m_prev;
                        }
                        next = exec->m_next;
                        delete exec;
                        exec = next;
                    } else {
                        exec = exec->m_next;
                    }
                }
            }
        }
        ray = ray->m_next;
    }
    current = m_head;
    fn_8042A5D0()->fn_8042A5C0(m_unitPool);
    while (current != 0) {
        EffectRayExecUnit *following = current->m_next;
        if (current->m_state & 1) {
            if (current->m_prev != 0) {
                current->m_prev->m_next = current->m_next;
            }
            if (current->m_next != 0) {
                current->m_next->m_prev = current->m_prev;
            }
            if (current == m_head) {
                m_head = current->m_next;
            }
            if (current == m_tail) {
                m_tail = current->m_prev;
            }
            delete current;
            m_activeCount--;
        }
        current = following;
    }
    for (moving = m_head; moving != 0; moving = moving->m_next) {
        fn_8040CFF8(&moving->m_start, &(const Vec3f &)fn_800091A4(&moving->m_velocity, dt));
        if (m_friction != 0.0f) {
            float length = fn_8040CF50(&moving->m_velocity);
            if (length > 0.0001f) {
                float loss = length * m_friction;
                if (loss > length) {
                    fn_8040CE38(&moving->m_velocity, 0.0f);
                } else {
                    fn_8040CE38(&moving->m_velocity, (length - loss) / length);
                }
            }
        }
    }
}

void EffectRay::vf_0x0C(float dt) {
    if (!(m_flags & 1)) {
        return;
    }
    if (m_flags & 4) {
        return;
    }
    const UnkRayDesc_804298D4 *desc = reinterpret_cast<const UnkRayDesc_804298D4 *>(m_desc);
    if (m_flags & 2) {
        m_time += dt;
    }
    if (!(m_config & 1) && m_time > 0.0001f + desc->m_duration) {
        m_flags &= ~1;
        return;
    }
    fn_8042A5D0()->fn_8042A5C0(m_commandPool);
    fn_804293B4();
    if (!(m_request & 1)) {
        EffectCommandExec *next;
        EffectCommandExec *exec = m_commandHead;
        while (exec != 0) {
            if (!exec->vf_0x0C(dt)) {
                if (exec->m_prev != 0) {
                    exec->m_prev->m_next = exec->m_next;
                }
                if (exec->m_next != 0) {
                    exec->m_next->m_prev = exec->m_prev;
                }
                if (exec == m_commandHead) {
                    m_commandHead = exec->m_next;
                }
                if (exec == m_commandTail) {
                    m_commandTail = exec->m_prev;
                }
                next = exec->m_next;
                delete exec;
                exec = next;
            } else {
                exec = exec->m_next;
            }
        }
    }
    if (m_request & 1) {
        m_flags &= ~1;
        return;
    }
    fn_80425C34(dt);
    if (m_flags & 0x10) {
        if ((m_config & 0x40000) && m_commandHead != 0) {
            fn_80428DFC(dt);
            fn_80428B20(dt);
        } else {
            fn_80428B20(dt);
            if (m_activeCount == 0) {
                m_flags &= ~1;
            }
        }
    } else {
        fn_80428DFC(dt);
        fn_80428B20(dt);
    }
}

} // namespace System
} // namespace Effect
