/* The special weapons' set-up and clean-up for all of them (file and function names inferred; the
 * order of the calls is retail's). Definitions are in reverse address order (deferred inlining emits
 * functions last-defined first). */
#include "Game/WeaponSpecial.h"

void UnkWeaponSpecial_80275AC4::Initialize() {
    UnkWeaponSpecialKatana_80275D14::Initialize();
    WeaponSpecialSatelliteLaser::Initialize();
    UnkWeaponSpecialVacuumEgg_8027734C::Initialize();
    UnkWeaponSpecialOmochaoGun_802763AC::Initialize();
    UnkWeaponSpecialHealCannon_80275984::Initialize();
    UnkWeaponSpecialShadowRifle_80276EBC::Initialize();
}

void UnkWeaponSpecial_80275AC4::Finalize() {
    UnkWeaponSpecialKatana_80275D14::Finalize();
    WeaponSpecialSatelliteLaser::Finalize();
    UnkWeaponSpecialVacuumEgg_8027734C::Finalize();
    UnkWeaponSpecialOmochaoGun_802763AC::Finalize();
    UnkWeaponSpecialHealCannon_80275984::Finalize();
    UnkWeaponSpecialShadowRifle_80276EBC::Finalize();
}
