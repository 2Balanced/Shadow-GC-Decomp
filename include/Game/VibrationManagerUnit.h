#ifndef GAME_VIBRATIONMANAGERUNIT_H
#define GAME_VIBRATIONMANAGERUNIT_H

#include "boost/scoped_ptr.hpp"
#include "boost/shared_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

namespace Vibration {

class Request;
/* The requests and the server of one pad (class name unknown; Game/VibrationManagerUnit.cpp). */
class UnkManagerUnitImpl_8034C85C;

/* Vibration::ManagerUnit (class name from the RTTI of its shared_ptr control block): the vibration
 * of one pad, which the vibration manager (Game/VibrationManagerTask.cpp) keeps for each pad. Its
 * implementation lives in Game/VibrationManagerUnit.cpp. Member names are inferred. */
class ManagerUnit {
  public:
    ManagerUnit(int pad);
    ~ManagerUnit();
    /* Drops the requests and stops the motor. */
    void fn_8034C7EC();
    /* Plays the requests for dt seconds; mode is the manager's state. */
    void fn_8034C7C8(float dt, int mode);
    /* The player the pad belongs to, or -1. */
    void fn_8034C7BC(int player);
    void fn_8034C774(boost::shared_ptr<Request> request);
    void fn_8034C72C(boost::shared_ptr<Request> request);
    void fn_8034C708();

    /* 0x0 */ boost::scoped_ptr<UnkManagerUnitImpl_8034C85C> m_impl;
};
SIZE_ASSERT(ManagerUnit, 0x4);

/* How many requests a handle has room for at first: one for each pad (Game/VibrationManagerTask.cpp;
 * name inferred). */
extern const u32 lbl_805FA370;

} // namespace Vibration

#endif
