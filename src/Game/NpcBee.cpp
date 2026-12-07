/* Player::Npc::Bee::NpcBee (class name from RTTI; base Player::Npc::Npc): Bee as a
 * non-player character (named "Bee"). fn_802187E4 makes it for the NPC maker
 * (Game/NpcMaker.cpp): it registers the NPC, switches its control to 2 and returns it. Its setup
 * (slot 0x30) builds the NPC's tasks below a task of its own: the controller, the executer of the
 * flying NPCs, the motion (Game/NpcBeeMotion.cpp), the attack, the effect and the sound,
 * then its aim and its control and behavior factories. The unit has the shape of
 * Game/BossSonic.cpp. File name from the class. Function and member names are inferred.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined
 * first). */
#include "Game/NpcCharacter.h"
#include "Game/Npc.h"
#include "Game/Player.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using boost::shared_ptr;
using boost::weak_ptr;
using Player::PlayerBase;
using Player::Npc::Npc;

extern "C" {
/* Bee's sound (Game/PlayerShadowSound.cpp) and the flying NPCs' factories
 * (Game/FlyTypeControlFactory.cpp, Game/FlyTypeBehaviorFactory.cpp). */
Task *fn_802DB6AC(Task *parent, const shared_ptr<PlayerBase> &player);
shared_ptr<Player::Control::Factory> fn_8029642C(const shared_ptr<Npc> &npc);
shared_ptr<Player::Behavior::Factory> fn_80296A90(const shared_ptr<Npc> &npc);
}

/* The NPC's name, which is also its root task's (name inferred). */
static const char lbl_805F6C18[] = "Bee";

/* The two ranges the constructor sets (names inferred). */
// lbl_805EFD28: value 274
static const float lbl_805EFD28 = NpcValue(3.5f);
static const float lbl_805EFD2C = NpcValue(2.0f);

namespace Player {
namespace Npc {
namespace Bee {

/* Bee's motion (Game/NpcBeeMotion.cpp; only its maker is declared here). */
class MotionImpl {
  public:
    static Task *fn_80218FD0(Task *parent, const boost::shared_ptr<Npc> &npc);
};

class NpcBee : public Npc {
  public:
    NpcBee();
    virtual ~NpcBee();
    virtual void vf_0x30();

    /* Makes Bee and sets it up. */
    static shared_ptr<Npc> fn_80218CA8();
};
SIZE_ASSERT(NpcBee, 0x294);

shared_ptr<Npc> NpcBee::fn_80218CA8() {
    shared_ptr<Npc> npc = shared_ptr<Npc>(new NpcBee);
    npc->m_self = npc;
    npc->vf_0x30();
    return npc;
}

NpcBee::NpcBee() : Npc(2, 0xA, lbl_805F6C18, 2) {
    field_0x274 = lbl_805EFD28;
    fn_80073820(this, lbl_805EFD2C);
}

NpcBee::~NpcBee() {}

void NpcBee::vf_0x30() {
    shared_ptr<Npc> npc = boost::dynamic_pointer_cast<Npc>(m_self.lock());
    m_layerTask = fn_80075E30(fn_801EB304(fn_8001C4F8(), 7), npc);
    m_rootTask = new Task(fn_801EB304(fn_8001C4F8(), 13));
    m_rootTask->m_name = lbl_805F6C18;
    fn_800B8310(m_layerTask, m_self);
    PlayerBase::vf_0x30();
    m_target = new NpcTarget(npc);
    new Controller(m_layerTask, npc);
    fn_80094088(m_rootTask, npc);
    FlyType::FlyTypeExecuter::fn_801EC2B8(m_rootTask, npc);
    MotionImpl::fn_80218FD0(m_rootTask, npc);
    new Attack(m_rootTask, npc);
    new Effect(m_rootTask, npc);
    fn_802DB6AC(m_rootTask, npc);
    *reinterpret_cast<UnkPlayerPart_80095BD4 **>(field_0x244 + (0x248 - 0x244)) =
        new UnkPlayerPart_80095BD4(npc);
    fn_8009EBC8(m_task, fn_8029642C(npc));
    fn_800A8078(m_behaviors, fn_80296A90(npc));
    fn_8007398C(this);
}

} // namespace Bee
} // namespace Npc
} // namespace Player

using Player::Npc::Bee::NpcBee;

/* Makes Bee, registers it with the NPCs and starts its control 2 (name inferred). */
extern "C" weak_ptr<CharInfo> fn_802187E4(void) {
    shared_ptr<Npc> npc = NpcBee::fn_80218CA8();
    if (npc) {
        fn_80074D94(fn_8006F754(), npc);
        fn_8009EBA4(npc->m_task, &Player::Control::InitializeArgs(2));
        fn_800A871C(fn_8006F8D0(npc.get()), 1);
    }
    return npc;
}
