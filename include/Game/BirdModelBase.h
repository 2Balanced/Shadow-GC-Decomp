#ifndef GAME_BIRDMODELBASE_H
#define GAME_BIRDMODELBASE_H

#include "Game/CharInfo.h"
#include "Game/MathTypes.h"
#include "boost/scoped_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* The motion table a bird's model is built with (layout in Game/AirBoltModel.cpp; the motion
 * object at 0x8022F058 reads it). */
struct UnkBirdMotionTable_8022F058;

namespace Vehicle {
namespace BirdBase {

/* Vehicle::BirdBase::BirdModelBase (class name from RTTI; Game/BirdModelBase.cpp): the model and
 * motion of a flying vehicle (Vehicle::AirBoltModel, Vehicle::AirWingModel). Its state lives in an
 * Impl that picks the flying motion from the owner's heading. Member and function names are
 * inferred. */
class BirdModelBase {
  public:
    class Impl;

    BirdModelBase(CharInfo *owner, const UnkBirdMotionTable_8022F058 *table);
    virtual ~BirdModelBase();

    /* Passes arg on to the motion object (0x8022EC24; meaning unknown). */
    void fn_802C8F14(void *arg);
    /* Pauses the motion and drops a pending pause request. */
    void fn_802C8F3C();
    /* Asks the motion to pause or resume on the next Update. */
    void fn_802C8F60();
    /* The motion's current time (meaning inferred). */
    float fn_802C8F98();
    /* The model's frame number index (meaning inferred). */
    void *fn_802C8FC4(int index);
    /* Places the model. */
    void fn_802C9000(const Vec3f *position, const Vec3f *rotation);
    /* Switches the flying state (meanings inferred from the motions each one plays). */
    void fn_802C9044(int state);
    void fn_802C9068(float dt);

    /* 0x4 */ boost::scoped_ptr<Impl> m_impl;
};
SIZE_ASSERT(BirdModelBase, 0x8);

} // namespace BirdBase
} // namespace Vehicle

#endif
