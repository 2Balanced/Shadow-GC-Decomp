/* Player::Npc::Omega::NpcOmega (class name from RTTI): the Omega NPC (named "Omega"). fn_80213AC4,
 * its maker for Game/NpcMaker.cpp, creates it, registers it with the NPCs and switches its control
 * to 2. The unit has the shape of Game/NpcOmega.cpp. Its setup (slot 0x30) builds the NPC's tasks below a task of its own, as Boss Sonic's does
 * (Game/BossSonic.cpp): the controller, the sound, the Sonic-type executer
 * (Game/SonicTypeExecuter.cpp), the motion (Game/NpcOmegaMotion.cpp), the attack and the effect,
 * then its aim (Player::Npc::NpcTarget) and the Sonic-type control and behavior factories
 * (Game/SonicTypeControlFactory.cpp, Game/SonicTypeBehaviorFactory.cpp). File name from the class.
 * Function and member names are inferred. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). */
#include "Game/Npc.h"
#include "Game/NpcTarget.h"
#include "Game/Player.h"
#include "Game/PlayerControl.h"
#include "Game/PlayerFactory.h"
#include "Game/Task.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using boost::shared_ptr;
using boost::weak_ptr;
using Player::PlayerBase;
using Player::Npc::Npc;

struct UnkCharManager_8006F754;
struct UnkNpcRecord_8006F8D0;

namespace Player {

/* Controller, Attack and Effect (class names from RTTI): tasks of a player character. Only their
 * constructors (0x8009ED38, 0x80077B1C, 0x800A2EC8) are called here. */
class Controller : public Task {
  public:
    Controller(Task *parent, const shared_ptr<PlayerBase> &player);

    /* 0x28 */ u8 field_0x28[0x30 - 0x28];
};
SIZE_ASSERT(Controller, 0x30);

class Attack : public Task {
  public:
    Attack(Task *parent, const shared_ptr<PlayerBase> &player);

    /* 0x28 */ u8 field_0x28[0x30 - 0x28];
};
SIZE_ASSERT(Attack, 0x30);

class Effect : public Task {
  public:
    Effect(Task *parent, const shared_ptr<PlayerBase> &player);

    /* 0x28 */ u8 field_0x28[0x30 - 0x28];
};
SIZE_ASSERT(Effect, 0x30);

namespace Npc {

/* The Sonic-type NPCs' executer (Game/SonicTypeExecuter.cpp; only its maker is declared here). */
namespace SonicType {
class SonicTypeExecuter {
  public:
    static SonicTypeExecuter *fn_80072030(Task *parent, const shared_ptr<Npc> &npc);
};
} // namespace SonicType

/* Omega's motion (Game/NpcOmegaMotion.cpp; only its maker is declared here). */
namespace Omega {
class MotionImpl {
  public:
    static Task *fn_802142A4(Task *parent, const shared_ptr<Npc> &npc);
};
} // namespace Omega

} // namespace Npc
} // namespace Player

/* What a player keeps at 0x248 (class unknown): a pointer to a 0x2C-byte object made for the
 * player (constructor 0x80095BD4). */
struct UnkPlayerPart_80095BD4 {
    UnkPlayerPart_80095BD4(const shared_ptr<PlayerBase> &player);

    /* 0x0 */ void *m_object;
};
SIZE_ASSERT(UnkPlayerPart_80095BD4, 0x4);

extern "C" {
void *fn_8001C4F8(void);
Task *fn_801EB304(void *root, int layer);
/* Task makers of a character (behaviour inferred from their sizes; fn_802DB784 makes Omega's sound,
 * Game/PlayerShadowSound.cpp). */
Task *fn_80075E30(Task *parent, const shared_ptr<Npc> &npc);
Task *fn_800B8310(Task *parent, const weak_ptr<PlayerBase> &player);
void fn_80094088(Task *parent, const shared_ptr<PlayerBase> &player);
Task *fn_802DB784(Task *parent, const shared_ptr<PlayerBase> &player);
/* Hands the controller its control factory and the executer its behavior factory. */
void fn_8009EBC8(Task *controller, const shared_ptr<Player::Control::Factory> &factory);
void fn_800A8078(Player::Behavior::UnkBehaviorExecuter_800A7F14 *behaviors,
                 const shared_ptr<Player::Behavior::Factory> &factory);
/* The Sonic-type factories (Game/SonicTypeControlFactory.cpp, Game/SonicTypeBehaviorFactory.cpp). */
shared_ptr<Player::Control::Factory> fn_802970D8(const shared_ptr<Npc> &npc);
shared_ptr<Player::Behavior::Factory> fn_80295DE4(const shared_ptr<Npc> &npc);
/* NPC helpers (behaviour inferred; see Game/BossSonic.cpp). */
void fn_80073820(Npc *npc, float range);
void fn_8007398C(Npc *npc);
/* The NPC manager: registers an NPC (behaviour inferred). */
UnkCharManager_8006F754 *fn_8006F754(void);
void fn_80074D94(UnkCharManager_8006F754 *manager, const shared_ptr<Npc> &npc);
/* Switches the control of the character's controller (see Game/BossSonicControlRestart.cpp). */
void fn_8009EBA4(Task *controller, const Player::Control::InitializeArgs *args);
/* An NPC's record and a setting of it (behaviour unknown). */
UnkNpcRecord_8006F8D0 *fn_8006F8D0(Npc *npc);
void fn_800A871C(UnkNpcRecord_8006F8D0 *record, int arg);
}

/* A value (name inferred). As a call it is not a constant expression, so the constant below is
 * stored by the static initializer, as in retail (as in Game/BossSonic.cpp). */
inline float Value(float value) {
    return value;
}

/* The NPC's name, which is also its root task's (name inferred). */
static const char lbl_805F6B58[] = "Omega";

/* The range the constructor sets (name inferred). */
static const float lbl_805EFD08 = Value(7.5f);

/* Sets the NPC's range at 0x274 and passes it on (meaning inferred; the value stays in the
 * argument register for both). */
inline void fn_80168798(Npc *npc, float range) {
    npc->field_0x274 = range;
    fn_80073820(npc, range);
}

namespace Player {
namespace Npc {
namespace Omega {

class NpcOmega : public Npc {
  public:
    NpcOmega();
    virtual ~NpcOmega();
    virtual void vf_0x30();

    /* Makes Omega. */
    static shared_ptr<Npc> fn_80213F84();
};
SIZE_ASSERT(NpcOmega, 0x294);

shared_ptr<Npc> NpcOmega::fn_80213F84() {
    shared_ptr<Npc> npc = shared_ptr<Npc>(new NpcOmega);
    npc->m_self = npc;
    npc->vf_0x30();
    return npc;
}

NpcOmega::NpcOmega() : Npc(2, 6, lbl_805F6B58, 2) {
    fn_80168798(this, lbl_805EFD08);
}

NpcOmega::~NpcOmega() {}

void NpcOmega::vf_0x30() {
    shared_ptr<Npc> npc = boost::dynamic_pointer_cast<Npc>(m_self.lock());
    m_layerTask = fn_80075E30(fn_801EB304(fn_8001C4F8(), 7), npc);
    m_rootTask = new Task(fn_801EB304(fn_8001C4F8(), 13));
    m_rootTask->m_name = lbl_805F6B58;
    fn_800B8310(m_layerTask, m_self);
    PlayerBase::vf_0x30();
    m_target = new NpcTarget(npc);
    new Controller(m_layerTask, npc);
    fn_80094088(m_rootTask, npc);
    SonicType::SonicTypeExecuter::fn_80072030(m_rootTask, npc);
    MotionImpl::fn_802142A4(m_rootTask, npc);
    new Attack(m_rootTask, npc);
    new Effect(m_rootTask, npc);
    fn_802DB784(m_rootTask, npc);
    *reinterpret_cast<UnkPlayerPart_80095BD4 **>(field_0x244 + (0x248 - 0x244)) =
        new UnkPlayerPart_80095BD4(npc);
    fn_8009EBC8(m_task, fn_802970D8(npc));
    fn_800A8078(m_behaviors, fn_80295DE4(npc));
    fn_8007398C(this);
}

} // namespace Omega
} // namespace Npc
} // namespace Player

using Player::Npc::Omega::NpcOmega;

/* Creates Omega, registers it with the NPCs and starts its control 2 (name inferred). */
extern "C" weak_ptr<CharInfo> fn_80213AC4(void) {
    shared_ptr<Npc> npc = NpcOmega::fn_80213F84();
    if (npc) {
        fn_80074D94(fn_8006F754(), npc);
        fn_8009EBA4(npc->m_task, &Player::Control::InitializeArgs(2));
        fn_800A871C(fn_8006F8D0(npc.get()), 1);
    }
    return npc;
}
