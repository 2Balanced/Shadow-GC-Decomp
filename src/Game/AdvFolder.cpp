/* AdvReal::AdvFolder (class name from RTTI; its task name is the same string): the front-end task.
 * It sets up the front-end managers, picks the first phase from the stage sequence that just ended
 * (none: the memory card check; a story: the story library, ...) and then runs the phase manager
 * (Game/AdvPhaseManager.cpp) every frame. File name from the class. Names marked "(name inferred)"
 * are not original. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first).
 *
 * Retail's range 0x802B61B8..0x802B7CC0 holds two translation units, this one and the phase
 * manager's: every data section of this one ends padded to 8 bytes (the 4-byte gap after
 * "AdvReal::AdvFolder" in .rodata, the 4 bytes after the float constant in .sdata2), and the
 * manager's sections start on those boundaries, as with Game/Mission.cpp's four units. Written as
 * one unit, GC/2.7 packed the manager's first RTTI name right behind the folder's name, 8 bytes
 * short of retail. */
#include "Game/AdvPhaseManager.h"
#include "Game/StageSequence.h"
#include "Game/Task.h"
#include "boost/shared_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* An object holding a number display, kept in a function-local static (class name unknown; its
 * constructor 0x80353AB0 and the functions 0x80353A70 and 0x80353A90 are in another unit). */
class TGiNumberDisplay;

class UnkDisplayHolder_80353AB0 {
  public:
    /* A weak copy at 0x80353AB0 (it calls the inline shared_ptr constructor, so it is not
     * inlined, and neither is GetInstance). */
    UnkDisplayHolder_80353AB0() : field_0x8(0) {}

    /* The holder, created on first use (name inferred). */
    static UnkDisplayHolder_80353AB0 *fn_802B61F4() {
        if (lbl_805F0504 == 0) {
            static UnkDisplayHolder_80353AB0 holder;
            lbl_805F0504 = &holder;
        }
        return lbl_805F0504;
    }

    static UnkDisplayHolder_80353AB0 *lbl_805F0504;

    /* 0x0 */ boost::shared_ptr<TGiNumberDisplay> m_display;
    /* 0x8 */ u32 field_0x8;
};
SIZE_ASSERT(UnkDisplayHolder_80353AB0, 0xC);

UnkDisplayHolder_80353AB0 *UnkDisplayHolder_80353AB0::lbl_805F0504;

class UnkManager_801E5D48;
class UnkManager_801E5CF8;

extern "C" {
/* The CSD project cache (Game/AdvCsdCache.cpp) and the two calls the folder makes on it when it
 * starts (nothing) and ends (empties it) (behaviour inferred). */
void *fn_801E5F0C(void);
void fn_802B5858(void *cache);
void fn_802B5838(void *cache);
/* Two more front-end managers and their start and end calls (behaviour unknown). */
UnkManager_801E5D48 *fn_801E5D48(void);
void fn_802BF1BC(UnkManager_801E5D48 *manager);
void fn_802BF184(UnkManager_801E5D48 *manager);
UnkManager_801E5CF8 *fn_801E5CF8(void);
void fn_802C8338(UnkManager_801E5CF8 *manager);
void fn_802C8308(UnkManager_801E5CF8 *manager);
/* The number display holder's start and end calls (behaviour unknown). */
void fn_80353A90(UnkDisplayHolder_80353AB0 *holder);
void fn_80353A70(UnkDisplayHolder_80353AB0 *holder);
/* Called on the frames the phase manager reports false (behaviour unknown). */
void fn_801D2FD4(void);
/* (behaviour unknown; see AdvMovie.cpp) */
void fn_80173834(int arg0, float time);
}
namespace AdvReal {

class AdvFolder : public Task {
  public:
    AdvFolder(Task *parent);
    virtual ~AdvFolder();
    virtual void Tick(float dt);

    /* Starts the front-end managers and requests the first phase (name inferred). */
    void fn_802B62AC();
    /* Shuts the front-end managers down (name inferred). */
    void fn_802B61B8();
};
SIZE_ASSERT(AdvFolder, 0x28);

AdvFolder::AdvFolder(Task *parent) : Task(parent) {
    m_name = "AdvReal::AdvFolder";
    m_flags |= 0x100;
    fn_802B62AC();
    fn_80173834(1, 0.0f);
}

AdvFolder::~AdvFolder() {
    fn_802B61B8();
}

void AdvFolder::Tick(float dt) {
    if (fn_801E5E00()->fn_802B74D8()) {
        fn_801E5E00()->fn_802B7498();
    } else {
        fn_801D2FD4();
    }
}

void AdvFolder::fn_802B62AC() {
    fn_802B5858(fn_801E5F0C());
    fn_802BF1BC(fn_801E5D48());
    fn_802C8338(fn_801E5CF8());
    fn_80353A90(UnkDisplayHolder_80353AB0::fn_802B61F4());
    switch (StageSequence::Manager::fn_802CF1D4()) {
    case -1:
        fn_802B7528(fn_801E5E00(), 9);
        break;
    case 3:
    case 4:
        fn_802B7528(fn_801E5E00(), 7);
        break;
    case 1:
        fn_802B7528(fn_801E5E00(), 3);
        break;
    case 0:
        fn_802B7528(fn_801E5E00(), 6);
        break;
    case 7:
        fn_802B7528(fn_801E5E00(), 4);
        break;
    case 2:
    case 5:
    case 6:
    default:
        fn_802B7528(fn_801E5E00(), 1);
        break;
    }
}


void AdvFolder::fn_802B61B8() {
    fn_802B5838(fn_801E5F0C());
    fn_802BF184(fn_801E5D48());
    fn_802C8308(fn_801E5CF8());
    fn_80353A70(UnkDisplayHolder_80353AB0::fn_802B61F4());
}

} // namespace AdvReal
