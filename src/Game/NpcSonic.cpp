/* Player::Npc::Sonic::NpcSonic (class name from RTTI; bases CharInfo, Player::PlayerObject,
 * Player::PlayerBase and Player::Npc::Npc): Sonic, a partner that fights beside the player. The NPC
 * (named "Sonic") is made by fn_8020FAE4, which Game/NpcMaker.cpp calls by its address for
 * character id 1: it registers the NPC, switches its control to 2 and returns it. Its setup (slot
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
namespace Sonic {
/* The Sonic NPC's motion (Game/NpcSonicMotion.cpp; only its maker is declared here). */
class MotionImpl {
  public:
    static Task *fn_8006C0B0(Task *parent, const boost::shared_ptr<Npc> &npc);
};
} // namespace Sonic
} // namespace Npc
} // namespace Player

extern "C" {
/* The character's sound task, and its control and behavior factories (behaviour inferred). */
Task *fn_802DB7CC(Task *parent, const shared_ptr<PlayerBase> &player);
shared_ptr<Player::Control::Factory> fn_802970D8(const shared_ptr<Npc> &npc);
shared_ptr<Player::Behavior::Factory> fn_80295DE4(const shared_ptr<Npc> &npc);
}

/* The NPC's name, which is also its root task's (name inferred). */
static const char lbl_805F6AE0[] = "Sonic";

/* The range the constructor sets at 0x274 (name inferred). */
// lbl_805EFCD8: value 274
static const float lbl_805EFCD8 = NpcValue(5.0f);

namespace Player {
namespace Npc {
namespace Sonic {

class NpcSonic : public Npc {
  public:
    NpcSonic();
    virtual ~NpcSonic();
    virtual void vf_0x30();

    /* Makes the NPC. */
    static shared_ptr<Npc> fn_8020FFA4();
};
SIZE_ASSERT(NpcSonic, 0x294);

shared_ptr<Npc> NpcSonic::fn_8020FFA4() {
    shared_ptr<Npc> npc = shared_ptr<Npc>(new NpcSonic);
    npc->m_self = npc;
    npc->vf_0x30();
    return npc;
}

NpcSonic::NpcSonic() : Npc(2, 1, lbl_805F6AE0, 2) {
    field_0x274 = lbl_805EFCD8;
    fn_80073820(this, lbl_805EFCD8);
}

NpcSonic::~NpcSonic() {}

void NpcSonic::vf_0x30() {
    shared_ptr<Npc> npc = boost::dynamic_pointer_cast<Npc>(m_self.lock());
    m_layerTask = fn_80075E30(fn_801EB304(fn_8001C4F8(), 7), npc);
    m_rootTask = new Task(fn_801EB304(fn_8001C4F8(), 13));
    m_rootTask->m_name = lbl_805F6AE0;
    fn_800B8310(m_layerTask, m_self);
    PlayerBase::vf_0x30();
    m_target = new NpcTarget(npc);
    new Controller(m_layerTask, npc);
    fn_80094088(m_rootTask, npc);
    SonicType::SonicTypeExecuter::fn_80072030(m_rootTask, npc);
    Sonic::MotionImpl::fn_8006C0B0(m_rootTask, npc);
    new Attack(m_rootTask, npc);
    new Effect(m_rootTask, npc);
    fn_802DB7CC(m_rootTask, npc);
    *reinterpret_cast<UnkPlayerPart_80095BD4 **>(field_0x244 + (0x248 - 0x244)) =
        new UnkPlayerPart_80095BD4(npc);
    fn_8009EBC8(m_task, fn_802970D8(npc));
    fn_800A8078(m_behaviors, fn_80295DE4(npc));
    fn_8007398C(this);
}

} // namespace Sonic
} // namespace Npc
} // namespace Player

/* Makes the Sonic NPC, registers it with the NPCs and starts its control 2 (name inferred). */
extern "C" weak_ptr<CharInfo> fn_8020FAE4(void) {
    shared_ptr<Npc> npc = Player::Npc::Sonic::NpcSonic::fn_8020FFA4();
    if (npc) {
        fn_80074D94(fn_8006F754(), npc);
        fn_8009EBA4(npc->m_task, &Player::Control::InitializeArgs(2));
        fn_800A871C(fn_8006F8D0(npc.get()), 1);
    }
    return npc;
}
