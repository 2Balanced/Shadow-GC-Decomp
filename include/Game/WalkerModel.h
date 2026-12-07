#ifndef GAME_WALKERMODEL_H
#define GAME_WALKERMODEL_H

#include "Game/CharInfo.h"
#include "boost/scoped_ptr.hpp"
#include "size_assert.h"

namespace Vehicle {

class WalkerModelImpl;

/* The model and motion of the walker (Vehicle::Walker; Game/WalkerModel.cpp). Its state lives in a
 * Vehicle::WalkerModelImpl (class name from the RTTI of a bound callback's type), so the class name
 * is inferred from it. Constructor 0x8020E39C, destructor 0x8020E2E0; the other functions are
 * declared by the units that call them. */
class UnkWalkerModel_8020E2E0 {
  public:
    UnkWalkerModel_8020E2E0(CharInfo *owner);
    ~UnkWalkerModel_8020E2E0();

    /* 0x0 */ boost::scoped_ptr<WalkerModelImpl> m_impl;
};
SIZE_ASSERT(UnkWalkerModel_8020E2E0, 0x4);

} // namespace Vehicle

#endif
