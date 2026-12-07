/* StageSequence::Manager (class name from RTTI; see Game/StageSequence.h): the GameSystem that
 * runs the stage sequence. Initialize creates the phase that SetNext chose and records its
 * number as the current sequence; IsFinished runs the phase until it ends. The file name and the
 * names marked "(name inferred)" are not original. Definitions are in reverse address order
 * (deferred inlining emits functions last-defined first). */
#include "Game/StageSequence.h"
#include "boost/shared_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* The game state (struct name unknown; see Game/AdvMemoryCheck.cpp). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0xCC];
    /* 0x0CC */ s32 m_sequence; /* the stage sequence playing (name inferred) */
    /* 0x0D0 */ u8 field_0xD0[0x150 - 0xD0];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

extern "C" {
/* Called when the sequence ends (behaviour unknown); fn_801E5840 takes fn_801E2128's result. */
void *fn_801E2128(void);
void fn_801E5840(void *arg0);
}

SIZE_ASSERT(StageSequence::Manager, 0x10);

namespace boost {

/* boost/shared_ptr.hpp only declares shared_ptr::reset, which the game has out of line; this unit
 * emits the copy for StageSequenceBase (boost 1.32's definition, as in Coaster.cpp). */
template <class T> inline void shared_ptr<T>::reset() {
    this_type().swap(*this);
}

} // namespace boost

namespace StageSequence {

/* The sequence the next Initialize starts, and the one playing (names inferred). */
// lbl_805EC170: next
static s32 lbl_805EC170 = -1;
static s32 lbl_805EC174 = -1;

Manager::Manager() : m_sequence(-1) {}

Manager::~Manager() {}

// fn_802CF1DC: set next
void Manager::fn_802CF1DC(s32 sequence) {
    lbl_805EC170 = sequence;
}

// fn_802CF1D4: get current
s32 Manager::fn_802CF1D4() {
    return lbl_805EC174;
}

bool Manager::vf_0x0C() {
    switch (lbl_805EC170) {
    case -1:
        m_phase.reset();
        break;
    case 0:
        m_phase.reset();
        m_sequence = lbl_805EC170;
        lbl_805EC174 = m_sequence;
        lbl_8057D6A0.m_sequence = m_sequence;
        m_phase = boost::shared_ptr<StageSequenceBase>(new PlayOnce::Phase);
        break;
    case 1:
        m_phase.reset();
        m_sequence = lbl_805EC170;
        lbl_805EC174 = m_sequence;
        lbl_8057D6A0.m_sequence = m_sequence;
        m_phase = boost::shared_ptr<StageSequenceBase>(new PlayStory::Phase);
        break;
    case 2:
        m_phase.reset();
        m_sequence = lbl_805EC170;
        lbl_805EC174 = m_sequence;
        lbl_8057D6A0.m_sequence = m_sequence;
        m_phase = boost::shared_ptr<StageSequenceBase>(new PlayEvent::Phase);
        break;
    case 3:
        m_phase.reset();
        m_sequence = lbl_805EC170;
        lbl_805EC174 = m_sequence;
        lbl_8057D6A0.m_sequence = m_sequence;
        m_phase = boost::shared_ptr<StageSequenceBase>(new Play2POnce::Phase);
        break;
    case 4:
        m_phase.reset();
        m_sequence = lbl_805EC170;
        lbl_805EC174 = m_sequence;
        lbl_8057D6A0.m_sequence = m_sequence;
        m_phase = boost::shared_ptr<StageSequenceBase>(new Play2PThree::Phase);
        break;
    case 5:
        m_phase.reset();
        m_sequence = lbl_805EC170;
        lbl_805EC174 = m_sequence;
        lbl_8057D6A0.m_sequence = m_sequence;
        m_phase = boost::shared_ptr<StageSequenceBase>(new MovieTest::Phase);
        break;
    case 6:
        m_phase.reset();
        m_sequence = lbl_805EC170;
        lbl_805EC174 = m_sequence;
        lbl_8057D6A0.m_sequence = m_sequence;
        m_phase = boost::shared_ptr<StageSequenceBase>(new PlayHard::Phase);
        break;
    case 7:
        m_phase.reset();
        m_sequence = lbl_805EC170;
        lbl_805EC174 = m_sequence;
        lbl_8057D6A0.m_sequence = m_sequence;
        m_phase = boost::shared_ptr<StageSequenceBase>(new PlayFlashback::Phase);
        break;
    }
    return true;
}

int Manager::vf_0x10() {
    if (m_phase && m_phase->Tick()) {
        return false;
    }
    return true;
}

bool Manager::vf_0x14() {
    lbl_805EC170 = -1;
    fn_801E5840(fn_801E2128());
    return true;
}

void Manager::vf_0x18() {
    if (m_phase) {
        m_phase->vf_0x10();
    }
}

} // namespace StageSequence
