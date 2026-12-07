/* SonicteamUSA::System::Range::RangePlane (class name and base from RTTI): a box (RangeBox) of shape
 * kind 4. It tests other shapes as the box does, through its own table of the box's tests (indexed
 * by the other shape's kind). Member names and meanings are inferred. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first). */
#define RANGE_UNIT
#include "Game/RangeBox.h"
#include "Game/RangeBase.h"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>

using SonicteamUSA::System::CharaColli::CharaColliBase;
using SonicteamUSA::System::Range::RangeBase;
using SonicteamUSA::System::Range::RangeBox;

namespace SonicteamUSA {
namespace System {
namespace Range {

class RangePlane : public RangeBox {
  public:
    RangePlane(const UnkColliShapeDesc_80037668 *desc, const Vec3f *position, const Vec3f *rotation, s32 order,
               boost::weak_ptr<CharaColliBase> owner);
    virtual ~RangePlane();
    virtual bool vf_0x48(RangeBase *other);
};

} // namespace Range
} // namespace System
} // namespace SonicteamUSA

using SonicteamUSA::System::Range::RangePlane;

extern "C" {
/* The box's tests (Game/RangeBox.cpp) and the capsule's and cylinder's tests against a box
 * (Game/RangeCapsule.cpp, Game/RangeCylinder.cpp). */
bool fn_8002A67C(RangeBase *box, RangeBase *sphere);
bool fn_80029ED0(RangeBase *box, RangeBase *other);
bool fn_8002EC10(RangeBase *capsule, RangeBase *box);
bool fn_80031EEC(RangeBase *cylinder, RangeBase *box);
}

typedef bool (*HitFn)(RangeBase *self, RangeBase *other);

static bool fn_8003496C(RangeBase *self, RangeBase *other);
static bool fn_8003494C(RangeBase *self, RangeBase *other);
static bool fn_80034920(RangeBase *self, RangeBase *other);
static bool fn_800348F4(RangeBase *self, RangeBase *other);
static bool fn_800348D4(RangeBase *self, RangeBase *other);

/* The tests by the other shape's kind (sphere, box, capsule, cylinder, plane). */
// lbl_8051CC48: hit table
static HitFn lbl_8051CC48[] = {fn_8003496C, fn_8003494C, fn_80034920, fn_800348F4, fn_800348D4};

RangePlane::RangePlane(const UnkColliShapeDesc_80037668 *desc, const Vec3f *position, const Vec3f *rotation,
                       s32 order, boost::weak_ptr<CharaColliBase> owner)
    : RangeBox(desc, position, rotation, order, owner) {
    m_priority = 4;
    vf_0x50(position, rotation, order);
    vf_0x58();
}

RangePlane::~RangePlane() {}

bool RangePlane::vf_0x48(RangeBase *other) {
    return lbl_8051CC48[other->m_priority](this, other);
}

static bool fn_8003496C(RangeBase *self, RangeBase *other) {
    return fn_8002A67C(self, other);
}

// fn_8003494C: hit box
static bool fn_8003494C(RangeBase *self, RangeBase *other) {
    return fn_80029ED0(self, other);
}

// fn_80034920: hit capsule
static bool fn_80034920(RangeBase *self, RangeBase *other) {
    return fn_8002EC10(other, self);
}

// fn_800348F4: hit cylinder
static bool fn_800348F4(RangeBase *self, RangeBase *other) {
    return fn_80031EEC(other, self);
}

// fn_800348D4: hit plane
static bool fn_800348D4(RangeBase *self, RangeBase *other) {
    return fn_80029ED0(self, other);
}
