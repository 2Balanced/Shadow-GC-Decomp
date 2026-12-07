/* Player::Npc::EggMonitor::NpcEggMonitor (class name from RTTI; bases CharInfo,
 * Player::PlayerObject, Player::PlayerBase and Player::Npc::Npc): the Egg Monitor, a flying
 * partner. The NPC (named "EggMonitor") is made by fn_802102C4, which Game/NpcMaker.cpp calls by
 * its address for character id 11: it registers the NPC, switches its control to 2 and returns it.
 * Its setup (slot 0x30) builds the NPC's tasks below a task of its own: the controller, the sound,
 * the executer, the motion, the attack and the effect, then its aim (Player::Npc::NpcTarget) and
 * its control and behavior factories, as Game/BossSonic.cpp does. File name from the class.
 * Function and member names are inferred. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). */
#include "Game/NpcCharacter.h"
#include "Game/NpcTarget.h"
#include "size_assert.h"

using boost::shared_ptr;
using boost::weak_ptr;
using Player::PlayerBase;
using Player::Npc::Npc;

namespace Player {
namespace Npc {
namespace EggMonitor {
/* The EggMonitor NPC's motion (Game/NpcEggMonitorMotion.cpp; only its maker is declared here). */
class MotionImpl {
  public:
    static Task *fn_801FD67C(Task *parent, const boost::shared_ptr<Npc> &npc);
};
} // namespace EggMonitor
} // namespace Npc
} // namespace Player

extern "C" {
/* The character's sound task, and its control and behavior factories (behaviour inferred). */
Task *fn_802DB6F4(Task *parent, const shared_ptr<PlayerBase> &player);
shared_ptr<Player::Control::Factory> fn_8029642C(const shared_ptr<Npc> &npc);
shared_ptr<Player::Behavior::Factory> fn_80296A90(const shared_ptr<Npc> &npc);
}

/* The NPC's name, which is also its root task's (name inferred). */
static const char lbl_804EE838[] = "EggMonitor";

/* The range the constructor sets at 0x274 and the one it passes on (names inferred). */
// lbl_805EFCE0: value 274
static const float lbl_805EFCE0 = NpcValue(5.0f);
static const float lbl_805EFCE4 = NpcValue(2.0f);

/* The game state (struct name unknown; see Game/MissionManager.h): the stage played. */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0xA8];
    /* 0x0A8 */ s32 m_stage; /* (name inferred) */
    /* 0x0AC */ u8 field_0xAC[0x150 - 0xAC];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* Sets a flag of the NPC (behaviour unknown). */
extern "C" void fn_80073A14(Npc *npc, int arg);

namespace Player {
namespace Npc {
namespace EggMonitor {

class NpcEggMonitor : public Npc {
  public:
    NpcEggMonitor();
    virtual ~NpcEggMonitor();
    virtual void vf_0x30();

    /* Makes the NPC. */
    static shared_ptr<Npc> fn_802107B0();
};
SIZE_ASSERT(NpcEggMonitor, 0x294);

shared_ptr<Npc> NpcEggMonitor::fn_802107B0() {
    shared_ptr<Npc> npc = shared_ptr<Npc>(new NpcEggMonitor);
    npc->m_self = npc;
    npc->vf_0x30();
    return npc;
}

NpcEggMonitor::NpcEggMonitor() : Npc(2, 0xB, lbl_804EE838, 0) {
    field_0x274 = lbl_805EFCE0;
    fn_80073820(this, lbl_805EFCE4);
    if (lbl_8057D6A0.m_stage == 0x192) {
        fn_80073A14(this, 2);
    }
}

NpcEggMonitor::~NpcEggMonitor() {}

void NpcEggMonitor::vf_0x30() {
    shared_ptr<Npc> npc = boost::dynamic_pointer_cast<Npc>(m_self.lock());
    m_layerTask = fn_80075E30(fn_801EB304(fn_8001C4F8(), 7), npc);
    m_rootTask = new Task(fn_801EB304(fn_8001C4F8(), 13));
    m_rootTask->m_name = lbl_804EE838;
    fn_800B8310(m_layerTask, m_self);
    PlayerBase::vf_0x30();
    m_target = new NpcTarget(npc);
    new Controller(m_layerTask, npc);
    fn_80094088(m_rootTask, npc);
    FlyType::FlyTypeExecuter::fn_801EC2B8(m_rootTask, npc);
    EggMonitor::MotionImpl::fn_801FD67C(m_rootTask, npc);
    new Attack(m_rootTask, npc);
    new Effect(m_rootTask, npc);
    fn_802DB6F4(m_rootTask, npc);
    *reinterpret_cast<UnkPlayerPart_80095BD4 **>(field_0x244 + (0x248 - 0x244)) =
        new UnkPlayerPart_80095BD4(npc);
    fn_8009EBC8(m_task, fn_8029642C(npc));
    fn_800A8078(m_behaviors, fn_80296A90(npc));
    fn_8007398C(this);
}

} // namespace EggMonitor
} // namespace Npc
} // namespace Player

/* Makes the EggMonitor NPC, registers it with the NPCs and starts its control 2 (name inferred). */
extern "C" weak_ptr<CharInfo> fn_802102C4(void) {
    shared_ptr<Npc> npc = Player::Npc::EggMonitor::NpcEggMonitor::fn_802107B0();
    if (npc) {
        fn_80074D94(fn_8006F754(), npc);
        fn_8009EBA4(npc->m_task, &Player::Control::InitializeArgs(2));
        fn_800A871C(fn_8006F8D0(npc.get()), 1);
    }
    return npc;
}
