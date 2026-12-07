/* @unnamed@NpcControlNoControl_cpp@::NpcNoControl (class name from RTTI; base
 * Player::Control::ControlBase): the control of an NPC that does nothing (control 3 of the NPC
 * control factories). fn_8006D150 makes one; other units call it by its address, so it keeps that
 * name. File name from the RTTI name; function names are inferred.
 *
 * The unit also holds ControlBase's destructor, its slot 0x18 and its vtable. They are the weak
 * copies of inline functions: the unit is the first ControlBase user in link order, so its copies
 * are the ones linked. Written so (defined `inline` here; the shared header keeps them out of line
 * for every other unit), ControlBase has no key function in this unit and its vtable is generated
 * at the end of the unit, behind NpcNoControl's: that is retail's .data (NpcNoControl's base list
 * and vtable, then ControlBase's) and .rodata order (NpcNoControl's RTTI name before ControlBase's).
 * With ~ControlBase as this unit's key function, ControlBase's vtable and name came first and the
 * flip failed on three addi immediates. The shared_ptr destructors stay inline (no
 * BOOST_SP_EXTERN_COUNTED_DESTRUCTORS), which keeps ~ControlBase out of line in ~NpcNoControl as
 * in retail; their weak copies fold into the earlier units' at link time. NpcNoControl's members
 * are out of line, defined in reverse address order (deferred inlining emits functions
 * last-defined first). */
#define BOOST_SP_EXTERN_BASE_DESTRUCTOR
#include "Game/Player.h"
#include "Game/PlayerControl.h"
#include "boost/shared_ptr.hpp"
#include "size_assert.h"

using boost::shared_ptr;
using Player::PlayerBase;
using Player::Control::ControlBase;

namespace Player {
namespace Control {

inline ControlBase::~ControlBase() {}

inline void ControlBase::vf_0x18() {}

} // namespace Control
} // namespace Player

namespace {

class NpcNoControl : public ControlBase {
  public:
    NpcNoControl(const shared_ptr<PlayerBase> &player) : ControlBase(player, lbl_805E3E78, 3) {}
    virtual ~NpcNoControl();
    virtual void vf_0x0C();
    virtual void vf_0x10();
    virtual void vf_0x14(float dt);

    static const char *lbl_805E3E78;
};
SIZE_ASSERT(NpcNoControl, 0x14);

const char *NpcNoControl::lbl_805E3E78 = "NpcNoControl";

NpcNoControl::~NpcNoControl() {}

void NpcNoControl::vf_0x0C() {}

void NpcNoControl::vf_0x10() {}

void NpcNoControl::vf_0x14(float dt) {}

} // namespace

extern "C" ControlBase *fn_8006D150(const shared_ptr<PlayerBase> &player) {
    return new NpcNoControl(player);
}

/* The unit's .sbss (0x805EE2F0): the instance pointer of the development defaults that
 * Game/SetManagerTask.cpp makes on first use (fn_800CBAA4). It starts a .sbss of its own (8-aligned,
 * with four bytes free on each side) somewhere between Game/WeaponStickBase.cpp and
 * Game/NpcControlRestartFollow.cpp, whose units in between have no other .sbss; the place is
 * chosen, not known (wave 51). Name unknown. */
void *lbl_805EE2F0;
