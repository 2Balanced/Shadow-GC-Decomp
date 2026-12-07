/* Test::EffBelt (class name from RTTI; declared in Game/EffBelt.h): a ribbon effect. Its state
 * (Impl, class name unknown) keeps the last positions in a ring buffer; each position carries the
 * direction across the ribbon and a rotation about the direction of travel, and the ribbon is drawn
 * as triangle strips between rings of 11 points with RenderWare's immediate mode. The ribbon's
 * alpha falls off along its length and fades out after Finish. File name inferred from the class.
 * Names marked "(name inferred)" are not original. Definitions are in reverse address order
 * (deferred inlining emits functions last-defined first).
 *
 * Matching since wave 49 (Impl::Draw closed with tools/schedtrace.py and tools/colsim.py, see its
 * comment). Wave 43: with UnkBeltRing_802DE76C's members defined out of line ahead of the ribbon's, the unit
 * has retail's function order. */
/* boost::scoped_array needs it (see boost/checked_delete.hpp). */
#define BOOST_CHECKED_ARRAY_DELETE

#include "Game/DebugDisp.h"
#include "Game/EffBelt.h"
#include "Game/EffLocusMultiVtx.h"
#include "Game/MathConstants.h"
#include "Game/MathTypes.h"
#include "Game/Player.h"
#include "Game/Quaternion.h"
#include "Game/Render.h"
#include "Game/Task.h"
#include "boost/scoped_array.hpp"
#include "boost/scoped_ptr.hpp"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* RenderWare's immediate-mode vertex and render state calls (rw/rwcore.h; as in
 * Game/ElecSearchLight.cpp). */
typedef struct RwV3d {
    float x;
    float y;
    float z;
} RwV3d;

typedef struct RwIm3DVertex {
    /* 0x00 */ RwV3d objVertex;
    /* 0x0C */ RwV3d objNormal;
    /* 0x18 */ u8 color[4];
    /* 0x1C */ float u;
    /* 0x20 */ float v;
} RwIm3DVertex;

typedef int (*RwRenderStateSetFunction)(int state, void *value);
typedef int (*RwRenderStateGetFunction)(int state, void *value);

typedef struct RwGlobals {
    /* 0x00 */ u8 field_0x0[0x20];
    /* 0x20 */ RwRenderStateSetFunction fpRenderStateSet;
    /* 0x24 */ RwRenderStateGetFunction fpRenderStateGet;
} RwGlobals;

extern "C" {
/* the engine instance */
extern RwGlobals *lbl_805F15B4;
/* RwIm3DTransform, RwIm3DRenderPrimitive and RwIm3DEnd. */
void *fn_8049A82C(RwIm3DVertex *vertices, u32 count, void *ltm, u32 flags);
int fn_8049AAF8(int prim);
int fn_8049A90C(void);
}

enum {
    rwRENDERSTATETEXTURERASTER = 1,
    rwRENDERSTATESRCBLEND = 10,
    rwRENDERSTATEDESTBLEND = 11,
    rwRENDERSTATEVERTEXALPHAENABLE = 12,
    rwRENDERSTATEFOGENABLE = 14,
    rwRENDERSTATECULLMODE = 20,
    rwCULLMODECULLNONE = 1,
    rwBLENDONE = 2,
    rwBLENDSRCALPHA = 5,
    rwPRIMTYPETRISTRIP = 4
};

/* A colour's green (not original): Draw reads it through this ahead of the setter, which numbers
 * the value above the other two bytes and loads it first, as retail does. */
inline u8 GreenOf(const UnkColor_8040D2EC &c) {
    return c.m_g;
}

/* The vertex setters (rw/rwcore.h; inline functions here, which evaluate their arguments before
 * storing, as retail does). */
inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 g, u8 b, u8 a) {
    vert->color[0] = r;
    vert->color[1] = g;
    vert->color[2] = b;
    vert->color[3] = a;
}

inline void RwIm3DVertexSetPos(RwIm3DVertex *vert, float x, float y, float z) {
    vert->objVertex.x = x;
    vert->objVertex.y = y;
    vert->objVertex.z = z;
}

#define RwRenderStateGet(state, value) (lbl_805F15B4->fpRenderStateGet((state), (void *)(value)))
#define RwRenderStateSet(state, value) (lbl_805F15B4->fpRenderStateSet((state), (void *)(value)))

/* Set while the game is paused (as in Game/CameraManagerUnit.cpp; meaning inferred). */
extern u8 lbl_805EE1DC;

typedef Vec3f (*VectorOpFn)(const Vec3f *a, const Vec3f *b);

extern "C" {
/* The matrix of a rotation, matrix * point (see Game/GadgetUtil.h), a rotation by angle about
 * axis, a cross product, a unit vector, vector * scale (behaviour inferred). */
Mtx34f fn_8040B228(const UnkQuatf_801B1DD4 *rotation);
Vec3f fn_8040B67C(const Mtx34f *matrix, const Vec3f *point);
UnkQuatf_801B1DD4 fn_8040C874(const Vec3f *axis, float angle);
Vec3f fn_8040CFB8(const Vec3f *a, const Vec3f *b);
Vec3f fn_8040CEE8(const Vec3f *vector);
Vec3f fn_8040CDA8(const Vec3f *vector, float scale);
/* The out-of-line assignment of a rotation (behaviour from its body). */
void fn_8007A34C(UnkQuatf_801B1DD4 *rotation, const UnkQuatf_801B1DD4 *value);
/* color -= value (behaviour inferred). */
void fn_8040D254(UnkColor_8040D2EC *color, const UnkColor_8040D2D8 &value);
}

/* color -= value (name inferred). */
inline void SubtractColor(UnkColor_8040D2EC &color, const UnkColor_8040D2D8 &value) {
    fn_8040D254(&color, value);
}

/* Copies value into vector through the game's out-of-line assignment (as in Game/GadgetUtil.h). */
inline void AssignVector(Vec3f &vector, const Vec3f &value) {
    fn_800091D0(&vector, &value);
}

/* vector * scale (name inferred; as in Game/WeaponSpecialVacuumEgg.cpp). */
inline Vec3f Scale(const Vec3f &vector, float scale) {
    return fn_8040CDA8(&vector, scale);
}

namespace Test {

/* A position of the ribbon (struct name inferred). */
struct UnkBeltPoint_802DE894 {
    UnkBeltPoint_802DE894() {}

    /* 0x00 */ Vec3f m_position;
    /* 0x0C */ Vec3f m_side;     /* from the position to the ring's first point */
    /* 0x18 */ UnkQuatf_801B1DD4 m_rotation; /* turns m_side to the ring's next point */
    /* 0x28 */ float m_alpha;
};
SIZE_ASSERT(UnkBeltPoint_802DE894, 0x2C);

/* The last positions, newest first (class name inferred). */
/* Its members are defined out of line, ahead of the ribbon's: retail emits them after all of
 * the ribbon's functions (Get, Push, the destructor, then the constructor, each followed by the
 * inline functions it calls), which is where deferred code generation puts the first functions
 * of the file. Written in the class, each came right after its first user. */
class UnkBeltRing_802DE76C {
  public:
    UnkBeltRing_802DE76C(int capacity);
    ~UnkBeltRing_802DE76C();

    /* The index-th newest position, or 0. */
    UnkBeltPoint_802DE894 *fn_802DE76C(int index);
    void fn_802DE7A4(const Vec3f &position, const Vec3f &side, const UnkQuatf_801B1DD4 &rotation);

    /* 0x0 */ boost::scoped_array<UnkBeltPoint_802DE894> m_points;
    /* 0x4 */ s32 m_head;
    /* 0x8 */ s32 m_count;
    /* 0xC */ s32 m_capacity;
};
SIZE_ASSERT(UnkBeltRing_802DE76C, 0x10);

UnkBeltRing_802DE76C::UnkBeltRing_802DE76C(int capacity) : m_head(0), m_count(0), m_capacity(capacity) {
    m_points.reset(new UnkBeltPoint_802DE894[capacity]);
}

UnkBeltRing_802DE76C::~UnkBeltRing_802DE76C() {}

void UnkBeltRing_802DE76C::fn_802DE7A4(const Vec3f &position, const Vec3f &side, const UnkQuatf_801B1DD4 &rotation) {
    m_head++;
    if (m_head >= m_capacity) {
        m_head = 0;
    }
    m_count++;
    if (m_count >= m_capacity) {
        m_count = m_capacity - 1;
    }
    UnkBeltPoint_802DE894 &point = m_points[m_head];
    fn_800091D0(&point.m_position, &position);
    fn_800091D0(&point.m_side, &side);
    fn_8007A34C(&point.m_rotation, &rotation);
}

UnkBeltPoint_802DE894 *UnkBeltRing_802DE76C::fn_802DE76C(int index) {
    if (index >= m_count) {
        return 0;
    }
    index = m_head - index;
    if (index < 0) {
        index += m_capacity;
    }
    return &m_points[index];
}

class EffBelt::Impl {
  public:
    Impl(int count, const UnkColor_8040D2EC &color, float width);
    Impl(const boost::weak_ptr<Player::PlayerBase> &player, int count,
         const UnkColor_8040D2EC &color, float width);
    ~Impl();

    /* Names inferred. */
    void fn_802DE4B4(const Vec3f &position);
    bool fn_802DE314();
    void fn_802DDF64();

    float Width() const {
        return m_width;
    }
    void Finish() {
        m_finished = true;
    }

    /* 0x00 */ boost::weak_ptr<Player::PlayerBase> m_player;
    /* 0x08 */ UnkColor_8040D2EC m_color; /* m_a is the ribbon's alpha */
    /* 0x0C */ float m_width;
    /* 0x10 */ UnkBeltRing_802DE76C m_ring;
    /* 0x20 */ bool m_finished;
    /* 0x21 */ bool m_visible;
};
SIZE_ASSERT(EffBelt::Impl, 0x24);

/* Deletes the ribbon (name inferred; see checked_delete below). */
inline void DeleteImpl(EffBelt::Impl *impl) {
    delete impl;
}

} // namespace Test

/* Retail keeps boost::checked_delete<Impl> out of line (0x802DDDF8) and ~Impl at its own place;
 * this specialization calls an inline helper, which gives retail's code and order (as in
 * Game/DiablonExecuter.cpp; see docs/research-notes.md). */
namespace boost {
template <> inline void checked_delete<Test::EffBelt::Impl>(Test::EffBelt::Impl *x) {
    Test::DeleteImpl(x);
}
} // namespace boost

namespace Test {

EffBelt::Impl::Impl(const boost::weak_ptr<Player::PlayerBase> &player, int count,
                    const UnkColor_8040D2EC &color, float width)
    : m_player(player), m_color(color), m_width(width), m_ring(count) {
    m_finished = false;
    m_visible = true;
}

EffBelt::Impl::Impl(int count, const UnkColor_8040D2EC &color, float width)
    : m_color(color), m_width(width), m_ring(count) {
    m_finished = false;
    m_visible = true;
}

EffBelt::Impl::~Impl() {}

/* Retail reads m_width before normalizing and keeps it in f31 across the call: GC/2.7 does that
 * when the width comes from the inline getter Width() and the scaled vector is copied with the
 * out-of-line assignment called directly. Inside AssignVector, Width() is two inline levels deep
 * and is called out of line; read as a member or through a local it is read after the call (wave
 * 41, probes/Game_EffBelt_W41b.py). */
void EffBelt::Impl::fn_802DE4B4(const Vec3f &position) {
    Vec3f direction;
    UnkBeltPoint_802DE894 *last = m_ring.fn_802DE76C(0);
    if (last != 0) {
        AssignVector(direction, fn_8040CEE8(&(const Vec3f &)((VectorOpFn)fn_8040CD74)(
                                    &last->m_position, &position)));
    } else {
        fn_800091D0(&direction, &(const Vec3f &)Vec3f(0.0f, 0.0f, -1.0f));
    }
    UnkQuatf_801B1DD4 rotation(fn_8040C874(&direction, 36.0f * (lbl_805FAD38 / 180.0f)));
    Vec3f side(0.0f, 1.0f, 0.0f);
    Vec3f across;
    AssignVector(across, fn_8040CFB8(&side, &direction));
    AssignVector(side, fn_8040CFB8(&direction, &across));
    fn_800091D0(&side, &(const Vec3f &)Scale(fn_8040CEE8(&side), Width()));
    m_ring.fn_802DE7A4(position, side, rotation);
}

/* Retail gives count r29 and the loop index r28 (the fade then takes count's) only when the empty
 * ring is tested on the member and count is declared after that early return (wave 42,
 * probes/Game_EffBelt_W42b.py; the alpha above is read the same way). Declared before the test,
 * GC/2.7 swaps the two whatever the order or scope of the other locals (about 70 shapes in waves
 * 39 to 41, probes/Game_EffBelt_R2.py to _W41c.py). */
bool EffBelt::Impl::fn_802DE314() {
    if (!m_player.expired()) {
        boost::shared_ptr<Player::PlayerBase> player = m_player.lock();
        m_visible = !player->vf_0x3C();
    }
    if (m_finished) {
        SubtractColor(m_color, UnkColor_8040D2D8(8, 0, 0, 0));
    }
    int alpha = m_color.m_a;
    if (m_color.m_a == 0) {
        return false;
    }
    if (m_ring.m_count == 0) {
        return true;
    }
    s32 count = m_ring.m_count;
    UnkBeltPoint_802DE894 *point = m_ring.fn_802DE76C(0);
    point->m_alpha = 0.0f;
    int i;
    for (i = 1; i < count; i++) {
        point = m_ring.fn_802DE76C(i);
        point->m_alpha = (int)alpha;
    }
    int fade = 0;
    for (i = count - 1; i >= count - 9; i--) {
        point = m_ring.fn_802DE76C(i);
        point->m_alpha = fade;
        fade += 0x20;
        if (fade > m_color.m_a) {
            break;
        }
    }
    return true;
}

/* Matching since wave 49 (agent g3, probes/Game_EffBelt_W49g3.py; t1's float-alpha lever,
 * probes/Game_EffBelt_W49t1b.py). Three things decided the order and registers that earlier waves
 * (23 rows, probes/Game_EffBelt_W4*.py) read as scheduling:
 * - the alpha passed as the float itself: (int)alpha left a clrlwi the store no longer used, the
 *   allocator deleted it, and both loop bodies were scheduled again after allocation, which put z's
 *   load ahead of y's;
 * - green read through an inline getter into a local ahead of the setter: the three colour loads
 *   have equal height and keep the frontend's order (the setter's arguments right to left, b, g,
 *   r), so green must be evaluated first, and as an inline's result it is numbered above blue and
 *   takes r6 (a plain local, or blue before green in the setter, loads in retail's order with the
 *   two registers swapped);
 * - in the second loop the vertex address written at each use instead of a pointer local: the
 *   index's mulli is then numbered after the red load (colsim: the only single change), which
 *   gives retail's r6-r9 and mulli r0. */
void EffBelt::Impl::fn_802DDF64() {
    RwIm3DVertex vertices[22];
    u32 srcBlend;
    u32 destBlend;
    u32 cullMode;
    u32 vertexAlpha;
    u32 fog;
    UnkBeltPoint_802DE894 *newest = m_ring.fn_802DE76C(0);
    UnkBeltPoint_802DE894 *point;
    int index = 1;
    point = m_ring.fn_802DE76C(index);
    if (m_visible && point != 0) {
        RwRenderStateGet(rwRENDERSTATESRCBLEND, &srcBlend);
        RwRenderStateGet(rwRENDERSTATEDESTBLEND, &destBlend);
        RwRenderStateGet(rwRENDERSTATECULLMODE, &cullMode);
        RwRenderStateGet(rwRENDERSTATEVERTEXALPHAENABLE, &vertexAlpha);
        RwRenderStateGet(rwRENDERSTATEFOGENABLE, &fog);
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA);
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDONE);
        RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE);
        RwRenderStateSet(rwRENDERSTATETEXTURERASTER, 0);
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, 1);
        RwRenderStateSet(rwRENDERSTATEFOGENABLE, 0);
        {
            Mtx34f turn;
            fn_8040C148(&turn, &(const Mtx34f &)fn_8040B228(&point->m_rotation));
            Vec3f side;
            fn_800091EC(&side, &point->m_side);
            for (int i = 0; i <= 10; i++) {
                RwIm3DVertex *vertex = &vertices[i * 2];
                u8 g = GreenOf(m_color);
                RwIm3DVertexSetRGBA(vertex, m_color.m_r, g, m_color.m_b, newest->m_alpha);
                float x = newest->m_position.x + side.x;
                float y = newest->m_position.y + side.y;
                float z = newest->m_position.z + side.z;
                vertex->objVertex.x = x;
                vertex->objVertex.y = y;
                vertex->objVertex.z = z;
                AssignVector(side, fn_8040B67C(&turn, &side));
            }
        }
        u32 parity = 0;
        while (point != 0) {
            Mtx34f turn;
            fn_8040C148(&turn, &(const Mtx34f &)fn_8040B228(&point->m_rotation));
            Vec3f side;
            fn_800091EC(&side, &point->m_side);
            parity ^= 1;
            for (int i = 0; i <= 10; i++) {
                u8 g = GreenOf(m_color);
                RwIm3DVertexSetRGBA(&vertices[parity + i * 2], m_color.m_r, g, m_color.m_b, point->m_alpha);
                float x = point->m_position.x + side.x;
                float y = point->m_position.y + side.y;
                float z = point->m_position.z + side.z;
                vertices[parity + i * 2].objVertex.x = x;
                vertices[parity + i * 2].objVertex.y = y;
                vertices[parity + i * 2].objVertex.z = z;
                AssignVector(side, fn_8040B67C(&turn, &side));
            }
            if (fn_8049A82C(vertices, 22, 0, 0x18) != 0) {
                fn_8049AAF8(rwPRIMTYPETRISTRIP);
            }
            point = m_ring.fn_802DE76C(++index);
        }
        fn_8049A90C();
        RwRenderStateSet(rwRENDERSTATEFOGENABLE, fog);
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, vertexAlpha);
        RwRenderStateSet(rwRENDERSTATECULLMODE, cullMode);
        RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend);
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend);
    }
}

EffBelt::EffBelt(const boost::weak_ptr<Player::PlayerBase> &player, int count,
                 const UnkColor_8040D2EC &color, float width)
    : Task(fn_80046178()->field_0x20), m_impl(new Impl(player, count, color, width)) {
    m_name = "Eff::Belt";
    m_flags |= 0x100;
}

EffBelt::EffBelt(int count, const UnkColor_8040D2EC &color, float width)
    : Task(fn_80046178()->field_0x20), m_impl(new Impl(count, color, width)) {
    m_name = "Eff::Belt";
    m_flags |= 0x100;
}

EffBelt::~EffBelt() {}

void EffBelt::Tick(float dt) {
    if (lbl_805EE1DC == 0) {
        if (!m_impl->fn_802DE314()) {
            m_flags |= 1;
        }
    }
    m_impl->fn_802DDF64();
}

// fn_802DDCC8: add position
void EffBelt::fn_802DDCC8(const Vec3f &position) {
    m_impl->fn_802DE4B4(position);
}

void EffBelt::fn_802DDC94() {
    m_impl->Finish();
}

} // namespace Test
