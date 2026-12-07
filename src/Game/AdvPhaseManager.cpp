/* The front-end phase manager (class name unknown; Game/AdvPhaseManager.h): the singleton behind
 * fn_801E5E00 that Game/AdvFolder.cpp runs every frame. It runs one AdvReal phase at a time,
 * creating each through a shared_ptr<AdvBase>. A translation unit of its own: retail's sections for
 * it start on the 8-byte boundaries that end the folder's (see Game/AdvFolder.cpp). File name from
 * the header; all names are inferred. Definitions are in reverse address order (deferred inlining
 * emits functions last-defined first). */
#include "Game/AdvBase.h"
#include "Game/AdvPhaseManager.h"
#include "boost/shared_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* boost/shared_ptr.hpp only declares shared_ptr::reset, which the game has out of line; this unit
 * emits the copy for AdvBase (boost 1.32's definition). */
namespace boost {
template <> inline void shared_ptr<AdvReal::AdvBase>::reset() {
    this_type().swap(*this);
}
} // namespace boost

/* The phases the manager creates (class names from the RTTI of their shared_ptr control blocks),
 * declared as far as creating and deleting them needs. Each is 8 bytes. */
namespace AdvReal {

#define ADV_DECLARE_PHASE(ctorArgs)                                                                 \
    class Phase : public AdvBase {                                                                  \
      public:                                                                                       \
        Phase ctorArgs;                                                                             \
        virtual ~Phase();                                                                           \
        virtual bool Tick();                                                                        \
        virtual bool Draw();                                                                        \
                                                                                                    \
        /* 0x4 */ void *m_impl;                                                                     \
    };

namespace Title {
ADV_DECLARE_PHASE(())
}
namespace Option {
ADV_DECLARE_PHASE(())
}
namespace StoryLibrary {
ADV_DECLARE_PHASE((int mode))
}
namespace Synopsis {
ADV_DECLARE_PHASE(())
}
namespace SelectMode {
ADV_DECLARE_PHASE(())
}
namespace BattleMode {
ADV_DECLARE_PHASE(())
}
namespace Movie {
ADV_DECLARE_PHASE(())
}
namespace MemoryCheck {
ADV_DECLARE_PHASE(())
}
namespace Logo {
ADV_DECLARE_PHASE(())
}

#undef ADV_DECLARE_PHASE

} // namespace AdvReal

UnkManager_801E5E00::UnkManager_801E5E00() {
    m_request = 1;
}

extern "C" bool fn_802B7528(UnkManager_801E5E00 *manager, s32 id) {
    manager->m_request = id;
    return true;
}

bool UnkManager_801E5E00::fn_802B74D8() {
    fn_802B6470();
    if (m_phase.get() != 0) {
        return m_phase->Tick();
    }
    return false;
}

bool UnkManager_801E5E00::fn_802B7498() {
    if (m_phase.get() != 0) {
        return m_phase->vf_0x10();
    }
    return false;
}

void UnkManager_801E5E00::fn_802B6470() {
    if (m_request != m_current) {
        m_current = m_request;
        m_phase.reset();
        switch (m_current) {
        case 0:
            break;
        case 1:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::Title::Phase);
            break;
        case 2:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::Option::Phase);
            break;
        case 3:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::StoryLibrary::Phase(0));
            break;
        case 4:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::StoryLibrary::Phase(1));
            break;
        case 5:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::Synopsis::Phase);
            break;
        case 6:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::SelectMode::Phase);
            break;
        case 7:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::BattleMode::Phase);
            break;
        case 8:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::Movie::Phase);
            break;
        case 9:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::MemoryCheck::Phase);
            break;
        case 10:
            m_phase = boost::shared_ptr<AdvReal::AdvBase>(new AdvReal::Logo::Phase);
            break;
        }
    }
}
