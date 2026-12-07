#ifndef GAME_NPCCHARACTER_H
#define GAME_NPCCHARACTER_H

/* What the NPC character units share (Game/NpcEspio.cpp, Game/NpcVector.cpp, Game/NpcRouge.cpp,
 * Game/NpcBee.cpp and Game/NpcAmy.cpp): the tasks a character's setup (slot 0x30) builds and the
 * functions it calls. Declared as Game/BossSonic.cpp declares them; names inferred. */
#include "Game/Npc.h"
#include "Game/NpcTarget.h"
#include "Game/Player.h"
#include "Game/PlayerControl.h"
#include "Game/PlayerFactory.h"
#include "Game/Task.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

struct UnkCharManager_8006F754;
struct UnkNpcRecord_8006F8D0;

namespace Player {

/* Controller, Attack and Effect (class names from RTTI): tasks of a player character. Only their
 * constructors (0x8009ED38, 0x80077B1C, 0x800A2EC8) are called here. */
class Controller : public Task {
  public:
    Controller(Task *parent, const boost::shared_ptr<PlayerBase> &player);

    /* 0x28 */ u8 field_0x28[0x30 - 0x28];
};
SIZE_ASSERT(Controller, 0x30);

class Attack : public Task {
  public:
    Attack(Task *parent, const boost::shared_ptr<PlayerBase> &player);

    /* 0x28 */ u8 field_0x28[0x30 - 0x28];
};
SIZE_ASSERT(Attack, 0x30);

class Effect : public Task {
  public:
    Effect(Task *parent, const boost::shared_ptr<PlayerBase> &player);

    /* 0x28 */ u8 field_0x28[0x30 - 0x28];
};
SIZE_ASSERT(Effect, 0x30);

namespace Npc {

/* The executers of the Sonic-type and the flying NPCs (Game/SonicTypeExecuter.cpp,
 * Game/FlyTypeExecuter.cpp; only their makers are declared here). */
namespace SonicType {
class SonicTypeExecuter {
  public:
    static SonicTypeExecuter *fn_80072030(Task *parent, const boost::shared_ptr<Npc> &npc);
};
} // namespace SonicType

namespace FlyType {
class FlyTypeExecuter {
  public:
    static FlyTypeExecuter *fn_801EC2B8(Task *parent, const boost::shared_ptr<Npc> &npc);
};
} // namespace FlyType

} // namespace Npc
} // namespace Player

/* What a player keeps at 0x248 (class unknown): a pointer to a 0x2C-byte object made for the
 * player (constructor 0x80095BD4). */
struct UnkPlayerPart_80095BD4 {
    UnkPlayerPart_80095BD4(const boost::shared_ptr<Player::PlayerBase> &player);

    /* 0x0 */ void *m_object;
};
SIZE_ASSERT(UnkPlayerPart_80095BD4, 0x4);

extern "C" {
void *fn_8001C4F8(void);
Task *fn_801EB304(void *root, int layer);
/* Task makers of a character (see Game/BossSonic.cpp). */
Task *fn_80075E30(Task *parent, const boost::shared_ptr<Player::Npc::Npc> &npc);
Task *fn_800B8310(Task *parent, const boost::weak_ptr<Player::PlayerBase> &player);
void fn_80094088(Task *parent, const boost::shared_ptr<Player::PlayerBase> &player);
/* Hands the controller its control factory and the executer its behavior factory. */
void fn_8009EBC8(Task *controller, const boost::shared_ptr<Player::Control::Factory> &factory);
void fn_800A8078(Player::Behavior::UnkBehaviorExecuter_800A7F14 *behaviors,
                 const boost::shared_ptr<Player::Behavior::Factory> &factory);
/* NPC helpers (see Game/BossSonic.cpp). */
void fn_80073820(Player::Npc::Npc *npc, float range);
void fn_8007398C(Player::Npc::Npc *npc);
/* The NPC manager: registers an NPC (behaviour inferred). */
UnkCharManager_8006F754 *fn_8006F754(void);
void fn_80074D94(UnkCharManager_8006F754 *manager, const boost::shared_ptr<Player::Npc::Npc> &npc);
/* Switches the control of the character's controller (see Game/BossSonicControlRestart.cpp). */
void fn_8009EBA4(Task *controller, const Player::Control::InitializeArgs *args);
/* An NPC's record and a setting of it (behaviour unknown). */
UnkNpcRecord_8006F8D0 *fn_8006F8D0(Player::Npc::Npc *npc);
void fn_800A871C(UnkNpcRecord_8006F8D0 *record, int arg);
}

/* A value (name inferred). As a call it is not a constant expression, so the constants of the
 * units are stored by their static initializers, as in retail (as in Game/BossSonic.cpp). */
inline float NpcValue(float value) {
    return value;
}

/* Sets the NPC's range at 0x274 and passes it on (meaning inferred; the value stays in the
 * argument register for both; as in Game/BossSonic.cpp). */
inline void SetNpcRange(Player::Npc::Npc *npc, float range) {
    npc->field_0x274 = range;
    fn_80073820(npc, range);
}

#endif
