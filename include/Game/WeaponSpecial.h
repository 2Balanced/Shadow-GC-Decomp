#ifndef GAME_WEAPONSPECIAL_H
#define GAME_WEAPONSPECIAL_H

/* The special weapons' set-up and clean-up. Each UnkWeaponSpecial_80275AC4<Name>.cpp unit defines a pair, which
 * Game/WeaponSpecial.cpp calls for all of them (namespace names follow the RTTI name
 * WeaponSpecialSatelliteLaser::SatelliteLaser; function names inferred). */
namespace UnkWeaponSpecial_80275AC4 {
/* Called from 0x8005E26C and 0x8005E300 (behaviour inferred). */
void Finalize();
void Initialize();
} // namespace UnkWeaponSpecial_80275AC4

namespace UnkWeaponSpecialKatana_80275D14 {
void Initialize();
void Finalize();
} // namespace UnkWeaponSpecialKatana_80275D14

namespace WeaponSpecialSatelliteLaser {
void Initialize();
void Finalize();
} // namespace WeaponSpecialSatelliteLaser

namespace UnkWeaponSpecialVacuumEgg_8027734C {
void Initialize();
void Finalize();
} // namespace UnkWeaponSpecialVacuumEgg_8027734C

namespace UnkWeaponSpecialOmochaoGun_802763AC {
void Initialize();
void Finalize();
} // namespace UnkWeaponSpecialOmochaoGun_802763AC

namespace UnkWeaponSpecialHealCannon_80275984 {
void Initialize();
void Finalize();
} // namespace UnkWeaponSpecialHealCannon_80275984

namespace UnkWeaponSpecialShadowRifle_80276EBC {
void Initialize();
void Finalize();
} // namespace UnkWeaponSpecialShadowRifle_80276EBC

#endif
