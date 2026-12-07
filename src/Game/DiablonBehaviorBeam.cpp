/* Boss::Diablon::Behavior::Beam (class name from RTTI): the Diablon behavior that fires the beam.
 * It has the parts charge and fire the beam (with a hint message), lets it fire for the beam time,
 * then has the parts stop and switches to the idle behavior once the parts are done (flag 4).
 * File name inferred from the class. Names marked "(name inferred)" are not original. Definitions
 * are in reverse address order (deferred inlining emits functions last-defined first). */
#include "Game/Diablon.h"
#include "boost/shared_ptr.hpp"
#include "size_assert.h"

/* The hint manager (class name unknown; see HintRing.cpp and EnemyHint.cpp). */
class UnkHintManager_801FB180;

/* The out-of-line copy of the inline accessor HintRing.cpp defines (0x80109D64). */
UnkHintManager_801FB180 *fn_80109D64();

extern "C" {
/* The hint manager showing message id of branch (see HintRing.cpp). */
s32 fn_801FAF00(UnkHintManager_801FB180 *manager, s32 id, s32 branch, int arg3, int arg4);
}

namespace Boss {
namespace Diablon {
namespace Behavior {

class Beam : public BehaviorBase {
  public:
    Beam(const boost::shared_ptr<Diablon> &owner) : BehaviorBase(owner, "Beam", 4) {}
    virtual ~Beam();
    virtual void vf_0x0C(int previous, const InitializeArgs &args);
    virtual void vf_0x10(int next);
    virtual void Tick(float dt);

    static boost::shared_ptr<BehaviorBase> fn_802E625C(const boost::shared_ptr<Diablon> &owner);
    static void fn_802E6258(void *executer);
    static void fn_802E6254(void *executer);

    /* 0x14 */ bool m_firing; /* the parts were told to fire and not yet to stop (name inferred) */
    /* 0x18 */ float m_timer;
    /* 0x1C */ s32 m_state;
};
SIZE_ASSERT(Beam, 0x20);

Beam::~Beam() {}

void Beam::vf_0x0C(int previous, const InitializeArgs &args) {
    m_owner->m_flags.Set(7);
    m_firing = false;
    m_state = 0;
}

void Beam::vf_0x10(int next) {
    m_owner->m_flags.Reset(7);
    if (m_firing && m_owner->m_executer != 0) {
        fn_802D9E4C(m_owner->m_executer, Parts::Action(7));
    }
}

void Beam::Tick(float dt) {
    switch (m_state) {
    case 0:
        fn_802D9E4C(m_owner->m_executer, Parts::Action(5));
        m_firing = true;
        m_state++;
        break;
    case 1:
        if (m_owner->m_flags.Test(4)) {
            fn_802D9E4C(m_owner->m_executer, Parts::Action(6));
            fn_802D9E4C(m_owner->m_executer, Parts::Action(13));
            fn_801FAF00(fn_80109D64(), m_owner->m_params->m_beamHintId, 0, 1, 0);
            m_timer = 0.0f;
            m_state++;
        }
        break;
    case 2:
        m_timer += dt;
        if (m_timer >= m_owner->m_params->m_beamTime && m_owner->m_flags.Test(4)) {
            m_state = 100;
        }
        break;
    case 100:
        fn_802D9E4C(m_owner->m_executer, Parts::Action(7));
        m_firing = false;
        m_state++;
        break;
    case 101:
        fn_802D9ED8(m_owner->m_executer, InitializeArgs(1));
        m_state++;
        break;
    }
}

boost::shared_ptr<BehaviorBase> Beam::fn_802E625C(const boost::shared_ptr<Diablon> &owner) {
    return boost::shared_ptr<BehaviorBase>(new Beam(owner));
}

void Beam::fn_802E6258(void *executer) {}

void Beam::fn_802E6254(void *executer) {}

/* The behavior table's entry (name inferred). */
// lbl_80507018: beam info
extern const Info lbl_80507018;
const Info lbl_80507018 = {Beam::fn_802E625C, Beam::fn_802E6258, Beam::fn_802E6254};

} // namespace Behavior
} // namespace Diablon
} // namespace Boss
