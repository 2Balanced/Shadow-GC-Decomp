#ifndef SHADOW_GAME_TORNADO_H
#define SHADOW_GAME_TORNADO_H

#include "Game/GadgetCharInfo.h"
#include "boost/shared_ptr.hpp"
#include "size_assert.h"

class Tornado;

/* TornadoCharInfo (class name from RTTI): the character info a TORNADO gadget registers with the
 * character list, so that a TORNADO_COLLI gadget can find the tornado of its number (Game/Tornado.cpp;
 * member names inferred). */
class TornadoCharInfo : public GadgetCharInfo {
  public:
    TornadoCharInfo(Tornado *tornado) : GadgetCharInfo(0x2A), m_tornado(tornado) {}
    virtual ~TornadoCharInfo();

    /* Sets the word at 0x5C, the character list's group (name inferred). */
    void SetGroup(s32 group) {
        field_0x5C = group;
    }

    /* Hands info to the tornado when its number is id; whether it did (name inferred; 0x800DF2C0). */
    bool fn_800DF2C0(int id, boost::shared_ptr<CharInfo> info);

    /* 0x6C */ Tornado *m_tornado;
};
SIZE_ASSERT(TornadoCharInfo, 0x70);

#endif
