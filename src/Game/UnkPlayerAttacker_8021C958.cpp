/* A one-function unit between ElecPillar and Meteor: it tells whether a character is one of the
 * playable characters (its word at 0x5C is 1, as for players, and its kind is 1, 2 or 3). Enemy
 * code (BkChaos, BkLarva, EnemyBaseAI, EnemyStatusCommon) asks it about whoever hit them, through
 * the C name fn_8021C958, so the function keeps that name. It sits after ElecPillar's template
 * instance, so it cannot be part of that unit; it owns no data. No RTTI names the file; its name
 * is this project's own. */
#include "Game/CharInfo.h"
#include "boost/shared_ptr.hpp"

extern "C" {
bool fn_8021C958(const boost::shared_ptr<CharInfo> &character) {
    CharInfo *info = character.get();
    if (info->field_0x5C == 1) {
        if (info->fn_802380AC() == 1 || info->fn_802380AC() == 2 || info->fn_802380AC() == 3) {
            return true;
        }
    }
    return false;
}
}
