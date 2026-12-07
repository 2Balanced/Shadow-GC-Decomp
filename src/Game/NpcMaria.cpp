/* Player::Npc::Maria::NpcMaria (class name from RTTI; bases CharInfo, Player::PlayerObject,
 * Player::PlayerBase and Player::Npc::Npc): Maria, a partner that follows the player. The NPC
 * (named "Maria") is made by fn_802112C4, which Game/NpcMaker.cpp calls by its address for
 * character id 9: it registers the NPC, switches its control to 2 and returns it. Its setup (slot
 * 0x30) builds the NPC's tasks below a task of its own: the controller, the sound, the executer,
 * the motion, the attack and the effect, then its aim (Player::Npc::NpcTarget) and its control and
 * behavior factories, as Game/BossSonic.cpp does. File name from the class. Function and member
 * names are inferred. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first). */
#include "Game/NpcCharacter.h"
#include "Game/NpcTarget.h"
#include "size_assert.h"

using boost::shared_ptr;
using boost::weak_ptr;
using Player::PlayerBase;
using Player::Npc::Npc;

namespace Player {
namespace Npc {
namespace Maria {
/* The Maria NPC's motion (Game/NpcMariaMotion.cpp; only its maker is declared here). */
class MotionImpl {
  public:
    static Task *fn_80211AA4(Task *parent, const boost::shared_ptr<Npc> &npc);
};
} // namespace Maria
} // namespace Npc
} // namespace Player

extern "C" {
/* The character's sound task, and its control and behavior factories (behaviour inferred). */
Task *fn_802DB760(Task *parent, const shared_ptr<PlayerBase> &player);
shared_ptr<Player::Control::Factory> fn_802970D8(const shared_ptr<Npc> &npc);
shared_ptr<Player::Behavior::Factory> fn_80295DE4(const shared_ptr<Npc> &npc);
}

/* The NPC's name, which is also its root task's (name inferred). */
static const char lbl_805F6B00[] = "Maria";

/* The range the constructor sets at 0x274 (name inferred). */
// lbl_805EFCF8: value 274
static const float lbl_805EFCF8 = NpcValue(7.0f);

namespace Player {
namespace Npc {
namespace Maria {

class NpcMaria : public Npc {
  public:
    NpcMaria();
    virtual ~NpcMaria();
    virtual void vf_0x30();

    /* Makes the NPC. */
    static shared_ptr<Npc> fn_80211784();
};
SIZE_ASSERT(NpcMaria, 0x294);

shared_ptr<Npc> NpcMaria::fn_80211784() {
    shared_ptr<Npc> npc = shared_ptr<Npc>(new NpcMaria);
    npc->m_self = npc;
    npc->vf_0x30();
    return npc;
}

NpcMaria::NpcMaria() : Npc(2, 9, lbl_805F6B00, 2) {
    field_0x274 = lbl_805EFCF8;
    fn_80073820(this, lbl_805EFCF8);
}

NpcMaria::~NpcMaria() {}

void NpcMaria::vf_0x30() {
    shared_ptr<Npc> npc = boost::dynamic_pointer_cast<Npc>(m_self.lock());
    m_layerTask = fn_80075E30(fn_801EB304(fn_8001C4F8(), 7), npc);
    m_rootTask = new Task(fn_801EB304(fn_8001C4F8(), 13));
    m_rootTask->m_name = lbl_805F6B00;
    fn_800B8310(m_layerTask, m_self);
    PlayerBase::vf_0x30();
    m_target = new NpcTarget(npc);
    new Controller(m_layerTask, npc);
    fn_80094088(m_rootTask, npc);
    SonicType::SonicTypeExecuter::fn_80072030(m_rootTask, npc);
    Maria::MotionImpl::fn_80211AA4(m_rootTask, npc);
    new Attack(m_rootTask, npc);
    new Effect(m_rootTask, npc);
    fn_802DB760(m_rootTask, npc);
    *reinterpret_cast<UnkPlayerPart_80095BD4 **>(field_0x244 + (0x248 - 0x244)) =
        new UnkPlayerPart_80095BD4(npc);
    fn_8009EBC8(m_task, fn_802970D8(npc));
    fn_800A8078(m_behaviors, fn_80295DE4(npc));
    fn_8007398C(this);
}

} // namespace Maria
} // namespace Npc
} // namespace Player

/* Makes the Maria NPC, registers it with the NPCs and starts its control 2 (name inferred). */
extern "C" weak_ptr<CharInfo> fn_802112C4(void) {
    shared_ptr<Npc> npc = Player::Npc::Maria::NpcMaria::fn_80211784();
    if (npc) {
        fn_80074D94(fn_8006F754(), npc);
        fn_8009EBA4(npc->m_task, &Player::Control::InitializeArgs(2));
        fn_800A871C(fn_8006F8D0(npc.get()), 1);
    }
    return npc;
}
