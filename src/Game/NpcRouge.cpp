/* Player::Npc::Rouge::NpcRouge (class name from RTTI; base Player::Npc::Npc): Rouge as a
 * non-player character (named "Rouge"). fn_802174EC makes it for the NPC maker
 * (Game/NpcMaker.cpp): it registers the NPC, switches its control to 2 and returns it. Its setup
 * (slot 0x30) builds the NPC's tasks below a task of its own: the controller, the executer of the
 * Sonic-type NPCs, the motion (Game/NpcRougeMotion.cpp), the attack, the effect and the sound,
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
/* Rouge's sound (Game/PlayerShadowSound.cpp) and the Sonic-type NPCs' factories
 * (Game/SonicTypeControlFactory.cpp, Game/SonicTypeBehaviorFactory.cpp). */
Task *fn_802DB7A8(Task *parent, const shared_ptr<PlayerBase> &player);
shared_ptr<Player::Control::Factory> fn_802970D8(const shared_ptr<Npc> &npc);
shared_ptr<Player::Behavior::Factory> fn_80295DE4(const shared_ptr<Npc> &npc);
}

/* The NPC's name, which is also its root task's (name inferred). */
static const char lbl_805F6BE8[] = "Rouge";

/* The range the constructor sets (name inferred). */
static const float lbl_805EFD20 = NpcValue(4.5f);

namespace Player {
namespace Npc {
namespace Rouge {

/* Rouge's motion (Game/NpcRougeMotion.cpp; only its maker is declared here). */
class MotionImpl {
  public:
    static Task *fn_80217CCC(Task *parent, const boost::shared_ptr<Npc> &npc);
};

class NpcRouge : public Npc {
  public:
    NpcRouge();
    virtual ~NpcRouge();
    virtual void vf_0x30();

    /* Makes Rouge and sets it up. */
    static shared_ptr<Npc> fn_802179AC();
};
SIZE_ASSERT(NpcRouge, 0x294);

shared_ptr<Npc> NpcRouge::fn_802179AC() {
    shared_ptr<Npc> npc = shared_ptr<Npc>(new NpcRouge);
    npc->m_self = npc;
    npc->vf_0x30();
    return npc;
}

NpcRouge::NpcRouge() : Npc(2, 5, lbl_805F6BE8, 2) {
    SetNpcRange(this, lbl_805EFD20);
}

NpcRouge::~NpcRouge() {}

void NpcRouge::vf_0x30() {
    shared_ptr<Npc> npc = boost::dynamic_pointer_cast<Npc>(m_self.lock());
    m_layerTask = fn_80075E30(fn_801EB304(fn_8001C4F8(), 7), npc);
    m_rootTask = new Task(fn_801EB304(fn_8001C4F8(), 13));
    m_rootTask->m_name = lbl_805F6BE8;
    fn_800B8310(m_layerTask, m_self);
    PlayerBase::vf_0x30();
    m_target = new NpcTarget(npc);
    new Controller(m_layerTask, npc);
    fn_80094088(m_rootTask, npc);
    SonicType::SonicTypeExecuter::fn_80072030(m_rootTask, npc);
    MotionImpl::fn_80217CCC(m_rootTask, npc);
    new Attack(m_rootTask, npc);
    new Effect(m_rootTask, npc);
    fn_802DB7A8(m_rootTask, npc);
    *reinterpret_cast<UnkPlayerPart_80095BD4 **>(field_0x244 + (0x248 - 0x244)) =
        new UnkPlayerPart_80095BD4(npc);
    fn_8009EBC8(m_task, fn_802970D8(npc));
    fn_800A8078(m_behaviors, fn_80295DE4(npc));
    fn_8007398C(this);
}

} // namespace Rouge
} // namespace Npc
} // namespace Player

using Player::Npc::Rouge::NpcRouge;

/* Makes Rouge, registers it with the NPCs and starts its control 2 (name inferred). */
extern "C" weak_ptr<CharInfo> fn_802174EC(void) {
    shared_ptr<Npc> npc = NpcRouge::fn_802179AC();
    if (npc) {
        fn_80074D94(fn_8006F754(), npc);
        fn_8009EBA4(npc->m_task, &Player::Control::InitializeArgs(2));
        fn_800A871C(fn_8006F8D0(npc.get()), 1);
    }
    return npc;
}
