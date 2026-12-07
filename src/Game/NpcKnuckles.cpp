/* Player::Npc::Knuckles::NpcKnuckles (class name from RTTI; bases CharInfo, Player::PlayerObject,
 * Player::PlayerBase and Player::Npc::Npc): Knuckles, a partner that fights beside the player. The
 * NPC (named "Knuckles") is made by fn_8020F2FC, which Game/NpcMaker.cpp calls by its address for
 * character id 3: it registers the NPC, switches its control to 2 and returns it. Its setup (slot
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
namespace Knuckles {
/* The Knuckles NPC's motion (Game/NpcKnucklesMotion.cpp; only its maker is declared here). */
class MotionImpl {
  public:
    static Task *fn_8020D394(Task *parent, const boost::shared_ptr<Npc> &npc);
};
} // namespace Knuckles
} // namespace Npc
} // namespace Player

extern "C" {
/* The character's sound task, and its control and behavior factories (behaviour inferred). */
Task *fn_802DB73C(Task *parent, const shared_ptr<PlayerBase> &player);
shared_ptr<Player::Control::Factory> fn_802970D8(const shared_ptr<Npc> &npc);
shared_ptr<Player::Behavior::Factory> fn_80295DE4(const shared_ptr<Npc> &npc);
}

/* The NPC's name, which is also its root task's (name inferred). */
static const char lbl_804EE598[] = "Knuckles";

/* The range the constructor sets at 0x274 (name inferred). */
// lbl_805EFCD0: value 274
static const float lbl_805EFCD0 = NpcValue(5.0f);

namespace Player {
namespace Npc {
namespace Knuckles {

class NpcKnuckles : public Npc {
  public:
    NpcKnuckles();
    virtual ~NpcKnuckles();
    virtual void vf_0x30();

    /* Makes the NPC. */
    static shared_ptr<Npc> fn_8020F7C4();
};
SIZE_ASSERT(NpcKnuckles, 0x294);

shared_ptr<Npc> NpcKnuckles::fn_8020F7C4() {
    shared_ptr<Npc> npc = shared_ptr<Npc>(new NpcKnuckles);
    npc->m_self = npc;
    npc->vf_0x30();
    return npc;
}

NpcKnuckles::NpcKnuckles() : Npc(2, 3, lbl_804EE598, 2) {
    field_0x274 = lbl_805EFCD0;
    fn_80073820(this, lbl_805EFCD0);
}

NpcKnuckles::~NpcKnuckles() {}

void NpcKnuckles::vf_0x30() {
    shared_ptr<Npc> npc = boost::dynamic_pointer_cast<Npc>(m_self.lock());
    m_layerTask = fn_80075E30(fn_801EB304(fn_8001C4F8(), 7), npc);
    m_rootTask = new Task(fn_801EB304(fn_8001C4F8(), 13));
    m_rootTask->m_name = lbl_804EE598;
    fn_800B8310(m_layerTask, m_self);
    PlayerBase::vf_0x30();
    m_target = new NpcTarget(npc);
    new Controller(m_layerTask, npc);
    fn_80094088(m_rootTask, npc);
    SonicType::SonicTypeExecuter::fn_80072030(m_rootTask, npc);
    Knuckles::MotionImpl::fn_8020D394(m_rootTask, npc);
    new Attack(m_rootTask, npc);
    new Effect(m_rootTask, npc);
    fn_802DB73C(m_rootTask, npc);
    *reinterpret_cast<UnkPlayerPart_80095BD4 **>(field_0x244 + (0x248 - 0x244)) =
        new UnkPlayerPart_80095BD4(npc);
    fn_8009EBC8(m_task, fn_802970D8(npc));
    fn_800A8078(m_behaviors, fn_80295DE4(npc));
    fn_8007398C(this);
}

} // namespace Knuckles
} // namespace Npc
} // namespace Player

/* Makes the Knuckles NPC, registers it with the NPCs and starts its control 2 (name inferred). */
extern "C" weak_ptr<CharInfo> fn_8020F2FC(void) {
    shared_ptr<Npc> npc = Player::Npc::Knuckles::NpcKnuckles::fn_8020F7C4();
    if (npc) {
        fn_80074D94(fn_8006F754(), npc);
        fn_8009EBA4(npc->m_task, &Player::Control::InitializeArgs(2));
        fn_800A871C(fn_8006F8D0(npc.get()), 1);
    }
    return npc;
}
