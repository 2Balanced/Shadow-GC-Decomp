# Names audit (wave 54)

Every non-placeholder name in `config/GUPE8P/symbols.txt` checked against the game's own evidence, as
CONTRIBUTING.md ('Names') requires: the RTTI type-name strings in the DOL, its other strings, the
compiler's own name forms, and the libraries' names. Placeholders (`fn_`, `lbl_`, `@N`, `$N`,
`jumptable_`, `Unk<Kind>_<address>`) are not listed. The plan that removes the invented names is
`tools/apply_names_plan.py`; its data is the table in [Invented names](#invented-names).

Owner ruling after wave 54: the CRI libraries' public names stay. The 31 exported CRI globals the plan had
turned into placeholders (`adxf_*`, `cvfs_*`, `gcci_*`, `mwsfcre_*`, `sfxcnv_*`, `axrna_*`, `sfx_tag_*`, `mwPlyPause`)
were restored and dropped from the plan; their rows below are kept for the record. File-local CRI internals and
offset-named globals (`mwsfcre_wk48`, `cvfs_x484`) remain placeholders.

Audit state: wave 54 worktree N1 (symbols.txt before the plan was applied). Strings are quoted by their
DOL address; read them with `build/GUPE8P/asm` or the DOL. Totals:

| Category | Symbols | Meaning |
|---|---:|---|
| Game RTTI / compiler-mangled | 16838 | every class in the name is named by an RTTI string; the member is a compiler name (`__ct`, `__dt`, `__vt`, `__RTTI`, operators, `__sinit_<file>`, `init$N`) or a placeholder |
| Game string | 14 | the name is spelled by a game string (`Class::Member` or a whole string) |
| Library | 6878 | Dolphin SDK, MSL, MW runtime, MetroTRK, RenderWare, CRI, boost, linker: vendored header, the library's own strings, or the library's published API |
| Library, unverified | 609 | Dolphin SDK / RenderWare internals that no repo header or DOL string confirms |
| Function-local statics | 405 | `name$N` / `name$localstaticN$fn`: local-variable names, which CONTRIBUTING allows |
| INVENTED (symbol names) | 11272 | no evidence |
| INVENTED (type names only) | 1674 | the member is fine but a class in the name has no RTTI or library evidence |
| **Total** | **37690** | |

## RTTI names that differ from the project's

Checked: every RTTI record (2217 type-name strings, from the `__RTTI__` symbols and the 1634 vtables
`tools/class_catalog.py` finds) against the project's name for that type at the record, at the vtable
(`__vt__`), at the destructor slot and at every method in the vtable; every class name in symbols.txt
against the RTTI qualified names; and every `<Name>_<address>` placeholder against RTTI class names.
Template arguments are compared too (the `CResourceBase<Chao::CSD::Project>` case, fixed before this
audit, would show here). Findings:

| # | Project name | Game name (evidence) | Where | Action |
|---|---|---|---|---|
| 1 | `__RTTI__19TPjsEventActionData` at 0x805E6814 and `__RTTI__4Task` at 0x805E681C | the record at 0x805E6814 points to the string `Task` (0x805F4C40), the one at 0x805E681C to `TPjsEventActionData` (0x804C3740) | Game/PjsEventActionScene (Matching) | labels swapped in symbols.txt; **applied by the plan** (the unit stays Matching, DOL OK) |
| 2 | `RwTexDictionary_80430DE8` | `RwTexDictionary` (RTTI 0x804ABBE8 `RwTexDictionary *`, 0x804ABC74 `TOneFileAsync<RwTexDictionary>`) | src/Game/EffectLensFlareRW3.cpp; `SetParts__21UnkLensFlare_80431FDCFP24RwTexDictionary_80430DE8...` at 0x80431D18 | `python tools/rename_class.py RwTexDictionary_80430DE8 RwTexDictionary`; **applied by the plan** |
| 3 | `Chao::CSD::RwTexDictionary` | global `RwTexDictionary` (same RTTI strings) | include/Game/CsdRW.h (declared inside `namespace Chao::CSD`), `__ct__Q34Chao3CSD12CRasterArrayFPQ34Chao3CSD15RwTexDictionary` at 0x80363AB4 | manual: declare `struct RwTexDictionary;` at global scope in CsdRW.h and drop the `Chao::CSD::` qualifier at its uses (rename_class cannot move a type out of a namespace); re-pair 0x80363AB4. Not applied |
| 4 | global `CollisionResultList` | `SonicteamUSA::System::Collision::CollisionResultList` (RTTI 0x804B6C90, 0x804B6E98) | `PushOut__FP11SweepVectorP19CollisionResultList` at 0x8026EF38; global declarations in src/Game/CameraModeGeneral.cpp, CharaColliBase.cpp, CharaColliManager.cpp, CollisionResult.cpp, EggMecaCtrlUnit.cpp, FleetHolder.cpp, MeteorsHolder.cpp, PJSCameraCollisionQuery.cpp, PlayerCharaColliImpl.cpp, StageCameraPostProcess.cpp | manual: wrap each declaration in `namespace SonicteamUSA { namespace System { namespace Collision {` (the class already has that name in other units). `rename_class.py CollisionResultList SonicteamUSA::System::Collision::CollisionResultList` would double the qualifier where it is already written out, so it must be done per file. Not applied |
| 5 | owner `Enemy` of `vf_0x0C__5EnemyFv` (0x8019AD0C) and `vf_0x10__5EnemyFv` (0x8019ABF4) | these two virtuals sit in the vtables of 23 RTTI classes that do not derive from `Enemy` (e.g. `BkChaos::BkChaos`, vtable 0x80556F84, whose RTTI bases are `EnemySetFunc`...`EnemyStatusObjBase`): they belong to a base those classes share with `Enemy` | Game/Enemy* units | owner class to be corrected when the slot is matched (names are `vf_` placeholders already). Not applied |

Not mismatches (checked): `RwRaster_8042E208` is RenderWare's `RwRaster` (a library name; no RTTI); the
placeholders `UnkEnemyShield_801A7E1C`, `UnkEffectSystem_801D167C`, `UnkTargetList_80224850`,
`UnkEnemy_8017D014`, `UnkTail_8032D0FC` and `UnkFeather_8032D4C0` are non-polymorphic helpers distinct
from the RTTI classes `EnemyShield`, `Effect::System::EffectSystem`, `TargetList`, `Enemy`,
`Player::Npc::Tails::Tail` and `Player::Npc::Bee::Feather` (those have their own vtables and
symbols). RTTI also names 38 original source files through `@unnamed@<File>_cpp@` namespaces.

## Game RTTI / compiler-mangled names

Compiler name forms over evidenced types:

| Form | Symbols |
|---|---:|
| compiler-generated name over library/placeholder types | 1131 |
| compiler-generated guard/array destructor of a function-local static | 244 |
| static-init function named by the compiler after the file (file name chosen by the project) | 149 |
| static-init function named by the compiler after the file (file = RTTI class) | 113 |
| static-init function named by the compiler after the file (file name in RTTI @unnamed@) | 19 |
| compiler-generated type-information record of a pointer or function type | 12 |

Symbols per RTTI class (the first class with RTTI evidence in each name; the string address is the evidence):

| Class | RTTI string | Symbols |
|---|---|---:|
| `AccelerateCommand` | 0x804D0ADC | 6 |
| `AccelerateInput` | 0x804AF500 | 3 |
| `AccelerateInputCommand` | 0x804D0B3C | 3 |
| `AdvReal::AdvBase` | 0x804FDF98 | 16 |
| `AdvReal::AdvCsdEffect` | 0x804FE8EC | 17 |
| `AdvReal::AdvFolder` | 0x804FE018 | 4 |
| `AdvReal::BattleMode::Phase` | 0x804FE294 | 12 |
| `AdvReal::Logo::Phase` | 0x804FE3F0 | 12 |
| `AdvReal::MemoryCheck::Phase` | 0x804FE378 | 12 |
| `AdvReal::Movie::Phase` | 0x804FE30C | 12 |
| `AdvReal::Option::Phase` | 0x804FE0BC | 12 |
| `AdvReal::SelectMode::Phase` | 0x804FE21C | 12 |
| `AdvReal::StaffRoll::StaffRollDrawTask` | 0x80510F3C | 3 |
| `AdvReal::StaffRoll::StaffRollTask` | 0x80510F00 | 4 |
| `AdvReal::StoryLibrary::Phase` | 0x804FE12C | 12 |
| `AdvReal::Synopsis::Phase` | 0x804FE1A8 | 12 |
| `AdvReal::Title::Phase` | 0x804FE030 | 12 |
| `Advertise` | 0x804D02D8 | 4 |
| `AnnounceAttackCommand` | 0x804D09DC | 4 |
| `ArkCannon` | 0x804F1668 | 12 |
| `ArkLaser` | 0x804F667C | 12 |
| `ArtWork::BreakableOrnament` | 0x804B86EC | 12 |
| `ArtWork::Ornament` | 0x804B8870 | 4 |
| `AttackCallbackContainer` | 0x804F282C | 19 |
| `AttackJump` | 0x804AEE9C | 4 |
| `AttackObject` | 0x804C945C | 12 |
| `AudioController::ActStageController` | 0x804D0474 | 4 |
| `AudioGCN` | 0x804D2FB8 | 4 |
| `AudioLoopManagerTask` | 0x804D04A8 | 4 |
| `AudioManagerTask` | 0x804D04EC | 4 |
| `Awake` | 0x804B2A20 | 4 |
| `BAGunShip::BAGunShip` | 0x8050AEE4 | 18 |
| `BAMine::BAMine` | 0x8050B11C | 18 |
| `BAShield::BAShield` | 0x8050B2E0 | 4 |
| `BASwitch::BASwitch` | 0x8050B314 | 18 |
| `BDHologram::BDHologram` | 0x8050B500 | 4 |
| `BDTrue::BDTrue` | 0x8050B524 | 4 |
| `BKTank::SetBKTank` | 0x8050D204 | 20 |
| `BKTankController::Controller` | 0x8050D4DC | 12 |
| `BackDrop` | 0x804F63F8 | 4 |
| `Balloon::Balloon` | 0x804B8908 | 24 |
| `Balloon::VacuumBalloon` | 0x804B8BBC | 13 |
| `Belt` | 0x804B2A88 | 4 |
| `BindCommand` | 0x804D0998 | 4 |
| `BkChaos::BkChaos` | 0x804FD9B0 | 9 |
| `BkChaos::BkChaosAI` | 0x804FD838 | 5 |
| `BkChaos::BkChaosTask` | 0x804FD7E4 | 4 |
| `BkChaos::BkChibiChaos` | 0x804FD584 | 16 |
| `BkChaos::EnemyAIState_BkChaosAI_AttackRolling` | 0x804FDC58 | 4 |
| `BkChaos::EnemyAIState_BkChaosAI_AttackStrech` | 0x804FDC88 | 4 |
| `BkChaos::EnemyAIState_BkChaosAI_Caution` | 0x804FDCB8 | 4 |
| `BkChaos::EnemyAIState_BkChaosAI_Wait` | 0x804FDCE0 | 4 |
| `BkChaos::EnemyAIState_BkChaosAI_WaitChibi` | 0x804FDD08 | 4 |
| `BkGiant::BkGiant` | 0x804F8D44 | 9 |
| `BkGiant::BkGiantAI` | 0x804F8BCC | 5 |
| `BkGiant::BkGiantTask` | 0x804F8B78 | 4 |
| `BkGiant::EnemyAIState_BkGiantAI_ChaseTarget` | 0x804F99A8 | 4 |
| `BkGiant::EnemyAIState_BkGiantAI_GunAttack` | 0x804F9950 | 4 |
| `BkGiant::EnemyAIState_BkGiantAI_RejectAttack` | 0x804F9920 | 4 |
| `BkGiant::EnemyAIState_BkGiantAI_StickAttack` | 0x804F997C | 4 |
| `BkLarva` | 0x804C8480 | 18 |
| `BkLarvaGenerator` | 0x804C85D4 | 12 |
| `BkNinja::BkNinja` | 0x804FD234 | 9 |
| `BkNinja::BkNinjaAI` | 0x804FD0BC | 5 |
| `BkNinja::BkNinjaTask` | 0x804FD068 | 4 |
| `BkNinja::EnemyAIState_BkNinjaAI_AppearHome` | 0x804FD4BC | 4 |
| `BkNinja::EnemyAIState_BkNinjaAI_GunAttack` | 0x804FD460 | 4 |
| `BkNinja::EnemyAIState_BkNinjaAI_MoveDisappear` | 0x804FD48C | 4 |
| `BkNinja::EnemyAIState_BkNinjaAI_WaitWarp` | 0x804FD4E8 | 4 |
| `BkSoldier` | 0x804C8D50 | 4 |
| `BkSoldierAI` | 0x804C6A68 | 5 |
| `BkSoldierBase` | 0x804C6AB0 | 12 |
| `BkWingLarge` | 0x804C920C | 4 |
| `BkWingLargeAI` | 0x804C6D48 | 5 |
| `BkWingLargeAirCutter` | 0x804C9444 | 3 |
| `BkWingLargeBase` | 0x804C6D94 | 9 |
| `BkWingSmall` | 0x804C956C | 4 |
| `BkWingSmallAI` | 0x804C6FC8 | 5 |
| `BkWingSmallBase` | 0x804C7014 | 9 |
| `BkWorm` | 0x805F5400 | 4 |
| `BkWormAI` | 0x804C7218 | 5 |
| `BkWormBase` | 0x804C7250 | 9 |
| `BlackBull0210` | 0x804F2730 | 4 |
| `BlackBull0210CtrlUnit` | 0x804F2674 | 5 |
| `BlackBull0210CtrlUnit_FixLookCharCamera` | 0x804F2608 | 4 |
| `BlackBull0210CtrlUnit_MoveMotion` | 0x804F268C | 4 |
| `BlackBull0210ModeCtrlUnit` | 0x804F28D0 | 4 |
| `BlackBull0210ModeCtrlUnit_ATK_BREATH` | 0x804F2A88 | 4 |
| `BlackBull0210ModeCtrlUnit_ATK_CLOSERANGE` | 0x804F2AD8 | 4 |
| `BlackBull0210ModeCtrlUnit_ATK_WAVERING` | 0x804F2AB0 | 4 |
| `BlackBull0210ModeCtrlUnit_BELOW_HALF` | 0x804F2A40 | 4 |
| `BlackBull0210ModeCtrlUnit_CHASE` | 0x804F2994 | 4 |
| `BlackBull0210ModeCtrlUnit_DEATH` | 0x804F2A68 | 4 |
| `BlackBull0210ModeCtrlUnit_DIZZY` | 0x804F29D8 | 4 |
| `BlackBull0210ModeCtrlUnit_EDIT` | 0x804F2974 | 4 |
| `BlackBull0210ModeCtrlUnit_ESCAPE` | 0x804F29B4 | 4 |
| `BlackBull0210ModeCtrlUnit_GET_ATK` | 0x804F2A1C | 4 |
| `BlackBull0210ModeCtrlUnit_GET_COMBO` | 0x804F29F8 | 4 |
| `BlackBull0210ModeCtrlUnit_MOVETEST` | 0x804F2B24 | 4 |
| `BlackBull0210ModeCtrlUnit_START` | 0x804F2B04 | 4 |
| `BlackBull0210ModeCtrlUnit_WAIT` | 0x804F2954 | 4 |
| `BlackBull0210VarParam` | 0x804F288C | 4 |
| `BlackBull0412` | 0x804F38B0 | 4 |
| `BlackBull0412CtrlUnit` | 0x804F3914 | 6 |
| `BlackBull0412CtrlUnit_FixLookCharCamera` | 0x804F6588 | 4 |
| `BlackBull0412CtrlUnit_MoveMotion` | 0x804F660C | 4 |
| `BlackBull0412ModeCtrlUnit` | 0x804F3968 | 4 |
| `BlackBull0412ModeCtrlUnit_ATK_BREATH` | 0x804F3AE0 | 4 |
| `BlackBull0412ModeCtrlUnit_ATK_CHARGE` | 0x804F3B5C | 4 |
| `BlackBull0412ModeCtrlUnit_ATK_CLOSERANGE` | 0x804F3B30 | 4 |
| `BlackBull0412ModeCtrlUnit_ATK_WAVERING` | 0x804F3B08 | 4 |
| `BlackBull0412ModeCtrlUnit_BELOW_HALF` | 0x804F3A98 | 4 |
| `BlackBull0412ModeCtrlUnit_DEATH` | 0x804F3AC0 | 4 |
| `BlackBull0412ModeCtrlUnit_EDIT` | 0x804F3A0C | 4 |
| `BlackBull0412ModeCtrlUnit_ESCAPE` | 0x804F3A2C | 4 |
| `BlackBull0412ModeCtrlUnit_GET_ATK` | 0x804F3A74 | 4 |
| `BlackBull0412ModeCtrlUnit_GET_COMBO` | 0x804F3A50 | 4 |
| `BlackBull0412ModeCtrlUnit_START` | 0x804F3BB4 | 4 |
| `BlackBull0412ModeCtrlUnit_WAIT` | 0x804F39EC | 4 |
| `BlackBull0412VarParam` | 0x804F3950 | 4 |
| `BlackBullCtrlUnit` | 0x804F2660 | 10 |
| `BlackBullCtrlUnit_AdjustEye` | 0x804F374C | 4 |
| `BlackBullCtrlUnit_AdjustNeck` | 0x804F3714 | 4 |
| `BlackBullCtrlUnit_AttackCallback` | 0x804F2808 | 5 |
| `BlackBullCtrlUnit_AttackCallbackBody` | 0x804F37E8 | 4 |
| `BlackBullCtrlUnit_AttackCallbackEye` | 0x804F37C4 | 4 |
| `BlackBullCtrlUnit_AttackCallbackOther` | 0x804F379C | 4 |
| `BlackBullCtrlUnit_CheckMotionAttribute` | 0x804F35D8 | 4 |
| `BlackBullCtrlUnit_Dizzy` | 0x804F3684 | 4 |
| `BlackBullCtrlUnit_FireBall` | 0x804F36F8 | 3 |
| `BlackBullCtrlUnit_FireExplosion` | 0x804F36D8 | 3 |
| `BlackBullCtrlUnit_GetStatus` | 0x804F3810 | 4 |
| `BlackBullCtrlUnit_KnockOff` | 0x804F3768 | 3 |
| `BlackBullCtrlUnit_Move` | 0x804F3784 | 4 |
| `BlackBullCtrlUnit_WallFire` | 0x804F369C | 3 |
| `BlackBullCtrlUnit_WaveRingFire` | 0x804F36B8 | 3 |
| `BlackBullVarParam` | 0x804F2878 | 5 |
| `BlackDoom` | 0x804F831C | 4 |
| `BlackDoomCtrlUnit` | 0x804F816C | 6 |
| `BlackDoomCtrlUnit_AlterEgo` | 0x804FF7A0 | 4 |
| `BlackDoomCtrlUnit_AttackCallback` | 0x804F82AC | 4 |
| `BlackDoomCtrlUnit_Boomerang` | 0x804F81E8 | 3 |
| `BlackDoomCtrlUnit_CheckMotionAttribute` | 0x804F819C | 4 |
| `BlackDoomCtrlUnit_Disk` | 0x804F8238 | 3 |
| `BlackDoomCtrlUnit_DispAura` | 0x804F8140 | 4 |
| `BlackDoomCtrlUnit_DispEye` | 0x804F8180 | 4 |
| `BlackDoomCtrlUnit_FixLookCharCamera` | 0x804F8250 | 4 |
| `BlackDoomCtrlUnit_GetStatus` | 0x804F82D0 | 4 |
| `BlackDoomCtrlUnit_Meteor` | 0x804F821C | 3 |
| `BlackDoomCtrlUnit_Move` | 0x804F8294 | 4 |
| `BlackDoomModeCtrlUnit` | 0x804F8398 | 4 |
| `BlackDoomModeCtrlUnit_ATK_BOOMERANG` | 0x804F84DC | 4 |
| `BlackDoomModeCtrlUnit_ATK_DISK` | 0x804F8498 | 4 |
| `BlackDoomModeCtrlUnit_ATK_METEOR` | 0x804F84B8 | 4 |
| `BlackDoomModeCtrlUnit_ATK_READY` | 0x804F8478 | 4 |
| `BlackDoomModeCtrlUnit_BELOW_HALF` | 0x804F851C | 4 |
| `BlackDoomModeCtrlUnit_DEATH` | 0x804F8540 | 4 |
| `BlackDoomModeCtrlUnit_EDIT` | 0x804F841C | 4 |
| `BlackDoomModeCtrlUnit_GET_ATK` | 0x804F8458 | 4 |
| `BlackDoomModeCtrlUnit_GET_COMBO` | 0x804F8438 | 4 |
| `BlackDoomModeCtrlUnit_MOVETEST` | 0x804F855C | 4 |
| `BlackDoomModeCtrlUnit_START` | 0x804F8500 | 4 |
| `BlackDoomModeCtrlUnit_WAIT` | 0x804F8400 | 4 |
| `BlackDoomVarParam` | 0x804F8384 | 4 |
| `BlastBreak` | 0x804B91F4 | 12 |
| `BlockChange` | 0x804B92E8 | 4 |
| `Bomb` | 0x804B938C | 11 |
| `Bomb::Bomb` | 0x804B938C | 33 |
| `Bomb::BombBlast` | 0x804B9580 | 11 |
| `BombServer` | 0x8050C4FC | 12 |
| `BombingWall` | 0x8050C3E4 | 12 |
| `Boss::Camera::LamborghiniImpl` | 0x8050CAF4 | 18 |
| `Boss::Desire::DesireBase` | 0x8050195C | 21 |
| `Boss::Diablon::Behavior::Beam` | 0x80507024 | 11 |
| `Boss::Diablon::Behavior::BehaviorBase` | 0x80501380 | 15 |
| `Boss::Diablon::Behavior::Bomb` | 0x8050714C | 11 |
| `Boss::Diablon::Behavior::Event` | 0x805013DC | 26 |
| `Boss::Diablon::Behavior::Idle` | 0x805017A4 | 11 |
| `Boss::Diablon::Behavior::InitializeArgs` | 0x8050163C | 4 |
| `Boss::Diablon::Behavior::InitializeArgsEvent` | 0x80507680 | 4 |
| `Boss::Diablon::Behavior::Move` | 0x8050CCFC | 12 |
| `Boss::Diablon::Behavior::Wipe` | 0x80507274 | 11 |
| `Boss::Diablon::Controller` | 0x80501908 | 4 |
| `Boss::Diablon::Desire::Beam` | 0x80507390 | 11 |
| `Boss::Diablon::Desire::Bomb` | 0x805074C0 | 11 |
| `Boss::Diablon::Desire::DiablonDesireBase` | 0x80501930 | 11 |
| `Boss::Diablon::Desire::Event` | 0x805075F0 | 11 |
| `Boss::Diablon::Desire::Move` | 0x8050CE18 | 11 |
| `Boss::Diablon::Desire::Wipe` | 0x80507788 | 11 |
| `Boss::Diablon::Diablon` | 0x80501F68 | 31 |
| `Boss::Diablon::Effect` | 0x805056A0 | 4 |
| `Boss::Diablon::Executer` | 0x80502050 | 4 |
| `Boss::Diablon::Parts::Action` | 0x805016A0 | 5 |
| `Boss::Diablon::Parts::ActionDamage` | 0x80501CC4 | 4 |
| `Boss::Diablon::Parts::ActionMove` | 0x8050180C | 4 |
| `Boss::Diablon::Parts::Barrier` | 0x805078B8 | 11 |
| `Boss::Diablon::Parts::Beam` | 0x8050CF48 | 11 |
| `Boss::Diablon::Parts::Body` | 0x80501B50 | 11 |
| `Boss::Diablon::Parts::Bomb` | 0x8050D080 | 11 |
| `Boss::Diablon::Parts::CameraControl` | 0x8050D670 | 3 |
| `Boss::Diablon::Parts::Charge` | 0x80501CF8 | 3 |
| `Boss::Diablon::Parts::ChargeMeter` | 0x80501D98 | 3 |
| `Boss::Diablon::Parts::HPGauge` | 0x80502078 | 4 |
| `Boss::Diablon::Parts::Head` | 0x80501E20 | 3 |
| `Boss::Diablon::Parts::ModelBase` | 0x80501C68 | 7 |
| `Boss::Diablon::Parts::PartsBase` | 0x80501978 | 15 |
| `Boss::Diablon::Parts::Shoulder` | 0x80501EA8 | 3 |
| `Boss::Diablon::ToUnderCommand` | 0x80501674 | 4 |
| `BossAfterCtrl` | 0x804D2E38 | 4 |
| `BossCharInfo` | 0x804F2790 | 29 |
| `BossCharaColli` | 0x804C6040 | 4 |
| `BossCtrl` | 0x804C6060 | 4 |
| `BossCtrlUnit` | 0x804F2650 | 37 |
| `BossCtrlUnit_CheckEvent` | 0x804F9FAC | 4 |
| `BossCtrlUnit_CheckFirstDamage` | 0x804F9FDC | 4 |
| `BossCtrlUnit_CheckMotionAttribute` | 0x804F3600 | 9 |
| `BossCtrlUnit_DamageEff` | 0x804FA03C | 4 |
| `BossCtrlUnit_DispGauge` | 0x804F9FC4 | 4 |
| `BossCtrlUnit_FixLookCharCamera` | 0x804F2630 | 10 |
| `BossCtrlUnit_PlayCameraMotion` | 0x804F9CF0 | 18 |
| `BossCtrlUnit_Shadow` | 0x804F9F2C | 4 |
| `BossCtrlUnit_StageObject` | 0x804F9F6C | 3 |
| `BossForceClear` | 0x80505860 | 4 |
| `BossModeCtrlUnit` | 0x804F28EC | 11 |
| `BossMotion` | 0x804C6070 | 4 |
| `BossRender` | 0x804C6080 | 4 |
| `BossRootTask` | 0x804F2740 | 13 |
| `BossTarget` | 0x804C6090 | 4 |
| `BossVarParam` | 0x804F2868 | 10 |
| `BreakObj` | 0x804B9894 | 12 |
| `BreakRoad` | 0x8050D9DC | 12 |
| `BreakWall::BreakWall` | 0x804C049C | 18 |
| `BulletSatelliteLaser::SatelliteLaser` | 0x804F7E20 | 3 |
| `CEnemyVacuumObject` | 0x804F95D8 | 13 |
| `CNowLoadingThread` | 0x804FF630 | 3 |
| `Cage::Cage` | 0x804B9990 | 12 |
| `CameraDemo` | 0x804B26E4 | 18 |
| `CameraEnd` | 0x804D1674 | 4 |
| `CameraMatrixChangeFor2D` | 0x804CF42C | 4 |
| `CameraRender` | 0x804CF3F0 | 4 |
| `CameraRenderClose` | 0x804CF400 | 4 |
| `CameraStart` | 0x804D1680 | 4 |
| `CancelCommand` | 0x804D0A58 | 4 |
| `CandleStick` | 0x804BE5F4 | 12 |
| `CandleStickSetState` | 0x804BE5D0 | 4 |
| `CaptureCage::CaptureCage` | 0x804B9AC8 | 18 |
| `CastCommand` | 0x804D0A2C | 3 |
| `Catapult::Catapult` | 0x804C06CC | 12 |
| `CatchStick` | 0x804B9D2C | 18 |
| `Chao` | 0x804AB384 | 21 |
| `Chao::CSD::CBase` | 0x804AB384 | 3 |
| `Chao::CSD::CMemoryAlloc` | 0x804AB644 | 3 |
| `Chao::CSD::CNode` | 0x804AB44C | 25 |
| `Chao::CSD::CScene` | 0x804AB508 | 70 |
| `Chao::CSD::CSceneList` | 0x804AB6F8 | 7 |
| `Chao::CSD::CTexList` | 0x804AB404 | 29 |
| `Chao::CSD::Project` | 0x804AB3D4 | 4 |
| `Chao::CSD::RCPtr` | 0x804AB398 | 4 |
| `Chao::CSD::RCPtr::RCObject` | 0x804AB398 | 4 |
| `ChaoData` | 0x804BE758 | 4 |
| `ChaoHolder` | 0x804BE824 | 4 |
| `CharCommand` | 0x804AEE78 | 100 |
| `CharCommandManagerTask` | 0x804D0840 | 4 |
| `CharCommandUnit` | 0x804AF6D0 | 60 |
| `CharInfo` | 0x804AEDB0 | 311 |
| `CharaColliMoveArgs` | 0x804AFC04 | 19 |
| `CircusBall::CircusBall` | 0x804BE95C | 12 |
| `CircusPole` | 0x804BEB80 | 12 |
| `CityBombBig` | 0x80509E04 | 18 |
| `CityBombSmall` | 0x80509FB0 | 18 |
| `CityChaosEmerald` | 0x804B81BC | 12 |
| `CityGadget` | 0x8050A2B4 | 12 |
| `CityGadgetState` | 0x8050A3A8 | 4 |
| `CityLaser` | 0x804B8304 | 13 |
| `CityLaserHolder` | 0x804B82A0 | 4 |
| `CloseWall::SetCloseWall` | 0x804F1C80 | 12 |
| `ClrVelocityCommand` | 0x804D0B04 | 4 |
| `Coaster` | 0x804BEE48 | 24 |
| `ColliDetectArgs` | 0x804B685C | 39 |
| `CollisionEffect` | 0x804C8FF0 | 16 |
| `CommandCollision::Args` | 0x804F525C | 15 |
| `CommandCollision::CommandCollision` | 0x804F5534 | 13 |
| `Container::ContainerHard` | 0x804BA358 | 32 |
| `Container::ContainerNormal` | 0x804B9F70 | 32 |
| `Container::ContainerSecret` | 0x804F786C | 32 |
| `Container::ContainerUnbreak` | 0x804BA734 | 12 |
| `Container::ContainerWeapon` | 0x804BA830 | 32 |
| `ContainerBehavior` | 0x804B96FC | 26 |
| `ControlAI` | 0x804FA38C | 4 |
| `ControlCannon` | 0x804F3038 | 4 |
| `ControlGun` | 0x804F30CC | 7 |
| `ControlLockon` | 0x804F32A8 | 4 |
| `ControlRestart` | 0x80510ACC | 4 |
| `ControlStick` | 0x804F3308 | 4 |
| `ControlVacuum` | 0x804F3360 | 4 |
| `ControlVehicleCommand` | 0x804D09F4 | 4 |
| `Cream` | 0x804BF1A0 | 12 |
| `CreamSetState` | 0x804BF180 | 4 |
| `CsdOneShot` | 0x805127A0 | 12 |
| `DamageBlock` | 0x804C07D0 | 4 |
| `DamageCommand` | 0x804AF0A0 | 7 |
| `DarkSpinEntrance` | 0x804F4E18 | 5 |
| `DashPanel::DashPanel` | 0x804BAC7C | 12 |
| `DashRing::DashRing` | 0x804BADCC | 12 |
| `DeadCommand` | 0x804D0AC0 | 4 |
| `DebugMissionClearCollision` | 0x80500214 | 4 |
| `DefenseShield` | 0x804F0DB0 | 12 |
| `DefenseShieldSetState` | 0x804F0D88 | 4 |
| `DefenseSystem` | 0x804F103C | 12 |
| `DefenseSystemSetState` | 0x804F1014 | 4 |
| `DefenseWall::SetDefenseWall` | 0x804F1D90 | 18 |
| `DeltaMorphAnimManagerTask` | 0x804D0DE0 | 3 |
| `DevilDoom` | 0x8050BC1C | 4 |
| `DevilDoomCtrlUnit` | 0x8050B8D4 | 7 |
| `DevilDoomCtrlUnit_AdjustEye` | 0x8050BA80 | 4 |
| `DevilDoomCtrlUnit_AdjustNeck` | 0x8050BA60 | 4 |
| `DevilDoomCtrlUnit_AdjustTarget` | 0x8050B940 | 4 |
| `DevilDoomCtrlUnit_AttackCallback` | 0x8050B904 | 4 |
| `DevilDoomCtrlUnit_AttackCallbackChest` | 0x8050BAF8 | 4 |
| `DevilDoomCtrlUnit_AttackCallbackEye` | 0x8050BB48 | 4 |
| `DevilDoomCtrlUnit_AttackCallbackEyeL` | 0x8050BB20 | 4 |
| `DevilDoomCtrlUnit_AttackCallbackEyeR` | 0x8050BB6C | 4 |
| `DevilDoomCtrlUnit_BallControl` | 0x8050B9C4 | 4 |
| `DevilDoomCtrlUnit_Bit` | 0x8050D824 | 4 |
| `DevilDoomCtrlUnit_BitAttackControl` | 0x8050D860 | 4 |
| `DevilDoomCtrlUnit_BitGroupControl` | 0x8050D83C | 4 |
| `DevilDoomCtrlUnit_BitLaser` | 0x8050D7CC | 3 |
| `DevilDoomCtrlUnit_CheckInterrupt` | 0x8050BA3C | 4 |
| `DevilDoomCtrlUnit_CheckMotionAttribute` | 0x8050B960 | 4 |
| `DevilDoomCtrlUnit_Cloud` | 0x8050B9AC | 4 |
| `DevilDoomCtrlUnit_DoomsEye` | 0x8050B8A8 | 4 |
| `DevilDoomCtrlUnit_FireBreath` | 0x8050BA1C | 3 |
| `DevilDoomCtrlUnit_FixLookCharCamera` | 0x8050BA9C | 4 |
| `DevilDoomCtrlUnit_GetStatus` | 0x8050BB94 | 4 |
| `DevilDoomCtrlUnit_Move` | 0x8050BAE0 | 4 |
| `DevilDoomCtrlUnit_PsychoObject` | 0x8050D720 | 3 |
| `DevilDoomCtrlUnit_PsychoObjectControl` | 0x8050D77C | 4 |
| `DevilDoomCtrlUnit_WingControl` | 0x8050B7F0 | 12 |
| `DevilDoomModeCtrlUnit` | 0x8050BC78 | 4 |
| `DevilDoomModeCtrlUnit_ATK_BIT1` | 0x8050BDF0 | 4 |
| `DevilDoomModeCtrlUnit_ATK_BIT2` | 0x8050BE10 | 4 |
| `DevilDoomModeCtrlUnit_ATK_BIT3` | 0x8050BE30 | 4 |
| `DevilDoomModeCtrlUnit_ATK_FIRE` | 0x8050BD7C | 4 |
| `DevilDoomModeCtrlUnit_ATK_PSYCHO_PREPARE` | 0x8050BD9C | 4 |
| `DevilDoomModeCtrlUnit_ATK_PSYCHO_THROW` | 0x8050BDC8 | 4 |
| `DevilDoomModeCtrlUnit_BELOW_HALF` | 0x8050BE6C | 4 |
| `DevilDoomModeCtrlUnit_CHAOS_CONTROL` | 0x8050BD58 | 4 |
| `DevilDoomModeCtrlUnit_DEATH` | 0x8050BE90 | 4 |
| `DevilDoomModeCtrlUnit_EDIT` | 0x8050BCFC | 4 |
| `DevilDoomModeCtrlUnit_GET_ATK` | 0x8050BD18 | 4 |
| `DevilDoomModeCtrlUnit_INVERSE` | 0x8050BD38 | 4 |
| `DevilDoomModeCtrlUnit_START` | 0x8050BE50 | 4 |
| `DevilDoomModeCtrlUnit_WAIT` | 0x8050BCE0 | 4 |
| `DevilDoomVarParam` | 0x8050BC64 | 4 |
| `DiablonSet` | 0x80501F18 | 4 |
| `Door::SetBaseDoor` | 0x804F4BDC | 12 |
| `Door::SetDoor` | 0x804C0800 | 12 |
| `Door::SetMorphDoor` | 0x804C08B4 | 12 |
| `Effect::PJS::EffectArrangerPJS` | 0x804CFA90 | 3 |
| `Effect::PJS::EffectDeleteResourceTask` | 0x804D0170 | 4 |
| `Effect::PJS::EffectDrawAddTask` | 0x804D00E8 | 4 |
| `Effect::PJS::EffectDrawBlurTask` | 0x804CFFA8 | 4 |
| `Effect::PJS::EffectDrawFullScreenShimmerSubTask` | 0x804CFEE0 | 4 |
| `Effect::PJS::EffectDrawFullScreenShimmerTask` | 0x804CFF10 | 4 |
| `Effect::PJS::EffectDrawGlareTask` | 0x804D0128 | 4 |
| `Effect::PJS::EffectDrawGlobalLensFlareAnotherTask` | 0x804D004C | 4 |
| `Effect::PJS::EffectDrawGlobalLensFlareTask` | 0x804CFFF0 | 4 |
| `Effect::PJS::EffectDrawOpaqTask` | 0x804D0080 | 4 |
| `Effect::PJS::EffectDrawPunchTask` | 0x804D00A0 | 4 |
| `Effect::PJS::EffectDrawScreenColorTask` | 0x804CFFC8 | 4 |
| `Effect::PJS::EffectDrawShimmerTask` | 0x804D014C | 4 |
| `Effect::PJS::EffectDrawSubTask` | 0x804D0108 | 4 |
| `Effect::PJS::EffectDrawTransTask` | 0x804D00C4 | 4 |
| `Effect::PJS::EffectGlobalParamPJS` | 0x804CF8EC | 3 |
| `Effect::PJS::EffectLensFlarePJS` | 0x804CF88C | 3 |
| `Effect::PJS::EffectLocusPJS` | 0x804CF98C | 3 |
| `Effect::PJS::EffectManagerPJS` | 0x804CF6F0 | 5 |
| `Effect::PJS::EffectObjectPJS` | 0x804CFC08 | 4 |
| `Effect::PJS::EffectParticle3DPJS` | 0x804CFCB8 | 4 |
| `Effect::PJS::EffectParticlePJS` | 0x804CFB20 | 3 |
| `Effect::PJS::EffectPostGlareTask` | 0x804CFF60 | 4 |
| `Effect::PJS::EffectPreGlareTask` | 0x804CFF40 | 4 |
| `Effect::PJS::EffectRayPJS` | 0x804CFA10 | 3 |
| `Effect::PJS::EffectSaveScreenTask` | 0x804CFF84 | 4 |
| `Effect::PJS::EffectShimmerPJS` | 0x804CF7DC | 4 |
| `Effect::PJS::EffectSystemPJS` | 0x804D1100 | 3 |
| `Effect::PJS::EffectTask` | 0x804CFD84 | 4 |
| `Effect::PJS::Launcher` | 0x8050B6DC | 24 |
| `Effect::PJS::Loader` | 0x8050B660 | 4 |
| `Effect::RW3::EffectArrangerRW3` | 0x8051B6F0 | 6 |
| `Effect::RW3::EffectGlobalParamRW3` | 0x8051B9D8 | 5 |
| `Effect::RW3::EffectLaunchInfoRW3` | 0x8051B448 | 7 |
| `Effect::RW3::EffectLensFlareRW3` | 0x8051B3B4 | 5 |
| `Effect::RW3::EffectLocusRW3` | 0x8051BAB0 | 6 |
| `Effect::RW3::EffectManagerRW3` | 0x8051B374 | 12 |
| `Effect::RW3::EffectObjectRW3` | 0x8051B568 | 6 |
| `Effect::RW3::EffectParticle3DRW3` | 0x8051B610 | 6 |
| `Effect::RW3::EffectParticleRW3` | 0x8051B684 | 6 |
| `Effect::RW3::EffectRayRW3` | 0x8051B190 | 6 |
| `Effect::RW3::EffectShimmerRW3` | 0x8051B824 | 5 |
| `Effect::RW3::EffectSystemRW3` | 0x8051B150 | 14 |
| `Effect::System::EffCmd2DAmplitudeExec` | 0x8051B068 | 3 |
| `Effect::System::EffCmd2DCycleExec` | 0x8051B044 | 3 |
| `Effect::System::EffCmd2DRotExec` | 0x8051AB60 | 3 |
| `Effect::System::EffCmd2DSclExec` | 0x8051A810 | 3 |
| `Effect::System::EffCmd2DWaveLengthExec` | 0x8051AFF8 | 3 |
| `Effect::System::EffCmd3DPosExec` | 0x8051A68C | 3 |
| `Effect::System::EffCmd3DRotExec` | 0x8051A66C | 3 |
| `Effect::System::EffCmd3DSclExec` | 0x8051A830 | 3 |
| `Effect::System::EffCmd3DVelExec` | 0x8051A628 | 3 |
| `Effect::System::EffCmdAmplitudeExec` | 0x8051AFD4 | 3 |
| `Effect::System::EffCmdCallbackExec` | 0x8051A760 | 4 |
| `Effect::System::EffCmdCycleExec` | 0x8051AFB4 | 3 |
| `Effect::System::EffCmdFrictionExec` | 0x8051ABCC | 3 |
| `Effect::System::EffCmdGenQuantityExec` | 0x8051ABA4 | 3 |
| `Effect::System::EffCmdGlareSWExec` | 0x8051A850 | 4 |
| `Effect::System::EffCmdGravityExec` | 0x8051ABF0 | 3 |
| `Effect::System::EffCmdLastAlphaExec` | 0x8051AD48 | 3 |
| `Effect::System::EffCmdLastColorExec` | 0x8051AD90 | 3 |
| `Effect::System::EffCmdLaunchExec` | 0x8051A73C | 4 |
| `Effect::System::EffCmdLengthExec` | 0x8051AD24 | 3 |
| `Effect::System::EffCmdLoopEndExec` | 0x8051A784 | 4 |
| `Effect::System::EffCmdLoopStartExec` | 0x8051A6B0 | 4 |
| `Effect::System::EffCmdMatAlphaExec` | 0x8051A7C8 | 5 |
| `Effect::System::EffCmdMatColorExec` | 0x8051A7EC | 5 |
| `Effect::System::EffCmdPtnAnimExec` | 0x8051A874 | 3 |
| `Effect::System::EffCmdRequestStopExec` | 0x8051A6F8 | 4 |
| `Effect::System::EffCmdSingleExec` | 0x8051A8E0 | 7 |
| `Effect::System::EffCmdTopAlphaExec` | 0x8051ADD8 | 3 |
| `Effect::System::EffCmdTopColorExec` | 0x8051ADFC | 3 |
| `Effect::System::EffCmdVector2Exec` | 0x8051A8BC | 4 |
| `Effect::System::EffCmdVector3Exec` | 0x8051A648 | 4 |
| `Effect::System::EffCmdWaitExec` | 0x8051A5A0 | 10 |
| `Effect::System::EffCmdWaveLengthExec` | 0x8051AF68 | 3 |
| `Effect::System::EffCmdWidthExec` | 0x8051ACE0 | 3 |
| `Effect::System::EffectArranger` | 0x8051AA74 | 7 |
| `Effect::System::EffectCommandExec` | 0x8051A5C0 | 10 |
| `Effect::System::EffectElement` | 0x8051A604 | 53 |
| `Effect::System::EffectGlobalParam` | 0x8051AE48 | 7 |
| `Effect::System::EffectLaunchInfo` | 0x8051B46C | 14 |
| `Effect::System::EffectLensFlare` | 0x8051AE98 | 6 |
| `Effect::System::EffectLocus` | 0x8051B0D4 | 7 |
| `Effect::System::EffectLocusExecUnit` | 0x8051B128 | 5 |
| `Effect::System::EffectManager` | 0x8051A908 | 13 |
| `Effect::System::EffectObject` | 0x8051A5E4 | 7 |
| `Effect::System::EffectParticle` | 0x8051AAFC | 8 |
| `Effect::System::EffectParticleExecUnit` | 0x8051AC14 | 6 |
| `Effect::System::EffectRay` | 0x8051AC84 | 7 |
| `Effect::System::EffectRayExecUnit` | 0x8051AE20 | 5 |
| `Effect::System::EffectShimmer` | 0x8051AF24 | 7 |
| `Effect::System::EffectSystem` | 0x8051B170 | 13 |
| `EggBalloon::SetEggBalloon` | 0x804C0A18 | 20 |
| `EggBalloonController::Controller` | 0x804F6C50 | 12 |
| `EggCannon` | 0x804B69C0 | 32 |
| `EggCannonBullet` | 0x804B685C | 17 |
| `EggFleet` | 0x804B6A98 | 21 |
| `EggFleetData` | 0x804B6A78 | 4 |
| `EggLastMech::AIState::Brake` | 0x8050C098 | 4 |
| `EggLastMech::AIState::BreakTime` | 0x8050BFA8 | 4 |
| `EggLastMech::AIState::End` | 0x8050BF50 | 4 |
| `EggLastMech::AIState::Event` | 0x8050C128 | 4 |
| `EggLastMech::AIState::EventStart` | 0x8050C144 | 4 |
| `EggLastMech::AIState::FeverBomb` | 0x8050C054 | 4 |
| `EggLastMech::AIState::FeverBombFailed` | 0x8050C02C | 4 |
| `EggLastMech::AIState::FeverMissile` | 0x8050C074 | 4 |
| `EggLastMech::AIState::FeverPawn` | 0x8050C00C | 4 |
| `EggLastMech::AIState::FeverRing` | 0x8050BFC8 | 4 |
| `EggLastMech::AIState::FeverShadow` | 0x8050BFE8 | 4 |
| `EggLastMech::AIState::Flee` | 0x8050C0D4 | 4 |
| `EggLastMech::AIState::Idle` | 0x8050C0F0 | 4 |
| `EggLastMech::AIState::Nop` | 0x8050C168 | 4 |
| `EggLastMech::AIState::Pursuit` | 0x8050C0B4 | 4 |
| `EggLastMech::AIState::Start` | 0x8050C10C | 4 |
| `EggLastMech::CameraTask` | 0x8050C360 | 4 |
| `EggLastMech::EggLastMech` | 0x8050A9F0 | 52 |
| `EggLastMech::EggLastMechAIStateBase` | 0x8050BF6C | 3 |
| `EggLastMech::EggLastMechCamera` | 0x8050C188 | 16 |
| `EggLastMech::EggLastMechSlotDisp2D` | 0x8050EA84 | 14 |
| `EggLastMech::EggLastMechSlotDisp2D::Impl` | 0x8050EA84 | 12 |
| `EggLastMech::EggLastMechTask` | 0x8050AE4C | 4 |
| `EggLastMech::SlotSwitch` | 0x8050F044 | 10 |
| `EggLastMechFeverRing::EggLastMechFeverRing` | 0x80512AC0 | 11 |
| `EggLastMechFeverRing::EggLastMechFeverRingGenerator` | 0x80512B94 | 4 |
| `EggMeca310` | 0x80507B18 | 4 |
| `EggMeca411` | 0x80507AB0 | 4 |
| `EggMeca511` | 0x80507A28 | 4 |
| `EggMecaCtrlUnit` | 0x804FC810 | 5 |
| `EggMecaCtrlUnit_AdjustCircleArea` | 0x804FC7DC | 4 |
| `EggMecaCtrlUnit_AttackCallback` | 0x804FC1D0 | 12 |
| `EggMecaCtrlUnit_Bomb` | 0x804FC57C | 19 |
| `EggMecaCtrlUnit_CheckMotionAttribute` | 0x804FC9FC | 4 |
| `EggMecaCtrlUnit_DispAura` | 0x804FC90C | 4 |
| `EggMecaCtrlUnit_DispCanopy` | 0x804FC9E0 | 4 |
| `EggMecaCtrlUnit_DispEggman` | 0x804FC9C4 | 4 |
| `EggMecaCtrlUnit_DispEye` | 0x804FC320 | 12 |
| `EggMecaCtrlUnit_DispGuideCircle` | 0x804FC8EC | 3 |
| `EggMecaCtrlUnit_FixLookCharCamera` | 0x804FCA48 | 4 |
| `EggMecaCtrlUnit_GetStatus` | 0x804FCAC4 | 4 |
| `EggMecaCtrlUnit_IronBall` | 0x804FC3D4 | 12 |
| `EggMecaCtrlUnit_Laser` | 0x804FC4AC | 12 |
| `EggMecaCtrlUnit_Move` | 0x804FCA8C | 4 |
| `EggMecaCtrlUnit_RollUpper` | 0x804FC64C | 12 |
| `EggMecaCtrlUnit_ShockWave` | 0x804FC704 | 22 |
| `EggMecaModeCtrlUnit` | 0x804FCB18 | 4 |
| `EggMecaModeCtrlUnit_ATK_BOMB` | 0x804FCD14 | 4 |
| `EggMecaModeCtrlUnit_ATK_HAMMER` | 0x804FCC28 | 4 |
| `EggMecaModeCtrlUnit_ATK_JUMP` | 0x804FCD54 | 4 |
| `EggMecaModeCtrlUnit_ATK_LASER` | 0x804FCD34 | 4 |
| `EggMecaModeCtrlUnit_ATK_MOVE` | 0x804FCC68 | 4 |
| `EggMecaModeCtrlUnit_ATK_SHOOT` | 0x804FCC48 | 4 |
| `EggMecaModeCtrlUnit_BELOW_HALF` | 0x804FCD90 | 4 |
| `EggMecaModeCtrlUnit_DASH` | 0x804FCC0C | 4 |
| `EggMecaModeCtrlUnit_DEATH` | 0x804FCDB0 | 4 |
| `EggMecaModeCtrlUnit_EDIT` | 0x804FCB98 | 4 |
| `EggMecaModeCtrlUnit_GET_ATK` | 0x804FCBD4 | 4 |
| `EggMecaModeCtrlUnit_GET_COMBO` | 0x804FCBB4 | 4 |
| `EggMecaModeCtrlUnit_MOVE` | 0x804FCBF0 | 4 |
| `EggMecaModeCtrlUnit_START` | 0x804FCD74 | 4 |
| `EggMecaModeCtrlUnit_WAIT` | 0x804FCB7C | 4 |
| `EggMecaVarParam` | 0x80507A70 | 4 |
| `EggPawn` | 0x805F4F50 | 4 |
| `EggPawnAI` | 0x804C655C | 5 |
| `EggPawnBase` | 0x804C66D8 | 9 |
| `EggPierrot::BakudanManager` | 0x804F9450 | 14 |
| `EggPierrot::EggPierrot` | 0x804F9250 | 9 |
| `EggPierrot::EggPierrotAI` | 0x804F90D0 | 5 |
| `EggPierrot::EggPierrotTask` | 0x804F9078 | 4 |
| `EggPierrot::EnemyAIState_EggPierrotAI_BakudanAttack` | 0x804F9BAC | 4 |
| `EggPierrot::EnemyAIState_EggPierrotAI_DashAttack` | 0x804F9BE0 | 4 |
| `EggPierrot::EnemyAIState_EggPierrotAI_GoHome` | 0x804F9C44 | 4 |
| `EggPierrot::EnemyAIState_EggPierrotAI_Ottoto` | 0x804F9C14 | 4 |
| `EggPierrot::EnemyAIState_EggPierrotAI_Wait` | 0x804F9C74 | 4 |
| `EggPierrot::PierrotBall` | 0x804F8EB8 | 22 |
| `EggShadowAndroid::Belt` | 0x804FBE14 | 4 |
| `EggShadowAndroid::EggShadowAndroid` | 0x804FBD5C | 9 |
| `EggShadowAndroid::EggShadowAndroidAI` | 0x804FBBD0 | 5 |
| `EggShadowAndroid::EggShadowAndroidTask` | 0x804FBB6C | 4 |
| `EggShadowAndroid::EnemyAIState_EggShadowAndroidAI_Falling` | 0x804FC028 | 4 |
| `EggShadowAndroid::EnemyAIState_EggShadowAndroidAI_HomingJump` | 0x804FC064 | 4 |
| `EggShadowAndroid::EnemyAIState_EggShadowAndroidAI_Jump` | 0x804FC0E4 | 4 |
| `EggShadowAndroid::EnemyAIState_EggShadowAndroidAI_MissileAttack` | 0x804FC11C | 4 |
| `EggShadowAndroid::EnemyAIState_EggShadowAndroidAI_RejectHoming` | 0x804FC0A4 | 4 |
| `ElecAccessPanel` | 0x804F3E44 | 13 |
| `ElecAccessPanelData` | 0x804F3E20 | 4 |
| `ElecBar` | 0x805F4830 | 5 |
| `ElecBarSub` | 0x804C1AB8 | 16 |
| `ElecBarrier` | 0x804F5960 | 4 |
| `ElecBlock` | 0x804C20F0 | 4 |
| `ElecBomb` | 0x804F5998 | 5 |
| `ElecBombData` | 0x804F59A4 | 4 |
| `ElecCircuit` | 0x804EB930 | 4 |
| `ElecCircuitColli` | 0x80510764 | 13 |
| `ElecCircuitEntrance` | 0x804EB9AC | 13 |
| `ElecCircuitExit` | 0x80500198 | 5 |
| `ElecCoreProgram` | 0x804EB5B8 | 18 |
| `ElecCoreWall` | 0x804F5AE0 | 18 |
| `ElecCristalWall` | 0x804EBAA0 | 13 |
| `ElecCristalWallSwitch` | 0x804EBBE0 | 5 |
| `ElecCube` | 0x804F0558 | 4 |
| `ElecFan` | 0x805F7C48 | 5 |
| `ElecFanDraw` | 0x804F5D48 | 11 |
| `ElecFireWall` | 0x804EB800 | 12 |
| `ElecFootingRotate` | 0x805056B8 | 4 |
| `ElecFootingRotateObj` | 0x80505714 | 29 |
| `ElecKyuu` | 0x804F2494 | 12 |
| `ElecPanel` | 0x804F4EDC | 35 |
| `ElecPanelData` | 0x804F4EBC | 4 |
| `ElecPanelManagerTask` | 0x804F5110 | 4 |
| `ElecPillar` | 0x804F0580 | 4 |
| `ElecRollHexa` | 0x804F5E28 | 12 |
| `ElecSearchLight` | 0x804C1C80 | 24 |
| `ElecSecurityCode` | 0x804C1FAC | 9 |
| `ElecSecurityCodeGenerator` | 0x804C20B0 | 5 |
| `ElecSmallCube` | 0x804F0458 | 12 |
| `ElecSmallPillar` | 0x804F2568 | 4 |
| `ElecWakka` | 0x804F25A0 | 4 |
| `Elevator::Elevator` | 0x804C0CBC | 18 |
| `EmbeddedBazooka::Bazooka` | 0x80511CA0 | 12 |
| `EmbeddedGun::AutoRifle` | 0x80511CEC | 12 |
| `Enemy` | 0x805F4F80 | 38 |
| `EnemyAIState_BkSoldierAI_AppearHome` | 0x804C6C48 | 4 |
| `EnemyAIState_BkSoldierAI_Attack` | 0x804C6CB4 | 4 |
| `EnemyAIState_BkSoldierAI_AttackVacuum` | 0x804C6C8C | 4 |
| `EnemyAIState_BkSoldierAI_Caution` | 0x804C6D20 | 4 |
| `EnemyAIState_BkSoldierAI_ChaseTarget` | 0x804C6CF8 | 4 |
| `EnemyAIState_BkSoldierAI_GoHome` | 0x804C6C6C | 4 |
| `EnemyAIState_BkSoldierAI_NearAttack` | 0x804C6CD4 | 4 |
| `EnemyAIState_BkWingLargeAI_Attack` | 0x804C6F54 | 4 |
| `EnemyAIState_BkWingLargeAI_Caution` | 0x804C6F78 | 4 |
| `EnemyAIState_BkWingLargeAI_DeadToAirWing` | 0x804C6F28 | 4 |
| `EnemyAIState_BkWingLargeAI_ResistVacuum` | 0x804C6F9C | 4 |
| `EnemyAIState_BkWingSmallAI_Attack` | 0x804C71D0 | 4 |
| `EnemyAIState_BkWingSmallAI_Caution` | 0x804C71F4 | 4 |
| `EnemyAIState_BkWingSmallAI_MoveOnPath` | 0x804C71A8 | 4 |
| `EnemyAIState_BkWormAI_AfterAttack` | 0x804C73EC | 4 |
| `EnemyAIState_BkWormAI_Appear` | 0x804C7454 | 4 |
| `EnemyAIState_BkWormAI_Attack` | 0x804C7410 | 4 |
| `EnemyAIState_BkWormAI_Move` | 0x804C73D0 | 4 |
| `EnemyAIState_BkWormAI_WaitAppear` | 0x804C7474 | 4 |
| `EnemyAIState_BkWormAI_WaitStanding` | 0x804C7430 | 4 |
| `EnemyAIState_EggPawnAI_DashAttack` | 0x804C6A44 | 4 |
| `EnemyAIState_EggPawnAI_TukiAttack` | 0x804C6A20 | 4 |
| `EnemyAIState_EggPawnAI_WeaponAttack` | 0x804C69FC | 4 |
| `EnemyAIState_EnemyBaseAI_CaptureWait` | 0x804CBA78 | 4 |
| `EnemyAIState_EnemyBaseAI_Caution` | 0x804CB9F0 | 4 |
| `EnemyAIState_EnemyBaseAI_Dead` | 0x804CB958 | 4 |
| `EnemyAIState_EnemyBaseAI_GoHome` | 0x804CB9D0 | 4 |
| `EnemyAIState_EnemyBaseAI_Guard` | 0x804CBA14 | 4 |
| `EnemyAIState_EnemyBaseAI_Idle` | 0x804CBAA0 | 4 |
| `EnemyAIState_EnemyBaseAI_None` | 0x804CBAC0 | 4 |
| `EnemyAIState_EnemyBaseAI_Recover` | 0x804CB934 | 4 |
| `EnemyAIState_EnemyBaseAI_Wait` | 0x804CBA34 | 4 |
| `EnemyAIState_EnemyBaseAI_WaitFinishDamaged` | 0x804CB9A4 | 4 |
| `EnemyAIState_EnemyBaseAI_WaitFinishFalling` | 0x804CB978 | 4 |
| `EnemyAIState_EnemyBaseAI_WarpWait` | 0x804CBA54 | 4 |
| `EnemyAIState_EnemyWalkerAI_Caution` | 0x804CB5EC | 4 |
| `EnemyAIState_EnemyWalkerAI_ReturnHome` | 0x804CB69C | 4 |
| `EnemyAIState_EnemyWalkerAI_ReturnHomeDash` | 0x804CB670 | 4 |
| `EnemyAIState_EnemyWalkerAI_WaitAction_Moving` | 0x804CB610 | 4 |
| `EnemyAIState_EnemyWalkerAI_WaitAction_Standing` | 0x804CB640 | 4 |
| `EnemyAIState_FlyerCommonAI_MoveOnPath` | 0x804C7658 | 4 |
| `EnemyAIState_FlyerCommonAI_WaitFloating` | 0x804C7680 | 4 |
| `EnemyAIState_GunBeetleAI_Attack` | 0x804C7884 | 4 |
| `EnemyAIState_GunBeetleAI_Caution` | 0x804C78A4 | 4 |
| `EnemyAIState_GunRobotAI_WeaponAttack` | 0x804C7D74 | 4 |
| `EnemyAIState_SoldierCommonAI_WaitAction_Moving` | 0x804C830C | 4 |
| `EnemyAIState_SoldierCommonAI_WaitAction_Standing` | 0x804C834C | 4 |
| `EnemyAttack` | 0x805055C8 | 10 |
| `EnemyBaseAI` | 0x804C6540 | 43 |
| `EnemyCharInfo` | 0x804CBAE0 | 14 |
| `EnemyCharaColliModule` | 0x804CC9C0 | 10 |
| `EnemyColliDetectArgs` | 0x804CCA90 | 9 |
| `EnemyCtrlFunc` | 0x804C6530 | 35 |
| `EnemyCtrlObjBase` | 0x804C6630 | 34 |
| `EnemyDispCommon` | 0x804C65C8 | 45 |
| `EnemyDispFunc` | 0x804C65B8 | 37 |
| `EnemyDispObjBase` | 0x804C6658 | 34 |
| `EnemyFlyerCommon` | 0x804C6EF4 | 13 |
| `EnemyMotionEventArg` | 0x804CC058 | 9 |
| `EnemyMotionSequenceModule` | 0x804CCBA0 | 4 |
| `EnemyMoveCommon` | 0x804C6598 | 36 |
| `EnemyMoveFlyer` | 0x804C6DE4 | 12 |
| `EnemyMoveFunc` | 0x804C6588 | 36 |
| `EnemyMoveObjBase` | 0x804C6644 | 34 |
| `EnemyMoveWalker` | 0x804C65A8 | 25 |
| `EnemyParaFunc` | 0x804C65FC | 36 |
| `EnemyParamCommon` | 0x804C660C | 37 |
| `EnemyParamObjBase` | 0x804C6680 | 34 |
| `EnemyRefBase` | 0x804C6694 | 36 |
| `EnemyReferer` | 0x804C6520 | 39 |
| `EnemyRender` | 0x805006E8 | 14 |
| `EnemyRender::Impl` | 0x805006E8 | 10 |
| `EnemySetFunc` | 0x804C6568 | 36 |
| `EnemySetObjBase` | 0x804C6620 | 34 |
| `EnemyShield` | 0x804CC894 | 23 |
| `EnemyShieldTask` | 0x804CC878 | 4 |
| `EnemyStatFunc` | 0x804C65D8 | 35 |
| `EnemyStatusCommon` | 0x804C65E8 | 45 |
| `EnemyStatusObjBase` | 0x804C666C | 34 |
| `EnemyTarget` | 0x8050CA20 | 13 |
| `EnemyWalker` | 0x804C66CC | 9 |
| `EnemyWalkerAI` | 0x804C654C | 8 |
| `EnemyWalkerCommon` | 0x804C66B8 | 26 |
| `EnemyWeapon` | 0x804CCD40 | 4 |
| `EnergyCore::EnergyCore` | 0x804BAF04 | 12 |
| `EnergyCore::EnergyCoreTask` | 0x804BAEE8 | 3 |
| `EnergyCore::SetEnergyCoreTask` | 0x804BAEC8 | 4 |
| `EscapePlane::SetEscapePlane` | 0x804F49C0 | 20 |
| `EscapePlaneController::Controller` | 0x804F5378 | 12 |
| `EscapePlaneRail::EscapePlaneRail` | 0x804FCE30 | 4 |
| `FallBuilding` | 0x804B84F8 | 21 |
| `FallBuildingData` | 0x804B84D4 | 4 |
| `FallBuildingHolder` | 0x804B85B8 | 4 |
| `FallRoad` | 0x8050D9A8 | 4 |
| `FallingStone` | 0x804B7D54 | 24 |
| `FallingStoneHard` | 0x804B76D0 | 20 |
| `FallingStoneSoft` | 0x804B7798 | 20 |
| `Fan::Fan` | 0x804BB020 | 13 |
| `Fire::Fire` | 0x804BB1B0 | 18 |
| `FireRing::FireRing` | 0x804BF2C4 | 18 |
| `FleetHolder` | 0x804B6B50 | 4 |
| `FlyerCommonAI` | 0x804C6D84 | 10 |
| `FlyerCommonBase` | 0x804C6F08 | 11 |
| `FlyingObject` | 0x804C946C | 4 |
| `Footing` | 0x805F4650 | 4 |
| `FootingBreak` | 0x804F5828 | 12 |
| `FootingMovable::FootingMovable` | 0x804C0EA8 | 18 |
| `FootingRoll` | 0x804F5644 | 12 |
| `Footmark` | 0x804B29D4 | 4 |
| `Fruit::FruitTask` | 0x804BB378 | 12 |
| `Gadget` | 0x805F3108 | 161 |
| `GadgetBuilder::CrashInfoCtrl` | 0x804EDA40 | 13 |
| `GadgetCharCollision` | 0x804C2458 | 15 |
| `GadgetCharInfo` | 0x804B8144 | 238 |
| `GadgetColliDetectArgs` | 0x804B9DBC | 35 |
| `GadgetCommand::AttackEndCommand` | 0x804F6C18 | 4 |
| `GadgetCommand::AttackStartCommand` | 0x804F6BF4 | 4 |
| `GadgetCommand::GadgetCommand` | 0x804C2654 | 10 |
| `GadgetCommand::MoveEndCommand` | 0x804F5340 | 9 |
| `GadgetCommand::MoveStartCommand` | 0x804F52F4 | 9 |
| `GadgetCrash3D::TObjEffCrash3D` | 0x804C2798 | 4 |
| `GadgetCrash3D::TObjEffCrash3DChildObj` | 0x804C2770 | 3 |
| `GadgetCrash3D::TObjEffCrash3DR` | 0x804C2750 | 4 |
| `GadgetCrash3D::TObjEffCrash3DRChildObj` | 0x804C2728 | 3 |
| `GadgetModelInfo` | 0x804C2924 | 34 |
| `GadgetParticle::GadgetParticleCtrl` | 0x804C2C88 | 67 |
| `GadgetPickup::PickupBase` | 0x804B97F0 | 13 |
| `GadgetPickup::PickupBaseTask` | 0x804C2E04 | 4 |
| `GadgetPickup::SetPickupBaseTask` | 0x804C2DE4 | 4 |
| `GadgetUtility::Watcher` | 0x804C2F10 | 14 |
| `GamePeripheralTask` | 0x80511638 | 4 |
| `GameSystem` | 0x804D02E4 | 7 |
| `GenerateCommand` | 0x804D09A4 | 3 |
| `GiGameOver` | 0x80505C24 | 12 |
| `GiHPGaugeEnemy` | 0x804B57D0 | 16 |
| `GiHPGaugeEnemyImpl` | 0x804B54D0 | 12 |
| `GiMissionTarget` | 0x804FDEB8 | 14 |
| `GiMissionTargetImpl` | 0x804FDDB8 | 12 |
| `GiantLantern` | 0x804F2BC0 | 12 |
| `GiantLanternSetState` | 0x804F2B98 | 4 |
| `GoalRing::GoalRing` | 0x804BB4AC | 12 |
| `Gong::CSD::GongCSD` | 0x804BF5FC | 12 |
| `Gong::Gong` | 0x804BF568 | 12 |
| `GravityChangeCollision` | 0x804F3CC8 | 4 |
| `GravityChangeSwitch` | 0x804F3BEC | 12 |
| `GravityChangeZone` | 0x804F3D1C | 12 |
| `GravitySignBoard` | 0x804F4E40 | 4 |
| `Grind` | 0x804B2A44 | 4 |
| `GrindGadget` | 0x804F1798 | 4 |
| `GunBeetle` | 0x804C9DE4 | 4 |
| `GunBeetleAI` | 0x804C76A8 | 5 |
| `GunBeetleBase` | 0x804C76F0 | 9 |
| `GunBigfoot::EnemyAIState_GunBigfootAI_GunAttack` | 0x804C7AD0 | 4 |
| `GunBigfoot::EnemyAIState_GunBigfootAI_HoverAttack` | 0x804C7A9C | 4 |
| `GunBigfoot::EnemyAIState_GunBigfootAI_WaitActAttack` | 0x804C7B00 | 4 |
| `GunBigfoot::EnemyAIState_GunBigfootAI_WaitCrouching` | 0x804C7B68 | 4 |
| `GunBigfoot::EnemyAIState_GunBigfootAI_WaitHovering` | 0x804C7B34 | 4 |
| `GunBigfoot::GunBigfoot` | 0x804C7910 | 9 |
| `GunBigfoot::GunBigfootAI` | 0x804C78C8 | 5 |
| `GunBigfoot::GunBigfootTask` | 0x804F8784 | 4 |
| `GunBuilding` | 0x8050DAE4 | 12 |
| `GunRobot` | 0x804C7BE8 | 10 |
| `GunRobotAI` | 0x804C7BA0 | 5 |
| `GunRobotTask` | 0x804CA450 | 4 |
| `GunSoldier::EnemyAIState_GunSoldierAI_AppearHome` | 0x804C7F9C | 4 |
| `GunSoldier::EnemyAIState_GunSoldierAI_Attack` | 0x804C8000 | 4 |
| `GunSoldier::EnemyAIState_GunSoldierAI_Caution` | 0x804C8098 | 4 |
| `GunSoldier::EnemyAIState_GunSoldierAI_ChaseTarget` | 0x804C8064 | 4 |
| `GunSoldier::EnemyAIState_GunSoldierAI_GoHome` | 0x804C7FD0 | 4 |
| `GunSoldier::EnemyAIState_GunSoldierAI_Hinshi` | 0x804C80F8 | 4 |
| `GunSoldier::EnemyAIState_GunSoldierAI_NearAttack` | 0x804C8030 | 4 |
| `GunSoldier::EnemyAIState_GunSoldierAI_Thanks` | 0x804C80C8 | 4 |
| `GunSoldier::EnemyAIState_GunSoldierAI_ToHinshi` | 0x804C8128 | 4 |
| `GunSoldier::GunSoldier` | 0x804CAF14 | 4 |
| `GunSoldier::GunSoldierAI` | 0x804C7DA0 | 5 |
| `GunSoldier::GunSoldierBase` | 0x804C7DF8 | 11 |
| `GunSoldier::STemporaryData` | 0x804CB27C | 5 |
| `HandleUser` | 0x804AB260 | 10 |
| `HealCannon` | 0x804F7238 | 3 |
| `HealingUnit::HealingBlast` | 0x804BB720 | 11 |
| `HealingUnit::HealingUnit` | 0x804BB5B0 | 27 |
| `HeatEffect` | 0x80510C68 | 11 |
| `HeavyDog0410` | 0x804F42E0 | 4 |
| `HeavyDog0410CtrlUnit` | 0x804F4344 | 6 |
| `HeavyDog0410CtrlUnit_Dust` | 0x804F64E0 | 4 |
| `HeavyDog0410CtrlUnit_Mine` | 0x804F6538 | 3 |
| `HeavyDog0410CtrlUnit_Move` | 0x804F656C | 4 |
| `HeavyDog0410ModeCtrlUnit` | 0x804F4398 | 4 |
| `HeavyDog0410ModeCtrlUnit_ATK_BARRIER` | 0x804F454C | 4 |
| `HeavyDog0410ModeCtrlUnit_ATK_MINE` | 0x804F4574 | 4 |
| `HeavyDog0410ModeCtrlUnit_ATK_ROCKET` | 0x804F4528 | 4 |
| `HeavyDog0410ModeCtrlUnit_BELOW_HALF` | 0x804F44E0 | 4 |
| `HeavyDog0410ModeCtrlUnit_CHASE` | 0x804F445C | 4 |
| `HeavyDog0410ModeCtrlUnit_DESTROY` | 0x804F4504 | 4 |
| `HeavyDog0410ModeCtrlUnit_EDIT` | 0x804F443C | 4 |
| `HeavyDog0410ModeCtrlUnit_ESCAPE` | 0x804F447C | 4 |
| `HeavyDog0410ModeCtrlUnit_GET_ATK` | 0x804F449C | 4 |
| `HeavyDog0410ModeCtrlUnit_MOVETEST` | 0x804F4598 | 4 |
| `HeavyDog0410ModeCtrlUnit_START` | 0x804F44C0 | 4 |
| `HeavyDog0410ModeCtrlUnit_WAIT` | 0x804F441C | 4 |
| `HeavyDog0410VarParam` | 0x804F4380 | 4 |
| `HeavyDog0510` | 0x804F4838 | 4 |
| `HeavyDog0510CtrlUnit` | 0x804F4614 | 5 |
| `HeavyDog0510CtrlUnit_Bomb` | 0x804F64A4 | 3 |
| `HeavyDog0510CtrlUnit_FixLookCharCamera` | 0x804F6420 | 4 |
| `HeavyDog0510CtrlUnit_Move` | 0x804F64C0 | 4 |
| `HeavyDog0510ModeCtrlUnit` | 0x804F45C0 | 4 |
| `HeavyDog0510ModeCtrlUnit_ATK_BARRIER` | 0x804F4774 | 4 |
| `HeavyDog0510ModeCtrlUnit_ATK_MINE` | 0x804F479C | 4 |
| `HeavyDog0510ModeCtrlUnit_ATK_ROCKET` | 0x804F4750 | 4 |
| `HeavyDog0510ModeCtrlUnit_BELOW_HALF` | 0x804F4708 | 4 |
| `HeavyDog0510ModeCtrlUnit_CHASE` | 0x804F4684 | 4 |
| `HeavyDog0510ModeCtrlUnit_DESTROY` | 0x804F472C | 4 |
| `HeavyDog0510ModeCtrlUnit_EDIT` | 0x804F4664 | 4 |
| `HeavyDog0510ModeCtrlUnit_ESCAPE` | 0x804F46A4 | 4 |
| `HeavyDog0510ModeCtrlUnit_GET_ATK` | 0x804F46C4 | 4 |
| `HeavyDog0510ModeCtrlUnit_MOVETEST` | 0x804F47C0 | 4 |
| `HeavyDog0510ModeCtrlUnit_START` | 0x804F46E8 | 4 |
| `HeavyDog0510ModeCtrlUnit_WAIT` | 0x804F4644 | 4 |
| `HeavyDog0510VarParam` | 0x804F489C | 4 |
| `HeavyDogCtrlUnit` | 0x804F4060 | 9 |
| `HeavyDogCtrlUnit_AttackCallback` | 0x804F4090 | 4 |
| `HeavyDogCtrlUnit_AttackCallbackBody` | 0x804F422C | 4 |
| `HeavyDogCtrlUnit_AttackCallbackCanopy` | 0x804F4204 | 4 |
| `HeavyDogCtrlUnit_Barrier` | 0x804F4180 | 3 |
| `HeavyDogCtrlUnit_CheckLauncherNum` | 0x804F415C | 4 |
| `HeavyDogCtrlUnit_CheckMotionAttribute` | 0x804F4110 | 4 |
| `HeavyDogCtrlUnit_DestroyEffect` | 0x804F4030 | 4 |
| `HeavyDogCtrlUnit_DispCanopy` | 0x804F40F4 | 4 |
| `HeavyDogCtrlUnit_DispEnergy` | 0x804F40D8 | 4 |
| `HeavyDogCtrlUnit_Engine` | 0x804F3F6C | 12 |
| `HeavyDogCtrlUnit_GetStatus` | 0x804F4250 | 4 |
| `HeavyDogCtrlUnit_RocketLauncher` | 0x804F41B4 | 4 |
| `HeavyDogCtrlUnit_Rotate` | 0x804F41EC | 4 |
| `HeavyDogVarParam` | 0x804F436C | 5 |
| `Helicopter` | 0x8050A414 | 24 |
| `HintCollision::SetHintCollision` | 0x804ED8D4 | 13 |
| `HintController::HintController` | 0x80509D78 | 5 |
| `HintRing` | 0x804BBA48 | 1 |
| `HintRing::SetHintRing` | 0x804BBA48 | 18 |
| `IAudio` | 0x805F5DE0 | 4 |
| `Impl` | 0x804F0D38 | 3 |
| `ItemIcon::Icon` | 0x8051126C | 31 |
| `ItemIcon::ManagerTask` | 0x80511308 | 3 |
| `ItemIcon::ManagerUnit` | 0x805113CC | 23 |
| `Jet` | 0x804B2A68 | 4 |
| `JumpBoard::JumpBoard` | 0x804BC284 | 12 |
| `KageTask` | 0x805129A0 | 12 |
| `Katana` | 0x804F7338 | 3 |
| `LandALoadMananger` | 0x804ABA2C | 4 |
| `LandDispManager` | 0x804ABA40 | 4 |
| `Laser` | 0x804F0A7C | 11 |
| `LaserRifle` | 0x804F0CA4 | 4 |
| `LeaveCommand` | 0x804D0A84 | 3 |
| `LightColli` | 0x804D2B64 | 13 |
| `LightColliMasterTask` | 0x804D2DB4 | 3 |
| `LineTarget` | 0x804D1150 | 16 |
| `LongSpring::LongSpring` | 0x804BC3D4 | 12 |
| `Magma::SetMagma` | 0x804F7E8C | 4 |
| `MagmaGuard::SetMagmaGuard` | 0x804F1F90 | 12 |
| `MagnetEffect` | 0x80510DD0 | 3 |
| `MaterialBlinkTask` | 0x8050FD28 | 3 |
| `MessageTask` | 0x804EBD88 | 4 |
| `Meteor` | 0x804F05F4 | 12 |
| `Meteors` | 0x804F07A8 | 26 |
| `MeteorsHolder` | 0x804F08F8 | 4 |
| `MeteorsTask` | 0x804F08EC | 3 |
| `Mission::BasicMessage` | 0x80507C24 | 25 |
| `Mission::BasicMessageManage` | 0x80507BF0 | 4 |
| `Mission::CountMessage` | 0x80507D9C | 24 |
| `Mission::CountMessageManage` | 0x80507D68 | 4 |
| `Mission::CountMission` | 0x804C2FE8 | 15 |
| `Mission::EnemyMission` | 0x804C31A4 | 12 |
| `Mission::GoalMission` | 0x804C30CC | 12 |
| `Mission::Message` | 0x80507CC8 | 6 |
| `Mission::MessageManage` | 0x80507C0C | 5 |
| `Mission::Mission` | 0x804C3000 | 38 |
| `Mission::MissionManagerTask` | 0x804C35A4 | 3 |
| `Mission::RingMission` | 0x804C3368 | 12 |
| `Mission::TimerCountMission` | 0x804C32F0 | 12 |
| `Mission::TimerGoalMission` | 0x804C327C | 12 |
| `Mission::TimerMessage` | 0x80508FB4 | 24 |
| `Mission::TimerMessageManage` | 0x80508F80 | 4 |
| `Mission::TimerMission` | 0x804C3210 | 14 |
| `MissionClearCollision` | 0x804F25C8 | 4 |
| `Monster` | 0x804BF980 | 12 |
| `MonsterCharInfo` | 0x804BFABC | 18 |
| `MonsterControl` | 0x804BFB80 | 12 |
| `MotionCallbackContainer` | 0x804F3734 | 14 |
| `MotionSequenceModule` | 0x804C1978 | 6 |
| `NowLoading` | 0x804FF668 | 4 |
| `NpcFlyType` | 0x804D3134 | 4 |
| `NpcNameDisplay` | 0x804ED580 | 12 |
| `NpcNoControl` | 0x804AEC20 | 3 |
| `NpcRestartFollow` | 0x804AED24 | 4 |
| `NpcSonicType` | 0x804AEDF8 | 4 |
| `NpcWatch::Watch` | 0x804AF3F0 | 4 |
| `OmochaoGun` | 0x804F7400 | 4 |
| `PJSCamera::AdjustCosRot` | 0x80512CB8 | 4 |
| `PJSCamera::AdjustLinerLocal` | 0x804CF318 | 4 |
| `PJSCamera::AdjustLinerWorld` | 0x804CF360 | 3 |
| `PJSCamera::AdjustOnlyAov` | 0x804CF3A8 | 3 |
| `PJSCamera::CameraModeFixEye` | 0x804CE880 | 4 |
| `PJSCamera::CameraModeFixEye2` | 0x804CE8E8 | 4 |
| `PJSCamera::CameraModeFixLook` | 0x804CE950 | 4 |
| `PJSCamera::CameraModeFixLook2` | 0x804CE9B8 | 4 |
| `PJSCamera::CameraModeFixLookChar` | 0x804EBD18 | 6 |
| `PJSCamera::CameraModeFree` | 0x804CEA20 | 3 |
| `PJSCamera::CameraModeGeneral` | 0x804CEA88 | 5 |
| `PJSCamera::CameraModeLookFront` | 0x804CEC00 | 4 |
| `PJSCamera::CameraModeSetCamEdit` | 0x804CEC68 | 4 |
| `PJSCamera::CameraModeSetEditor` | 0x804CECD0 | 4 |
| `PJSCamera::CameraModeTestPlayer` | 0x804CED38 | 3 |
| `PJSCamera::CameraModeTestPlayerNoRot` | 0x804CEDA0 | 4 |
| `PJSCamera::Collision::ProcessBase` | 0x804CEE40 | 6 |
| `PJSCamera::Collision::ProcessDeltaMoveNoLook` | 0x804CEE10 | 12 |
| `PJSCamera::Collision::ProcessRay2Eye` | 0x804CEE64 | 12 |
| `PJSCamera::ExternalCameraRequest` | 0x804CF218 | 41 |
| `PJSCamera::PJSCameraFactory` | 0x804CF50C | 4 |
| `PJSCamera::PJSCameraMode` | 0x804CE8C8 | 18 |
| `PJSCamera::PJSCameraPostTask` | 0x804CF638 | 4 |
| `PJSCamera::PJSCameraPreTask` | 0x804CF658 | 4 |
| `PJSCamera::PJSCameraTargetInfo` | 0x804F9CA0 | 5 |
| `PJSCamera::StageCameraManager` | 0x804CF144 | 6 |
| `PJSCamera::StageCameraPostProcess` | 0x804CF198 | 10 |
| `PJSPeripheral::ManagerImpGc` | 0x80512C70 | 4 |
| `Parachute::Parachute` | 0x804FA074 | 11 |
| `PathObject` | 0x804C0B9C | 10 |
| `PickupCharInfo` | 0x804B0B5C | 45 |
| `PickupCharInfo::SetGrabPositionArgs` | 0x804B941C | 13 |
| `PickupCommand` | 0x804D0A38 | 3 |
| `Player` | 0x804AEBC0 | 1 |
| `Player::ActingAccelerateCommand` | 0x804B1E1C | 3 |
| `Player::AddWeaponCommand` | 0x804B2080 | 4 |
| `Player::ApproachControlCommand` | 0x804B2048 | 4 |
| `Player::Attack` | 0x804AF648 | 4 |
| `Player::AttackImpl` | 0x804AF57C | 12 |
| `Player::Barrier` | 0x80510B48 | 4 |
| `Player::Behavior::AirAttack` | 0x804AF790 | 4 |
| `Player::Behavior::Behavior` | 0x804AF450 | 63 |
| `Player::Behavior::ChaosBlast` | 0x804AF7D4 | 12 |
| `Player::Behavior::ChaosControl` | 0x804AF908 | 12 |
| `Player::Behavior::Damage` | 0x804AFA88 | 4 |
| `Player::Behavior::DarkSpin` | 0x804AFAD8 | 4 |
| `Player::Behavior::Dead` | 0x804AFB1C | 4 |
| `Player::Behavior::DriveVehicle` | 0x804AFB6C | 4 |
| `Player::Behavior::EdgeHang` | 0x804AFC04 | 12 |
| `Player::Behavior::ElectricCircuit` | 0x804AF42C | 4 |
| `Player::Behavior::ExternalControl` | 0x804AFD80 | 4 |
| `Player::Behavior::Factory` | 0x804B3198 | 8 |
| `Player::Behavior::Fall` | 0x804AFDDC | 4 |
| `Player::Behavior::FirstMeet` | 0x804EBE5C | 18 |
| `Player::Behavior::Fly` | 0x804D30B4 | 4 |
| `Player::Behavior::Grind` | 0x804AFEAC | 12 |
| `Player::Behavior::Ground` | 0x804B000C | 4 |
| `Player::Behavior::GroundAttack` | 0x804B0058 | 12 |
| `Player::Behavior::Hide` | 0x804D30F4 | 4 |
| `Player::Behavior::HomingAttack` | 0x804B0234 | 18 |
| `Player::Behavior::HomingJump` | 0x804B04D8 | 4 |
| `Player::Behavior::Idle` | 0x804B0524 | 4 |
| `Player::Behavior::InitializeArgs` | 0x804AF158 | 21 |
| `Player::Behavior::InitializeArgsDamage` | 0x804AF130 | 4 |
| `Player::Behavior::InitializeArgsDarkSpin` | 0x804B1BA8 | 4 |
| `Player::Behavior::InitializeArgsDriveVehicle` | 0x804B1D54 | 4 |
| `Player::Behavior::InitializeArgsEdgeHang` | 0x804AFBB4 | 4 |
| `Player::Behavior::InitializeArgsElectricCircuit` | 0x804B1DB4 | 4 |
| `Player::Behavior::InitializeArgsExternalControl` | 0x804AFD20 | 4 |
| `Player::Behavior::InitializeArgsGrind` | 0x804AFE60 | 5 |
| `Player::Behavior::InitializeArgsGround` | 0x804B0180 | 4 |
| `Player::Behavior::InitializeArgsHomingAttack` | 0x804B01E0 | 5 |
| `Player::Behavior::InitializeArgsHomingJump` | 0x804B0444 | 4 |
| `Player::Behavior::InitializeArgsJump` | 0x804AF490 | 4 |
| `Player::Behavior::InitializeArgsLaunch` | 0x804B1D2C | 4 |
| `Player::Behavior::InitializeArgsLineHang` | 0x804B1BD4 | 4 |
| `Player::Behavior::InitializeArgsPickupObject` | 0x804B09E0 | 5 |
| `Player::Behavior::InitializeArgsPickupWeapon` | 0x804B0B78 | 6 |
| `Player::Behavior::InitializeArgsSomethingHang` | 0x804B1C00 | 3 |
| `Player::Behavior::InitializeArgsThrow` | 0x804B0E40 | 5 |
| `Player::Behavior::InitializeArgsTurnOver` | 0x804B0FAC | 5 |
| `Player::Behavior::InitializeArgsWallHang` | 0x804B0804 | 4 |
| `Player::Behavior::InitializeArgsWallJump` | 0x804B1294 | 4 |
| `Player::Behavior::Jump` | 0x804B06A0 | 4 |
| `Player::Behavior::JumpDash` | 0x804B06E4 | 12 |
| `Player::Behavior::Landing` | 0x804B0864 | 4 |
| `Player::Behavior::Launch` | 0x804B08AC | 4 |
| `Player::Behavior::LightDash` | 0x804B0900 | 4 |
| `Player::Behavior::LineHang` | 0x804B0950 | 4 |
| `Player::Behavior::Ottotto` | 0x804B0994 | 4 |
| `Player::Behavior::PickupObject` | 0x804B0A34 | 12 |
| `Player::Behavior::PickupWeapon` | 0x804B0BCC | 12 |
| `Player::Behavior::Sliding` | 0x804B0D14 | 4 |
| `Player::Behavior::SomethingHang` | 0x804B0D6C | 4 |
| `Player::Behavior::SpinDash` | 0x804B0DC0 | 4 |
| `Player::Behavior::Stream` | 0x804B0E04 | 4 |
| `Player::Behavior::Super` | 0x80507B5C | 4 |
| `Player::Behavior::Throw` | 0x804B0E8C | 12 |
| `Player::Behavior::TurnOver` | 0x804B0FFC | 12 |
| `Player::Behavior::WallHang` | 0x804B1174 | 12 |
| `Player::Behavior::WallJump` | 0x804B131C | 12 |
| `Player::CancelActingCommand` | 0x804B1E00 | 4 |
| `Player::CancelBehaviorCommand` | 0x804B22A0 | 4 |
| `Player::CancelUseWeaponCommand` | 0x804B2480 | 4 |
| `Player::CastWeaponCommand` | 0x804B209C | 4 |
| `Player::ChaosBlastCommand` | 0x804B20F0 | 4 |
| `Player::ChaosControlCommand` | 0x804B20D4 | 4 |
| `Player::CharaColliMove` | 0x804B149C | 4 |
| `Player::CollisionEventArgs` | 0x804B0234 | 13 |
| `Player::Control::Approach` | 0x804B235C | 4 |
| `Player::Control::Bukuu` | 0x804B2398 | 4 |
| `Player::Control::ControlBase` | 0x804AEC50 | 30 |
| `Player::Control::Factory` | 0x804B3358 | 9 |
| `Player::Control::InitializeArgs` | 0x804AED7C | 5 |
| `Player::Control::InitializeArgsApproach` | 0x804B1C80 | 5 |
| `Player::Control::UserInput` | 0x804B24D4 | 4 |
| `Player::Controller` | 0x804B2460 | 4 |
| `Player::DarkSpinCommand` | 0x804B2160 | 4 |
| `Player::Effect` | 0x804B2944 | 4 |
| `Player::ElectricCircuitCommand` | 0x804B1E60 | 4 |
| `Player::EndActionCommand` | 0x804B2214 | 4 |
| `Player::EndAttackCommand` | 0x804B2268 | 4 |
| `Player::EndExternalControlCommand` | 0x804B23D0 | 4 |
| `Player::EndJumpCommand` | 0x804AEE60 | 4 |
| `Player::EndParallelMoveCommand` | 0x804B1F6C | 4 |
| `Player::EndUseWeaponCommand` | 0x804B2554 | 4 |
| `Player::Executer` | 0x804AF0E8 | 8 |
| `Player::ExternalOption` | 0x804B2CD8 | 12 |
| `Player::GetItemCommand` | 0x804B2068 | 3 |
| `Player::GetOnVehicleCommand` | 0x804B1FB0 | 4 |
| `Player::GrindCommand` | 0x804B2190 | 4 |
| `Player::HomingAttackCommand` | 0x804B21E0 | 4 |
| `Player::HomingJumpCommand` | 0x804B21C4 | 3 |
| `Player::IKEventArgs` | 0x804B3BA4 | 9 |
| `Player::IgnoreInputCommand` | 0x804B1F34 | 5 |
| `Player::InternalOption` | 0x804B2D14 | 12 |
| `Player::InvincibleCommand` | 0x804B1F50 | 4 |
| `Player::JumpDashCommand` | 0x804B2570 | 4 |
| `Player::LaunchCommand` | 0x804B1FE4 | 4 |
| `Player::LightDashCommand` | 0x804B2144 | 4 |
| `Player::MotionEventArgs` | 0x804AF7D4 | 15 |
| `Player::Npc::Amy::MotionImpl` | 0x804F03F4 | 3 |
| `Player::Npc::Amy::NpcAmy` | 0x804F0110 | 12 |
| `Player::Npc::Bee::Feather` | 0x8050EA54 | 5 |
| `Player::Npc::Bee::MotionImpl` | 0x804F00C0 | 3 |
| `Player::Npc::Bee::NpcBee` | 0x804EFEB8 | 12 |
| `Player::Npc::BossSonic::BossSonic` | 0x804FA164 | 17 |
| `Player::Npc::BossSonic::BossSonicExecuter` | 0x805102B0 | 12 |
| `Player::Npc::BossSonic::BossSonicWork` | 0x804FA278 | 15 |
| `Player::Npc::BossSonic::Desire::Attack` | 0x80510428 | 11 |
| `Player::Npc::BossSonic::Desire::BossSonicDesireBase` | 0x8050FDF8 | 10 |
| `Player::Npc::BossSonic::Desire::CounterAttack` | 0x8050FE48 | 11 |
| `Player::Npc::BossSonic::Desire::Dodge` | 0x8050FFE0 | 11 |
| `Player::Npc::BossSonic::Desire::Move` | 0x80510148 | 11 |
| `Player::Npc::BossSonic::SonicTypeControl` | 0x804FA3D8 | 12 |
| `Player::Npc::BossSonic::SubControlDodge` | 0x805103F0 | 4 |
| `Player::Npc::BossSonic::SubControlJump` | 0x8050FDC0 | 5 |
| `Player::Npc::BossSonicTarget` | 0x804FA518 | 4 |
| `Player::Npc::DoomsEye::MotionImpl` | 0x804D2A8C | 3 |
| `Player::Npc::DoomsEye::NpcDoomsEye` | 0x804EE9B4 | 12 |
| `Player::Npc::EggMonitor::MotionImpl` | 0x804EC188 | 3 |
| `Player::Npc::EggMonitor::NpcEggMonitor` | 0x804EE844 | 12 |
| `Player::Npc::EnemyDeadByPlayerCommand` | 0x804AF180 | 4 |
| `Player::Npc::Espio::MotionImpl` | 0x804EF7DC | 3 |
| `Player::Npc::Espio::NpcEspio` | 0x804EF4D8 | 12 |
| `Player::Npc::FlyType::FlyTypeBehaviorFactory` | 0x804FA8A8 | 12 |
| `Player::Npc::FlyType::FlyTypeControlFactory` | 0x804FA740 | 12 |
| `Player::Npc::FlyType::FlyTypeExecuter` | 0x804D2878 | 12 |
| `Player::Npc::HideCommand` | 0x804AF210 | 4 |
| `Player::Npc::Knuckles::MotionImpl` | 0x804EE1E4 | 3 |
| `Player::Npc::Knuckles::NpcKnuckles` | 0x804EE5A4 | 12 |
| `Player::Npc::Maria::MotionImpl` | 0x804EEDF8 | 3 |
| `Player::Npc::Maria::NpcMaria` | 0x804EEB08 | 12 |
| `Player::Npc::Npc` | 0x804AED9C | 102 |
| `Player::Npc::NpcCommand` | 0x804AF1B4 | 4 |
| `Player::Npc::NpcHand` | 0x804AEF58 | 4 |
| `Player::Npc::NpcManageUnit` | 0x804AF2C8 | 23 |
| `Player::Npc::NpcMotion` | 0x804AEBD8 | 16 |
| `Player::Npc::NpcTarget` | 0x804ED848 | 4 |
| `Player::Npc::Omega::MotionImpl` | 0x804EF484 | 3 |
| `Player::Npc::Omega::NpcOmega` | 0x804EF1D8 | 12 |
| `Player::Npc::Rouge::MotionImpl` | 0x804EFE64 | 3 |
| `Player::Npc::Rouge::NpcRouge` | 0x804EFB80 | 12 |
| `Player::Npc::ShowCommand` | 0x804AF1F4 | 4 |
| `Player::Npc::Sonic::MotionImpl` | 0x804AEBA0 | 3 |
| `Player::Npc::Sonic::NpcSonic` | 0x804EE6F8 | 12 |
| `Player::Npc::SonicType::SonicTypeBehaviorFactory` | 0x804FA5E0 | 12 |
| `Player::Npc::SonicType::SonicTypeControlFactory` | 0x804FA9F8 | 12 |
| `Player::Npc::SonicType::SonicTypeExecuter` | 0x804AEFD0 | 12 |
| `Player::Npc::Sound` | 0x8050B798 | 3 |
| `Player::Npc::Tails::MotionImpl` | 0x804EF184 | 3 |
| `Player::Npc::Tails::NpcTails` | 0x804EEE48 | 12 |
| `Player::Npc::Tails::Tail` | 0x8050EA04 | 5 |
| `Player::Npc::Vector::MotionImpl` | 0x804EFB2C | 3 |
| `Player::Npc::Vector::NpcVector` | 0x804EF830 | 12 |
| `Player::PathImpl` | 0x804B2E90 | 18 |
| `Player::PickupObjectCommand` | 0x804B202C | 4 |
| `Player::PickupWeaponCommand` | 0x804B20B8 | 4 |
| `Player::Player` | 0x804AF4B8 | 22 |
| `Player::PlayerBase` | 0x804AEDD4 | 83 |
| `Player::PlayerCharaColliImpl` | 0x804B1550 | 11 |
| `Player::PlayerCommand` | 0x804AEE84 | 12 |
| `Player::PlayerManageUnit` | 0x804B2B88 | 23 |
| `Player::PlayerMotion` | 0x804AEBC0 | 18 |
| `Player::PlayerObject` | 0x804AEDBC | 36 |
| `Player::PlayerShadow` | 0x804B3058 | 12 |
| `Player::PlayerTargetBase` | 0x804B3D60 | 7 |
| `Player::PressGroundCommand` | 0x804B1E98 | 4 |
| `Player::ResetCameraCommand` | 0x804B1DE4 | 4 |
| `Player::ResetCommand` | 0x804B1A9C | 4 |
| `Player::SetExternalMotionCommand` | 0x804B1EF4 | 4 |
| `Player::SetGravityCommand` | 0x804B1EB4 | 3 |
| `Player::SetLookAtPositionCommand` | 0x804B1E3C | 3 |
| `Player::SetLoopPathCommand` | 0x804AFFC0 | 5 |
| `Player::SetMotionCommand` | 0x804B1F18 | 4 |
| `Player::Shadow::ControlWeaponBase` | 0x804F3014 | 8 |
| `Player::Shadow::Electric` | 0x804F9730 | 4 |
| `Player::Shadow::MotionEye` | 0x804B3D18 | 4 |
| `Player::Shadow::MotionHand` | 0x804B379C | 4 |
| `Player::Shadow::MotionSub` | 0x80511C80 | 4 |
| `Player::Shadow::PlayerTarget` | 0x804B3D40 | 4 |
| `Player::Shadow::ShadowBehavior` | 0x804B3178 | 12 |
| `Player::Shadow::ShadowControl` | 0x804B3338 | 12 |
| `Player::Shadow::ShadowExecuter` | 0x804B3500 | 12 |
| `Player::Shadow::ShadowMotion` | 0x804B3BA4 | 12 |
| `Player::Shadow::ShadowWeapon` | 0x804F2EF8 | 12 |
| `Player::Shadow::Sound` | 0x80505560 | 3 |
| `Player::Shadow::Super` | 0x804F8124 | 4 |
| `Player::SlidingCommand` | 0x804B21FC | 4 |
| `Player::SoundBase` | 0x80505578 | 6 |
| `Player::SpinDashCommand` | 0x804B2178 | 4 |
| `Player::StartActionCommand` | 0x804B2230 | 4 |
| `Player::StartAttackCommand` | 0x804B2284 | 4 |
| `Player::StartExternalControlCommand` | 0x804B1ED0 | 4 |
| `Player::StartJumpCommand` | 0x804B224C | 4 |
| `Player::StartParallelMoveCommand` | 0x804B1F8C | 4 |
| `Player::StartUseWeaponCommand` | 0x804B2510 | 4 |
| `Player::StreamCommand` | 0x804B1FCC | 4 |
| `Player::ThrowCommand` | 0x804B2014 | 4 |
| `Player::ToSuperCommand` | 0x804B1E80 | 4 |
| `Player::TouchHangCommand` | 0x804B210C | 3 |
| `Player::TouchLineCommand` | 0x804B2128 | 4 |
| `Player::TurnOverCommand` | 0x804B1FFC | 4 |
| `Player::WaitTalkingCommand` | 0x804B2AEC | 4 |
| `Player::WeaponBase` | 0x804B3E00 | 5 |
| `PoisonGas::PoisonGas` | 0x804BC524 | 24 |
| `PoleHolder` | 0x804B7954 | 4 |
| `PopFooting::SetPopFooting` | 0x804F2104 | 4 |
| `PostManageTask` | 0x804FAB50 | 3 |
| `PowerDeviceCage` | 0x804B6F98 | 18 |
| `PowerDeviceCageSetState` | 0x804B7160 | 4 |
| `PowerDeviceNaked` | 0x804B71E8 | 12 |
| `PowerDeviceNakedSetState` | 0x804B71BC | 4 |
| `RailSwitch::SetRailSwitch` | 0x804F4CF8 | 12 |
| `RainEffect` | 0x804B7340 | 4 |
| `RangeEffect` | 0x804B29AC | 4 |
| `ReadyCommand` | 0x804D0A68 | 4 |
| `RecoverCommand` | 0x804D0A48 | 4 |
| `RednerDrawArgs` | 0x804AD780 | 44 |
| `Reflector` | 0x804F1298 | 4 |
| `RegularRing::Ring` | 0x804BC7D0 | 18 |
| `RegularRing::RingState` | 0x804BC870 | 3 |
| `ReleaseCommand` | 0x804D0988 | 4 |
| `Render` | 0x804ABD94 | 15 |
| `RenderDiv` | 0x804D1668 | 4 |
| `RenderStart` | 0x804CF414 | 4 |
| `RenderStatic` | 0x804D1608 | 4 |
| `RenderStop` | 0x804CF420 | 4 |
| `RenderUnit` | 0x804ABD88 | 4 |
| `Researcher` | 0x8050C864 | 12 |
| `ResearcherCharInfo` | 0x8050C93C | 11 |
| `Resource` | 0x804AA5EC | 20 |
| `ResourceManagerTask` | 0x804AA5D8 | 4 |
| `ResourceOneFile` | 0x804AA630 | 4 |
| `ResourceOneFileReq` | 0x804AE928 | 4 |
| `ResultTask` | 0x804ED3FC | 4 |
| `RideCommand` | 0x804C1BDC | 4 |
| `Ring` | 0x804F2CD8 | 21 |
| `Rocket` | 0x804BC9F8 | 1 |
| `Rocket::Rocket` | 0x804BC9F8 | 29 |
| `Rocket::RocketBase` | 0x804BCB2C | 12 |
| `Rocket::RocketTask` | 0x804BCC94 | 4 |
| `RollCircle` | 0x804B7514 | 4 |
| `RollCircleObj` | 0x804B7430 | 37 |
| `RollCircleSetState` | 0x804B74F0 | 4 |
| `RpClump` | 0x804ABBFC | 15 |
| `RpDMorphAnimation` | 0x804ABC20 | 4 |
| `RpWorld` | 0x804ABC14 | 4 |
| `RtDict` | 0x804ABC08 | 4 |
| `RwTexDictionary` | 0x804ABBE8 | 4 |
| `SBkLarvaStateData` | 0x804C8670 | 5 |
| `Sample` | 0x805F90A0 | 4 |
| `SaveCycle::Check::Phase` | 0x805061BC | 12 |
| `SaveCycle::CheckModule::Phase` | 0x8050622C | 12 |
| `SaveCycle::CycleBase` | 0x805062A8 | 11 |
| `SaveCycle::CycleTask` | 0x80506098 | 4 |
| `SaveCycle::Load::Phase` | 0x805060BC | 12 |
| `SaveCycle::MessageDrawTask` | 0x80506F40 | 4 |
| `SaveCycle::Save::Phase` | 0x8050614C | 12 |
| `SavePoint` | 0x804BCD34 | 1 |
| `SavePoint::PauseWatch` | 0x804BCF8C | 3 |
| `SavePoint::SavePoint` | 0x804BCD34 | 24 |
| `SavePointSelect::Args` | 0x804BCE80 | 7 |
| `SavePointSelect::EventArgs` | 0x8050F83C | 4 |
| `SavePointSelect::SavePointSelectImpl` | 0x8050F3DC | 12 |
| `SavePointSelect::SavePointSelectTask` | 0x8050F4B8 | 4 |
| `SavedataAnalyzer::StoryCheck` | 0x804FFE14 | 12 |
| `ScatteringRing::ScatteringRing` | 0x804BD090 | 17 |
| `ScoreCommand` | 0x804D0978 | 4 |
| `SecretDisk::SecretDisk` | 0x8050A6FC | 12 |
| `SecretDoor::SecretDoor` | 0x804BD298 | 4 |
| `SecretKey::SecretKey` | 0x804BD2BC | 12 |
| `SecurityLaser::SetSecurityLaser` | 0x804F2188 | 12 |
| `SetAdapterEventArgs` | 0x804D2B04 | 5 |
| `SetAdapterState` | 0x804B6688 | 24 |
| `SetAngleCommand` | 0x804CE558 | 4 |
| `SetCharacterTask` | 0x804BD00C | 3 |
| `SetCollision::SetCollision` | 0x804BD3F8 | 13 |
| `SetControl::WakeupByRangeEventArgs` | 0x804D2AE0 | 4 |
| `SetEnemyBase` | 0x804C8470 | 3 |
| `SetGenerator::FindArgs` | 0x804F7EF8 | 4 |
| `SetGenerator::Manager` | 0x804F7F10 | 14 |
| `SetGenerator::SetGenerator` | 0x804F7EC8 | 5 |
| `SetGenerator::SetGeneratorState` | 0x804F7F9C | 4 |
| `SetItem::ItemBox` | 0x804BBD24 | 41 |
| `SetItem::ItemBoxTask` | 0x804BC184 | 4 |
| `SetItem::SetItemBoxTask` | 0x804BC16C | 4 |
| `SetItem::VacuumItemBox` | 0x804BC034 | 13 |
| `SetLightCommand` | 0x804D09B4 | 4 |
| `SetManagerTask` | 0x804B6708 | 4 |
| `SetParticle` | 0x804BD570 | 4 |
| `SetPositionCommand` | 0x804D0B28 | 6 |
| `SetSeLoop` | 0x80510878 | 4 |
| `SetSeOneShot` | 0x805109C0 | 4 |
| `SetTransparentCommand` | 0x804D09C4 | 4 |
| `SetVehicle::SetVehicleTask` | 0x804BD594 | 4 |
| `SetVelocityCommand` | 0x804CE574 | 4 |
| `SetWeapon::Arms` | 0x804BD5D0 | 23 |
| `SetWeapon::SetWeaponTask` | 0x804BD694 | 4 |
| `SetWeapon::WeaponTask` | 0x804BD758 | 4 |
| `ShadowRifle` | 0x804F7678 | 3 |
| `ShootingGame::Balloon` | 0x804BFCB0 | 11 |
| `ShootingGame::BalloonGenerator` | 0x804BFD80 | 12 |
| `ShootingGame::Kind::__Kind` | 0x804BFECC | 12 |
| `ShootingGame::ManagerTask` | 0x804C00B8 | 3 |
| `ShootingGame::RandomSampling` | 0x804BFECC | 12 |
| `ShootingGame::Score` | 0x804C0104 | 12 |
| `Slow` | 0x804B29FC | 4 |
| `SoldierCommonAI` | 0x804C6AA0 | 9 |
| `SoldierCommonBase` | 0x804C6C24 | 8 |
| `SonicUSA::System::Random` | 0x8051A4F0 | 4 |
| `Sonicteam::Gindows::Object` | 0x804CE77C | 1 |
| `Sonicteam::Gindows::Utility::VariableEditor::Variable` | 0x804CE798 | 1 |
| `Sonicteam::System::Diagnostics::DebugListener` | 0x804ABB54 | 4 |
| `Sonicteam::System::Diagnostics::DefaultDebugListener` | 0x8051A330 | 5 |
| `Sonicteam::System::Geometry::Line` | 0x804B9EB0 | 25 |
| `Sonicteam::System::Heap` | 0x8051A2B0 | 3 |
| `Sonicteam::System::IHeap` | 0x804AB8E0 | 3 |
| `Sonicteam::System::Peripheral::IKeyboardManagerImp` | 0x805116A8 | 6 |
| `Sonicteam::System::Peripheral::IManagerImp` | 0x8051164C | 6 |
| `Sonicteam::System::Peripheral::IMouseManagerImp` | 0x80511678 | 8 |
| `Sonicteam::System::Peripheral::Pad2Keyboard::Implementor` | 0x8051A478 | 4 |
| `Sonicteam::System::Peripheral::Pad2MouseImplementor` | 0x8051A410 | 4 |
| `SonicteamUSA::System::BitTable` | 0x804AB230 | 5 |
| `SonicteamUSA::System::BranchCallBackParam` | 0x804B2E90 | 2 |
| `SonicteamUSA::System::Camera::CameraAdjust` | 0x804AA268 | 8 |
| `SonicteamUSA::System::Camera::CameraFactory` | 0x804AA298 | 5 |
| `SonicteamUSA::System::Camera::CameraManagerUnit` | 0x804AA3BC | 23 |
| `SonicteamUSA::System::Camera::CameraMode` | 0x804AA0D4 | 54 |
| `SonicteamUSA::System::Camera::CameraModeMtnViewer` | 0x804AA0A0 | 3 |
| `SonicteamUSA::System::Camera::CameraModeStop` | 0x804AA100 | 3 |
| `SonicteamUSA::System::Camera::CameraModeUser` | 0x804AA180 | 23 |
| `SonicteamUSA::System::Camera::CameraModeUser::SwitchEventArgs` | 0x804B26E4 | 17 |
| `SonicteamUSA::System::Camera::CameraModeUser::UpdateEventArgs` | 0x804B27E0 | 22 |
| `SonicteamUSA::System::Camera::CameraRequest` | 0x804F6828 | 33 |
| `SonicteamUSA::System::Camera::CameraScreen` | 0x804F6940 | 23 |
| `SonicteamUSA::System::Camera::CameraShake` | 0x804AA308 | 15 |
| `SonicteamUSA::System::Camera::CameraTargetInfo` | 0x804F8580 | 6 |
| `SonicteamUSA::System::CharaColli::AttackCallbackParam` | 0x804ABFA8 | 127 |
| `SonicteamUSA::System::CharaColli::CharaColliAttack` | 0x804AC7D0 | 54 |
| `SonicteamUSA::System::CharaColli::CharaColliBase` | 0x804AB1E8 | 174 |
| `SonicteamUSA::System::CharaColli::CharaColliBaseCharInfo` | 0x804AC380 | 27 |
| `SonicteamUSA::System::CharaColli::CharaColliBody` | 0x804B5B58 | 12 |
| `SonicteamUSA::System::CharaColli::CharaColliBodyCharInfo` | 0x804B5C00 | 12 |
| `SonicteamUSA::System::CharaColli::CharaColliGeneral` | 0x804B5D80 | 13 |
| `SonicteamUSA::System::CharaColli::CharaColliGeneralBone` | 0x804B5E28 | 12 |
| `SonicteamUSA::System::CharaColli::CharaColliGeneralCharInfo` | 0x804B5E94 | 13 |
| `SonicteamUSA::System::CharaColli::CharaColliManageTask` | 0x804B6650 | 4 |
| `SonicteamUSA::System::Collision::CollisionResult` | 0x804CEB10 | 16 |
| `SonicteamUSA::System::Collision::CollisionResultList` | 0x804B6C90 | 17 |
| `SonicteamUSA::System::DebugDisp` | 0x80505934 | 4 |
| `SonicteamUSA::System::DebugDispBase` | 0x805059C0 | 9 |
| `SonicteamUSA::System::DebugDispBox` | 0x80505AD0 | 3 |
| `SonicteamUSA::System::DebugDispCapsule` | 0x80505A84 | 3 |
| `SonicteamUSA::System::DebugDispCylinder` | 0x80505B70 | 3 |
| `SonicteamUSA::System::DebugDispLine` | 0x80505B24 | 4 |
| `SonicteamUSA::System::DebugDispSphere` | 0x80505BC0 | 3 |
| `SonicteamUSA::System::Effect::EffectArrangerUSA` | 0x804AA908 | 5 |
| `SonicteamUSA::System::Effect::EffectGlobalParamUSA` | 0x804CF958 | 5 |
| `SonicteamUSA::System::Effect::EffectLaunchInfoUSA` | 0x804AA8B0 | 26 |
| `SonicteamUSA::System::Effect::EffectLocusUSA` | 0x804CF9E0 | 5 |
| `SonicteamUSA::System::Effect::EffectManagerUSA` | 0x804AAE10 | 5 |
| `SonicteamUSA::System::Effect::EffectObjectUSA` | 0x804AAB48 | 5 |
| `SonicteamUSA::System::Effect::EffectParticle3DUSA` | 0x804AAC30 | 5 |
| `SonicteamUSA::System::Effect::EffectParticleUSA` | 0x804AACC8 | 5 |
| `SonicteamUSA::System::Effect::EffectRayUSA` | 0x804AAD18 | 5 |
| `SonicteamUSA::System::Effect::EffectShimmerUSA` | 0x804AAA60 | 4 |
| `SonicteamUSA::System::Effect::EffectSystemUSA` | 0x804AA9F0 | 5 |
| `SonicteamUSA::System::Fade::FadeDrawTask` | 0x804AB844 | 4 |
| `SonicteamUSA::System::Fade::FadeTask` | 0x804AB81C | 4 |
| `SonicteamUSA::System::JointPathData` | 0x804B2E90 | 31 |
| `SonicteamUSA::System::PathCtrl` | 0x804BF098 | 16 |
| `SonicteamUSA::System::PathData` | 0x804AA72C | 43 |
| `SonicteamUSA::System::Range::RangeBase` | 0x804AA888 | 11 |
| `SonicteamUSA::System::Range::RangeBox` | 0x804AAEB4 | 4 |
| `SonicteamUSA::System::Range::RangeCapsule` | 0x804AAF14 | 3 |
| `SonicteamUSA::System::Range::RangeCylinder` | 0x804AAF74 | 3 |
| `SonicteamUSA::System::Range::RangePlane` | 0x804AAFC8 | 3 |
| `SonicteamUSA::System::Range::RangeSphere` | 0x804AB04C | 3 |
| `SonicteamUSA::System::Range::RangeTriangle` | 0x804AA85C | 7 |
| `SonicteamUSA::System::Thread` | 0x804AB784 | 6 |
| `SpaceGadget` | 0x804F62DC | 12 |
| `Splitter` | 0x804F13F0 | 4 |
| `Spring::Spring` | 0x804BD818 | 18 |
| `SpringCommand` | 0x804D0868 | 4 |
| `SpringPanel` | 0x804C2284 | 19 |
| `StageAction::ContinueAction` | 0x804C40A8 | 12 |
| `StageAction::DeadAction` | 0x804C4120 | 12 |
| `StageAction::EndAction` | 0x804C4450 | 12 |
| `StageAction::EventAction` | 0x804C3ED8 | 12 |
| `StageAction::FlashbackAction` | 0x804C42E8 | 12 |
| `StageAction::GoalAction` | 0x804C3F4C | 12 |
| `StageAction::IAction` | 0x804ED67C | 19 |
| `StageAction::InitAction` | 0x804C3DD8 | 12 |
| `StageAction::PauseAction` | 0x804C3FBC | 12 |
| `StageAction::PlayAction` | 0x804C3E68 | 12 |
| `StageAction::RestartAction` | 0x804C4030 | 12 |
| `StageAction::Result2PAction` | 0x804C4364 | 20 |
| `StageAction::SaveAction` | 0x804C4190 | 12 |
| `StageAction::ShowAction` | 0x804C4278 | 20 |
| `StageAction::TimeupAction` | 0x804C43DC | 12 |
| `StageAction::TryAgainAction` | 0x804C4200 | 12 |
| `StageBase::Base` | 0x804C5DAC | 13 |
| `StageManager` | 0x804C5D9C | 25 |
| `StageMovie` | 0x8050111C | 24 |
| `StageRouteDisplay` | 0x80501098 | 20 |
| `StageSequence::Manager` | 0x80500840 | 4 |
| `StageSequence::MovieTest::Phase` | 0x80500B0C | 12 |
| `StageSequence::MovieTest::phaseImpl` | 0x8050F138 | 12 |
| `StageSequence::Play2POnce::Phase` | 0x80500A04 | 12 |
| `StageSequence::Play2PThree::Phase` | 0x80500A88 | 12 |
| `StageSequence::PlayEvent::Phase` | 0x80500984 | 12 |
| `StageSequence::PlayFlashback::Phase` | 0x80500C0C | 12 |
| `StageSequence::PlayHard::Phase` | 0x80500B8C | 12 |
| `StageSequence::PlayOnce::Phase` | 0x80500864 | 12 |
| `StageSequence::PlayStory::Phase` | 0x80500904 | 12 |
| `StageSequence::StageSequenceBase` | 0x80500818 | 15 |
| `StageStaffroll` | 0x80501174 | 14 |
| `StageTitleTask` | 0x804EDB18 | 3 |
| `StageTriggerEventTask` | 0x804F5180 | 3 |
| `Stick::Stick` | 0x804BD9D0 | 12 |
| `StonePole` | 0x804B7860 | 15 |
| `StonePoleAir` | 0x804B7CA8 | 11 |
| `StonePoleFlat` | 0x804B7BEC | 11 |
| `StonePoleSlope` | 0x804B7C48 | 11 |
| `StoneStatue` | 0x804B7E70 | 12 |
| `StoneStatueSetState` | 0x804B7F2C | 4 |
| `StretchGrass::SetStretchGrass` | 0x804C1288 | 18 |
| `SuctionPillar::SuctionPillar` | 0x8050B55C | 12 |
| `SuperComputer::SetSuperComputer` | 0x804F2328 | 12 |
| `Switch::Switch` | 0x804BDB18 | 18 |
| `SwitchCommand` | 0x804D0AB0 | 7 |
| `TBGRead` | 0x805F1BA8 | 4 |
| `TBGReadManager` | 0x804AB888 | 4 |
| `TBlockManage` | 0x804AB250 | 4 |
| `TBlockManage::forBlockCheck` | 0x804AB27C | 19 |
| `TCsdSystem` | 0x804AB65C | 5 |
| `TDestroyManager` | 0x804AB748 | 4 |
| `TEnemyAIState` | 0x804C69EC | 20 |
| `TEnemyCommonBase` | 0x804C66A4 | 36 |
| `TEnemySetBase` | 0x804C6578 | 37 |
| `TEnemySetTask` | 0x804C6510 | 18 |
| `TEnemyVacuumBullet` | 0x804F9580 | 3 |
| `TExpandBG` | 0x804AB778 | 4 |
| `TExpandNotice` | 0x804AB768 | 4 |
| `TFileControlAsycManager` | 0x804AB870 | 4 |
| `TFogSet` | 0x805F4B90 | 15 |
| `TGameDefaultParam` | 0x804D0E38 | 17 |
| `TGameInfomation` | 0x804B5A00 | 4 |
| `TGiCommandWindow` | 0x804EC2C8 | 4 |
| `TGiCommandWindowImpl` | 0x804EC220 | 11 |
| `TGiHPGaugeBoss` | 0x804B5474 | 4 |
| `TGiHPGaugeBossImpl` | 0x804B53D0 | 12 |
| `TGiHdGage` | 0x804B5184 | 13 |
| `TGiHissatu` | 0x804B5314 | 12 |
| `TGiNumberDisplay` | 0x804EC5D4 | 23 |
| `TGiPause` | 0x804B3E18 | 12 |
| `TGiRingChallenge` | 0x804EC8C8 | 4 |
| `TGiRingChallengeImpl` | 0x804EC820 | 11 |
| `TGiScoreDisplay` | 0x804ECEAC | 4 |
| `TGiScoreDisplayImpl` | 0x804ECDC8 | 12 |
| `TMemoryCardCtrl` | 0x804FB924 | 4 |
| `TMessageDisp` | 0x804C5F60 | 16 |
| `TMovieManager` | 0x804AB198 | 3 |
| `TNumEdit` | 0x804ABF9C | 71 |
| `TObjBGM` | 0x805F5DEC | 4 |
| `TObjSERIF` | 0x804D0540 | 4 |
| `TOneFileAsync` | 0x804ABC60 | 4 |
| `TOneFileNotice` | 0x804ABC34 | 4 |
| `TPauseManager` | 0x804D11E0 | 4 |
| `TPjsCsd` | 0x805F1B20 | 5 |
| `TPjsEventActionData` | 0x804C3740 | 2 |
| `TPjsEventActionFade` | 0x8050D8B0 | 12 |
| `TPjsEventActionManager` | 0x804C3D10 | 4 |
| `TPjsEventActionScene` | 0x804C3728 | 5 |
| `TPjsEventFolder` | 0x804C3DC8 | 4 |
| `TPjsSceneTour` | 0x804AB48C | 15 |
| `TStageInitalizeTask` | 0x804C5C88 | 4 |
| `TStageKeyNoInput` | 0x804C5CB8 | 4 |
| `TTextureChange` | 0x804ABE28 | 5 |
| `Target` | 0x805F6048 | 90 |
| `TargetList` | 0x804D2790 | 4 |
| `TargetManageTask` | 0x804D2758 | 3 |
| `TargetSearchList` | 0x804AD664 | 32 |
| `TargetSwitch` | 0x804BDCF8 | 12 |
| `Task` | 0x805F1828 | 355 |
| `Test::EffBelt` | 0x805057F0 | 5 |
| `Test::EffLocusMultiVtx` | 0x80505810 | 6 |
| `TestNakazawa` | 0x80505840 | 4 |
| `TextureUVAnimManagerTask` | 0x804D2820 | 4 |
| `ThreatObj` | 0x804C028C | 21 |
| `ThreatObjHolder` | 0x804C0344 | 4 |
| `ThrowBomb` | 0x804EDE58 | 9 |
| `ThrowBombImpl` | 0x804EDC50 | 45 |
| `ThrowBombTask` | 0x804EDF7C | 4 |
| `ThrowCommand` | 0x804D0A1C | 3 |
| `ThrowContainer::Container` | 0x804F7E58 | 3 |
| `ThrowObject` | 0x804F7E74 | 6 |
| `ThrowObjectImpl` | 0x804F8000 | 11 |
| `ThrowVacuumBomb::Bomb` | 0x80510B68 | 3 |
| `Torch` | 0x804F33C0 | 12 |
| `TorchItem` | 0x804F3510 | 4 |
| `Tornado` | 0x805F32E8 | 4 |
| `TornadoCharInfo` | 0x804B80A8 | 17 |
| `TornadoCollision` | 0x804B8180 | 4 |
| `TornadoTowing` | 0x804B7FD8 | 6 |
| `TrigerCounter` | 0x804C2B58 | 31 |
| `TurnOver::TurnOverTask` | 0x804BDE08 | 18 |
| `UpDownReel::UpDownReel` | 0x804BE054 | 18 |
| `UpdateTask` | 0x8050D6D8 | 4 |
| `UseCommand` | 0x804D0A78 | 5 |
| `VacuumBomb::Bomb` | 0x80510B90 | 13 |
| `VacuumCityBombSmall` | 0x8050A128 | 13 |
| `VacuumCommand` | 0x804D0A0C | 5 |
| `VacuumContainer::Container` | 0x804F48B8 | 13 |
| `VacuumEgg` | 0x804F77B4 | 4 |
| `VacuumEggItem` | 0x804F7770 | 3 |
| `VacuumObject` | 0x804B8BD4 | 23 |
| `VacuumObjectTask` | 0x804F2CB0 | 4 |
| `VacuumThrowBomb` | 0x804EDE64 | 15 |
| `Vehicle::AirBoltModel` | 0x805003DC | 4 |
| `Vehicle::AirSaucer` | 0x804CD0D8 | 18 |
| `Vehicle::AirWingCameraImpl` | 0x804CD374 | 17 |
| `Vehicle::AirWingModel` | 0x804CD600 | 4 |
| `Vehicle::AttackImpl` | 0x804CD700 | 12 |
| `Vehicle::BatteryArmy` | 0x804B8D1C | 18 |
| `Vehicle::BatteryBlackKiller` | 0x804B8F84 | 18 |
| `Vehicle::BirdBase::AirBolt` | 0x80500550 | 4 |
| `Vehicle::BirdBase::AirWing` | 0x804CD2C0 | 3 |
| `Vehicle::BirdBase::BirdBase` | 0x804CD300 | 13 |
| `Vehicle::BirdBase::BirdModelBase` | 0x804CD618 | 5 |
| `Vehicle::CharaColliMove` | 0x8050FA88 | 4 |
| `Vehicle::Effect` | 0x80511C00 | 4 |
| `Vehicle::GunLift` | 0x8050C650 | 18 |
| `Vehicle::MotionEventArgs` | 0x804EE4C0 | 8 |
| `Vehicle::TVehicleBase` | 0x804B2588 | 47 |
| `Vehicle::TVehicleCamera` | 0x804CD924 | 26 |
| `Vehicle::TVehicleCar` | 0x804CE148 | 4 |
| `Vehicle::TVehicleCarMove` | 0x804CE1A4 | 22 |
| `Vehicle::VehicleBaseImpl` | 0x804CD7E8 | 12 |
| `Vehicle::VehicleTask` | 0x804CD894 | 4 |
| `Vehicle::Walker` | 0x804CCE88 | 18 |
| `Vehicle::WalkerModelImpl` | 0x804EE4C0 | 12 |
| `VehicleArrow` | 0x8051066C | 14 |
| `VehicleArrowImpl` | 0x80510590 | 11 |
| `Vibration::ManagerTask` | 0x805116E0 | 4 |
| `Vibration::ManagerUnit` | 0x8051170C | 23 |
| `Vibration::Request` | 0x80511810 | 56 |
| `Vibration::RequestHandle` | 0x8051179C | 19 |
| `Vibration::RequestWithPos` | 0x80511878 | 11 |
| `Vibration::Server` | 0x80511AE0 | 5 |
| `Vibration::ServerGC` | 0x80511AF8 | 4 |
| `Vine::FireBall` | 0x804C17A8 | 11 |
| `Vine::FireBallBlast` | 0x804C1854 | 11 |
| `Vine::Vine` | 0x804C16BC | 12 |
| `WaitInitialize` | 0x804EE020 | 4 |
| `WaitTask` | 0x804B3DA8 | 4 |
| `WallJumpCommand` | 0x804D0AA0 | 3 |
| `WarpHole::ManagerTask` | 0x804BE2DC | 3 |
| `WarpHole::SetWarpHole` | 0x804BE21C | 12 |
| `Watch` | 0x804B3DDC | 4 |
| `WatchCamera::Monitor` | 0x804F617C | 13 |
| `WatchCamera::SetWatchCamera` | 0x804F5F40 | 19 |
| `WatchCamera::Sight` | 0x804F6208 | 13 |
| `WatchJump` | 0x804AEECC | 4 |
| `Weapon::AirBolt::AirBolt` | 0x805005D0 | 12 |
| `Weapon::AntiAircraftRifle` | 0x804ACA84 | 3 |
| `Weapon::AntiTankMissile` | 0x804ACB8C | 3 |
| `Weapon::AutoRifle` | 0x804ACC54 | 3 |
| `Weapon::Bazooka` | 0x804ACD50 | 3 |
| `Weapon::BigBarrel` | 0x804ACEA8 | 3 |
| `Weapon::BlackBarrel` | 0x804AD008 | 3 |
| `Weapon::BlackSword` | 0x804AD0FC | 4 |
| `Weapon::Bullet::BulletBase` | 0x804ABF48 | 11 |
| `Weapon::Bullet::BulletGun` | 0x804AC244 | 11 |
| `Weapon::Bullet::BulletManagerTask` | 0x804AC608 | 4 |
| `Weapon::Bullet::BulletPosition` | 0x804F30CC | 13 |
| `Weapon::Bullet::Cannon` | 0x804ABFA8 | 11 |
| `Weapon::Bullet::CannonBomb` | 0x804AC0E0 | 12 |
| `Weapon::Bullet::ChaosSpear::ChaosSpear` | 0x80509444 | 11 |
| `Weapon::Bullet::Homing` | 0x804AC4D0 | 11 |
| `Weapon::Bullet::LaserReflectEventArgs` | 0x804F30CC | 3 |
| `Weapon::Bullet::Ring` | 0x804AC640 | 11 |
| `Weapon::ChaosSpear::ChaosSpear` | 0x805090F8 | 12 |
| `Weapon::DarkHammer` | 0x805092B8 | 4 |
| `Weapon::EggBazooka` | 0x804EB424 | 3 |
| `Weapon::EggGun` | 0x804EB508 | 3 |
| `Weapon::FlashShot` | 0x804AD298 | 3 |
| `Weapon::Grenade` | 0x804AD348 | 3 |
| `Weapon::HandGun` | 0x804AD440 | 3 |
| `Weapon::HeavyShot` | 0x805093B0 | 3 |
| `Weapon::Item` | 0x804AC970 | 20 |
| `Weapon::LightShot` | 0x804AD548 | 3 |
| `Weapon::LockonMark` | 0x804AD82C | 5 |
| `Weapon::LockonMarkImpl` | 0x804AD780 | 11 |
| `Weapon::LockonTarget` | 0x804AD5D8 | 43 |
| `Weapon::RingShot` | 0x804AD930 | 3 |
| `Weapon::RocketLauncher` | 0x804ADAFC | 3 |
| `Weapon::Stick` | 0x804AE53C | 3 |
| `Weapon::SubMachineGun` | 0x804AE720 | 3 |
| `Weapon::TankCannon` | 0x804AE7FC | 3 |
| `Weapon::VacuumPod` | 0x804F15B4 | 4 |
| `Weapon::Vulcan` | 0x804AE8C8 | 3 |
| `Weapon::WeaponBase` | 0x804AC8E8 | 71 |
| `Weapon::WeaponCannonBase` | 0x804ACD74 | 19 |
| `Weapon::WeaponGunBase` | 0x804ACAB4 | 31 |
| `Weapon::WeaponLaserBase` | 0x804CCDB0 | 11 |
| `Weapon::WeaponLockonBase` | 0x804ACBB8 | 19 |
| `Weapon::WeaponStickBase` | 0x804AD124 | 17 |
| `Weapon::WeaponStickBaseImpl` | 0x804AE598 | 12 |
| `Weapon::WeaponVacuumBase` | 0x804CCDE0 | 25 |
| `WeaponSpecialSatelliteLaser::SatelliteLaser` | 0x804F7520 | 3 |
| `Weight::Weight` | 0x804BE368 | 18 |
| `WormShooterBase` | 0x804F70E4 | 4 |
| `_stMtnCallbackParam` | 0x804F3F6C | 11 |
| `_stMtnPlayWork` | 0x804C2944 | 16 |
| `folderPause` | 0x804B40C8 | 12 |
| `folderStoryRoute` | 0x804B4140 | 12 |
| `folderTargetWindow` | 0x804B41A4 | 12 |

## Game string names

| Address | Symbol | Evidence |
|---|---|---|
| 0x80085170 | `AnnounceAttack__Q36Player8Behavior12HomingAttackFv` | DOL string @804D08C8 |
| 0x8008ACCC | `TurnOver__Q36Player8Behavior8LineHangFv` | DOL string @804B0FA0 |
| 0x800B0124 | `SetMotion__Q36Player6Shadow10MotionHandFPC22UnkHandMotion_800B07FCf` | DOL string @804B180C |
| 0x800D54A8 | `BreakObj__10RollCircleFUl` | DOL string @804B9888 |
| 0x801801AC | `StartAttack__11BkSoldierAIFv` | DOL string @804B1660 |
| 0x80187DEC | `StartAttack__Q210GunSoldier12GunSoldierAIFv` | DOL string @804B1660 |
| 0x801ED9D8 | `SetLight__27UnkLightColliState_801E6500FQ25boost19weak_ptr<8CharInfo>i` | DOL string @804D0890 |
| 0x8023C304 | `AnnounceAttack__Q235@unnamed@PlayerShadowWeaponGun_cpp@10ControlGunFv` | DOL string @804D08C8 |
| 0x80256720 | `SetCollision__Q24Door11SetBaseDoorFi` | DOL string @804BD3E8 |
| 0x802FB5C0 | `SetMotion__Q211EggLastMech11EggLastMechFi` | DOL string @804B180C |
| 0x8032DD74 | `SetAngle__Q311EggLastMech21EggLastMechSlotDisp2D4ImplFif` | DOL string @804D0950 |
| 0x8036AE24 | `SetPosition__Q34Chao3CSD5CNodeFff` | DOL string @804D095C |
| 0x8042F8B4 | `PostGlare__17UnkGlare_80430524Fv` | DOL string @804CFE80 |
| 0x8042FD14 | `PreGlare__17UnkGlare_80430524Fv` | DOL string @804CFE8C |

Single-word strings such as `Show`, `Hide`, `Reset`, `Release`, `Leave` (0x805F2418...) exist but name motion or
command data, not functions, so they are not counted as evidence for methods of those names.

## Library names

| Library | Evidence | Symbols |
|---|---|---:|
| CRI | DOL string @... | 58 |
| Dolphin SDK | declared in include/dolphin | 253 |
| Dolphin SDK | exported SDK API name (SDK prefix); no repo header declares it | 216 |
| Dolphin SDK | DOL string @... | 10 |
| MSL | Metrowerks MSL source shipped with CodeWarrior | 136 |
| MSL | Metrowerks MSL source shipped with CodeWarrior; DOL string @... | 1 |
| MW runtime | Metrowerks MW runtime source shipped with CodeWarrior | 149 |
| MW runtime | C entry point called by __start | 1 |
| MetroTRK | Metrowerks MetroTRK source shipped with CodeWarrior | 192 |
| RenderWare | RenderWare API name (Rw/Rp/Rt prefix) | 1 |
| linker | MWLD linker-generated table name | 3 |
| std/boost | vendored boost 1.32 / MSL stand-in headers | 5476 |
| std/boost | std/boost-internal name, project MSL stand-in or boost macro expansion | 382 |

The std-internal names that the project's MSL stand-ins or game units define (`__ptrvec_imp`, `__podvec`,
`__vec_ptr_base`, `__ptrvec_convert_iterator`, `__defctor`, `do_assign`, ...) are counted as MSL names but
have no evidence beyond the stand-ins themselves; boost's `void_function_obj_invoker1` and
`function_obj_invoker1` come from macro expansion in the vendored function_template.hpp.

### Library names without repo evidence

Internal (mostly file-static) names in the Dolphin SDK and RenderWare units. They follow the libraries' own
naming and are not invented by this project as far as anyone can tell, but nothing in the repository or the
DOL proves them. The plan leaves them; the owner should rule whether they need a vendored header or
a placeholder.

| Unit | Names |
|---|---|
| RenderWare/RpAtomicGameCube.c | `atomicAllInOneName`, `atomicAllInOneNode` |
| RenderWare/RpClump.c | `atomicFreeList`, `clumpFreeList`, `atomicFreeListBlockSize`, `atomicFreeListPreallocBlocks`, `clumpFreeListBlockSize`, `clumpFreeListPreallocBlocks`, `clumpCameraExtOffset`, `clumpLightExtOffset`, `atomicExtB`, `atomicExtA`, `clumpModule` |
| RenderWare/RpDMorph.c | `s_engine` |
| RenderWare/RpGameCubeRender.c | `defaultVertexDesc`, `vertexDescModule` |
| RenderWare/RpGeometry.c | `geometryTKList`, `geometryModule` |
| RenderWare/RpGeometryGameCubeInstance.c | `geometryVtxDesc` |
| RenderWare/RpHAnim.c | `s_freeListSpace`, `s_freeListBlockSize`, `s_freeListPreallocBlocks` |
| RenderWare/RpLight.c | `lightTKList`, `lightFreeList`, `lightFreeListBlockSize`, `lightFreeListPreallocBlocks`, `lightModule` |
| RenderWare/RpLightGameCube.c | `lightObjs`, `lightExtOffset` |
| RenderWare/RpMatFX.c | `MatFXModule`, `MatFXFreeListSpace`, `MatFXFreeListBlockSize`, `MatFXFreeListPreallocBlocks`, `MatFXMaterialDataOffset`, `MatFXAtomicDataOffset`, `MatFXWorldSectorDataOffset` |
| RenderWare/RpMatFXGameCube.c | `MatFXGameCubeState`, `MatFXAtomicPipeline`, `MatFXWorldSectorPipeline`, `MatFXWhite`, `MatFXBlack` |
| RenderWare/RpMaterial.c | `materialTKList`, `defaultSurfaceProperties`, `materialFreeList`, `materialFreeListBlockSize`, `materialFreeListPreallocBlocks`, `rightsExtraData`, `rightsPluginID`, `materialModule` |
| RenderWare/RpMaterialGameCube.c | `opaqueWhite`, `opaqueBlack` |
| RenderWare/RpMesh.c | `buildMeshFreeList` |
| RenderWare/RpMultiTexture.c | `MTPlatforms`, `MTEffectTypes`, `MTModuleInfo`, `MTDefaultDict` |
| RenderWare/RpMultiTextureGameCubeRender.c | `GcnMatGlobalsOffset` |
| RenderWare/RpPTank.c | `s_strides`, `s_defaultCallbacks` |
| RenderWare/RpPTankGameCube.c | `ptankPipeline` |
| RenderWare/RpPTankGameCubeRender.c | `PTankSineCoefficients`, `PTankHalfOffsetsPtr`, `PTankSineCoefficientsPtr`, `PTankWhite`, `PTankBlack`, `PTankHalfOffsets`, `PTankGXFifo` |
| RenderWare/RpSkin.c | `skinFreeList`, `skinFreeListBlockSize`, `skinFreeListPreallocBlocks` |
| RenderWare/RpSkinGameCube.c | `skinVertexFormat` |
| RenderWare/RpUVAnim.c | `uvAnimModule`, `uvAnimFreeListBlockSize`, `uvAnimFreeListPreallocBlocks`, `uvAnimFreeList`, `uvAnimMaterialOffset` |
| RenderWare/RpUserData.c | `userDataGeometryOffset`, `userDataGeometryStreamOffset`, `userDataSectorOffset`, `userDataSectorStreamOffset`, `userDataFrameOffset`, `userDataFrameStreamOffset`, `userDataCameraOffset`, `userDataCameraStreamOffset`, `userDataLightOffset`, `userDataLightStreamOffset`, `userDataMaterialOffset`, `userDataMaterialStreamOffset`, `userDataTextureOffset`, `userDataTextureStreamOffset`, `userDataModule` |
| RenderWare/RpWorld.c | `worldFreeList`, `worldModule` |
| RenderWare/RpWorldSector.c | `sectorModule` |
| RenderWare/RpWorldSectorGameCube.c | `sectorAllInOneName`, `sectorAllInOneNode` |
| RenderWare/RpWorldSectorGameCubeInstance.c | `worldSectorVtxDesc` |
| RenderWare/RpWorldStream.c | `sectorExtB`, `sectorExtA`, `worldExtB`, `worldExtA`, `binWorldModule` |
| RenderWare/Rt2dBrush.c | `brushFreeList`, `brushFreeListBlockSize`, `brushFreeListPreallocBlocks` |
| RenderWare/Rt2dFont.c | `fontFreeList`, `fontDictFreeList`, `fontFreeListBlockSize`, `fontFreeListPreallocBlocks`, `fontDictFreeListBlockSize`, `fontDictFreeListPreallocBlocks`, `fontModuleOpen` |
| RenderWare/RwCamera.c | `cameraTKList`, `cameraFreeList`, `cameraFreeListBlockSize`, `cameraFreeListPreallocBlocks`, `cameraModule` |
| RenderWare/RwChunkGroup.c | `chunkGroupFreeList`, `chunkGroupFreeListBlockSize`, `chunkGroupFreeListPreallocBlocks`, `chunkGroupModule` |
| RenderWare/RwEngine.c | `engineTKList`, `staticGlobals`, `engineInstancesOpened` |
| RenderWare/RwFrame.c | `frameTKList`, `frameFreeList`, `frameFreeListBlockSize`, `frameFreeListPreallocBlocks`, `frameModule` |
| RenderWare/RwFrameBinary.c | `frameListStreamFastLink` |
| RenderWare/RwGameCubeDevice.c | `sDlVideoModes`, `sDlProjection`, `sDlDevice`, `sDlQueue`, `sDlRenderMode` |
| RenderWare/RwGameCubeIm2D.c | `sIm2DPrimitives`, `sIm2DProjection`, `sIm2DPosMtx`, `sIm2DSavedProjection` |
| RenderWare/RwGameCubeRasterRender.c | `sDlBlitProjection`, `sDlBlitPosMtx`, `sDlClearProjection`, `sDlClearPosMtx` |
| RenderWare/RwGameCubeRenderState.c | `sDlFogTypes`, `sDlBlendFactors` |
| RenderWare/RwGameCubeTexture.c | `sDlFilterModes`, `sDlAddressModes`, `sDlBoundRasters` |
| RenderWare/RwIm3DGameCubePipes.c | `Im3DVertexOffsets`, `ImmInstanceNode`, `SubmitNoLightNode`, `Im3DTransformParam` |
| RenderWare/RwImage.c | `imageTKList`, `imageFreeList`, `imageFormatFreeList`, `imageFreeListBlockSize`, `imageFreeListPreallocBlocks`, `imageFormatFreeListPreallocBlocks`, `imageModule` |
| RenderWare/RwPaletteQuantize.c | `palQuantSpread`, `palQuantDepth` |
| RenderWare/RwPlugin.c | `pluginEntryFreeListSpace`, `pluginEntryFreeListBlockSize`, `pluginEntryFreeListPreallocBlocks`, `pluginRegistries`, `numPluginRegistries`, `pluginEntryFreeList` |
| RenderWare/RwPowerPipe.c | `sExecution`, `sPipelineFreeList` |
| RenderWare/RwRaster.c | `rasterTKList`, `rasterFreeList`, `rasterFreeListBlockSize`, `rasterFreeListPreallocBlocks`, `rasterModule` |
| RenderWare/RwStreamIo.c | `streamFreeList`, `streamFreeListBlockSize`, `streamFreeListPreallocBlocks`, `streamModule` |
| RenderWare/RwString.c | `nullString` |
| RenderWare/RwTexture.c | `hexDigits`, `textureTKList`, `texDictTKList`, `textureFreeList`, `texDictFreeList`, `textureFreeListBlockSize`, `textureFreeListPreallocBlocks`, `texDictFreeListBlockSize`, `texDictFreeListPreallocBlocks`, `defaultTexDict`, `textureModule` |
| RenderWare/RwV3d.c | `vectorModule` |
| dolphin/ai/ai.c | `__AISHandler`, `__AIDHandler`, `__AICallbackStackSwitch`, `__AI_SRC_INIT`, `__AIS_Callback`, `__AID_Callback`, `__CallbackStack`, `__OldStack`, `__AI_init_flag`, `__AID_Active`, `bound_32KHz`, `bound_48KHz`, `min_wait`, `max_wait` |
| dolphin/ar/ar.c | `__ARHandler`, `__ARChecksize`, `__AR_Callback`, `__AR_Size`, `__AR_InternalSize`, `__AR_ExpansionSize`, `__AR_StackPointer`, `__AR_FreeBlocks`, `__AR_BlockLength`, `__AR_init_flag` |
| dolphin/ar/arq.c | `__ARQServiceQueueLo`, `__ARQCallbackHack`, `__ARQInterruptServiceRoutine`, `__ARQRequestQueueHi`, `__ARQRequestTailHi`, `__ARQRequestQueueLo`, `__ARQRequestTailLo`, `__ARQRequestPendingHi`, `__ARQRequestPendingLo`, `__ARQCallbackHi`, `__ARQCallbackLo`, `__ARQChunkSize`, `__ARQ_init_flag` |
| dolphin/ax/AXAlloc.c | `__AXStackHead`, `__AXStackTail`, `__AXCallbackStack` |
| dolphin/ax/AXAux.c | `__AXBufferAuxA`, `__AXBufferAuxB`, `__AXCallbackAuxA`, `__AXCallbackAuxB`, `__AXContextAuxA`, `__AXContextAuxB`, `__AXAuxADspWrite`, `__AXAuxADspRead`, `__AXAuxBDspWrite`, `__AXAuxBDspRead`, `__AXAuxDspWritePosition`, `__AXAuxDspReadPosition`, `__AXAuxDspWritePositionDpl2`, `__AXAuxDspReadPositionDpl2`, `__AXAuxCpuReadWritePosition` |
| dolphin/ax/AXCL.c | `__AXCommandList`, `__AXCommandListPosition`, `__AXClWrite`, `__AXCommandListCycles`, `__AXCompressor` |
| dolphin/ax/AXOut.c | `__AXDSPInitCallback`, `__AXDSPResumeCallback`, `__AXDSPDoneCallback`, `__AXOutBuffer`, `__AXOutSBuffer`, `__AXDramImage`, `__AXLocalProfile`, `__AXOutFrame`, `__AXAiDmaFrame`, `__AXOutDspReady`, `__AXOsTime`, `__AXUserFrameCallback`, `__AXDSPInitFlag`, `__AXDSPDoneFlag`, `__AXDebugSteppingMode`, `__AXOutThreadQueue`, `__AXOutputBufferMode` |
| dolphin/ax/AXProf.c | `__AXProfile`, `__AXMaxProfiles`, `__AXCurrentProfile`, `__AXProfileInitialized` |
| dolphin/ax/AXSPB.c | `__AXStudio`, `__AXDpopL`, `__AXDpopR`, `__AXDpopS`, `__AXDpopAL`, `__AXDpopAR`, `__AXDpopAS`, `__AXDpopBL`, `__AXDpopBR`, `__AXDpopBS` |
| dolphin/ax/AXVPB.c | `__AXSrcCycles`, `__AXMainMixCycles`, `__AXAuxMixCycles`, `__AXPB`, `__AXITD`, `__AXUpdates`, `__AXVPB`, `__AXMaxDspCycles`, `__AXRecDspCycles`, `__AXNumVoices` |
| dolphin/ax/DSPCode.c | `axDspSlave`, `axDspSlaveLength` |
| dolphin/axfx/AXFXHooks.c | `__AXFXAllocFunction`, `__AXFXFreeFunction` |
| dolphin/axfx/reverb_std.c | `lens`, `value0_3`, `value0_6`, `i2fMagic` |
| dolphin/card/CARDBios.c | `TimeoutHandler`, `Retry`, `UnlockedCallback`, `__CARDStart`, `OnReset`, `ResetFunctionInfo`, `__CARDEncode`, `__CARDFastMode` |
| dolphin/card/CARDBlock.c | `WriteCallback`, `EraseCallback` |
| dolphin/card/CARDCheck.c | `VerifyID`, `VerifyDir`, `VerifyFAT` |
| dolphin/card/CARDCreate.c | `CreateCallbackFat` |
| dolphin/card/CARDDelete.c | `DeleteCallback` |
| dolphin/card/CARDDir.c | `WriteCallback`, `EraseCallback` |
| dolphin/card/CARDFormat.c | `FormatCallback` |
| dolphin/card/CARDMount.c | `IsCard`, `DoMount`, `DoUnmount`, `SectorSizeTable`, `LatencyTable` |
| dolphin/card/CARDRdwr.c | `BlockReadCallback`, `BlockWriteCallback` |
| dolphin/card/CARDRead.c | `ReadCallback` |
| dolphin/card/CARDStat.c | `UpdateIconOffsets` |
| dolphin/card/CARDUnlock.c | `bitrev`, `ReadArrayUnlock`, `DummyLen`, `InitCallback`, `DoneCallback`, `CardData` |
| dolphin/card/CARDWrite.c | `WriteCallback`, `EraseCallback` |
| dolphin/dsp/dsp.c | `__DSP_init_flag` |
| dolphin/dvd/dvd.c | `cbForStateError`, `AlarmHandler`, `cbForStateMotorStopped`, `stateReady`, `stateBusy`, `ImmCommand`, `BB2`, `CurrDiskID`, `DummyCommandBlock`, `ResetAlarm`, `autoInvalidation`, `checkOptionalCommand`, `DmaCommand`, `executing`, `IDShouldBe`, `bootInfo`, `PauseFlag`, `PausingFlag`, `AutoFinishing`, `FatalErrorFlag`, `CurrCommand`, `Canceling`, `CancelCallback`, `ResumeFromHere`, `CancelLastError`, `LastError`, `NumInternalRetry`, `ResetRequired`, `FirstTimeInBootrom`, `MotorState`, `DVDInitialized`, `LastState` |
| dolphin/dvd/dvdFatal.c | `Messages`, `Japanese`, `English`, `FatalFunc` |
| dolphin/dvd/dvderror.c | `ErrorCode2Num`, `ErrorTable` |
| dolphin/dvd/dvdfs.c | `BootInfo`, `FstStart`, `FstStringStart`, `MaxEntryNum`, `currentDirectory` |
| dolphin/dvd/dvdlow.c | `AlarmHandlerForTimeout`, `CommandList`, `AlarmForWA`, `AlarmForTimeout`, `AlarmForBreak`, `Prev`, `Curr`, `FirstRead`, `StopAtNextInt`, `LastLength`, `Callback`, `ResetCoverCallback`, `LastResetEnd`, `ResetOccurred`, `WaitingCoverClose`, `Breaking`, `WorkAroundType`, `WorkAroundSeekLocation`, `LastReadFinished`, `LastReadIssued`, `LastCommandWasRead`, `NextCommandNumber` |
| dolphin/dvd/dvdqueue.c | `WaitingQueue` |
| dolphin/dvd/fstload.c | `bb2Buf`, `bb2`, `idTmp` |
| dolphin/exi/EXIBios.c | `SetExiInterruptMask`, `__EXIProbe`, `EXIIntrruptHandler`, `TCIntrruptHandler`, `EXTIntrruptHandler`, `UnlockedHandler`, `Ecb`, `IDSerialPort1` |
| dolphin/exi/EXIUart.c | `ProbeBarnacle`, `InitializeUART`, `WriteUARTN`, `Chan`, `Dev`, `Enabled`, `BarnacleEnabled` |
| dolphin/gx/GXFifo.c | `GXCPInterruptHandler`, `CPUFifo`, `GPFifo`, `CPGPLinked`, `GXOverflowSuspendInProgress`, `BreakPointCB`, `__GXCurrentBP` |
| dolphin/gx/GXInit.c | `__GXDefaultTexRegionCallback`, `__GXDefaultTlutRegionCallback`, `__GXShutdown`, `GXDefaultTexData`, `GXDefaultVATList`, `GXDefaultProjData`, `GXTexRegionAddrTable`, `GXResetFuncInfo`, `FifoObj`, `gxData` |
| dolphin/gx/GXMisc.c | `GXTokenInterruptHandler`, `GXFinishInterruptHandler`, `TokenCB`, `DrawDoneCB`, `DrawDone`, `FinishQueue` |
| dolphin/gx/GXTev.c | `TEVCOpTableST0` |
| dolphin/gx/GXTexture.c | `__SetSURegs`, `GXTexMode0Ids`, `GXTexMode1Ids`, `GXTexImage0Ids`, `GXTexImage1Ids`, `GXTexImage2Ids`, `GXTexImage3Ids`, `GXTexTlutIds`, `GX2HWFiltConv` |
| dolphin/mtx/mtx.c | `Unit01` |
| dolphin/odemuexi2/DebuggerDriver.c | `SendCount`, `MTRCallback`, `DBGCallback`, `SendMailData`, `RecvDataLeng`, `pEXIInputFlag`, `EXIInputFlag` |
| dolphin/odenotstub/odenotstub.c | `Hu_IsStub` |
| dolphin/os/OS.c | `InquiryCallback`, `OSExceptionInit`, `__OSDBIntegrator`, `OSExceptionVector`, `DriveInfo`, `BootInfo`, `BI2DebugFlag`, `BI2DebugFlagHolder`, `ZeroF`, `ZeroPS`, `AreWeInitialized`, `OSExceptionTable` |
| dolphin/os/OSAlarm.c | `InsertAlarm`, `DecrementerExceptionCallback`, `DecrementerExceptionHandler`, `OnReset`, `ResetFunctionInfo`, `AlarmQueue` |
| dolphin/os/OSAlloc.c | `DLInsert`, `HeapArray`, `NumHeaps`, `ArenaStart`, `ArenaEnd` |
| dolphin/os/OSArena.c | `__OSArenaLo`, `__OSArenaHi` |
| dolphin/os/OSAudioSystem.c | `DSPInitCode` |
| dolphin/os/OSContext.c | `__OSLoadFPUContext`, `__OSSaveFPUContext`, `OSSwitchFPUContext` |
| dolphin/os/OSExec.c | `PackArgs`, `Run`, `ReadDisc`, `Callback`, `GetApploaderPosition`, `Prepared`, `apploaderPosition` |
| dolphin/os/OSFatal.c | `ScreenReport`, `ConfigureVideo`, `Halt` |
| dolphin/os/OSInterrupt.c | `SetInterruptMask`, `ExternalInterruptHandler`, `InterruptPrioTable`, `InterruptHandlerTable` |
| dolphin/os/OSMemory.c | `OnReset`, `MEMIntrruptHandler`, `Config24MB`, `Config48MB`, `RealMode`, `ResetFunctionInfo` |
| dolphin/os/OSReboot.c | `SaveStart`, `SaveEnd` |
| dolphin/os/OSReset.c | `KillThreads`, `ResetFunctionQueue`, `bootThisDol` |
| dolphin/os/OSResetSW.c | `ResetCallback`, `Down`, `LastState`, `HoldUp`, `HoldDown` |
| dolphin/os/OSRtc.c | `WriteSramCallback`, `WriteSram`, `UnlockSram`, `Scb` |
| dolphin/os/OSThread.c | `DefaultSwitchThreadCallback`, `UnsetRun`, `SetEffectivePriority`, `SelectThread`, `RunQueue`, `SwitchThreadCallback`, `RunQueueBits`, `RunQueueHint`, `Reschedule` |
| dolphin/os/__ppc_eabi_init.cpp | `__init_hardware`, `__flush_cache`, `__init_user`, `__init_cpp`, `_ExitProcess` |
| dolphin/os/__start.c | `__check_pad3`, `__set_debug_bba`, `__get_debug_bba`, `__start`, `__init_registers`, `__init_data`, `Debug_BBA` |
| dolphin/pad/Pad.c | `ResetFunctionInfo`, `Origin`, `CmdProbeDevice`, `ResettingChan`, `XPatchBits`, `AnalogMode`, `Spec`, `MakeStatus`, `CmdReadOrigin`, `CmdCalibrate`, `Initialized`, `EnabledBits`, `ResettingBits`, `RecalibrateBits`, `WaitingBits`, `CheckingBits`, `PendingBits`, `BarrelBits`, `SamplingCallback` |
| dolphin/si/SIBios.c | `CompleteTransfer`, `SIInterruptHandler`, `SIEnablePollingInterrupt`, `__SITransfer`, `SIGetResponseRaw`, `AlarmHandler`, `GetTypeCallback`, `Packet`, `Alarm`, `TypeTime`, `XferTime`, `TypeCallback`, `RDSTHandler`, `InputBufferValid`, `InputBuffer`, `InputBufferVcount` |
| dolphin/si/SISamplingRate.c | `XYNTSC`, `XYPAL`, `SamplingRate` |
| dolphin/vi/vi.c | `timing`, `taps`, `regs`, `shdwRegs`, `HorVer`, `IsInitialized`, `retraceCount`, `flushFlag`, `retraceQueue`, `PreCB`, `PostCB`, `PositionCallback`, `encoderType`, `displayOffsetH`, `displayOffsetV`, `changeMode`, `changed`, `shdwChangeMode`, `shdwChanged`, `CurrTiming`, `CurrTvMode`, `NextBufAddr`, `CurrBufAddr`, `FBSet`, `timingExtra` |

## Function-local statics

`name$N` and `name$localstaticN$<function>` are local variables (CONTRIBUTING allows plain local names);
the compiler appends the suffix. `init$N` guards and `__arraydtor$N` are compiler names (counted above).

| Unit | Names |
|---|---|
| CRI/mpv_optstub.c | `zero$4` |
| Game/AdvFolder.cpp | `holder$localstatic3$GetInstance__25UnkDisplayHolder_80353AB0Fv` |
| Game/AdvSelectMode.cpp | `s_messageScale$561`, `s_numberScaleX$564`, `s_numberScaleY$567`, `s_numberOffset$570`, `s_left$573`, `s_top$576`, `s_width$579`, `s_height$582`, `s_keysX$585`, `s_keysY$588` |
| Game/Advertise.cpp | `s_card$372` |
| Game/AudioLoopManagerTask.cpp | `s_sounds$110` |
| Game/AudioManagerTask.cpp | `s_side$341` |
| Game/BAGunShip.cpp | `s_attackLabels$1003` |
| Game/BKTankColi.cpp | `s_type$571` |
| Game/Balloon.cpp | `s_items$572`, `s_type$964` |
| Game/BalloonGenerator.cpp | `s_buffer$975`, `s_idLabels$976`, `s_format$972` |
| Game/BkChaos.cpp | `s_shapeTypes$1368`, `s_shapeType$1371` |
| Game/BkChaosAI.cpp | `s_state$487`, `s_state$494`, `s_state$501`, `s_state$508`, `s_state$515` |
| Game/BkGiant.cpp | `s_weaponTypes$655`, `s_appearTypes$659`, `s_appearType$662` |
| Game/BkGiantAI.cpp | `s_state$512`, `s_state$519`, `s_state$526`, `s_state$533` |
| Game/BkLarva.cpp | `s_contacts$969`, `s_appearTypes$1226`, `s_count$972`, `s_appearType$1229` |
| Game/BkNinjaAI.cpp | `s_state$512`, `s_state$519`, `s_state$526`, `s_state$533` |
| Game/BkSoldier.cpp | `s_weaponTypes$911`, `s_appearTypes$921`, `s_waitTypes$928`, `s_buffer$932`, `s_toggle$722`, `s_appearType$933` |
| Game/BkSoldierAI.cpp | `s_state$localstatic3$GetStandingState__15SoldierCommonAIFv`, `s_state$localstatic3$GetMovingState__15SoldierCommonAIFv`, `s_state$526`, `s_state$533`, `s_state$540`, `s_state$547`, `s_state$554`, `s_state$561`, `s_state$568` |
| Game/BkWingLargeAI.cpp | `s_state$localstatic3$GetWaitFloatingState__13FlyerCommonAIFv`, `s_state$localstatic3$GetMoveOnPathState__13FlyerCommonAIFv`, `s_state$501`, `s_state$508`, `s_state$515`, `s_state$522` |
| Game/BkWingSmallAI.cpp | `s_state$494`, `s_state$501`, `s_state$508` |
| Game/BkWorm.cpp | `s_weaponTypes$729` |
| Game/BkWormAI.cpp | `s_state$471`, `s_state$478`, `s_state$485`, `s_state$492`, `s_state$499`, `s_state$506` |
| Game/BulletBase.cpp | `s_manager$397` |
| Game/CandleStick.cpp | `s_object$localstatic3$CandleSwitchManagerObject__Fv` |
| Game/CircusPole.cpp | `s_object$localstatic3$DeltaMorphAnimManagerObject__Fv` |
| Game/ContainerContent.cpp | `s_lift$69` |
| Game/ContainerHard.cpp | `s_selectLabels$1073`, `s_coreLabels$1080`, `s_ringNum$1084`, `s_notAvailable$1087`, `s_select$1090` |
| Game/ContainerNormal.cpp | `s_selectLabels$1075`, `s_coreLabels$1082`, `s_ringNum$1086`, `s_notAvailable$1089`, `s_select$1092` |
| Game/ContainerSecret.cpp | `s_notUsed$1070` |
| Game/ContainerWeapon.cpp | `s_notUsed$1065` |
| Game/CountMessage.cpp | `jitter$517` |
| Game/DebugListener.cpp | `s_instance$localstatic3$Create__Q39Sonicteam6System68CreateStatic<Q49Sonicteam6System11Diagnostics20DefaultDebugListener>Fv` |
| Game/DiscErrorHandler.cpp | `s_stopped$213` |
| Game/EffectSystemUSA.cpp | `s_pool$localstatic3$PooledListPool_Instance__Fv`, `s_renderer$localstatic3$UnkRenderer_800289B0_Instance__Fv` |
| Game/EggBalloon.cpp | `s_muzzleParts$883`, `s_aimIds$884`, `s_cannonParts$979`, `s_forward$1018`, `s_hatchIds$882` |
| Game/EggBalloonColi.cpp | `s_typeLabels$578`, `s_timeLabels$588`, `s_rateLabels$592`, `s_type$575` |
| Game/EggLastMechAIState.cpp | `s_state$646`, `s_state$417`, `s_state$435`, `s_state$455`, `s_state$530`, `s_state$550`, `s_state$588`, `s_state$675`, `s_state$698`, `s_time$719`, `s_state$729`, `s_state$757`, `s_state$788`, `s_state$812`, `s_state$832`, `s_state$856`, `s_state$876` |
| Game/EggLastMechCamera.cpp | `s_blend$865` |
| Game/EggLastMechSlotSwitch.cpp | `s_hint$799` |
| Game/EggPawn.cpp | `s_appearTypes$865`, `s_weaponTypes$870`, `s_actionTypes$875`, `s_moveTypes$1512`, `s_buffer$879`, `s_buffer$1517`, `s_flags$localstatic3$vfStat_0xA8__13EnemyStatFuncFv`, `s_state$localstatic3$GetNoneState__11EnemyBaseAIFv`, `s_state$localstatic3$GetIdleState__11EnemyBaseAIFv`, `s_state$localstatic3$GetCaptureWaitState__11EnemyBaseAIFv`, `s_state$localstatic3$GetWarpWaitState__11EnemyBaseAIFv`, `s_state$localstatic3$GetWaitState__11EnemyBaseAIFv`, `s_state$localstatic3$GetGuardState__11EnemyBaseAIFv`, `s_state$localstatic3$GetCautionState__11EnemyBaseAIFv`, `s_state$localstatic3$GetGoHomeState__11EnemyBaseAIFv`, `s_state$localstatic3$GetWaitFinishDamagedState__11EnemyBaseAIFv`, `s_state$localstatic3$GetWaitFinishFallingState__11EnemyBaseAIFv`, `s_state$localstatic3$GetDeadState__11EnemyBaseAIFv`, `s_state$localstatic3$GetRecoverState__11EnemyBaseAIFv`, `s_state$localstatic3$GetReturnHomeState__13EnemyWalkerAIFv`, `s_state$localstatic3$GetReturnHomeDashState__13EnemyWalkerAIFv`, `s_state$localstatic3$GetStandingState__13EnemyWalkerAIFv`, `s_state$localstatic3$GetMovingState__13EnemyWalkerAIFv`, `s_state$localstatic3$GetCautionState__13EnemyWalkerAIFv`, `s_appearType$880`, `s_moveType$1518` |
| Game/EggPawnAI.cpp | `s_state$625`, `s_state$632`, `s_state$639` |
| Game/EggPierrot.cpp | `s_appearTypes$1297`, `s_appearType$1300` |
| Game/EggPierrotAI.cpp | `s_state$514`, `s_state$521`, `s_state$528`, `s_state$535`, `s_state$542` |
| Game/EggShadowAndroid.cpp | `s_appearTypes$814`, `s_appearType$817` |
| Game/EggShadowAndroidAI.cpp | `s_state$527`, `s_state$534`, `s_state$541`, `s_state$548`, `s_state$555` |
| Game/ElecCoreProgram.cpp | `color0$823`, `color1$826`, `color2$829`, `color3$832`, `color4$835`, `color5$838`, `color6$841`, `color7$844`, `color0$877`, `color1$880` |
| Game/ElecPanel.cpp | `colors$999`, `types$1004` |
| Game/EnemyWeapon.cpp | `s_rangeSq$497` |
| Game/EnergyCore.cpp | `s_items$566` |
| Game/EscapePlaneColi.cpp | `s_typeLabels$604`, `s_timeLabels$609`, `s_rateLabels$613`, `s_type$601` |
| Game/FadeTask.cpp | `s_instance$localstatic3$FaderInstance__Fv` |
| Game/Fan.cpp | `s_typeLabels$932`, `s_formLabels$935`, `s_xLabels$938`, `s_yLabels$941`, `s_zLabels$944`, `s_idLabels$946`, `s_form$949` |
| Game/FlashbackQueue.cpp | `s_front$12` |
| Game/FootingMovable.cpp | `typeNames$1051`, `speedLabels$1059`, `accLabels$1062`, `pauseLabels$1064`, `posLabels$1066`, `param0Labels$1068`, `param1Labels$1071`, `param2Labels$1073`, `type$1048` |
| Game/GameSystem.cpp | `s_list$localstatic3$CreateThreadList__Fv`, `s_screen$localstatic3$CreateNowLoadingScreen__Fv`, `s_index$localstatic3$fn_801E2878`, `s_constructed$localstatic3$CreateSystemManager__Fv`, `s_manager$localstatic4$CreateSystemManager__Fv`, `s_first$122`, `s_last$125` |
| Game/GiMissionTarget.cpp | `s_fileNames$743` |
| Game/GoalAction.cpp | `s_black$152`, `s_black$162`, `s_black$170`, `s_white$234` |
| Game/GunBeetle.cpp | `s_matrix$499` |
| Game/GunBeetleAI.cpp | `s_state$492`, `s_state$499` |
| Game/GunBigfoot.cpp | `s_appearTypes$761`, `s_weaponTypes$758`, `s_appearType$767` |
| Game/GunBigfootAI.cpp | `s_state$514`, `s_state$521`, `s_state$528`, `s_state$535`, `s_state$542` |
| Game/GunRobot.cpp | `s_moveTypes$1412`, `s_tables$619`, `s_buffer$835`, `s_buffer$1420`, `s_bodyTypes$820`, `s_appearType$836`, `s_moveType$1417` |
| Game/GunRobotAI.cpp | `s_state$554` |
| Game/GunSoldier.cpp | `s_buffer$917`, `s_appearType$918` |
| Game/GunSoldierAI.cpp | `s_state$535`, `s_state$542`, `s_state$549`, `s_state$556`, `s_state$563`, `s_state$570`, `s_state$577`, `s_state$584`, `s_state$591` |
| Game/Helicopter.cpp | `s_moveTypeLabels$1105`, `s_param0Labels$1108`, `s_param1Labels$1111`, `s_param2Labels$1114`, `s_moveSecLabels$1117`, `s_pauseSecLabels$1120`, `s_type$1122` |
| Game/HintController.cpp | `s_path$109` |
| Game/HintRing.cpp | `s_naviLabels$897`, `s_object$localstatic3$UVAnimManagerObject__Fv`, `s_object$localstatic3$HintManagerObject__Fv`, `s_brunchLabels$894` |
| Game/LandManager.cpp | `s_owner$localstatic3$UnkRenderOwner_80046178_Instance__Fv` |
| Game/LightColli.cpp | `lightFlags$910`, `effectFlags$913`, `s_shape$916`, `s_type$917`, `s_lightFlag$918`, `s_effectFlag$919`, `effectNumber$923`, `doNotUse$926` |
| Game/LongSpring.cpp | `s_low$723`, `s_high$727`, `s_offsets$746`, `s_lowInitialized$722`, `s_highInitialized$726`, `s_offsetsInitialized$745` |
| Game/ManagerImpGc.cpp | `s_cursor$25`, `s_cursorInit$26` |
| Game/MemoryCardCtrl.cpp | `key$663` |
| Game/Npc.cpp | `s_manager$localstatic3$fn_80074470`, `s_list$localstatic3$fn_80074194` |
| Game/NpcControlRestartFollow.cpp | `s_manager$localstatic3$fn_8006D6A8` |
| Game/NpcControlSonicType.cpp | `s_manager$localstatic3$fn_8006F754` |
| Game/NpcHand.cpp | `s_angles$461` |
| Game/PathData.cpp | `s_object$localstatic3$SoundManagerObject__Fv`, `s_manager$localstatic3$fn_8001B4C8` |
| Game/PjsEventActionScene.cpp | `s_destructorLink$582`, `s_object$583` |
| Game/PlayerBase.cpp | `s_data$localstatic3$fn_80079808`, `s_manager$localstatic3$fn_80078C88` |
| Game/PlayerCommands.cpp | `s_instance$localstatic3$ItemIconsObject__Fv`, `s_instance$localstatic3$CommandsObject__Fv`, `s_instance$localstatic3$CamerasObject__Fv` |
| Game/PlayerEffect.cpp | `s_instance$localstatic3$Create__Q39Sonicteam6System45CreateStatic<Q36Effect3PJS16EffectManagerPJS>Fv` |
| Game/RainEffect.cpp | `s_tasks$localstatic3$StageTasksObject__Fv` |
| Game/RegularRing.cpp | `s_typeLabels$1109`, `s_param0Labels$1114`, `s_param1Labels$1118`, `s_ghostLabels$1120`, `s_type$1123` |
| Game/ResourceManagerTask.cpp | `s_manager$235`, `s_instance$242` |
| Game/ResourceOneFile.cpp | `empty$705` |
| Game/Result2PAction.cpp | `white$700`, `black$702`, `black$709`, `white$716`, `black$718`, `black$761`, `black$765` |
| Game/RwSkeleton.cpp | `s_object$56` |
| Game/SavePoint.cpp | `s_object$localstatic3$UnkObject_801A2AF4_Instance__Fv`, `s_object$995`, `s_object$localstatic3$UnkObject_802E5B2C_Instance__Fv` |
| Game/SecurityLaser.cpp | `s_types$839` |
| Game/SetCollision.cpp | `s_kind$816`, `s_form$819` |
| Game/SetHintCollision.cpp | `s_formLabels$773`, `s_xLabels$777`, `s_yLabels$780`, `s_zLabels$783`, `s_flagLabels$785`, `s_brunchLabels$794`, `s_appearLabels$797`, `s_form$800` |
| Game/SetItem.cpp | `s_items$566`, `s_messages$567`, `s_clumps$995`, `s_names$localstatic3$ItemName__Fi` |
| Game/SetManagerTask.cpp | `s_defaults$824`, `s_format$544`, `s_format$667`, `s_bank$757` |
| Game/SetSeLoop.cpp | `s_typeLabels$481`, `s_dampingLabels$497`, `s_type$499`, `s_range$502` |
| Game/SetSeOneShot.cpp | `s_typeLabels$463`, `s_type$480`, `s_range$483` |
| Game/SetVehicle.cpp | `notAvailable$155` |
| Game/SetWeapon.cpp | `notUsed$866` |
| Game/SonicUSARandom.cpp | `mag01$localstatic3$Next__Q38SonicUSA6System6RandomFv` |
| Game/SonicteamMotionBank.cpp | `s_track$385`, `s_cursor$456`, `s_cursor$501` |
| Game/SonicteamQuaternion.cpp | `next$57` |
| Game/Stick.cpp | `s_notUsed$854` |
| Game/TBlockManage.cpp | `s_stage$169` |
| Game/TCsdSystem.cpp | `s_path$632`, `s_path$636` |
| Game/TFogSet.cpp | `s_table$40` |
| Game/TGiPause.cpp | `s_path$754` |
| Game/TMovieManager.cpp | `s_fileSystem$27` |
| Game/TOneFileAsync.cpp | `s_manager$localstatic3$TOneFileAsyncManager_Instance__Fv` |
| Game/TPjsCsd.cpp | `s_instance$608` |
| Game/TVehicleCar.cpp | `s_instance$330` |
| Game/TextureRasterCache.cpp | `s_cache$80` |
| Game/ThrowBomb.cpp | `s_color$690`, `s_maxHits$772`, `s_minBounce$783`, `s_data$899` |
| Game/TimerMessage.cpp | `jitter$491` |
| Game/Tornado.cpp | `s_manager$371`, `s_instance$368` |
| Game/UnkCollisionQuery_80020D40.cpp | `s_pool$localstatic3$AttackIgnorePoolObject__Fv`, `s_pool$localstatic3$ListPoolObject__Fv`, `s_manager$localstatic3$ColliderManagerObject__Fv`, `s_pool$localstatic3$TrianglePoolObject__Fv`, `s_pool$localstatic3$HitPoolObject__Fv` |
| Game/UnkEventModel_80170A9C.cpp | `s_destructorLink$538`, `s_destructorLink$551`, `s_initialized$537`, `s_initialized$549`, `s_object$550`, `s_object$730` |
| Game/UnkEventPropList_8017251C.cpp | `s_object$412` |
| Game/UnkHandleTable_80045AD0.cpp | `s_pool$localstatic3$UnkHandlePool_80045AD0_Instance__Fv` |
| Game/UnkHandles_800459CC.cpp | `s_table$localstatic3$UnkHandleTable_80045A00_Instance__Fv` |
| Game/UnkPathManager_8001B494.cpp | `s_layers$localstatic3$fn_8001C4F8` |
| Game/UpDownReel.cpp | `s_turnStep$953` |
| Game/VehicleCarResource.cpp | `s_result$15` |
| Game/Vine.cpp | `s_turnStep$726`, `s_halfTurn$729` |
| Game/WarpHole.cpp | `s_table$851` |
| Game/WeaponLockonBase.cpp | `s_manager$localstatic3$TargetManagerObject__Fv` |
| Game/csdRW.cpp | `s_unknown$55` |
| Game/csdTexListRW2.cpp | `s_tag$localstatic3$DeleteTag__Q34Chao3CSD11CTexListRW2Fv` |
| Game/folderStoryRoute.cpp | `s_holder$297` |
| PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/ansi_fp.c | `pow_10$388` |
| PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/string.c | `empty$159`, `next$160` |
| PowerPC_EABI_Support/MSL/MSL_C/PPC_EABI/SRC/uart_console_io_gcn.c | `initialized$4` |
| TRK_MINNOW_DOLPHIN/MetroTRK/Os/dolphin/dolphin_trk_glue.c | `EndofProgramInstruction$162` |
| dolphin/dvd/fstload.c | `block$14` |
| dolphin/gx/GXAttr.c | `tbl1$62`, `tbl2$63`, `tbl3$64` |
| dolphin/gx/GXInit.c | `peCount$20`, `time$21`, `calledOnce$22`, `resetFuncRegistered$86` |
| dolphin/gx/GXPixel.c | `p2f$133` |
| dolphin/gx/GXTev.c | `c2r$193` |
| dolphin/pad/Pad.c | `recalibrated$361` |
| dolphin/si/SIBios.c | `cmdFixDevice$306`, `cmdTypeAndStatus$76`, `cmdTypeAndStatus$351` |
| dolphin/vi/vi.c | `message$251` |

## Invented names

11272 symbols carry an invented name: cri CRI plain 128, game member 8918, game plain 1669, game slot placeholder 557.

### Applied by the plan

`python tools/apply_names_plan.py` renames these 3492 symbols (scope `g`: the identifier everywhere in
src/ and include/; `f`: only in the unit's own source, for file statics whose name other units' statics
share) and puts `// <placeholder>: <words of the old name>` above the definition. Files listed are those
that use the identifier (all of them change for `g`; only the unit source for `f`).

| Address | Invented | Placeholder | Scope | Files |
|---|---|---|---|---|
| 0x8000AB90 | `DegToRad__Ff` | `fn_8000AB90__Ff` | g | `include/Game/PjsEventActionScene.h`, `src/Game/ArkLaser.cpp`, `src/Game/BAGunShip.cpp`, `src/Game/BAMine.cpp` +64 more |
| 0x8000ADC0 | `GetLookRate__Q412SonicteamUSA6System6Camera12CameraAdjustFff` | `fn_8000ADC0__Q412SonicteamUSA6System6Camera12CameraAdjustFff` | g | `include/Game/CameraAdjust.h`, `src/Game/CameraAdjust.cpp` |
| 0x8000B76C | `AddAdjust__Q412SonicteamUSA6System6Camera13CameraFactoryFiPCcPFRC23UnkCameraBlend_8000B2C0_PQ412SonicteamUSA6System6Camera12CameraAdjust` | `fn_8000B76C__Q412SonicteamUSA6System6Camera13CameraFactoryFiPCcPFRC23UnkCameraBlend_8000B2C0_PQ412SonicteamUSA6System6Camera12CameraAdjust` | g | `include/Game/CameraManagerUnit.h`, `src/Game/CameraFactory.cpp`, `src/Game/PJSCameraFactory.cpp` |
| 0x8000D598 | `ResetShake__FRQ25boost55shared_ptr<Q412SonicteamUSA6System6Camera11CameraShake>` | `fn_8000D598__FRQ25boost55shared_ptr<Q412SonicteamUSA6System6Camera11CameraShake>` | g | `src/Game/CameraManager.cpp` |
| 0x8000D728 | `MakeShake__Ffff` | `fn_8000D728__Ffff` | g | `src/Game/CameraManager.cpp` |
| 0x8000DA1C | `ModeState__FRCQ25boost54shared_ptr<Q412SonicteamUSA6System6Camera10CameraMode>` | `fn_8000DA1C__FRCQ25boost54shared_ptr<Q412SonicteamUSA6System6Camera10CameraMode>` | g | `src/Game/CameraAdjust.cpp`, `src/Game/CameraManager.cpp`, `src/Game/CameraModeFixEye.cpp`, `src/Game/CameraModeFixEye2.cpp` +10 more |
| 0x8000DAB0 | `SetFov__FPQ412SonicteamUSA6System6Camera10CameraModef` | `fn_8000DAB0__FPQ412SonicteamUSA6System6Camera10CameraModef` | g | `src/Game/CameraManager.cpp` |
| 0x8000F7BC | `ViewWindow__FP25UnkCameraManager_80009548i` | `fn_8000F7BC__FP25UnkCameraManager_80009548i` | g | `src/Game/CameraProjection.cpp` |
| 0x8000F808 | `ViewMatrix__FP25UnkCameraManager_80009548i` | `fn_8000F808__FP25UnkCameraManager_80009548i` | g | `src/Game/CameraProjection.cpp` |
| 0x80019684 | `UpdateDistances__Q312SonicteamUSA6System8PathDataFv` | `fn_80019684__Q312SonicteamUSA6System8PathDataFv` | g | `include/Game/PathData.h`, `src/Game/PathData.cpp`, `src/Game/UnkPathManager_8001B494.cpp` |
| 0x80019AFC | `UpdateJoint__Q312SonicteamUSA6System20UnkPathLink_80017DBCFQ25boost44shared_ptr<Q312SonicteamUSA6System8PathData>PQ312SonicteamUSA6System13JointPathDatab` | `fn_80019AFC__Q312SonicteamUSA6System20UnkPathLink_80017DBCFQ25boost44shared_ptr<Q312SonicteamUSA6System8PathData>PQ312SonicteamUSA6System13JointPathDatab` | g | `include/Game/PathData.h`, `src/Game/PathData.cpp` |
| 0x80019E2C | `UpdateJoints__Q312SonicteamUSA6System20UnkPathLink_80017DBCFv` | `fn_80019E2C__Q312SonicteamUSA6System20UnkPathLink_80017DBCFv` | g | `include/Game/PathData.h`, `src/Game/PathData.cpp`, `src/Game/UnkPathManager_8001B494.cpp` |
| 0x8001A058 | `UpdateOffsets__Q312SonicteamUSA6System20UnkPathLink_80017DBCFv` | `fn_8001A058__Q312SonicteamUSA6System20UnkPathLink_80017DBCFv` | g | `include/Game/PathData.h`, `src/Game/PathData.cpp`, `src/Game/UnkPathManager_8001B494.cpp` |
| 0x8001A830 | `Join__Q312SonicteamUSA6System20UnkPathLink_80017DBCFQ25boost44shared_ptr<Q312SonicteamUSA6System8PathData>Q25boost44shared_ptr<Q312SonicteamUSA6System8PathData>bb` | `fn_8001A830__Q312SonicteamUSA6System20UnkPathLink_80017DBCFQ25boost44shared_ptr<Q312SonicteamUSA6System8PathData>Q25boost44shared_ptr<Q312SonicteamUSA6System8PathData>bb` | g | `include/Game/PathData.h`, `src/Game/PathData.cpp` |
| 0x8001AE40 | `AddJoint__FPQ312SonicteamUSA6System21UnkJointList_80016BB4RCQ25boost42weak_ptr<Q312SonicteamUSA6System8PathData>bb` | `fn_8001AE40__FPQ312SonicteamUSA6System21UnkJointList_80016BB4RCQ25boost42weak_ptr<Q312SonicteamUSA6System8PathData>bb` | g | `src/Game/PathData.cpp`, `src/Game/UnkPathManager_8001B494.cpp` |
| 0x8001AF0C | `Connect__Q312SonicteamUSA6System20UnkPathLink_80017DBCFQ25boost44shared_ptr<Q312SonicteamUSA6System8PathData>` | `fn_8001AF0C__Q312SonicteamUSA6System20UnkPathLink_80017DBCFQ25boost44shared_ptr<Q312SonicteamUSA6System8PathData>` | g | `include/Game/PathData.h`, `src/Game/PathData.cpp`, `src/Game/UnkPathManager_8001B494.cpp` |
| 0x80028730 | `GetCamera__Q412SonicteamUSA6System6Effect15EffectSystemUSAFv` | `fn_80028730__Q412SonicteamUSA6System6Effect15EffectSystemUSAFv` | g | `include/Effect/System/EffectSystem.h`, `src/Game/EffectFogRW3.cpp`, `src/Game/EffectGlareRW3.cpp`, `src/Game/EffectGlowRW3.cpp` +8 more |
| 0x80028774 | `Copy__Q412SonicteamUSA6System6Effect15EffectSystemUSAFPvPCvUl` | `fn_80028774__Q412SonicteamUSA6System6Effect15EffectSystemUSAFPvPCvUl` | g | `include/Effect/System/EffectSystem.h`, `include/Game/UnkWords_8007A4D4.h`, `src/Game/EffectKage.cpp`, `src/Game/EffectParticle.cpp` +2 more |
| 0x800287A0 | `Fill__Q412SonicteamUSA6System6Effect15EffectSystemUSAFPvcUl` | `fn_800287A0__Q412SonicteamUSA6System6Effect15EffectSystemUSAFPvcUl` | g | `include/Effect/System/EffectSystem.h`, `src/Game/EffectParticle.cpp`, `src/Game/EffectRay.cpp`, `src/Game/EffectSystemUSA.cpp` |
| 0x80029178 | `UpdateRotationFlags__Q412SonicteamUSA6System5Range9RangeBaseFv` | `fn_80029178__Q412SonicteamUSA6System5Range9RangeBaseFv` | g | `include/Game/RangeBase.h`, `src/Game/RangeBase.cpp`, `src/Game/RangeBox.cpp`, `src/Game/RangeCapsule.cpp` +2 more |
| 0x80029700 | `GetCorner__Q412SonicteamUSA6System5Range8RangeBoxFi` | `fn_80029700__Q412SonicteamUSA6System5Range8RangeBoxFi` | g | `include/Game/RangeBox.h`, `src/Game/RangeBox.cpp` |
| 0x8002988C | `GetHalfSize__Q412SonicteamUSA6System5Range8RangeBoxFv` | `fn_8002988C__Q412SonicteamUSA6System5Range8RangeBoxFv` | g | `include/Game/RangeBox.h`, `src/Game/RangeBox.cpp`, `src/Game/RangeCapsule.cpp`, `src/Game/RangeCylinder.cpp` |
| 0x800298BC | `GetEdge__Q412SonicteamUSA6System5Range8RangeBoxFi` | `fn_800298BC__Q412SonicteamUSA6System5Range8RangeBoxFi` | g | `include/Game/RangeBox.h`, `src/Game/RangeBox.cpp` |
| 0x8002A6FC | `GetRadius__Q412SonicteamUSA6System5Range11RangeSphereFv` | `fn_8002A6FC__Q412SonicteamUSA6System5Range11RangeSphereFv` | g | `include/Game/RangeCapsule.h`, `include/Game/RangeSphere.h`, `src/Game/EggPierrot.cpp`, `src/Game/RangeBox.cpp` +3 more |
| 0x8002B24C | `SetEdgeNormal__24UnkColliContact_8001FF00FRC5Vec3f` | `fn_8002B24C__24UnkColliContact_8001FF00FRC5Vec3f` | g | `include/Game/RangeBase.h`, `src/Game/RangeBox.cpp`, `src/Game/RangeCylinder.cpp` |
| 0x8002B270 | `GetDistance__24UnkColliContact_8001FF00CFv` | `fn_8002B270__24UnkColliContact_8001FF00CFv` | g | `include/Game/RangeBase.h`, `include/Game/TVehicleCamera.h`, `src/Game/RangeBox.cpp`, `src/Game/RangeCapsule.cpp` +3 more |
| 0x8002B278 | `SetNormal__24UnkColliContact_8001FF00FRC5Vec3f` | `fn_8002B278__24UnkColliContact_8001FF00FRC5Vec3f` | g | `include/Game/RangeBase.h`, `src/Game/RangeBox.cpp`, `src/Game/RangeCapsule.cpp`, `src/Game/RangeCylinder.cpp` +1 more |
| 0x8002B34C | `SetHalfSize__Q412SonicteamUSA6System5Range8RangeBoxFPC5Vec3f` | `fn_8002B34C__Q412SonicteamUSA6System5Range8RangeBoxFPC5Vec3f` | g | `include/Game/RangeBox.h`, `src/Game/RangeBox.cpp` |
| 0x8002CD30 | `FaceNormal__Q412SonicteamUSA6System5Range8RangeBoxFPC5Vec3fPC5Vec3f` | `fn_8002CD30__Q412SonicteamUSA6System5Range8RangeBoxFPC5Vec3fPC5Vec3f` | g | `include/Game/RangeBox.h`, `src/Game/RangeBox.cpp` |
| 0x8002CFAC | `HitSegment__Q412SonicteamUSA6System5Range8RangeBoxFPC21UnkDebugLine_80020A20P24UnkColliContact_8001FF00` | `fn_8002CFAC__Q412SonicteamUSA6System5Range8RangeBoxFPC21UnkDebugLine_80020A20P24UnkColliContact_8001FF00` | g | `include/Game/RangeBox.h`, `src/Game/RangeBox.cpp` |
| 0x8002DFB4 | `SweepCapsule__FPCQ49Sonicteam6System8Geometry4LinePC18UnkSphere_8004E6CCP5Vec3fP24UnkColliContact_8001FF00ff` | `fn_8002DFB4__FPCQ49Sonicteam6System8Geometry4LinePC18UnkSphere_8004E6CCP5Vec3fP24UnkColliContact_8001FF00ff` | g | `src/Game/RangeBox.cpp`, `src/Game/RangeCapsule.cpp` |
| 0x8002E4F4 | `TestCapsule__FPCQ49Sonicteam6System8Geometry4LinePC18UnkSphere_8004E6CCP24UnkColliContact_8001FF00ff` | `fn_8002E4F4__FPCQ49Sonicteam6System8Geometry4LinePC18UnkSphere_8004E6CCP24UnkColliContact_8001FF00ff` | g | `src/Game/RangeCapsule.cpp` |
| 0x8002F97C | `HitEndSegment__Q412SonicteamUSA6System5Range12RangeCapsuleFPC5Vec3fPC5Vec3fPC21UnkDebugLine_80020A20P24UnkColliContact_8001FF00` | `fn_8002F97C__Q412SonicteamUSA6System5Range12RangeCapsuleFPC5Vec3fPC5Vec3fPC21UnkDebugLine_80020A20P24UnkColliContact_8001FF00` | g | `include/Game/RangeCapsule.h`, `src/Game/RangeCapsule.cpp` |
| 0x8003022C | `HitEndLine__Q412SonicteamUSA6System5Range12RangeCapsuleFPC5Vec3fPC5Vec3fPC21UnkDebugLine_80020A20P24UnkColliContact_8001FF00` | `fn_8003022C__Q412SonicteamUSA6System5Range12RangeCapsuleFPC5Vec3fPC5Vec3fPC21UnkDebugLine_80020A20P24UnkColliContact_8001FF00` | g | `include/Game/RangeCapsule.h`, `src/Game/RangeCapsule.cpp` |
| 0x80031504 | `SinCos2__FPfPfff` | `fn_80031504__FPfPfff` | g | `src/Game/RangeCylinder.cpp` |
| 0x80031568 | `SinCos__FPfPff` | `fn_80031568__FPfPff` | g | `src/Game/RangeCylinder.cpp`, `src/Game/SonicUSAEuler.cpp`, `src/Game/SonicteamMatrix.cpp`, `src/Game/SonicteamQuaternion.cpp` +2 more |
| 0x80032B54 | `HitCaps__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00` | `fn_80032B54__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00` | g | `include/Game/RangeCylinder.h`, `src/Game/RangeCylinder.cpp` |
| 0x80033258 | `HitBottom__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00` | `fn_80033258__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00` | g | `include/Game/RangeCylinder.h`, `src/Game/RangeCylinder.cpp` |
| 0x800333D8 | `HitTop__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00` | `fn_800333D8__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00` | g | `include/Game/RangeCylinder.h`, `src/Game/RangeCylinder.cpp` |
| 0x80033548 | `HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f` | `fn_80033548__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f` | g | `include/Game/RangeCylinder.h`, `src/Game/RangeCylinder.cpp` |
| 0x80033840 | `DistanceSq2D__FPC5Vec2fPC5Vec2f` | `fn_80033840__FPC5Vec2fPC5Vec2f` | g | `src/Game/RangeCylinder.cpp` |
| 0x800342C4 | `HitLine__Q412SonicteamUSA6System5Range13RangeCylinderFPC21UnkDebugLine_80020A20P24UnkColliContact_8001FF00` | `fn_800342C4__Q412SonicteamUSA6System5Range13RangeCylinderFPC21UnkDebugLine_80020A20P24UnkColliContact_8001FF00` | g | `include/Game/RangeCylinder.h`, `src/Game/RangeCylinder.cpp` |
| 0x800348D4 | `HitPlane__FPQ412SonicteamUSA6System5Range9RangeBasePQ412SonicteamUSA6System5Range9RangeBase` | `fn_800348D4__FPQ412SonicteamUSA6System5Range9RangeBasePQ412SonicteamUSA6System5Range9RangeBase` | g | `src/Game/RangePlane.cpp` |
| 0x800348F4 | `HitCylinder__FPQ412SonicteamUSA6System5Range9RangeBasePQ412SonicteamUSA6System5Range9RangeBase` | `fn_800348F4__FPQ412SonicteamUSA6System5Range9RangeBasePQ412SonicteamUSA6System5Range9RangeBase` | g | `src/Game/RangePlane.cpp` |
| 0x80034920 | `HitCapsule__FPQ412SonicteamUSA6System5Range9RangeBasePQ412SonicteamUSA6System5Range9RangeBase` | `fn_80034920__FPQ412SonicteamUSA6System5Range9RangeBasePQ412SonicteamUSA6System5Range9RangeBase` | g | `src/Game/RangePlane.cpp` |
| 0x8003494C | `HitBox__FPQ412SonicteamUSA6System5Range9RangeBasePQ412SonicteamUSA6System5Range9RangeBase` | `fn_8003494C__FPQ412SonicteamUSA6System5Range9RangeBasePQ412SonicteamUSA6System5Range9RangeBase` | g | `src/Game/RangePlane.cpp` |
| 0x80034B30 | `SetRadius__Q412SonicteamUSA6System5Range11RangeSphereFf` | `fn_80034B30__Q412SonicteamUSA6System5Range11RangeSphereFf` | g | `include/Game/LineTarget.h`, `include/Game/RangeSphere.h`, `src/Game/Fire.cpp`, `src/Game/PoisonGas.cpp` +5 more |
| 0x80034C1C | `SweepSphere__FPC5Vec3fPC18UnkSphere_8004E6CCP5Vec3fP24UnkColliContact_8001FF00f` | `fn_80034C1C__FPC5Vec3fPC18UnkSphere_8004E6CCP5Vec3fP24UnkColliContact_8001FF00f` | g | `src/Game/RangeBox.cpp`, `src/Game/RangeCapsule.cpp`, `src/Game/RangeCylinder.cpp`, `src/Game/RangeSphere.cpp` |
| 0x80035010 | `TestSphere__FPC5Vec3fPC18UnkSphere_8004E6CCfP24UnkColliContact_8001FF00` | `fn_80035010__FPC5Vec3fPC18UnkSphere_8004E6CCfP24UnkColliContact_8001FF00` | g | `src/Game/RangeCapsule.cpp`, `src/Game/RangeCylinder.cpp`, `src/Game/RangeSphere.cpp` |
| 0x800356A4 | `TestLine__FPC5Vec3fPC21UnkDebugLine_80020A20fP24UnkColliContact_8001FF00` | `fn_800356A4__FPC5Vec3fPC21UnkDebugLine_80020A20fP24UnkColliContact_8001FF00` | g | `src/Game/RangeCapsule.cpp`, `src/Game/RangeCylinder.cpp`, `src/Game/RangeSphere.cpp` |
| 0x80035840 | `TestSegment__FPC5Vec3fPC21UnkDebugLine_80020A20fP24UnkColliContact_8001FF00` | `fn_80035840__FPC5Vec3fPC21UnkDebugLine_80020A20fP24UnkColliContact_8001FF00` | g | `src/Game/RangeCapsule.cpp`, `src/Game/RangeCylinder.cpp`, `src/Game/RangeSphere.cpp` |
| 0x80035E2C | `GetNormal__Q412SonicteamUSA6System5Range13RangeTriangleFv` | `fn_80035E2C__Q412SonicteamUSA6System5Range13RangeTriangleFv` | g | `include/Game/RangeTriangle.h`, `src/Game/RangeTriangle.cpp`, `src/Game/UnkCollisionQuery_80020D40.cpp`, `src/Game/UnkSphereSweep_800221A8.cpp` +1 more |
| 0x80035F0C | `GetVertex__Q412SonicteamUSA6System5Range13RangeTriangleFi` | `fn_80035F0C__Q412SonicteamUSA6System5Range13RangeTriangleFi` | g | `include/Game/RangeTriangle.h`, `src/Game/RangeTriangle.cpp`, `src/Game/UnkCollisionQuery_80020D40.cpp` |
| 0x800367A8 | `UploadFrame__13TMovieManagerFP22UnkMovieFrame_80402DEC` | `fn_800367A8__13TMovieManagerFP22UnkMovieFrame_80402DEC` | g | `src/Game/TMovieManager.cpp` |
| 0x8003A6B4 | `UpdateLoads__12TBlockManageFv` | `fn_8003A6B4__12TBlockManageFv` | g | `include/Game/TBlockManage.h`, `src/Game/TBlockManage.cpp` |
| 0x8003A8AC | `UpdateRequests__12TBlockManageFv` | `fn_8003A8AC__12TBlockManageFv` | g | `include/Game/TBlockManage.h`, `src/Game/TBlockManage.cpp` |
| 0x80042164 | `AllocDebug__Q34Chao3CSD12CMemoryAllocFUlPCci` | `fn_80042164__Q34Chao3CSD12CMemoryAllocFUlPCci` | g | `include/Game/CsdLib.h`, `include/Game/CsdRCPtr.h`, `src/Game/csdBase.cpp` |
| 0x80042190 | `FreeDebug__Q34Chao3CSD12CMemoryAllocFPv` | `fn_80042190__Q34Chao3CSD12CMemoryAllocFPv` | g | `include/Game/CsdLib.h`, `include/Game/CsdRCPtr.h`, `src/Game/csdBase.cpp` |
| 0x80043740 | `DestroyOne__15TDestroyManagerFv` | `fn_80043740__15TDestroyManagerFv` | g | `src/Game/TDestroyManager.cpp` |
| 0x80045348 | `SetLoading__14TBGReadManagerFb` | `fn_80045348__14TBGReadManagerFb` | g | `include/Game/TBGRead.h`, `src/Game/TBGRead.cpp` |
| 0x8004616C | `GetRenderLevel__FP23UnkRenderOwner_80046178i` | `fn_8004616C__FP23UnkRenderOwner_80046178i` | g | `src/Game/LandManager.cpp` |
| 0x80046380 | `OnTexDictLoaded__FPvPv` | `fn_80046380__FPvPv` | g | `src/Game/LandManager.cpp` |
| 0x800463F0 | `OnCollisionLoaded__FPvPv` | `fn_800463F0__FPvPv` | g | `src/Game/LandManager.cpp` |
| 0x80046410 | `OnLayerLoaded__FPvPv` | `fn_80046410__FPvPv` | g | `src/Game/LandManager.cpp` |
| 0x80046504 | `LoadLayers__17LandALoadManangerFP21UnkLandBlock_8003A840P19UnkOneFile_8004CFB0i` | `fn_80046504__17LandALoadManangerFP21UnkLandBlock_8003A840P19UnkOneFile_8004CFB0i` | g | `src/Game/LandManager.cpp` |
| 0x80046CC4 | `CreateWorlds__17UnkStage_8003A840Fv` | `fn_80046CC4__17UnkStage_8003A840Fv` | g | `src/Game/LandManager.cpp` |
| 0x80047B34 | `CreateOfType__17UnkLight_80047D60FSc` | `fn_80047B34__17UnkLight_80047D60FSc` | g | `src/Game/UnkRenderer_800289B0.cpp` |
| 0x8004E3F0 | `Empty__26UnkRenderCallback_80062CD0Fv` | `fn_8004E3F0__26UnkRenderCallback_80062CD0Fv` | g | `src/Game/RenderUnit.cpp` |
| 0x8004F1D0 | `FreeTextures__14TTextureChangeFv` | `fn_8004F1D0__14TTextureChangeFv` | g | `src/Game/TTextureChange.cpp` |
| 0x8004F57C | `UnkStringConcat__FRCQ23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>RCQ23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>` | `fn_8004F57C__FRCQ23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>RCQ23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>` | g | `src/Game/TTextureChange.cpp` |
| 0x8004FC34 | `AddMaterial__FP10RpMaterialPv` | `fn_8004FC34__FP10RpMaterialPv` | g | `src/Game/AdbManager.cpp` |
| 0x8005001C | `ResetTextureChangeTime__Fv` | `fn_8005001C__Fv` | g | `src/Game/AdbManager.cpp`, `src/Game/PjsEventActionScene.cpp` |
| 0x80050C44 | `Realloc__FPvUlUl` | `fn_80050C44__FPvUlUl` | g | `src/Game/gcn.cpp` |
| 0x80050D7C | `Calloc__FUlUlUl` | `fn_80050D7C__FUlUlUl` | g | `src/Game/gcn.cpp` |
| 0x80050DFC | `Malloc__FUlUl` | `fn_80050DFC__FUlUl` | g | `src/Game/gcn.cpp` |
| 0x800517E0 | `DestroyTexDictionary__FPvPv` | `fn_800517E0__FPvPv` | g | `src/Game/RwSkeleton.cpp` |
| 0x800524C4 | `HitTest5__FRCQ26Weapon8ShotInfof` | `fn_800524C4__FRCQ26Weapon8ShotInfof` | g | `src/Game/BulletCannon.cpp` |
| 0x800524FC | `HitTest4__FRCQ26Weapon8ShotInfof` | `fn_800524FC__FRCQ26Weapon8ShotInfof` | g | `src/Game/BulletCannon.cpp` |
| 0x80052534 | `HitTest3__FRCQ26Weapon8ShotInfof` | `fn_80052534__FRCQ26Weapon8ShotInfof` | g | `src/Game/BulletCannon.cpp` |
| 0x8005256C | `HitTest2__FRCQ26Weapon8ShotInfof` | `fn_8005256C__FRCQ26Weapon8ShotInfof` | g | `src/Game/BulletCannon.cpp` |
| 0x800525A4 | `HitTest1__FRCQ26Weapon8ShotInfof` | `fn_800525A4__FRCQ26Weapon8ShotInfof` | g | `src/Game/BulletCannon.cpp` |
| 0x800525DC | `HitTest0__FRCQ26Weapon8ShotInfof` | `fn_800525DC__FRCQ26Weapon8ShotInfof` | g | `src/Game/BulletCannon.cpp` |
| 0x80052BB4 | `Initialize3__Fv` | `fn_80052BB4__Fv` | g | `src/Game/BulletCannon.cpp` |
| 0x800538D4 | `InitialState__FRCQ26Weapon8ShotInfof` | `fn_800538D4__FRCQ26Weapon8ShotInfof` | g | `src/Game/BulletCannon.cpp` |
| 0x800544A8 | `StartCannonBomb__Q26Weapon6BulletFRCQ36Weapon6Bullet10BulletBaseiRCQ25boost63weak_ptr<Q412SonicteamUSA6System10CharaColli16CharaColliAttack>` | `fn_800544A8__Q26Weapon6BulletFRCQ36Weapon6Bullet10BulletBaseiRCQ25boost63weak_ptr<Q412SonicteamUSA6System10CharaColli16CharaColliAttack>` | g | `include/Game/BulletCannonBomb.h`, `src/Game/BulletCannon.cpp`, `src/Game/BulletCannonBomb.cpp`, `src/Game/BulletGun.cpp` |
| 0x80055484 | `HitTest10__FRCQ26Weapon8ShotInfof` | `fn_80055484__FRCQ26Weapon8ShotInfof` | g | `src/Game/BulletGun.cpp` |
| 0x800554C4 | `HitTest9__FRCQ26Weapon8ShotInfof` | `fn_800554C4__FRCQ26Weapon8ShotInfof` | g | `src/Game/BulletGun.cpp` |
| 0x800556DC | `Create13__FRCQ26Weapon8ShotInfo` | `fn_800556DC__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletGun.cpp` |
| 0x80055738 | `Create12__FRCQ26Weapon8ShotInfo` | `fn_80055738__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletGun.cpp` |
| 0x80055794 | `Create11__FRCQ26Weapon8ShotInfo` | `fn_80055794__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletGun.cpp` |
| 0x800587C0 | `IsLineTarget__FP22UnkLineObject_800587C0` | `fn_800587C0__FP22UnkLineObject_800587C0` | g | `src/Game/BulletHoming.cpp` |
| 0x80058E9C | `DeleteAll__Q46Weapon6Bullet13BulletManager4ImplFv` | `fn_80058E9C__Q46Weapon6Bullet13BulletManager4ImplFv` | g | `src/Game/BulletManagerTask.cpp` |
| 0x80058F24 | `SizeOf__FP19UnkPtrList_8001B5B8` | `fn_80058F24__FP19UnkPtrList_8001B5B8` | g | `src/Game/BulletManagerTask.cpp` |
| 0x800593D0 | `GetWorld__17UnkStage_8003A840Fi` | `fn_800593D0__17UnkStage_8003A840Fi` | g | `include/Game/PjsEventActionScene.h`, `src/Game/BossCtrlUnit.cpp`, `src/Game/BulletManagerTask.cpp`, `src/Game/DiablonPartsModelBase.cpp` +8 more |
| 0x8005A91C | `AttackIgnorePool__Fv` | `fn_8005A91C__Fv` | g | `include/Game/AttackIgnoreList.h`, `src/Game/CharaColliManager.cpp`, `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x8005AEAC | `IsIgnoring__FPQ412SonicteamUSA6System10CharaColli16CharaColliAttackQ25boost63weak_ptr<Q412SonicteamUSA6System10CharaColli16CharaColliAttack>` | `fn_8005AEAC__FPQ412SonicteamUSA6System10CharaColli16CharaColliAttackQ25boost63weak_ptr<Q412SonicteamUSA6System10CharaColli16CharaColliAttack>` | g | `src/Game/BulletUtil.cpp`, `src/Game/CharaColliManager.cpp` |
| 0x8005AFC0 | `AttackOf__FPQ412SonicteamUSA6System10CharaColli22CharaColliBaseCharInfo` | `fn_8005AFC0__FPQ412SonicteamUSA6System10CharaColli22CharaColliBaseCharInfo` | g | `src/Game/BulletUtil.cpp`, `src/Game/CharaColliManager.cpp`, `src/Game/EnemyStatusCommon.cpp`, `src/Game/PlayerAttack.cpp` +1 more |
| 0x8005B5A0 | `LineFilter__FPC22UnkLineObject_8005B5A0` | `fn_8005B5A0__FPC22UnkLineObject_8005B5A0` | g | `src/Game/BulletUtil.cpp` |
| 0x8005C0E4 | `FireEffect__FPC6Mtx34f` | `fn_8005C0E4__FPC6Mtx34f` | g | `src/Game/WeaponAntiAircraftRifle.cpp` |
| 0x8005FC64 | `SearchTarget__Q26Weapon24UnkLockonSearch_8006065CFv` | `fn_8005FC64__Q26Weapon24UnkLockonSearch_8006065CFv` | g | `src/Game/WeaponLockonBase.cpp` |
| 0x80060148 | `SetLine__Q26Weapon24UnkLockonSearch_8006065CFPC6Mtx34ff` | `fn_80060148__Q26Weapon24UnkLockonSearch_8006065CFPC6Mtx34ff` | g | `src/Game/WeaponLockonBase.cpp` |
| 0x80060788 | `UpdateMarks__Q26Weapon25UnkLockonTargets_80060D3CFRC5Vec3f` | `fn_80060788__Q26Weapon25UnkLockonTargets_80060D3CFRC5Vec3f` | g | `src/Game/WeaponLockonBase.cpp` |
| 0x80060880 | `DropLost__Q26Weapon25UnkLockonTargets_80060D3CFv` | `fn_80060880__Q26Weapon25UnkLockonTargets_80060D3CFv` | g | `src/Game/WeaponLockonBase.cpp` |
| 0x80060934 | `Exclude__Q26Weapon25UnkLockonTargets_80060D3CFQ25boost30shared_ptr<16TargetSearchList>` | `fn_80060934__Q26Weapon25UnkLockonTargets_80060D3CFQ25boost30shared_ptr<16TargetSearchList>` | g | `src/Game/WeaponLockonBase.cpp` |
| 0x80060C30 | `At__Q26Weapon25UnkLockonTargets_80060D3CFi` | `fn_80060C30__Q26Weapon25UnkLockonTargets_80060D3CFi` | g | `src/Game/WeaponLockonBase.cpp` |
| 0x80060F20 | `ReleaseMark__Q26Weapon12LockonTargetFv` | `fn_80060F20__Q26Weapon12LockonTargetFv` | g | `include/Game/WeaponLockonTarget.h`, `src/Game/WeaponLockonBase.cpp` |
| 0x80060FB4 | `ResetTarget__Q26Weapon12LockonTargetFv` | `fn_80060FB4__Q26Weapon12LockonTargetFv` | g | `include/Game/WeaponLockonTarget.h`, `src/Game/WeaponLockonBase.cpp` |
| 0x80061F0C | `TargetPosition__Q26Weapon14LockonMarkImplFRCQ25boost17weak_ptr<6Target>` | `fn_80061F0C__Q26Weapon14LockonMarkImplFRCQ25boost17weak_ptr<6Target>` | g | `include/Game/LineTarget.h`, `include/Game/Target.h`, `src/Game/LineTarget.cpp`, `src/Game/Target.cpp` +1 more |
| 0x800623B0 | `MakeQuad__Q26Weapon14LockonMarkImplFP12RwIm2DVertexRC5Vec3fff` | `fn_800623B0__Q26Weapon14LockonMarkImplFP12RwIm2DVertexRC5Vec3fff` | g | `src/Game/WeaponLockonMark.cpp` |
| 0x800625AC | `NotifyReleased__Q26Weapon14LockonMarkImplFv` | `fn_800625AC__Q26Weapon14LockonMarkImplFv` | g | `src/Game/WeaponLockonMark.cpp` |
| 0x8006269C | `NotifyLocked__Q26Weapon14LockonMarkImplFv` | `fn_8006269C__Q26Weapon14LockonMarkImplFv` | g | `src/Game/WeaponLockonMark.cpp` |
| 0x80063508 | `ScaleNode__FP19_stMtnCallbackParam` | `fn_80063508__FP19_stMtnCallbackParam` | g | `src/Game/WeaponModel.cpp` |
| 0x80063DAC | `UpdateParts__Q26Weapon27UnkWeaponModelImpl_8006465CFff` | `fn_80063DAC__Q26Weapon27UnkWeaponModelImpl_8006465CFff` | g | `src/Game/WeaponModel.cpp` |
| 0x800640FC | `StopBlink__Q26Weapon27UnkWeaponModelImpl_8006465CFv` | `fn_800640FC__Q26Weapon27UnkWeaponModelImpl_8006465CFv` | g | `src/Game/WeaponModel.cpp` |
| 0x8006414C | `NodeMatrix__Q26Weapon27UnkWeaponModelImpl_8006465CFi` | `fn_8006414C__Q26Weapon27UnkWeaponModelImpl_8006465CFi` | g | `src/Game/WeaponModel.cpp` |
| 0x80064B44 | `CreateItem8__Fv` | `fn_80064B44__Fv` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x80064B84 | `Instantiate8__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80064B84__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x80064C0C | `Finalize8__Fv` | `fn_80064C0C__Fv` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x80064C44 | `Initialize8__Fv` | `fn_80064C44__Fv` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x80064C9C | `FireEffect4__FPC6Mtx34f` | `fn_80064C9C__FPC6Mtx34f` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x80064D2C | `CreateItem4__Fv` | `fn_80064D2C__Fv` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x80064D6C | `Instantiate4__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80064D6C__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x80064DF4 | `Finalize4__Fv` | `fn_80064DF4__Fv` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x80064E84 | `PlayMuzzleFlash__Q26Weapon14RocketLauncherFv` | `fn_80064E84__Q26Weapon14RocketLauncherFv` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x800651D8 | `CreateItemStick0700__Fv` | `fn_800651D8__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x8006521C | `InstantiateStick0700__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_8006521C__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x800652D0 | `FinalizeStick0700__Fv` | `fn_800652D0__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065300 | `InitializeStick0700__Fv` | `fn_80065300__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065344 | `CreateItemStick0604__Fv` | `fn_80065344__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065388 | `InstantiateStick0604__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80065388__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x8006543C | `FinalizeStick0604__Fv` | `fn_8006543C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x8006546C | `InitializeStick0604__Fv` | `fn_8006546C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800654B0 | `CreateItemStick0603__Fv` | `fn_800654B0__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800654F4 | `InstantiateStick0603__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_800654F4__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x800655A8 | `FinalizeStick0603__Fv` | `fn_800655A8__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800655D8 | `InitializeStick0603__Fv` | `fn_800655D8__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065628 | `CreateItemStick0602__Fv` | `fn_80065628__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x8006566C | `InstantiateStick0602__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_8006566C__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80065720 | `FinalizeStick0602__Fv` | `fn_80065720__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065750 | `InitializeStick0602__Fv` | `fn_80065750__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065794 | `CreateItemStick0601__Fv` | `fn_80065794__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800657D8 | `InstantiateStick0601__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_800657D8__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x8006588C | `FinalizeStick0601__Fv` | `fn_8006588C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800658BC | `InitializeStick0601__Fv` | `fn_800658BC__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065900 | `CreateItemStick0600__Fv` | `fn_80065900__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065944 | `InstantiateStick0600__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80065944__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x800659F8 | `FinalizeStick0600__Fv` | `fn_800659F8__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065A28 | `InitializeStick0600__Fv` | `fn_80065A28__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065A6C | `CreateItemStick0504__Fv` | `fn_80065A6C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065AB0 | `InstantiateStick0504__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80065AB0__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80065B64 | `FinalizeStick0504__Fv` | `fn_80065B64__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065B94 | `InitializeStick0504__Fv` | `fn_80065B94__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065BE4 | `CreateItemStick0503__Fv` | `fn_80065BE4__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065C28 | `InstantiateStick0503__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80065C28__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80065CDC | `FinalizeStick0503__Fv` | `fn_80065CDC__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065D0C | `InitializeStick0503__Fv` | `fn_80065D0C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065D5C | `CreateItemStick0502__Fv` | `fn_80065D5C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065DA0 | `InstantiateStick0502__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80065DA0__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80065E54 | `FinalizeStick0502__Fv` | `fn_80065E54__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065E84 | `InitializeStick0502__Fv` | `fn_80065E84__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065EC8 | `CreateItemStick0501__Fv` | `fn_80065EC8__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065F0C | `InstantiateStick0501__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80065F0C__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80065FC0 | `FinalizeStick0501__Fv` | `fn_80065FC0__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80065FF0 | `InitializeStick0501__Fv` | `fn_80065FF0__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066034 | `CreateItemStick0404__Fv` | `fn_80066034__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066078 | `InstantiateStick0404__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80066078__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x8006612C | `FinalizeStick0404__Fv` | `fn_8006612C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x8006615C | `InitializeStick0404__Fv` | `fn_8006615C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800661AC | `CreateItemStick0403__Fv` | `fn_800661AC__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800661F0 | `InstantiateStick0403__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_800661F0__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x800662A4 | `FinalizeStick0403__Fv` | `fn_800662A4__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800662D4 | `InitializeStick0403__Fv` | `fn_800662D4__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066324 | `CreateItemStick0402__Fv` | `fn_80066324__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066368 | `InstantiateStick0402__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80066368__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x8006641C | `FinalizeStick0402__Fv` | `fn_8006641C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x8006644C | `InitializeStick0402__Fv` | `fn_8006644C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066490 | `CreateItemStick0401__Fv` | `fn_80066490__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800664D4 | `InstantiateStick0401__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_800664D4__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80066588 | `FinalizeStick0401__Fv` | `fn_80066588__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800665B8 | `InitializeStick0401__Fv` | `fn_800665B8__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066608 | `CreateItemStick0400__Fv` | `fn_80066608__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x8006664C | `InstantiateStick0400__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_8006664C__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80066700 | `FinalizeStick0400__Fv` | `fn_80066700__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066730 | `InitializeStick0400__Fv` | `fn_80066730__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066774 | `CreateItemStick0302__Fv` | `fn_80066774__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800667B8 | `InstantiateStick0302__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_800667B8__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x8006686C | `FinalizeStick0302__Fv` | `fn_8006686C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x8006689C | `InitializeStick0302__Fv` | `fn_8006689C__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800668E0 | `CreateItemStick0301__Fv` | `fn_800668E0__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066924 | `InstantiateStick0301__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80066924__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x800669D8 | `FinalizeStick0301__Fv` | `fn_800669D8__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066A08 | `InitializeStick0301__Fv` | `fn_80066A08__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066A58 | `CreateItemStick0202__Fv` | `fn_80066A58__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066A9C | `InstantiateStick0202__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80066A9C__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80066B50 | `FinalizeStick0202__Fv` | `fn_80066B50__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066B80 | `InitializeStick0202__Fv` | `fn_80066B80__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066BC4 | `CreateItemStick0201__Fv` | `fn_80066BC4__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066C08 | `InstantiateStick0201__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80066C08__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80066CBC | `FinalizeStick0201__Fv` | `fn_80066CBC__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066CEC | `InitializeStick0201__Fv` | `fn_80066CEC__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066D30 | `CreateItemStick0200__Fv` | `fn_80066D30__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066D74 | `InstantiateStick0200__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80066D74__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80066E28 | `FinalizeStick0200__Fv` | `fn_80066E28__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066E58 | `InitializeStick0200__Fv` | `fn_80066E58__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066EA8 | `CreateItemStick0100__Fv` | `fn_80066EA8__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066EEC | `InstantiateStick0100__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80066EEC__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80066FA0 | `FinalizeStick0100__Fv` | `fn_80066FA0__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80066FD0 | `InitializeStick0100__Fv` | `fn_80066FD0__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80067014 | `CreateItemEggSpear__Fv` | `fn_80067014__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80067054 | `InstantiateEggSpear__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80067054__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80067104 | `FinalizeEggSpear__Fv` | `fn_80067104__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80067134 | `InitializeEggSpear__Fv` | `fn_80067134__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80067178 | `CreateItemSurvivalKnife__Fv` | `fn_80067178__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x800671B8 | `InstantiateSurvivalKnife__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_800671B8__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponStick.cpp` |
| 0x80067268 | `FinalizeSurvivalKnife__Fv` | `fn_80067268__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80067298 | `InitializeSurvivalKnife__Fv` | `fn_80067298__Fv` | g | `src/Game/WeaponStick.cpp` |
| 0x80067B0C | `CountHit__Q26Weapon19WeaponStickBaseImplFRQ412SonicteamUSA6System10CharaColli19AttackCallbackParam` | `fn_80067B0C__Q26Weapon19WeaponStickBaseImplFRQ412SonicteamUSA6System10CharaColli19AttackCallbackParam` | g | `src/Game/WeaponStickBase.cpp` |
| 0x80067B7C | `PushTarget__Q26Weapon19WeaponStickBaseImplFRQ412SonicteamUSA6System10CharaColli19AttackCallbackParam` | `fn_80067B7C__Q26Weapon19WeaponStickBaseImplFRQ412SonicteamUSA6System10CharaColli19AttackCallbackParam` | g | `src/Game/WeaponStickBase.cpp` |
| 0x80067C10 | `StopSwing__Q26Weapon19WeaponStickBaseImplFv` | `fn_80067C10__Q26Weapon19WeaponStickBaseImplFv` | g | `src/Game/WeaponStickBase.cpp` |
| 0x80067F38 | `StartSwing__Q26Weapon19WeaponStickBaseImplFv` | `fn_80067F38__Q26Weapon19WeaponStickBaseImplFv` | g | `src/Game/WeaponStickBase.cpp` |
| 0x800685A0 | `SetBlade__Q26Weapon19WeaponStickBaseImplFPC5Vec3fPC5Vec3f` | `fn_800685A0__Q26Weapon19WeaponStickBaseImplFPC5Vec3fPC5Vec3f` | g | `src/Game/WeaponStickBase.cpp` |
| 0x80069C7C | `RequestReferences__18ResourceOneFileReqFP19UnkBinData_8040E61CP19UnkOneFile_8004CFB0` | `fn_80069C7C__18ResourceOneFileReqFP19UnkBinData_8040E61CP19UnkOneFile_8004CFB0` | g | `include/Game/ResourceOneFileReq.h`, `src/Game/ResourceOneFileReq.cpp` |
| 0x8006A114 | `LoadBinFiles__18ResourceOneFileReqFP19UnkOneFile_8004CFB0` | `fn_8006A114__18ResourceOneFileReqFP19UnkOneFile_8004CFB0` | g | `include/Game/ResourceOneFileReq.h`, `src/Game/ResourceOneFileReq.cpp` |
| 0x8006D360 | `GiveUp__Q237@unnamed@NpcControlRestartFollow_cpp@16NpcRestartFollowFv` | `fn_8006D360__Q237@unnamed@NpcControlRestartFollow_cpp@16NpcRestartFollowFv` | g | `src/Game/NpcControlRestartFollow.cpp` |
| 0x8006D3B4 | `FindRestartPoint__Q237@unnamed@NpcControlRestartFollow_cpp@16NpcRestartFollowFRCQ25boost33shared_ptr<Q26Player10PlayerBase>P5Vec3f` | `fn_8006D3B4__Q237@unnamed@NpcControlRestartFollow_cpp@16NpcRestartFollowFRCQ25boost33shared_ptr<Q26Player10PlayerBase>P5Vec3f` | g | `src/Game/NpcControlRestartFollow.cpp` |
| 0x8006DA60 | `GetFollowPoint__FP5Vec3fRCQ25boost31weak_ptr<Q26Player10PlayerBase>i` | `fn_8006DA60__FP5Vec3fRCQ25boost31weak_ptr<Q26Player10PlayerBase>i` | g | `src/Game/NpcControlRestartFollow.cpp` |
| 0x8006DE7C | `FaceLeader__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFRCQ25boost33shared_ptr<Q26Player10PlayerBase>` | `fn_8006DE7C__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFRCQ25boost33shared_ptr<Q26Player10PlayerBase>` | g | `src/Game/NpcControlSonicType.cpp` |
| 0x8006E014 | `FollowMove__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf` | `fn_8006E014__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf` | g | `src/Game/NpcControlSonicType.cpp` |
| 0x8006E61C | `WalkIfIdle__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFv` | `fn_8006E61C__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFv` | g | `src/Game/NpcControlSonicType.cpp` |
| 0x8006E774 | `UpdateFollow__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf` | `fn_8006E774__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf` | g | `src/Game/NpcControlSonicType.cpp` |
| 0x8006F238 | `UpdateWatch__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf` | `fn_8006F238__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf` | g | `src/Game/NpcControlSonicType.cpp` |
| 0x8006F41C | `DecayTimers__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf` | `fn_8006F41C__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf` | g | `src/Game/NpcControlSonicType.cpp` |
| 0x8007435C | `CanFollow__20UnkNpcState_800745C8FRCQ25boost33shared_ptr<Q26Player10PlayerBase>RCQ25boost19weak_ptr<8CharInfo>` | `fn_8007435C__20UnkNpcState_800745C8FRCQ25boost33shared_ptr<Q26Player10PlayerBase>RCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/Npc.cpp` |
| 0x80074C74 | `IsKept` | `fn_80074C74` | g | `src/Game/NpcManageUnit.cpp` |
| 0x80076318 | `MoveAlong__Q36Player8Behavior15ElectricCircuitFf` | `fn_80076318__Q36Player8Behavior15ElectricCircuitFf` | g | `src/Game/PlayerBehaviorElectricCircuit.cpp` |
| 0x80077294 | `SetField298__Q26Player6PlayerFl` | `fn_80077294__Q26Player6PlayerFl` | g | `include/Game/Player.h`, `src/Game/Player.cpp` |
| 0x80078740 | `StopIfActive__Q26Player10AttackImplFv` | `fn_80078740__Q26Player10AttackImplFv` | g | `src/Game/PlayerAttack.cpp` |
| 0x8007876C | `SetKind__Q26Player10AttackImplFi` | `fn_8007876C__Q26Player10AttackImplFi` | g | `include/Game/PickupCharInfo.h`, `include/Game/Player.h`, `src/Game/Bomb.cpp`, `src/Game/ContainerHard.cpp` +8 more |
| 0x8007AF10 | `Pow__Fff` | `fn_8007AF10__Fff` | g | `src/Game/PlayerBehaviorChaosBlast.cpp` |
| 0x8007DC60 | `UpdateGetOn__Q36Player8Behavior12DriveVehicleFv` | `fn_8007DC60__Q36Player8Behavior12DriveVehicleFv` | g | `src/Game/PlayerBehaviorDriveVehicle.cpp` |
| 0x8007E124 | `GetOn__Q36Player8Behavior12DriveVehicleFv` | `fn_8007E124__Q36Player8Behavior12DriveVehicleFv` | g | `src/Game/PlayerBehaviorDriveVehicle.cpp` |
| 0x8007F318 | `ClimbUp__Q36Player8Behavior8EdgeHangFf` | `fn_8007F318__Q36Player8Behavior8EdgeHangFf` | g | `src/Game/PlayerBehaviorEdgeHang.cpp` |
| 0x80080784 | `UpdateEffectMatrix__Q36Player8Behavior4FallFv` | `fn_80080784__Q36Player8Behavior4FallFv` | g | `src/Game/PlayerBehaviorFall.cpp` |
| 0x80081080 | `ChangeRail__Q36Player8Behavior5GrindFv` | `fn_80081080__Q36Player8Behavior5GrindFv` | g | `src/Game/PlayerBehaviorGrind.cpp` |
| 0x800813D8 | `UpdateChange__Q36Player8Behavior5GrindFf` | `fn_800813D8__Q36Player8Behavior5GrindFf` | g | `src/Game/PlayerBehaviorGrind.cpp` |
| 0x80081788 | `FindRail__Q36Player8Behavior5GrindFPi` | `fn_80081788__Q36Player8Behavior5GrindFPi` | g | `src/Game/PlayerBehaviorGrind.cpp` |
| 0x800829E8 | `TurnTowards__FPC5Vec3fPC5Vec3ff` | `fn_800829E8__FPC5Vec3fPC5Vec3ff` | g | `src/Game/PlayerBehaviorGrind.cpp` |
| 0x80082C48 | `ResetSpeed__Q36Player8Behavior6GroundFv` | `fn_80082C48__Q36Player8Behavior6GroundFv` | g | `src/Game/PlayerBehaviorGround.cpp` |
| 0x80082CC8 | `SetSpeedRange__Q36Player8Behavior6GroundFv` | `fn_80082CC8__Q36Player8Behavior6GroundFv` | g | `src/Game/PlayerBehaviorGround.cpp` |
| 0x80082DF0 | `ChooseMode__Q36Player8Behavior6GroundFPC5Vec3f` | `fn_80082DF0__Q36Player8Behavior6GroundFPC5Vec3f` | g | `src/Game/PlayerBehaviorGround.cpp` |
| 0x80082F04 | `Skid__Q36Player8Behavior6GroundFf` | `fn_80082F04__Q36Player8Behavior6GroundFf` | g | `src/Game/PlayerBehaviorGround.cpp` |
| 0x800852A8 | `TurnAngle__Q26Player8BehaviorFfff` | `fn_800852A8__Q26Player8BehaviorFfff` | g | `src/Game/PlayerBehaviorHomingAttack.cpp` |
| 0x80087128 | `Curl__Q36Player8Behavior4JumpFv` | `fn_80087128__Q36Player8Behavior4JumpFv` | g | `src/Game/PlayerBehaviorJump.cpp` |
| 0x8008769C | `CharaKind__FPQ26Player10PlayerBase` | `fn_8008769C__FPQ26Player10PlayerBase` | g | `src/Game/PlayerBehaviorJump.cpp`, `src/Game/PlayerOption.cpp` |
| 0x80087F84 | `FrameTime__FPQ26Player10PlayerBase` | `fn_80087F84__FPQ26Player10PlayerBase` | g | `src/Game/BlackBull0412ModeCtrlUnit.cpp`, `src/Game/BlackBullCtrlUnit.cpp`, `src/Game/BlackDoomCtrlUnit.cpp`, `src/Game/BlackDoomCtrlUnitAlterEgo.cpp` +14 more |
| 0x80089764 | `CheckPath__Q36Player8Behavior9LightDashFv` | `fn_80089764__Q36Player8Behavior9LightDashFv` | g | `src/Game/PlayerBehaviorLightDash.cpp` |
| 0x80089884 | `IsType4Or5__Q412SonicteamUSA6System10CharaColli14CharaColliBaseCFv` | `fn_80089884__Q412SonicteamUSA6System10CharaColli14CharaColliBaseCFv` | g | `include/Game/CharaColli.h`, `src/Game/PlayerBehaviorLightDash.cpp` |
| 0x8008A65C | `MoveToLine__Q36Player8Behavior8LineHangFf` | `fn_8008A65C__Q36Player8Behavior8LineHangFf` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x8008A75C | `HandOffset__Q36Player8Behavior8LineHangFv` | `fn_8008A75C__Q36Player8Behavior8LineHangFv` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x8008ABC8 | `Classify__Q36Player8Behavior8LineHangFRCQ25boost43weak_ptr<Q49Sonicteam6System8Geometry4Line>` | `fn_8008ABC8__Q36Player8Behavior8LineHangFRCQ25boost43weak_ptr<Q49Sonicteam6System8Geometry4Line>` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x8008AC84 | `TurnBack__Q36Player8Behavior8LineHangFv` | `fn_8008AC84__Q36Player8Behavior8LineHangFv` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x8008AD14 | `UpdateUpright__Q36Player8Behavior8LineHangFf` | `fn_8008AD14__Q36Player8Behavior8LineHangFf` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x8008AF08 | `UpdateLevel__Q36Player8Behavior8LineHangFf` | `fn_8008AF08__Q36Player8Behavior8LineHangFf` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x8008DA10 | `UpdateStand__Q36Player8Behavior7SlidingFv` | `fn_8008DA10__Q36Player8Behavior7SlidingFv` | g | `src/Game/PlayerBehaviorSliding.cpp` |
| 0x8008DA84 | `UpdateSlide__Q36Player8Behavior7SlidingFf` | `fn_8008DA84__Q36Player8Behavior7SlidingFf` | g | `src/Game/PlayerBehaviorSliding.cpp` |
| 0x8008E2C8 | `HandsOffset__Q36Player8Behavior13SomethingHangFv` | `fn_8008E2C8__Q36Player8Behavior13SomethingHangFv` | g | `src/Game/PlayerBehaviorSomethingHang.cpp` |
| 0x8008ED8C | `UpdateRoll__Q36Player8Behavior8SpinDashFf` | `fn_8008ED8C__Q36Player8Behavior8SpinDashFf` | g | `src/Game/PlayerBehaviorSpinDash.cpp` |
| 0x8008F044 | `UpdateCharge__Q36Player8Behavior8SpinDashFf` | `fn_8008F044__Q36Player8Behavior8SpinDashFf` | g | `src/Game/PlayerBehaviorSpinDash.cpp` |
| 0x8008F1AC | `UpdateCrouch__Q36Player8Behavior8SpinDashFv` | `fn_8008F1AC__Q36Player8Behavior8SpinDashFv` | g | `src/Game/PlayerBehaviorSpinDash.cpp`, `src/Game/WalkerModel.cpp` |
| 0x800903D8 | `SendCancel__Q36Player8Behavior8TurnOverFv` | `fn_800903D8__Q36Player8Behavior8TurnOverFv` | g | `src/Game/PlayerBehaviorTurnOver.cpp` |
| 0x800904FC | `SendUse__Q36Player8Behavior8TurnOverFv` | `fn_800904FC__Q36Player8Behavior8TurnOverFv` | g | `src/Game/PlayerBehaviorTurnOver.cpp` |
| 0x800905D0 | `SendReady__Q36Player8Behavior8TurnOverFv` | `fn_800905D0__Q36Player8Behavior8TurnOverFv` | g | `src/Game/PlayerBehaviorTurnOver.cpp` |
| 0x80091228 | `JumpDirection__Q36Player8Behavior8WallHangFv` | `fn_80091228__Q36Player8Behavior8WallHangFv` | g | `src/Game/PlayerBehaviorWallHang.cpp` |
| 0x800913C8 | `TurnToWall__Q36Player8Behavior8WallHangFRC5Vec3f` | `fn_800913C8__Q36Player8Behavior8WallHangFRC5Vec3f` | g | `src/Game/PlayerBehaviorWallHang.cpp` |
| 0x800925FC | `HitsWall__Q36Player8Behavior8WallJumpFPC5Vec3fPC5Vec3f` | `fn_800925FC__Q36Player8Behavior8WallJumpFPC5Vec3fPC5Vec3f` | g | `src/Game/PlayerBehaviorWallJump.cpp` |
| 0x80092694 | `WallAhead__Q36Player8Behavior8WallJumpFRC5Vec3fRC5Vec3f` | `fn_80092694__Q36Player8Behavior8WallJumpFRC5Vec3fRC5Vec3f` | g | `src/Game/PlayerBehaviorWallJump.cpp` |
| 0x80095F54 | `GetAttack__Q26Player20PlayerCharaColliImplCFv` | `fn_80095F54__Q26Player20PlayerCharaColliImplCFv` | g | `src/Game/PlayerCharaColliImpl.cpp` |
| 0x80095F9C | `GetNearest__Q26Player20PlayerCharaColliImplCFv` | `fn_80095F9C__Q26Player20PlayerCharaColliImplCFv` | g | `src/Game/PlayerCharaColliImpl.cpp` |
| 0x80095FC0 | `ClearTarget__Q26Player20PlayerCharaColliImplFv` | `fn_80095FC0__Q26Player20PlayerCharaColliImplFv` | g | `src/Game/PlayerCharaColliImpl.cpp` |
| 0x8009643C | `GetAttackMode__Q26Player20PlayerCharaColliImplCFv` | `fn_8009643C__Q26Player20PlayerCharaColliImplCFv` | g | `src/Game/PlayerCharaColliImpl.cpp` |
| 0x800964BC | `SetAttacking__Q26Player20PlayerCharaColliImplFb` | `fn_800964BC__Q26Player20PlayerCharaColliImplFb` | g | `src/Game/PlayerCharaColliImpl.cpp` |
| 0x8009EDB0 | `CheckDead__Q36Player10Controller4ImplFv` | `fn_8009EDB0__Q36Player10Controller4ImplFv` | g | `src/Game/PlayerController.cpp` |
| 0x8009EED0 | `CheckDamage__Q36Player10Controller4ImplFv` | `fn_8009EED0__Q36Player10Controller4ImplFv` | g | `src/Game/PlayerController.cpp` |
| 0x8009EF64 | `UpdateTimers__Q36Player10Controller4ImplFf` | `fn_8009EF64__Q36Player10Controller4ImplFf` | g | `src/Game/PlayerController.cpp` |
| 0x8009F234 | `IsUsingWeapon__Q36Player10Controller4ImplFv` | `fn_8009F234__Q36Player10Controller4ImplFv` | g | `src/Game/PlayerController.cpp` |
| 0x8009F29C | `OnPath__Q36Player10Controller4ImplFv` | `fn_8009F29C__Q36Player10Controller4ImplFv` | g | `src/Game/PlayerController.cpp` |
| 0x8009F398 | `SwitchControl__Q36Player10Controller4ImplFRCQ36Player7Control14InitializeArgs` | `fn_8009F398__Q36Player10Controller4ImplFRCQ36Player7Control14InitializeArgs` | g | `src/Game/PlayerController.cpp` |
| 0x8009F574 | `SetFactory__Q36Player10Controller4ImplFRCQ25boost37shared_ptr<Q36Player7Control7Factory>` | `fn_8009F574__Q36Player10Controller4ImplFRCQ25boost37shared_ptr<Q36Player7Control7Factory>` | g | `src/Game/PlayerController.cpp` |
| 0x8009FA44 | `ClearHints__Q36Player7Control9UserInputFv` | `fn_8009FA44__Q36Player7Control9UserInputFv` | g | `src/Game/PlayerControlUserInput.cpp` |
| 0x8009FA8C | `ShowHints__Q36Player7Control9UserInputFPCQ36Player7Control11CommandPairPCQ36Player7Control11CommandPairPCQ36Player7Control11CommandPairPCQ36Player7Control11CommandPair` | `fn_8009FA8C__Q36Player7Control9UserInputFPCQ36Player7Control11CommandPairPCQ36Player7Control11CommandPairPCQ36Player7Control11CommandPairPCQ36Player7Control11CommandPair` | g | `src/Game/PlayerControlUserInput.cpp` |
| 0x8009FD64 | `CollectCommands__Q36Player7Control9UserInputFPC23UnkPlayerInput_800A85B0RC5Vec3fRQ25boost21shared_ptr<8CharInfo>RQ25boost21shared_ptr<8CharInfo>PQ36Player7Control11CommandPairPQ36Player7Control11CommandPairPQ36Player7Control11CommandPairPQ36Player7Control11CommandPair` | `fn_8009FD64__Q36Player7Control9UserInputFPC23UnkPlayerInput_800A85B0RC5Vec3fRQ25boost21shared_ptr<8CharInfo>RQ25boost21shared_ptr<8CharInfo>PQ36Player7Control11CommandPairPQ36Player7Control11CommandPairPQ36Player7Control11CommandPairPQ36Player7Control11CommandPair` | g | `src/Game/PlayerControlUserInput.cpp` |
| 0x800A13C4 | `GetMove__Q36Player7Control9UserInputFPC23UnkPlayerInput_800A85B0` | `fn_800A13C4__Q36Player7Control9UserInputFPC23UnkPlayerInput_800A85B0` | g | `src/Game/PlayerControlUserInput.cpp` |
| 0x800A14E4 | `CanLightDash__Q36Player7Control9UserInputFRC5Vec3f` | `fn_800A14E4__Q36Player7Control9UserInputFRC5Vec3f` | g | `src/Game/PlayerControlUserInput.cpp` |
| 0x800A1664 | `CanHomingAttack__Q36Player7Control9UserInputFRCQ25boost17weak_ptr<6Target>` | `fn_800A1664__Q36Player7Control9UserInputFRCQ25boost17weak_ptr<6Target>` | g | `src/Game/PlayerControlUserInput.cpp` |
| 0x800A18B0 | `IsParallelMove__Q36Player7Control9UserInputFPC23UnkPlayerInput_800A85B0` | `fn_800A18B0__Q36Player7Control9UserInputFPC23UnkPlayerInput_800A85B0` | g | `src/Game/PlayerControlUserInput.cpp` |
| 0x800A191C | `CheckIdle__Q36Player7Control9UserInputFv` | `fn_800A191C__Q36Player7Control9UserInputFv` | g | `src/Game/PlayerControlUserInput.cpp` |
| 0x800A2F48 | `StartRange__Q36Player6Effect4ImplFRCi` | `fn_800A2F48__Q36Player6Effect4ImplFRCi` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A2F74 | `LaunchGround__Q36Player6Effect4ImplFiPC5Vec3fRC5Vec3f` | `fn_800A2F74__Q36Player6Effect4ImplFiPC5Vec3fRC5Vec3f` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A30C8 | `EndSlow__Q36Player6Effect4ImplFv` | `fn_800A30C8__Q36Player6Effect4ImplFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A30E0 | `StartSlow__Q36Player6Effect4ImplFP4Task` | `fn_800A30E0__Q36Player6Effect4ImplFP4Task` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A3140 | `EndChaosBlur__Q36Player6Effect4ImplFv` | `fn_800A3140__Q36Player6Effect4ImplFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A332C | `StartChaosBlur__Q36Player6Effect4ImplFv` | `fn_800A332C__Q36Player6Effect4ImplFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A33BC | `StartDarkAwake__Q36Player6Effect4ImplFP4Task` | `fn_800A33BC__Q36Player6Effect4ImplFP4Task` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A3448 | `StartHeroAwake__Q36Player6Effect4ImplFP4Task` | `fn_800A3448__Q36Player6Effect4ImplFP4Task` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A34D4 | `SetGrindSparks__Q36Player6Effect4ImplFb` | `fn_800A34D4__Q36Player6Effect4ImplFb` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A3500 | `EndGrind__Q36Player6Effect4ImplFv` | `fn_800A3500__Q36Player6Effect4ImplFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A352C | `StartGrind__Q36Player6Effect4ImplFP4Task` | `fn_800A352C__Q36Player6Effect4ImplFP4Task` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A3584 | `EndJet__Q36Player6Effect4ImplFv` | `fn_800A3584__Q36Player6Effect4ImplFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A35A8 | `StartJet__Q36Player6Effect4ImplFP4Task` | `fn_800A35A8__Q36Player6Effect4ImplFP4Task` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A361C | `EndVoiceJet__Q36Player6Effect4ImplFv` | `fn_800A361C__Q36Player6Effect4ImplFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A3640 | `StartVoiceJet__Q36Player6Effect4ImplFP4Task` | `fn_800A3640__Q36Player6Effect4ImplFP4Task` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A36B4 | `EndBelt__Q36Player6Effect4ImplFv` | `fn_800A36B4__Q36Player6Effect4ImplFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A3708 | `StartBelt__Q36Player6Effect4ImplFP4Taskf` | `fn_800A3708__Q36Player6Effect4ImplFP4Taskf` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A3774 | `StartCameraDemo__Q36Player6Effect4ImplFP4Taski` | `fn_800A3774__Q36Player6Effect4ImplFP4Taski` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A3F18 | `GetEffect__Q226@unnamed@PlayerEffect_cpp@8FootmarkFv` | `fn_800A3F18__Q226@unnamed@PlayerEffect_cpp@8FootmarkFv` | g | `src/Game/PlayerEffect.cpp`, `src/Game/PlayerShadowExecuter.cpp` |
| 0x800A43C8 | `UpdateBlur__Q226@unnamed@PlayerEffect_cpp@4SlowFv` | `fn_800A43C8__Q226@unnamed@PlayerEffect_cpp@4SlowFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A5148 | `SetSparks__Q226@unnamed@PlayerEffect_cpp@5GrindFb` | `fn_800A5148__Q226@unnamed@PlayerEffect_cpp@5GrindFb` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A5E78 | `SetWindow__26@unnamed@PlayerEffect_cpp@FP22UnkCameraView_8000B4ACRC5Vec2f` | `fn_800A5E78__26@unnamed@PlayerEffect_cpp@FP22UnkCameraView_8000B4ACRC5Vec2f` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A5E8C | `StartCut__Q226@unnamed@PlayerEffect_cpp@10CameraDemoFv` | `fn_800A5E8C__Q226@unnamed@PlayerEffect_cpp@10CameraDemoFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A5F4C | `StartBlend__Q226@unnamed@PlayerEffect_cpp@10CameraDemoFv` | `fn_800A5F4C__Q226@unnamed@PlayerEffect_cpp@10CameraDemoFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A65AC | `SetupMode__Q226@unnamed@PlayerEffect_cpp@10CameraDemoFv` | `fn_800A65AC__Q226@unnamed@PlayerEffect_cpp@10CameraDemoFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A6DF4 | `UpdateView__Q226@unnamed@PlayerEffect_cpp@10CameraDemoFv` | `fn_800A6DF4__Q226@unnamed@PlayerEffect_cpp@10CameraDemoFv` | g | `src/Game/PlayerEffect.cpp` |
| 0x800A82E8 | `Nothing__25UnkPlayerHistory_800A82C8Fv` | `fn_800A82E8__25UnkPlayerHistory_800A82C8Fv` | g | `src/Game/CameraManager.cpp`, `src/Game/CameraMotionPlay.cpp`, `src/Game/CameraProjection.cpp`, `src/Game/LandManager.cpp` +2 more |
| 0x800A82EC | `Record__25UnkPlayerHistory_800A82C8Fv` | `fn_800A82EC__25UnkPlayerHistory_800A82C8Fv` | g | `src/Game/PlayerBase.cpp`, `src/Game/PlayerHistory.cpp` |
| 0x800AB514 | `IsPlayerChara__FPQ26Player10PlayerBase` | `fn_800AB514__FPQ26Player10PlayerBase` | g | `src/Game/PlayerOption.cpp` |
| 0x800AC0D8 | `GetPointFlags__FPQ312SonicteamUSA6System8PathCtrl` | `fn_800AC0D8__FPQ312SonicteamUSA6System8PathCtrl` | g | `src/Game/PlayerPath.cpp` |
| 0x800AC148 | `SetBranchCallBack__FPQ312SonicteamUSA6System8PathCtrlRCQ25boost139function1<PQ312SonicteamUSA6System13JointPathData,RQ312SonicteamUSA6System19BranchCallBackParam,Q23std34allocator<Q25boost13function_base>>` | `fn_800AC148__FPQ312SonicteamUSA6System8PathCtrlRCQ25boost139function1<PQ312SonicteamUSA6System13JointPathData,RQ312SonicteamUSA6System19BranchCallBackParam,Q23std34allocator<Q25boost13function_base>>` | g | `src/Game/PlayerPath.cpp` |
| 0x800AC3EC | `OnBranch__Q26Player8PathImplFRQ312SonicteamUSA6System19BranchCallBackParam` | `fn_800AC3EC__Q26Player8PathImplFRQ312SonicteamUSA6System19BranchCallBackParam` | g | `src/Game/PlayerPath.cpp` |
| 0x800AC724 | `SetFrame__Q26Player8PathImplFRC5Vec3fRC5Vec3f` | `fn_800AC724__Q26Player8PathImplFRC5Vec3fRC5Vec3f` | g | `src/Game/PlayerPath.cpp` |
| 0x800AC980 | `Reattach__Q26Player8PathImplFv` | `fn_800AC980__Q26Player8PathImplFv` | g | `src/Game/PlayerPath.cpp` |
| 0x800ACB2C | `FindNear__Q26Player8PathImplFRC5Vec3fRC5Vec3fUcf` | `fn_800ACB2C__Q26Player8PathImplFRC5Vec3fRC5Vec3fUcf` | g | `src/Game/PlayerPath.cpp` |
| 0x800ACB90 | `FindJoint__Q26Player8PathImplFv` | `fn_800ACB90__Q26Player8PathImplFv` | g | `src/Game/PlayerPath.cpp` |
| 0x800ACD18 | `IsJointPath__6PlayerFPCUl` | `fn_800ACD18__6PlayerFPCUl` | g | `src/Game/PlayerPath.cpp` |
| 0x800ACD2C | `IsSearchPath__6PlayerFPCUl` | `fn_800ACD2C__6PlayerFPCUl` | g | `src/Game/PlayerPath.cpp` |
| 0x800AF224 | `UpdateRingLoss__Q36Player6Shadow14ShadowExecuterFv` | `fn_800AF224__Q36Player6Shadow14ShadowExecuterFv` | g | `src/Game/PlayerShadowExecuter.cpp` |
| 0x800AF2BC | `UpdateGauge__Q36Player6Shadow14ShadowExecuterFv` | `fn_800AF2BC__Q36Player6Shadow14ShadowExecuterFv` | g | `src/Game/PlayerShadowExecuter.cpp` |
| 0x800AF3D0 | `UpdateRingEffects__Q36Player6Shadow14ShadowExecuterFv` | `fn_800AF3D0__Q36Player6Shadow14ShadowExecuterFv` | g | `src/Game/PlayerShadowExecuter.cpp` |
| 0x800AF480 | `UpdatePickup__Q36Player6Shadow14ShadowExecuterFv` | `fn_800AF480__Q36Player6Shadow14ShadowExecuterFv` | g | `src/Game/PlayerShadowExecuter.cpp` |
| 0x800B0038 | `GetAnims__Q36Player6Shadow10MotionHandFPP14_stMtnPlayWorkPP14_stMtnPlayWork` | `fn_800B0038__Q36Player6Shadow10MotionHandFPP14_stMtnPlayWorkPP14_stMtnPlayWork` | g | `src/Game/PlayerShadowMotion.cpp`, `src/Game/PlayerShadowMotionHand.cpp` |
| 0x800B05F4 | `UpdatePose__Q36Player6Shadow14MotionHandImplFv` | `fn_800B05F4__Q36Player6Shadow14MotionHandImplFv` | g | `src/Game/PlayerShadowMotionHand.cpp` |
| 0x800B1648 | `Slot3HandCallback__Q26Player6ShadowFPv` | `fn_800B1648__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1680 | `Slot3ForearmCallback__Q26Player6ShadowFPv` | `fn_800B1680__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B16B8 | `Slot3ArmCallback__Q26Player6ShadowFPv` | `fn_800B16B8__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1728 | `Slot2HandCallback__Q26Player6ShadowFPv` | `fn_800B1728__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1760 | `Slot2ForearmCallback__Q26Player6ShadowFPv` | `fn_800B1760__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1798 | `Slot2ArmCallback__Q26Player6ShadowFPv` | `fn_800B1798__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1808 | `HeadCallback__Q26Player6ShadowFPv` | `fn_800B1808__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1838 | `HoldCallback__Q26Player6ShadowFPv` | `fn_800B1838__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1B1C | `AimCallback__Q26Player6ShadowFPv` | `fn_800B1B1C__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1D34 | `BlendRotation__Q26Player6ShadowFP6Mtx34fPC6Mtx34fPC6Mtx34ff` | `fn_800B1D34__Q26Player6ShadowFP6Mtx34fPC6Mtx34fPC6Mtx34ff` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1ED8 | `LeftArmCallback__Q26Player6ShadowFPv` | `fn_800B1ED8__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1EFC | `LeftForearmCallback__Q26Player6ShadowFPv` | `fn_800B1EFC__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1F20 | `LeftHandCallback__Q26Player6ShadowFPv` | `fn_800B1F20__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1F44 | `RightArmCallback__Q26Player6ShadowFPv` | `fn_800B1F44__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1F68 | `RightForearmCallback__Q26Player6ShadowFPv` | `fn_800B1F68__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1F8C | `RightHandCallback__Q26Player6ShadowFPv` | `fn_800B1F8C__Q26Player6ShadowFPv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B1FB0 | `ArmIK__Q26Player6ShadowFPQ36Player6Shadow20UnkNodeArgs_800B10CCi` | `fn_800B1FB0__Q26Player6ShadowFPQ36Player6Shadow20UnkNodeArgs_800B10CCi` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B21A8 | `ForearmIK__Q26Player6ShadowFPQ36Player6Shadow20UnkNodeArgs_800B10CCi` | `fn_800B21A8__Q26Player6ShadowFPQ36Player6Shadow20UnkNodeArgs_800B10CCi` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B23B0 | `HandIK__Q26Player6ShadowFPQ36Player6Shadow20UnkNodeArgs_800B10CCi` | `fn_800B23B0__Q26Player6ShadowFPQ36Player6Shadow20UnkNodeArgs_800B10CCi` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B27E4 | `Step800B27E4__Q36Player6Shadow12ShadowMotionFv` | `fn_800B27E4__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2814 | `Step800B2814__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2814__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2844 | `Step800B2844__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2844__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2A18 | `Step800B2A18__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2A18__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2B44 | `Step800B2B44__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2B44__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2B48 | `Step800B2B48__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2B48__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2C0C | `Step800B2C0C__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2C0C__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2D38 | `Step800B2D38__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2D38__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2E28 | `Step800B2E28__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2E28__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2EA4 | `Step800B2EA4__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2EA4__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B2F48 | `Step800B2F48__Q36Player6Shadow12ShadowMotionFv` | `fn_800B2F48__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B30F8 | `Step800B30F8__Q36Player6Shadow12ShadowMotionFv` | `fn_800B30F8__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B31E0 | `Step800B31E0__Q36Player6Shadow12ShadowMotionFv` | `fn_800B31E0__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B32B4 | `Step800B32B4__Q36Player6Shadow12ShadowMotionFv` | `fn_800B32B4__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B334C | `Step800B334C__Q36Player6Shadow12ShadowMotionFv` | `fn_800B334C__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B3624 | `StartWalk__Q36Player6Shadow12ShadowMotionFv` | `fn_800B3624__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B3AAC | `Stand__Q36Player6Shadow12ShadowMotionFv` | `fn_800B3AAC__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B4088 | `InstallIK__Q36Player6Shadow12ShadowMotionFv` | `fn_800B4088__Q36Player6Shadow12ShadowMotionFv` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x800B5B90 | `GetBlinkFrame__Q36Player6Shadow9MotionEyeFv` | `fn_800B5B90__Q36Player6Shadow9MotionEyeFv` | g | `include/Game/PlayerShadowMotionEye.h`, `src/Game/PlayerShadowMotion.cpp`, `src/Game/PlayerShadowMotionEye.cpp` |
| 0x800B6FE0 | `TurnTo__Q46Player6Shadow12PlayerTarget4ImplFRC5Vec3f` | `fn_800B6FE0__Q46Player6Shadow12PlayerTarget4ImplFRC5Vec3f` | g | `src/Game/PlayerShadowTarget.cpp` |
| 0x800B71B4 | `ToWorld__Q46Player6Shadow12PlayerTarget4ImplFRC5Vec3f` | `fn_800B71B4__Q46Player6Shadow12PlayerTarget4ImplFRC5Vec3f` | g | `src/Game/PlayerShadowTarget.cpp` |
| 0x800B7264 | `GetAimPosition__Q46Player6Shadow12PlayerTarget4ImplFv` | `fn_800B7264__Q46Player6Shadow12PlayerTarget4ImplFv` | g | `src/Game/PlayerShadowTarget.cpp` |
| 0x800B7288 | `LookAt__Q46Player6Shadow12PlayerTarget4ImplFRC5Vec3ff` | `fn_800B7288__Q46Player6Shadow12PlayerTarget4ImplFRC5Vec3ff` | g | `src/Game/CameraModeGeneral.cpp`, `src/Game/PlayerShadowTarget.cpp` |
| 0x800B8740 | `LoadTextures__8TGiPauseFPCc` | `fn_800B8740__8TGiPauseFPCc` | g | `include/Game/TGiPause.h`, `src/Game/TGiPause.cpp` |
| 0x800B8970 | `GetProjectPath__8TGiPauseFv` | `fn_800B8970__8TGiPauseFv` | g | `include/Game/TGiPause.h`, `src/Game/TGiPause.cpp` |
| 0x800B9FAC | `UpdatePlayer__11folderPauseFv` | `fn_800B9FAC__11folderPauseFv` | g | `include/Game/TGiPause.h`, `src/Game/folderPause.cpp` |
| 0x800BA110 | `UpdateCursor__11folderPauseFv` | `fn_800BA110__11folderPauseFv` | g | `include/Game/TGiPause.h`, `src/Game/folderPause.cpp` |
| 0x800BAC10 | `SetScene__13TPjsSceneTourFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | `fn_800BAC10__13TPjsSceneTourFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | g | `include/Game/CsdSceneCtrl.h`, `src/Game/ResultTask.cpp`, `src/Game/folderPause.cpp`, `src/Game/folderStoryRoute.cpp` +1 more |
| 0x800BAF94 | `UpdateIcons__16folderStoryRouteFv` | `fn_800BAF94__16folderStoryRouteFv` | g | `include/Game/TGiPause.h`, `src/Game/folderStoryRoute.cpp` |
| 0x800BB7A4 | `UpdateStages__16folderStoryRouteFv` | `fn_800BB7A4__16folderStoryRouteFv` | g | `include/Game/TGiPause.h`, `src/Game/folderStoryRoute.cpp` |
| 0x800BC004 | `SetNumberScale__18folderTargetWindowFf` | `fn_800BC004__18folderTargetWindowFf` | g | `include/Game/TGiPause.h`, `src/Game/folderTargetWindow.cpp` |
| 0x800BC040 | `InitNumbers__18folderTargetWindowFv` | `fn_800BC040__18folderTargetWindowFv` | g | `include/Game/TGiPause.h`, `src/Game/folderTargetWindow.cpp` |
| 0x800BC364 | `DrawCount__18folderTargetWindowFi` | `fn_800BC364__18folderTargetWindowFi` | g | `include/Game/TGiPause.h`, `src/Game/folderTargetWindow.cpp` |
| 0x800BF3A8 | `UpdateBars__18GiHPGaugeEnemyImplFQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | `fn_800BF3A8__18GiHPGaugeEnemyImplFQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | g | `src/Game/GiHPGaugeEnemy.cpp` |
| 0x800C1E4C | `EndPosition__Q412SonicteamUSA6System10CharaColli14ColliShapeListCFv` | `fn_800C1E4C__Q412SonicteamUSA6System10CharaColli14ColliShapeListCFv` | g | `include/Game/CharaColliGeneral.h` |
| 0x800C1F30 | `BeginPosition__Q412SonicteamUSA6System10CharaColli14ColliShapeListCFv` | `fn_800C1F30__Q412SonicteamUSA6System10CharaColli14ColliShapeListCFv` | g | `include/Game/CharaColliGeneral.h` |
| 0x800C4B34 | `FreeNode__FP28UnkAttackIgnorePool_800535A4P21UnkColliNode_800C4D5C` | `fn_800C4B34__FP28UnkAttackIgnorePool_800535A4P21UnkColliNode_800C4D5C` | g | `src/Game/CharaColliManager.cpp` |
| 0x800CBD58 | `CreateFleet__11FleetHolderFP21UnkPlacement_800C9CD0` | `fn_800CBD58__11FleetHolderFP21UnkPlacement_800C9CD0` | g | `src/Game/FleetHolder.cpp` |
| 0x800CC130 | `ShowDebug__8EggFleetFv` | `fn_800CC130__8EggFleetFv` | g | `src/Game/FleetHolder.cpp` |
| 0x800CC260 | `RemoveCannon__8EggFleetFUl` | `fn_800CC260__8EggFleetFUl` | g | `src/Game/FleetHolder.cpp` |
| 0x800CC330 | `AddDeadCannon__8EggFleetFUl` | `fn_800CC330__8EggFleetFUl` | g | `src/Game/FleetHolder.cpp` |
| 0x800CC39C | `IsCannonDead__8EggFleetFUl` | `fn_800CC39C__8EggFleetFUl` | g | `src/Game/FleetHolder.cpp` |
| 0x800CC4C4 | `Wreck__8EggFleetFv` | `fn_800CC4C4__8EggFleetFv` | g | `src/Game/FleetHolder.cpp` |
| 0x800CC814 | `Sink__8EggFleetFv` | `fn_800CC814__8EggFleetFv` | g | `src/Game/FleetHolder.cpp` |
| 0x800CE858 | `PlaceBarrel__9EggCannonFv` | `fn_800CE858__9EggCannonFv` | g | `src/Game/FleetHolder.cpp` |
| 0x800CE900 | `AimBarrel__9EggCannonFQ25boost21shared_ptr<8CharInfo>f` | `fn_800CE900__9EggCannonFQ25boost21shared_ptr<8CharInfo>f` | g | `src/Game/FleetHolder.cpp` |
| 0x800CE9E8 | `FindBarrel__9EggCannonFv` | `fn_800CE9E8__9EggCannonFv` | g | `src/Game/FleetHolder.cpp` |
| 0x800CEA8C | `PlaceBase__9EggCannonFv` | `fn_800CEA8C__9EggCannonFv` | g | `src/Game/FleetHolder.cpp` |
| 0x800CEB20 | `AimBase__9EggCannonFQ25boost21shared_ptr<8CharInfo>f` | `fn_800CEB20__9EggCannonFQ25boost21shared_ptr<8CharInfo>f` | g | `src/Game/FleetHolder.cpp` |
| 0x800CEBE8 | `FindBase__9EggCannonFv` | `fn_800CEBE8__9EggCannonFv` | g | `src/Game/FleetHolder.cpp` |
| 0x800D2510 | `LeaveState__15PowerDeviceCageFi` | `fn_800D2510__15PowerDeviceCageFi` | g | `src/Game/PowerDeviceCage.cpp` |
| 0x800D3904 | `ShowDamage__16PowerDeviceNakedFv` | `fn_800D3904__16PowerDeviceNakedFv` | g | `src/Game/PowerDeviceNaked.cpp` |
| 0x800D5A88 | `ResetState__10RollCircleFv` | `fn_800D5A88__10RollCircleFv` | g | `src/Game/RollCircle.cpp` |
| 0x800D762C | `CreatePole__10PoleHolderFP21UnkPlacement_800C9CD0` | `fn_800D762C__10PoleHolderFP21UnkPlacement_800C9CD0` | g | `src/Game/PoleHolder.cpp` |
| 0x800D8390 | `IsPlayerNear__9StonePoleFv` | `fn_800D8390__9StonePoleFv` | g | `src/Game/PoleHolder.cpp` |
| 0x800D8D14 | `RemoveStone__9StonePoleFUl` | `fn_800D8D14__9StonePoleFUl` | g | `src/Game/PoleHolder.cpp` |
| 0x800D8E1C | `CreateStones__9StonePoleFv` | `fn_800D8E1C__9StonePoleFv` | g | `src/Game/PoleHolder.cpp` |
| 0x800D954C | `GetStone__9StonePoleFUl` | `fn_800D954C__9StonePoleFUl` | g | `src/Game/PoleHolder.cpp` |
| 0x800D9ACC | `CreateFallingStone__FP21UnkPlacement_800C9CD0P9StonePoleUli` | `fn_800D9ACC__FP21UnkPlacement_800C9CD0P9StonePoleUli` | g | `src/Game/PoleHolder.cpp` |
| 0x800DC690 | `TurnToCharacter__11StoneStatueFf` | `fn_800DC690__11StoneStatueFf` | g | `src/Game/StoneStatue.cpp` |
| 0x800DCCA4 | `IsSameAngle__Fff` | `fn_800DCCA4__Fff` | g | `src/Game/StoneStatue.cpp` |
| 0x800DE7B0 | `Rise__13TornadoTowingFQ25boost21shared_ptr<8CharInfo>f` | `fn_800DE7B0__13TornadoTowingFQ25boost21shared_ptr<8CharInfo>f` | g | `src/Game/Tornado.cpp` |
| 0x800DE914 | `Circle__13TornadoTowingFQ25boost21shared_ptr<8CharInfo>f` | `fn_800DE914__13TornadoTowingFQ25boost21shared_ptr<8CharInfo>f` | g | `src/Game/Tornado.cpp` |
| 0x800E05D8 | `CreateLaser__15CityLaserHolderFP21UnkPlacement_800C9CD0` | `fn_800E05D8__15CityLaserHolderFP21UnkPlacement_800C9CD0` | g | `src/Game/CityLaser.cpp` |
| 0x800E19F0 | `IsExpired__FQ25boost61weak_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>` | `fn_800E19F0__FQ25boost61weak_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>` | g | `include/Game/EggLastMech.h`, `src/Game/CityLaser.cpp`, `src/Game/EggLastMechAIState.cpp`, `src/Game/ScatteringWeapon.cpp` |
| 0x800E8CD4 | `GetSelf__Q27Vehicle12TVehicleBaseCFv` | `fn_800E8CD4__Q27Vehicle12TVehicleBaseCFv` | g | `include/Game/TVehicleBase.h`, `src/Game/BirdBase.cpp`, `src/Game/BossSonicControlRestart.cpp`, `src/Game/BossSonicExecuter.cpp` +9 more |
| 0x800F2254 | `ScaleBoundingSpheres__Q24Cage4CageFv` | `fn_800F2254__Q24Cage4CageFv` | g | `src/Game/Cage.cpp` |
| 0x800F2FD4 | `ScalePartBoundingSpheres__4CageFP21UnkModelPart_8015FA78Pv` | `fn_800F2FD4__4CageFP21UnkModelPart_8015FA78Pv` | g | `src/Game/Cage.cpp` |
| 0x800F3014 | `ScaleBoundingSphere__4CageFP8RpAtomicPv` | `fn_800F3014__4CageFP8RpAtomicPv` | g | `src/Game/Cage.cpp` |
| 0x800F8D2C | `ProbeGround__FP17ContainerBehaviorPC5Vec3fPC5Vec3fPf` | `fn_800F8D2C__FP17ContainerBehaviorPC5Vec3fPC5Vec3fPf` | g | `src/Game/ContainerBehavior.cpp` |
| 0x800F8E88 | `IsSpecialSurface__FP21UnkCollision_80021E24` | `fn_800F8E88__FP21UnkCollision_80021E24` | g | `src/Game/ContainerBehavior.cpp`, `src/Game/EggMecaCtrlUnit.cpp`, `src/Game/TVehicleCarMove.cpp` |
| 0x801018C8 | `DrawCollision__Q210EnergyCore10EnergyCoreFv` | `fn_801018C8__Q210EnergyCore10EnergyCoreFv` | g | `src/Game/EnergyCore.cpp` |
| 0x801018EC | `SetType__Q210EnergyCore10EnergyCoreFi` | `fn_801018EC__Q210EnergyCore10EnergyCoreFi` | g | `src/Game/EnergyCore.cpp` |
| 0x80102218 | `CreateStage__Q23Fan3FanFP21UnkPlacement_800C9CD0` | `fn_80102218__Q23Fan3FanFP21UnkPlacement_800C9CD0` | g | `src/Game/Fan.cpp` |
| 0x801025A4 | `UpdateFan__Q23Fan3FanFf` | `fn_801025A4__Q23Fan3FanFf` | g | `src/Game/Fan.cpp` |
| 0x80103C4C | `CatchCharacter__3FanFQ25boost21shared_ptr<8CharInfo>Pv` | `fn_80103C4C__3FanFQ25boost21shared_ptr<8CharInfo>Pv` | g | `src/Game/Fan.cpp` |
| 0x80103D44 | `PushCharacter__3FanFQ25boost21shared_ptr<8CharInfo>Pv` | `fn_80103D44__3FanFQ25boost21shared_ptr<8CharInfo>Pv` | g | `src/Game/Fan.cpp` |
| 0x80106F48 | `TouchCharacter__8GoalRingFQ25boost21shared_ptr<8CharInfo>Pv` | `fn_80106F48__8GoalRingFQ25boost21shared_ptr<8CharInfo>Pv` | g | `src/Game/GoalRing.cpp` |
| 0x8010735C | `StartTask__Q211HealingUnit11HealingUnitFRQ25boost40shared_ptr<Q212GadgetPickup10PickupBase>RC5Vec3fRC5Vec3ff` | `fn_8010735C__Q211HealingUnit11HealingUnitFRQ25boost40shared_ptr<Q212GadgetPickup10PickupBase>RC5Vec3fRC5Vec3ff` | g | `src/Game/HealingUnit.cpp` |
| 0x80107EAC | `HealCharacter__11HealingUnitFQ25boost21shared_ptr<8CharInfo>Pv` | `fn_80107EAC__11HealingUnitFQ25boost21shared_ptr<8CharInfo>Pv` | g | `src/Game/HealingUnit.cpp` |
| 0x80109B80 | `GetCameraAngles__FP25UnkCameraManager_80009548i` | `fn_80109B80__FP25UnkCameraManager_80009548i` | g | `src/Game/AudioChannel.cpp`, `src/Game/BDTrue.cpp`, `src/Game/HintRing.cpp`, `src/Game/SetItem.cpp` |
| 0x80109D64 | `GetHintManager__Fv` | `fn_80109D64__Fv` | g | `src/Game/AdvMessage.cpp`, `src/Game/BDHologram.cpp`, `src/Game/BlackBull0210ModeCtrlUnit.cpp`, `src/Game/BlackBull0412ModeCtrlUnit.cpp` +38 more |
| 0x8010A458 | `GetUVAnimManager__Fv` | `fn_8010A458__Fv` | g | `src/Game/BkChaos.cpp`, `src/Game/EffectObjectPJS.cpp`, `src/Game/EggMecaCtrlUnit.cpp`, `src/Game/GadgetModelInfo.cpp` +4 more |
| 0x8010B27C | `Data__40UnkHintListBase<21UnkHintEntry_801FB180>Fv` | `fn_8010B27C__40UnkHintListBase<21UnkHintEntry_801FB180>Fv` | g | `include/Game/EnemyRender.h`, `include/Game/UnkHintManager.h`, `src/Game/BkChaos.cpp`, `src/Game/EggLastMech.cpp` +1 more |
| 0x8010B284 | `Capacity__40UnkHintListBase<21UnkHintEntry_801FB180>Fv` | `fn_8010B284__40UnkHintListBase<21UnkHintEntry_801FB180>Fv` | g | `include/Game/UnkHintManager.h` |
| 0x8010BBE8 | `PlaceBox__Q27SetItem14SetItemBoxTaskFv` | `fn_8010BBE8__Q27SetItem14SetItemBoxTaskFv` | g | `src/Game/SetItem.cpp` |
| 0x8010F708 | `UpdatePoints__Q210LongSpring10LongSpringFv` | `fn_8010F708__Q210LongSpring10LongSpringFv` | g | `src/Game/LongSpring.cpp` |
| 0x801123D0 | `DisableTargets__Q211RegularRing4RingFv` | `fn_801123D0__Q211RegularRing4RingFv` | g | `src/Game/RegularRing.cpp` |
| 0x8011245C | `EnableTargets__Q211RegularRing4RingFv` | `fn_8011245C__Q211RegularRing4RingFv` | g | `src/Game/RegularRing.cpp` |
| 0x80112A04 | `ResetColliders__Q211RegularRing4RingFv` | `fn_80112A04__Q211RegularRing4RingFv` | g | `src/Game/RegularRing.cpp` |
| 0x80112CBC | `LayoutRings__Q211RegularRing4RingFPCQ211RegularRing10RingParams` | `fn_80112CBC__Q211RegularRing4RingFPCQ211RegularRing10RingParams` | g | `src/Game/RegularRing.cpp` |
| 0x8011318C | `FreeRings__Q211RegularRing4RingFv` | `fn_8011318C__Q211RegularRing4RingFv` | g | `src/Game/RegularRing.cpp` |
| 0x8011357C | `CreateRings__Q211RegularRing4RingFPCQ211RegularRing10RingParams` | `fn_8011357C__Q211RegularRing4RingFPCQ211RegularRing10RingParams` | g | `src/Game/RegularRing.cpp` |
| 0x80116FEC | `FindRider__6RocketFQ25boost21shared_ptr<8CharInfo>Pv` | `fn_80116FEC__6RocketFQ25boost21shared_ptr<8CharInfo>Pv` | g | `src/Game/Rocket.cpp` |
| 0x80117494 | `CanSave__Q29SavePoint9SavePointFv` | `fn_80117494__Q29SavePoint9SavePointFv` | g | `src/Game/SavePoint.cpp` |
| 0x80117614 | `OnCancel__Q29SavePoint9SavePointFRQ215SavePointSelect4Args` | `fn_80117614__Q29SavePoint9SavePointFRQ215SavePointSelect4Args` | g | `src/Game/SavePoint.cpp` |
| 0x80117668 | `OnSelect__Q29SavePoint9SavePointFRQ215SavePointSelect4Args` | `fn_80117668__Q29SavePoint9SavePointFRQ215SavePointSelect4Args` | g | `src/Game/SavePoint.cpp` |
| 0x80118F68 | `SaveGame__9SavePointFQ25boost21shared_ptr<8CharInfo>Pv` | `fn_80118F68__9SavePointFQ25boost21shared_ptr<8CharInfo>Pv` | g | `src/Game/SavePoint.cpp` |
| 0x80119A8C | `PlaceCharacter__Q226@unnamed@SetCharacter_cpp@16SetCharacterTaskFRQ25boost19weak_ptr<8CharInfo>P21UnkPlacement_800C9CD0` | `fn_80119A8C__Q226@unnamed@SetCharacter_cpp@16SetCharacterTaskFRQ25boost19weak_ptr<8CharInfo>P21UnkPlacement_800C9CD0` | g | `src/Game/SetCharacter.cpp` |
| 0x80119BDC | `SpawnCharacter__Q226@unnamed@SetCharacter_cpp@16SetCharacterTaskFP21UnkPlacement_800C9CD0` | `fn_80119BDC__Q226@unnamed@SetCharacter_cpp@16SetCharacterTaskFP21UnkPlacement_800C9CD0` | g | `src/Game/SetCharacter.cpp` |
| 0x80119F50 | `GetGroundHeight__Q214ScatteringRing14ScatteringRingFRC5Vec3f` | `fn_80119F50__Q214ScatteringRing14ScatteringRingFRC5Vec3f` | g | `src/Game/ScatteringRing.cpp` |
| 0x8011B754 | `RemoveLocks__Q210SecretDoor10SecretDoorFib` | `fn_8011B754__Q210SecretDoor10SecretDoorFib` | g | `src/Game/SecretDoor.cpp` |
| 0x8011CCA8 | `OnColliSwitchOff__Q212SetCollision12SetCollisionFR15ColliDetectArgs` | `fn_8011CCA8__Q212SetCollision12SetCollisionFR15ColliDetectArgs` | g | `src/Game/SetCollision.cpp` |
| 0x8011CD04 | `OnColliGoal__Q212SetCollision12SetCollisionFR15ColliDetectArgs` | `fn_8011CD04__Q212SetCollision12SetCollisionFR15ColliDetectArgs` | g | `src/Game/SetCollision.cpp` |
| 0x8011CD60 | `OnColliSwitchOn__Q212SetCollision12SetCollisionFR15ColliDetectArgs` | `fn_8011CD60__Q212SetCollision12SetCollisionFR15ColliDetectArgs` | g | `src/Game/SetCollision.cpp` |
| 0x8011CDBC | `OnColliNone__Q212SetCollision12SetCollisionFR15ColliDetectArgs` | `fn_8011CDBC__Q212SetCollision12SetCollisionFR15ColliDetectArgs` | g | `src/Game/SetCollision.cpp` |
| 0x8011E1A0 | `SpawnVehicle__Q210SetVehicle14SetVehicleTaskFv` | `fn_8011E1A0__Q210SetVehicle14SetVehicleTaskFv` | g | `src/Game/SetVehicle.cpp` |
| 0x8011E23C | `CheckSwitch__Q210SetVehicle14SetVehicleTaskFv` | `fn_8011E23C__Q210SetVehicle14SetVehicleTaskFv` | g | `src/Game/SetVehicle.cpp` |
| 0x8011ECA8 | `PlaceArms__Q29SetWeapon13SetWeaponTaskFv` | `fn_8011ECA8__Q29SetWeapon13SetWeaponTaskFv` | g | `src/Game/SetWeapon.cpp` |
| 0x8011F350 | `StartBlink__Q29SetWeapon4ArmsFv` | `fn_8011F350__Q29SetWeapon4ArmsFv` | g | `src/Game/SetWeapon.cpp` |
| 0x80121B30 | `StartBreak__Q25Stick5StickFv` | `fn_80121B30__Q25Stick5StickFv` | g | `src/Game/Stick.cpp` |
| 0x80121D50 | `SpawnBreakDebris__Q25Stick5StickFv` | `fn_80121D50__Q25Stick5StickFv` | g | `src/Game/Stick.cpp` |
| 0x80123328 | `OnRelease__Q26Switch6SwitchFR15ColliDetectArgs` | `fn_80123328__Q26Switch6SwitchFR15ColliDetectArgs` | g | `src/Game/Switch.cpp` |
| 0x80125524 | `CreateTank__Q28TurnOver12TurnOverTaskFP21UnkPlacement_800C9CD0` | `fn_80125524__Q28TurnOver12TurnOverTaskFP21UnkPlacement_800C9CD0` | g | `src/Game/TurnOver.cpp` |
| 0x801255B8 | `CreateTurnOver__Q28TurnOver12TurnOverTaskFP21UnkPlacement_800C9CD0` | `fn_801255B8__Q28TurnOver12TurnOverTaskFP21UnkPlacement_800C9CD0` | g | `src/Game/TurnOver.cpp` |
| 0x80125728 | `ReleaseHandle__Q28TurnOver12TurnOverTaskFv` | `fn_80125728__Q28TurnOver12TurnOverTaskFv` | g | `src/Game/TurnOver.cpp` |
| 0x8012773C | `TurnAngleToward__Ffff` | `fn_8012773C__Ffff` | g | `include/Game/AngleUtil.h`, `src/Game/BkChaos.cpp`, `src/Game/Coaster.cpp`, `src/Game/EggBalloon.cpp` +9 more |
| 0x8012A9BC | `FindDestination__8WarpHoleFQ25boost21shared_ptr<8CharInfo>Pv` | `fn_8012A9BC__8WarpHoleFQ25boost21shared_ptr<8CharInfo>Pv` | g | `src/Game/WarpHole.cpp` |
| 0x8012AD4C | `OnTriggerDetect__Q26Weight6WeightFR15ColliDetectArgs` | `fn_8012AD4C__Q26Weight6WeightFR15ColliDetectArgs` | g | `src/Game/Weight.cpp` |
| 0x8012ADA4 | `OnPressDetect__Q26Weight6WeightFR15ColliDetectArgs` | `fn_8012ADA4__Q26Weight6WeightFR15ColliDetectArgs` | g | `src/Game/Weight.cpp` |
| 0x8012D064 | `GetCandleSwitchManager__Fv` | `fn_8012D064__Fv` | g | `src/Game/CandleStick.cpp`, `src/Game/ContinueAction.cpp`, `src/Game/RestartAction.cpp`, `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x8012DACC | `CreateChao__10ChaoHolderFP21UnkPlacement_800C9CD0` | `fn_8012DACC__10ChaoHolderFP21UnkPlacement_800C9CD0` | g | `src/Game/ChaoHolder.cpp` |
| 0x8012E670 | `ResetPosition__4ChaoFv` | `fn_8012E670__4ChaoFv` | g | `src/Game/ChaoHolder.cpp` |
| 0x80130B2C | `GetDeltaMorphAnimManager__Fv` | `fn_80130B2C__Fv` | g | `src/Game/CircusPole.cpp`, `src/Game/DeltaMorphAnimManagerTask.cpp`, `src/Game/GameSystem.cpp`, `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80131C6C | `InitPath__7CoasterFv` | `fn_80131C6C__7CoasterFv` | g | `src/Game/Coaster.cpp` |
| 0x80135328 | `OnBackColliDetect__Q28FireRing8FireRingFR15ColliDetectArgs` | `fn_80135328__Q28FireRing8FireRingFR15ColliDetectArgs` | g | `src/Game/FireRing.cpp` |
| 0x8013547C | `OnFrontColliDetect__Q28FireRing8FireRingFR15ColliDetectArgs` | `fn_8013547C__Q28FireRing8FireRingFR15ColliDetectArgs` | g | `src/Game/FireRing.cpp` |
| 0x801373F4 | `OnStrikerColliDetect__Q24Gong4GongFR15ColliDetectArgs` | `fn_801373F4__Q24Gong4GongFR15ColliDetectArgs` | g | `src/Game/Gong.cpp` |
| 0x801375AC | `OnGongColliDetect__Q24Gong4GongFR15ColliDetectArgs` | `fn_801375AC__Q24Gong4GongFR15ColliDetectArgs` | g | `src/Game/Gong.cpp` |
| 0x801380C0 | `HitStriker__4GongFQ25boost21shared_ptr<8CharInfo>Pv` | `fn_801380C0__4GongFQ25boost21shared_ptr<8CharInfo>Pv` | g | `src/Game/Gong.cpp` |
| 0x80138338 | `HitGong__4GongFQ25boost21shared_ptr<8CharInfo>Pv` | `fn_80138338__4GongFQ25boost21shared_ptr<8CharInfo>Pv` | g | `src/Game/Gong.cpp` |
| 0x8013CDB0 | `Shuffle__Q212ShootingGame17RandomSampling<f>Fv` | `fn_8013CDB0__Q212ShootingGame17RandomSampling<f>Fv` | g | `src/Game/BalloonGenerator.cpp` |
| 0x8013D33C | `IsActionDone__18StageActionManagerFv` | `fn_8013D33C__18StageActionManagerFv` | g | `include/Game/StageAction.h`, `src/Game/ShootingGameManager.cpp` |
| 0x8013DA24 | `ResetModel__Q212ShootingGame5ScoreFv` | `fn_8013DA24__Q212ShootingGame5ScoreFv` | g | `src/Game/ShootingGameScore.cpp` |
| 0x8013DD50 | `SetVariant__Q212ShootingGame5ScoreFi` | `fn_8013DD50__Q212ShootingGame5ScoreFi` | g | `src/Game/ShootingGameScore.cpp` |
| 0x8013F54C | `IsPlayerInRange__9ThreatObjFv` | `fn_8013F54C__9ThreatObjFv` | g | `src/Game/ThreatObjHolder.cpp` |
| 0x80140300 | `Crack__Q29BreakWall9BreakWallFv` | `fn_80140300__Q29BreakWall9BreakWallFv` | g | `src/Game/BreakWall.cpp` |
| 0x80141AD4 | `StartPartParticle__9BreakWallFPvP26UnkParticleAttach_80169D00` | `fn_80141AD4__9BreakWallFPvP26UnkParticleAttach_80169D00` | g | `src/Game/BreakWall.cpp` |
| 0x8014458C | `IsCharacterIn__Q24Door7SetDoorFv` | `fn_8014458C__Q24Door7SetDoorFv` | g | `src/Game/Door.cpp` |
| 0x80145A94 | `DropBomb__Q210EggBalloon13SetEggBalloonFv` | `fn_80145A94__Q210EggBalloon13SetEggBalloonFv` | g | `src/Game/EggBalloon.cpp`, `src/Game/HeavyDog0510ModeCtrlUnit.cpp` |
| 0x80145E84 | `FindCannons__Q210EggBalloon13SetEggBalloonFi` | `fn_80145E84__Q210EggBalloon13SetEggBalloonFi` | g | `src/Game/EggBalloon.cpp` |
| 0x80146080 | `AimCannons__Q210EggBalloon13SetEggBalloonFii` | `fn_80146080__Q210EggBalloon13SetEggBalloonFii` | g | `src/Game/EggBalloon.cpp` |
| 0x8014788C | `FindPartFrame__10EggBalloonFPvPv` | `fn_8014788C__10EggBalloonFPvPv` | g | `src/Game/EggBalloon.cpp` |
| 0x801498E0 | `StartParticle__Q214FootingMovable14FootingMovableFv` | `fn_801498E0__Q214FootingMovable14FootingMovableFv` | g | `src/Game/FootingMovable.cpp` |
| 0x8014AA34 | `SetNormalSyncPosition__Q214FootingMovable14FootingMovableFf` | `fn_8014AA34__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014AB28 | `UpdateNormalPause__Q214FootingMovable14FootingMovableFf` | `fn_8014AB28__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014ABBC | `StartNormalPause__Q214FootingMovable14FootingMovableFf` | `fn_8014ABBC__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014AC0C | `UpdatePathSync__Q214FootingMovable14FootingMovableFf` | `fn_8014AC0C__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014ACF4 | `StartPathSync__Q214FootingMovable14FootingMovableFf` | `fn_8014ACF4__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014ADC0 | `UpdateNormalSync__Q214FootingMovable14FootingMovableFf` | `fn_8014ADC0__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014AE10 | `StartNormalSync__Q214FootingMovable14FootingMovableFf` | `fn_8014AE10__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014AE68 | `UpdateOneWay__Q214FootingMovable14FootingMovableFf` | `fn_8014AE68__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014AF04 | `UpdateLoopPath__Q214FootingMovable14FootingMovableFf` | `fn_8014AF04__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014AFA0 | `UpdatePath__Q214FootingMovable14FootingMovableFf` | `fn_8014AFA0__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014B05C | `UpdateNormal__Q214FootingMovable14FootingMovableFf` | `fn_8014B05C__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014B148 | `StartLoopPath__Q214FootingMovable14FootingMovableFf` | `fn_8014B148__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014B21C | `StartPath__Q214FootingMovable14FootingMovableFf` | `fn_8014B21C__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014B328 | `StartNormal__Q214FootingMovable14FootingMovableFf` | `fn_8014B328__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014B3B8 | `UpdateWaitSwitch__Q214FootingMovable14FootingMovableFf` | `fn_8014B3B8__Q214FootingMovable14FootingMovableFf` | g | `src/Game/FootingMovable.cpp` |
| 0x8014D7F8 | `SetMorphWeights__FP8RpAtomicPv` | `fn_8014D7F8__FP8RpAtomicPv` | g | `src/Game/StretchGrass.cpp` |
| 0x8014E454 | `UpdateClump__Q24Vine8FireBallFv` | `fn_8014E454__Q24Vine8FireBallFv` | g | `src/Game/Vine.cpp` |
| 0x8014EE4C | `GetLoseRangeSq__Q24Vine4VineFv` | `fn_8014EE4C__Q24Vine4VineFv` | g | `src/Game/Vine.cpp` |
| 0x8014EE60 | `IsSequenceDone__Q24Vine4VineFi` | `fn_8014EE60__Q24Vine4VineFi` | g | `src/Game/Vine.cpp` |
| 0x8014EE84 | `PlaySequence__Q24Vine4VineFii` | `fn_8014EE84__Q24Vine4VineFii` | g | `src/Game/Vine.cpp` |
| 0x8014EFFC | `InitMotion__Q24Vine4VineFv` | `fn_8014EFFC__Q24Vine4VineFv` | g | `src/Game/Vine.cpp` |
| 0x8014F1B4 | `UpdateHit__Q24Vine4VineFf` | `fn_8014F1B4__Q24Vine4VineFf` | g | `src/Game/Vine.cpp` |
| 0x8014F234 | `UpdateRevive__Q24Vine4VineFf` | `fn_8014F234__Q24Vine4VineFf` | g | `src/Game/Vine.cpp` |
| 0x8014F2F0 | `UpdateDead__Q24Vine4VineFf` | `fn_8014F2F0__Q24Vine4VineFf` | g | `src/Game/Vine.cpp` |
| 0x8014F3E0 | `UpdateDie__Q24Vine4VineFf` | `fn_8014F3E0__Q24Vine4VineFf` | g | `src/Game/Vine.cpp` |
| 0x8014F620 | `UpdateStart__Q24Vine4VineFf` | `fn_8014F620__Q24Vine4VineFf` | g | `src/Game/Vine.cpp` |
| 0x80150E24 | `UpdatePlacement__10ElecBarSubFv` | `fn_80150E24__10ElecBarSubFv` | g | `src/Game/ElecBar.cpp` |
| 0x8015245C | `ClearBars__7ElecBarFv` | `fn_8015245C__7ElecBarFv` | g | `src/Game/ElecBar.cpp` |
| 0x801526AC | `CreateBars__7ElecBarFv` | `fn_801526AC__7ElecBarFv` | g | `src/Game/ElecBar.cpp` |
| 0x801536F8 | `BuildCone__15ElecSearchLightFPC6Mtx34f` | `fn_801536F8__15ElecSearchLightFPC6Mtx34f` | g | `src/Game/ElecSearchLight.cpp` |
| 0x80153CE8 | `UpdateSweep__15ElecSearchLightFv` | `fn_80153CE8__15ElecSearchLightFv` | g | `src/Game/ElecSearchLight.cpp` |
| 0x80153D68 | `GetLightAngles__15ElecSearchLightFP5Vec3f` | `fn_80153D68__15ElecSearchLightFP5Vec3f` | g | `src/Game/ElecSearchLight.cpp` |
| 0x80153E08 | `Pull__15ElecSearchLightFv` | `fn_80153E08__15ElecSearchLightFv` | g | `src/Game/ElecSearchLight.cpp` |
| 0x80154238 | `GetSegmentDistanceSq__15ElecSearchLightFPC5Vec3fPC19UnkSegment_80020A20P5Vec3fPf` | `fn_80154238__15ElecSearchLightFPC5Vec3fPC19UnkSegment_80020A20P5Vec3fPf` | g | `src/Game/ElecSearchLight.cpp` |
| 0x80154A78 | `Revive__15ElecSearchLightFf` | `fn_80154A78__15ElecSearchLightFf` | g | `src/Game/ElecSearchLight.cpp` |
| 0x801564AC | `UpdateFrames__16ElecSecurityCodeFf` | `fn_801564AC__16ElecSecurityCodeFf` | g | `include/Game/ElecSecurityCode.h`, `src/Game/ElecSecurityCode.cpp` |
| 0x8015685C | `HomeSplit__16ElecSecurityCodeFf` | `fn_8015685C__16ElecSecurityCodeFf` | g | `include/Game/ElecSecurityCode.h`, `src/Game/ElecSecurityCode.cpp` |
| 0x80156A10 | `Home__16ElecSecurityCodeFf` | `fn_80156A10__16ElecSecurityCodeFf` | g | `include/Game/ElecSecurityCode.h`, `src/Game/ElecSecurityCode.cpp` |
| 0x8015BB28 | `IsAllIgnored__19GadgetCharCollisionFP25UnkColliContacts_8001EE04` | `fn_8015BB28__19GadgetCharCollisionFP25UnkColliContacts_8001EE04` | g | `include/Game/GadgetCharCollision.h`, `src/Game/GadgetCharCollision.cpp` |
| 0x8015D9BC | `FindHierarchy__FP7RwFramePv` | `fn_8015D9BC__FP7RwFramePv` | g | `src/Game/ClumpUpdater.cpp`, `src/Game/GadgetCrash3D.cpp` |
| 0x8015E17C | `FindAtomic__FP8RpAtomicPv` | `fn_8015E17C__FP8RpAtomicPv` | g | `src/Game/GadgetCrash3D.cpp` |
| 0x8016248C | `ApplyMaterial__15GadgetModelInfoFi` | `fn_8016248C__15GadgetModelInfoFi` | g | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp` |
| 0x80162644 | `StopBlinking__15GadgetModelInfoFv` | `fn_80162644__15GadgetModelInfoFv` | g | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp` |
| 0x80162AD0 | `LoadVariant__15GadgetModelInfoFii` | `fn_80162AD0__15GadgetModelInfoFii` | g | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp` |
| 0x80163534 | `DetachParts__15GadgetModelInfoFv` | `fn_80163534__15GadgetModelInfoFv` | g | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp` |
| 0x80163660 | `AttachParts__15GadgetModelInfoFv` | `fn_80163660__15GadgetModelInfoFv` | g | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp` |
| 0x80163770 | `MoveToArea__15GadgetModelInfoFi` | `fn_80163770__15GadgetModelInfoFi` | g | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp` |
| 0x80163830 | `MoveToWorld__15GadgetModelInfoFv` | `fn_80163830__15GadgetModelInfoFv` | g | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp` |
| 0x80164014 | `StopAtomicMaterial__FP8RpAtomicPv` | `fn_80164014__FP8RpAtomicPv` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x80164064 | `DropAtomicMaterial__FP8RpAtomicPv` | `fn_80164064__FP8RpAtomicPv` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x801640A4 | `StartMaterialAnim__FP8RpAtomicPv` | `fn_801640A4__FP8RpAtomicPv` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x80164128 | `SetAtomicMaterial__FP8RpAtomicPv` | `fn_80164128__FP8RpAtomicPv` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x80164168 | `SetAtomicLayer__FP8RpAtomicPv` | `fn_80164168__FP8RpAtomicPv` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x801641EC | `RenderAtomic__FP8RpAtomic` | `fn_801641EC__FP8RpAtomic` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x801643B4 | `SetMaterialAlpha__FP10RpMaterialPv` | `fn_801643B4__FP10RpMaterialPv` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x801643C8 | `SetMaterialColor__FP10RpMaterialPv` | `fn_801643C8__FP10RpMaterialPv` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x80165944 | `IsRegistered__31UnkCandleSwitchManager_801660A0CFUc` | `fn_80165944__31UnkCandleSwitchManager_801660A0CFUc` | g | `include/Game/TrigerCounter.h`, `src/Game/CandleStick.cpp`, `src/Game/TrigerCounter.cpp` |
| 0x80165D4C | `ResetCounters__31UnkCandleSwitchManager_801660A0Fv` | `fn_80165D4C__31UnkCandleSwitchManager_801660A0Fv` | g | `include/Game/TrigerCounter.h`, `src/Game/ContinueAction.cpp`, `src/Game/RestartAction.cpp`, `src/Game/TrigerCounter.cpp` |
| 0x80165EFC | `Disable__31UnkCandleSwitchManager_801660A0Fv` | `fn_80165EFC__31UnkCandleSwitchManager_801660A0Fv` | g | `include/Game/TrigerCounter.h`, `src/Game/CandleStick.cpp`, `src/Game/HeavyDogCtrlUnit.cpp`, `src/Game/TrigerCounter.cpp` |
| 0x80165F3C | `Enable__31UnkCandleSwitchManager_801660A0Fv` | `fn_80165F3C__31UnkCandleSwitchManager_801660A0Fv` | g | `include/Game/TrigerCounter.h`, `src/Game/CandleStick.cpp`, `src/Game/HeavyDogCtrlUnit.cpp`, `src/Game/TrigerCounter.cpp` |
| 0x80168798 | `SetRange__Q212GadgetPickup14PickupBaseTaskFf` | `fn_80168798__Q212GadgetPickup14PickupBaseTaskFf` | g | `include/Game/BkChaos.h`, `include/Game/GadgetPickup.h`, `src/Game/BkChaos.cpp`, `src/Game/Bomb.cpp` +9 more |
| 0x801687A4 | `IsPickupDone__Q212GadgetPickup14PickupBaseTaskFv` | `fn_801687A4__Q212GadgetPickup14PickupBaseTaskFv` | g | `include/Game/GadgetPickup.h`, `src/Game/GadgetPickup.cpp` |
| 0x80168804 | `ResetPickup__Q212GadgetPickup14PickupBaseTaskFP21UnkPlacement_800C9CD0` | `fn_80168804__Q212GadgetPickup14PickupBaseTaskFP21UnkPlacement_800C9CD0` | g | `include/Game/GadgetPickup.h`, `src/Game/GadgetPickup.cpp` |
| 0x8016939C | `FindWorldParm__FP8RpAtomicPv` | `fn_8016939C__FP8RpAtomicPv` | g | `src/Game/GadgetSwitch.cpp` |
| 0x80169474 | `ApplyObjParm__FP8RpAtomicPv` | `fn_80169474__FP8RpAtomicPv` | g | `src/Game/GadgetSwitch.cpp` |
| 0x8016A200 | `MakeFileName__8FogTableFv` | `fn_8016A200__8FogTableFv` | g | `include/Game/FogTable.h`, `src/Game/FogTable.cpp` |
| 0x8016A35C | `TurnFogOff__7TFogSetFv` | `fn_8016A35C__7TFogSetFv` | g | `src/Game/TFogSet.cpp` |
| 0x8016A3A4 | `GetActiveAreas__7TFogSetFPUc` | `fn_8016A3A4__7TFogSetFPUc` | g | `src/Game/TFogSet.cpp` |
| 0x8016AF4C | `OnFailed__Q27Mission7MissionFv` | `fn_8016AF4C__Q27Mission7MissionFv` | g | `include/Game/Mission.h`, `src/Game/Mission.cpp` |
| 0x8016B058 | `OnCleared__Q27Mission7MissionFv` | `fn_8016B058__Q27Mission7MissionFv` | g | `include/Game/Mission.h`, `src/Game/Mission.cpp` |
| 0x8016D9D8 | `CheckAllFailed__Q27Mission14MissionManagerFv` | `fn_8016D9D8__Q27Mission14MissionManagerFv` | g | `include/Game/MissionManager.h`, `src/Game/Mission.cpp`, `src/Game/MissionManagerTask.cpp` |
| 0x8016DDC4 | `IsFlagSet__Q27Mission14MissionManagerFi` | `fn_8016DDC4__Q27Mission14MissionManagerFi` | g | `include/Game/MissionManager.h`, `src/Game/MissionManagerTask.cpp`, `src/Game/PlayerControlUserInput.cpp` |
| 0x8016DEF4 | `ResetAll__Q27Mission14MissionManagerFv` | `fn_8016DEF4__Q27Mission14MissionManagerFv` | g | `include/Game/MissionManager.h`, `src/Game/MissionManagerTask.cpp`, `src/Game/RestartAction.cpp` |
| 0x8016DF7C | `RestoreAll__Q27Mission14MissionManagerFv` | `fn_8016DF7C__Q27Mission14MissionManagerFv` | g | `include/Game/MissionManager.h`, `src/Game/ContinueAction.cpp`, `src/Game/MissionManagerTask.cpp` |
| 0x8016E070 | `MarkStartMission__Q27Mission14MissionManagerFv` | `fn_8016E070__Q27Mission14MissionManagerFv` | g | `include/Game/MissionManager.h`, `src/Game/MissionManagerTask.cpp` |
| 0x8016F6D8 | `SetAtomicAlpha__22UnkEventModel_80170A9CFP8RpAtomicPv` | `fn_8016F6D8__22UnkEventModel_80170A9CFP8RpAtomicPv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x8016F70C | `ResetAtomic__22UnkEventModel_80170A9CFP8RpAtomicPv` | `fn_8016F70C__22UnkEventModel_80170A9CFP8RpAtomicPv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x8016F73C | `GetFollowMatrix__22UnkEventModel_80170A9CFP8RwMatrix` | `fn_8016F73C__22UnkEventModel_80170A9CFP8RwMatrix` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x8016F9E0 | `SetLayer__22UnkEventModel_80170A9CFPCc` | `fn_8016F9E0__22UnkEventModel_80170A9CFPCc` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x8017000C | `SetupUpdaters__22UnkEventModel_80170A9CFv` | `fn_8017000C__22UnkEventModel_80170A9CFv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x8017014C | `SetupMotions__22UnkEventModel_80170A9CFv` | `fn_8017014C__22UnkEventModel_80170A9CFv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x80170298 | `OnBonesLoaded__22UnkEventModel_80170A9CFPvPv` | `fn_80170298__22UnkEventModel_80170A9CFPvPv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x801703EC | `LoadBones__22UnkEventModel_80170A9CFP19UnkOneFile_8004CFB0i` | `fn_801703EC__22UnkEventModel_80170A9CFP19UnkOneFile_8004CFB0i` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventCharaList_80172D4C.cpp`, `src/Game/UnkEventModel_80170A9C.cpp`, `src/Game/UnkEventPropList_8017251C.cpp` |
| 0x80170440 | `OnMotionLoaded__22UnkEventModel_80170A9CFPvPv` | `fn_80170440__22UnkEventModel_80170A9CFPvPv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x801705EC | `OnMorphLoaded__22UnkEventModel_80170A9CFPvPv` | `fn_801705EC__22UnkEventModel_80170A9CFPvPv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x8017061C | `LoadMorph__22UnkEventModel_80170A9CFP19UnkOneFile_8004CFB0i` | `fn_8017061C__22UnkEventModel_80170A9CFP19UnkOneFile_8004CFB0i` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventCharaList_80172D4C.cpp`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x8017066C | `OnClumpLoaded__22UnkEventModel_80170A9CFP7RpClumpP22UnkEventModel_80170A9C` | `fn_8017066C__22UnkEventModel_80170A9CFP7RpClumpP22UnkEventModel_80170A9C` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x8017079C | `ReleaseParts__22UnkEventModel_80170A9CFv` | `fn_8017079C__22UnkEventModel_80170A9CFv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/NpcEggMonitorMotion.cpp`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x80170DF8 | `IsAdbFile__20TPjsEventActionSceneFPCc` | `fn_80170DF8__20TPjsEventActionSceneFPCc` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp` |
| 0x80170E5C | `IsCenFile__20TPjsEventActionSceneFPCc` | `fn_80170E5C__20TPjsEventActionSceneFPCc` | g | `include/Game/PjsEventActionScene.h`, `src/Game/CenFile.cpp`, `src/Game/PjsEventActionScene.cpp` |
| 0x80170EC4 | `IsSnnFile__20TPjsEventActionSceneFPCc` | `fn_80170EC4__20TPjsEventActionSceneFPCc` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp` |
| 0x80170F2C | `IsSnbFile__20TPjsEventActionSceneFPCc` | `fn_80170F2C__20TPjsEventActionSceneFPCc` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp` |
| 0x80170F94 | `IsTxdFile__20TPjsEventActionSceneFPCc` | `fn_80170F94__20TPjsEventActionSceneFPCc` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp` |
| 0x80170FF8 | `UpdateLoading__20TPjsEventActionSceneFv` | `fn_80170FF8__20TPjsEventActionSceneFv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp` |
| 0x80171544 | `OnAdbLoaded__20TPjsEventActionSceneFPvPv` | `fn_80171544__20TPjsEventActionSceneFPvPv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp` |
| 0x801715C8 | `SortFiles__20TPjsEventActionSceneFv` | `fn_801715C8__20TPjsEventActionSceneFv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp` |
| 0x801716E0 | `OnArchiveOpened__20TPjsEventActionSceneFPv` | `fn_801716E0__20TPjsEventActionSceneFPv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp` |
| 0x801717BC | `StartLoad__20TPjsEventActionSceneFv` | `fn_801717BC__20TPjsEventActionSceneFv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp` |
| 0x80171B38 | `GetEndTime__23UnkEventCamera_80171F80Fv` | `fn_80171B38__23UnkEventCamera_80171F80Fv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp`, `src/Game/UnkEventCamera_80171F80.cpp` |
| 0x80172868 | `GetCloneNumber__26UnkEventCharaList_80172D4CFPCc` | `fn_80172868__26UnkEventCharaList_80172D4CFPCc` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventCharaList_80172D4C.cpp` |
| 0x80172930 | `LinkParts__26UnkEventCharaList_80172D4CFv` | `fn_80172930__26UnkEventCharaList_80172D4CFv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp`, `src/Game/UnkEventCharaList_80172D4C.cpp` |
| 0x80172E24 | `GetEventChara__FPCc` | `fn_80172E24__FPCc` | g | `include/Game/PjsEventActionScene.h`, `src/Game/UnkEventCharaList_80172D4C.cpp` |
| 0x80172EB8 | `IsEventChara__FPCc` | `fn_80172EB8__FPCc` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp`, `src/Game/UnkEventCharaList_80172D4C.cpp`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x80172F80 | `OtherIndex__22TPjsEventActionManagerFv` | `fn_80172F80__22TPjsEventActionManagerFv` | g | `include/Game/PjsEventAction.h`, `src/Game/PjsEventActionManager.cpp` |
| 0x801738C4 | `RequestSkip__22TPjsEventActionManagerFv` | `fn_801738C4__22TPjsEventActionManagerFv` | g | `include/Game/PjsEventAction.h`, `src/Game/PjsEventActionManager.cpp`, `src/Game/PjsEventFolder.cpp` |
| 0x80173908 | `FindScenes__22TPjsEventActionManagerFv` | `fn_80173908__22TPjsEventActionManagerFv` | g | `include/Game/PjsEventAction.h`, `src/Game/PjsEventActionManager.cpp` |
| 0x80174234 | `IsShortEvent__Fi` | `fn_80174234__Fi` | g | `src/Game/PjsEventActionManager.cpp` |
| 0x80176FE8 | `WaitBlock__19TStageInitalizeTaskFb` | `fn_80176FE8__19TStageInitalizeTaskFb` | g | `src/Game/StageInitalizeTask.cpp` |
| 0x801773AC | `ReleaseBlocks__12StageManagerFv` | `fn_801773AC__12StageManagerFv` | g | `include/Game/StageManager.h`, `src/Game/StageManager.cpp` |
| 0x801773E4 | `SetUpBlocks__12StageManagerFv` | `fn_801773E4__12StageManagerFv` | g | `include/Game/StageManager.h`, `src/Game/StageManager.cpp` |
| 0x801774B4 | `LoadStageData__12StageManagerFb` | `fn_801774B4__12StageManagerFb` | g | `include/Game/StageManager.h`, `src/Game/StageManager.cpp` |
| 0x801775B0 | `OnStageDataLoaded__12StageManagerFP12StageManager` | `fn_801775B0__12StageManagerFP12StageManager` | g | `include/Game/StageManager.h`, `src/Game/StageManager.cpp` |
| 0x8017777C | `OnPathLoaded__FPv` | `fn_8017777C__FPv` | g | `src/Game/StageManager.cpp` |
| 0x80177860 | `IsPathNodeHidden__FPCUl` | `fn_80177860__FPCUl` | g | `src/Game/StageManager.cpp` |
| 0x8017B5A0 | `vfMove_0x24__13EnemyMoveFuncFv` | `fn_8017B5A0__13EnemyMoveFuncFv` | g | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp` |
| 0x8017C3B0 | `GetFrameTime__5EnemyFv` | `fn_8017C3B0__5EnemyFv` | g | `include/Game/Enemy.h`, `src/Game/BkChaos.cpp`, `src/Game/BkSoldier.cpp`, `src/Game/EggPawn.cpp` +9 more |
| 0x8017C8B4 | `HasShield__11EggPawnBaseFv` | `fn_8017C8B4__11EggPawnBaseFv` | g | `include/Game/EggPawn.h`, `src/Game/EggPawn.cpp`, `src/Game/EggPawnAI.cpp` |
| 0x8017CBAC | `PlayGroundEffect__FP17EnemyWalkerCommon` | `fn_8017CBAC__FP17EnemyWalkerCommon` | g | `src/Game/EggPawn.cpp` |
| 0x8017D810 | `WalkerParamLabel<11EggPawnBase>__FP22UnkLabelQuery_800CBC20PPCc` | `fn_8017D810<11EggPawnBase>__FP22UnkLabelQuery_800CBC20PPCc` | g | `src/Game/EggPawn.cpp` |
| 0x8017E64C | `GetTukiAttackState__Fv` | `fn_8017E64C__Fv` | g | `src/Game/EggPawnAI.cpp` |
| 0x801802D8 | `GetAttackVacuumState__Fv` | `fn_801802D8__Fv` | g | `src/Game/BkSoldierAI.cpp` |
| 0x801811C4 | `SpawnAirWing__13BkWingLargeAIFv` | `fn_801811C4__13BkWingLargeAIFv` | g | `include/Game/BkWingLarge.h`, `src/Game/BkWingLargeAI.cpp` |
| 0x8018131C | `GetDeadToAirWingState__Fv` | `fn_8018131C__Fv` | g | `src/Game/BkWingLargeAI.cpp` |
| 0x80181640 | `GetResistVacuumState__Fv` | `fn_80181640__Fv` | g | `src/Game/BkWingLargeAI.cpp` |
| 0x80181F28 | `GetDeltaTime__11EnemyBaseAIFv` | `fn_80181F28__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/BkWingSmallAI.cpp`, `src/Game/EnemyBaseAI.cpp`, `src/Game/FlyerCommonAI.cpp` +1 more |
| 0x80182790 | `GetWaitAppearState__Fv` | `fn_80182790__Fv` | g | `src/Game/BkWormAI.cpp` |
| 0x80182A5C | `GetMoveState__Fv` | `fn_80182A5C__Fv` | g | `src/Game/BkWormAI.cpp` |
| 0x80182C14 | `GetAfterAttackState__Fv` | `fn_80182C14__Fv` | g | `src/Game/BkWormAI.cpp` |
| 0x80182E9C | `GetWaitStandingState__Fv` | `fn_80182E9C__Fv` | g | `src/Game/BkWormAI.cpp` |
| 0x8018318C | `GetAppearState__Fv` | `fn_8018318C__Fv` | g | `src/Game/BkWormAI.cpp` |
| 0x801832F8 | `GetInterval__10BkWormBaseFv` | `fn_801832F8__10BkWormBaseFv` | g | `include/Game/BkWorm.h`, `src/Game/BkWormAI.cpp` |
| 0x80183300 | `GetMovePoint__8BkWormAIFP5Vec3f` | `fn_80183300__8BkWormAIFP5Vec3f` | g | `include/Game/BkWorm.h`, `src/Game/BkWormAI.cpp` |
| 0x80183A5C | `GetAttackTime__15FlyerCommonBaseFv` | `fn_80183A5C__15FlyerCommonBaseFv` | g | `include/Game/EnemyFlyer.h`, `src/Game/FlyerCommonAI.cpp` |
| 0x80183EAC | `GetHomeRotation__5EnemyFv` | `fn_80183EAC__5EnemyFv` | g | `include/Game/Enemy.h`, `src/Game/BkNinjaAI.cpp`, `src/Game/FlyerCommonAI.cpp`, `src/Game/FlyerCommonBase.cpp` +1 more |
| 0x80184C20 | `SetAimPoint__Q210GunBigfoot10GunBigfootFRC5Vec3f` | `fn_80184C20__Q210GunBigfoot10GunBigfootFRC5Vec3f` | g | `include/Game/GunBigfoot.h`, `src/Game/GunBigfootAI.cpp` |
| 0x801857C0 | `GetHoverAttackState__10GunBigfootFv` | `fn_801857C0__10GunBigfootFv` | g | `src/Game/GunBigfootAI.cpp` |
| 0x80185950 | `GetWaitHoveringState__10GunBigfootFv` | `fn_80185950__10GunBigfootFv` | g | `src/Game/GunBigfootAI.cpp` |
| 0x80185AD0 | `GetWaitActAttackState__10GunBigfootFv` | `fn_80185AD0__10GunBigfootFv` | g | `src/Game/GunBigfootAI.cpp` |
| 0x80185B7C | `GetWaitCrouchingState__10GunBigfootFv` | `fn_80185B7C__10GunBigfootFv` | g | `src/Game/GunBigfootAI.cpp` |
| 0x80187C0C | `GetHinshiState__10GunSoldierFv` | `fn_80187C0C__10GunSoldierFv` | g | `src/Game/GunSoldierAI.cpp` |
| 0x80187F80 | `GetThanksState__10GunSoldierFv` | `fn_80187F80__10GunSoldierFv` | g | `src/Game/GunSoldierAI.cpp` |
| 0x8018816C | `GetToHinshiState__10GunSoldierFv` | `fn_8018816C__10GunSoldierFv` | g | `src/Game/GunSoldierAI.cpp` |
| 0x80188DF4 | `GetWaitTime__17SoldierCommonBaseFi` | `fn_80188DF4__17SoldierCommonBaseFi` | g | `include/Game/Enemy.h`, `src/Game/SoldierCommonAI.cpp` |
| 0x80188E04 | `GetPointIndex__17SoldierCommonBaseFv` | `fn_80188E04__17SoldierCommonBaseFv` | g | `include/Game/Enemy.h`, `src/Game/SoldierCommonAI.cpp` |
| 0x801892E0 | `GetForward__FP15SoldierCommonAI` | `fn_801892E0__FP15SoldierCommonAI` | g | `src/Game/SoldierCommonAI.cpp` |
| 0x80189600 | `GetMinSpeed__16BkLarvaGeneratorFv` | `fn_80189600__16BkLarvaGeneratorFv` | g | `include/Game/BkLarva.h`, `src/Game/BkLarva.cpp` |
| 0x80189A4C | `SaveState__16BkLarvaGeneratorFv` | `fn_80189A4C__16BkLarvaGeneratorFv` | g | `include/Game/BkLarva.h`, `src/Game/BkLarva.cpp` |
| 0x8018A92C | `Separate__7BkLarvaFv` | `fn_8018A92C__7BkLarvaFv` | g | `include/Game/BkLarva.h`, `src/Game/BkLarva.cpp` |
| 0x8018B114 | `GetMaxSpeed__16BkLarvaGeneratorFv` | `fn_8018B114__16BkLarvaGeneratorFv` | g | `include/Game/BkLarva.h`, `src/Game/BkLarva.cpp` |
| 0x8018DF2C | `GetVehicle__23UnkVehicleSlot_801B48D4Fv` | `fn_8018DF2C__23UnkVehicleSlot_801B48D4Fv` | g | `src/Game/BkNinja.cpp`, `src/Game/BkSoldier.cpp` |
| 0x8018F860 | `GetFrameTime2__5EnemyFv` | `fn_8018F860__5EnemyFv` | g | `include/Game/Enemy.h`, `src/Game/BkNinja.cpp`, `src/Game/BkSoldier.cpp`, `src/Game/GunRobot.cpp` |
| 0x8018F870 | `MakeRotation__FPC5Vec3fi` | `fn_8018F870__FPC5Vec3fi` | g | `include/Game/Enemy.h`, `src/Game/BkNinja.cpp`, `src/Game/BkSoldier.cpp`, `src/Game/GunRobot.cpp` |
| 0x80192268 | `FireShots__10BkWormBaseFv` | `fn_80192268__10BkWormBaseFv` | g | `include/Game/BkWorm.h`, `src/Game/BkWorm.cpp` |
| 0x80192394 | `CreateLockons__10BkWormBaseFv` | `fn_80192394__10BkWormBaseFv` | g | `include/Game/BkWorm.h`, `src/Game/BkWorm.cpp` |
| 0x80193434 | `GetAttackEndPoint__15FlyerCommonBaseFP5Vec3f` | `fn_80193434__15FlyerCommonBaseFP5Vec3f` | g | `include/Game/EnemyFlyer.h`, `src/Game/BkWingSmallAI.cpp`, `src/Game/FlyerCommonBase.cpp` |
| 0x80193460 | `MoveAlongPath__15FlyerCommonBaseFf` | `fn_80193460__15FlyerCommonBaseFf` | g | `include/Game/EnemyFlyer.h`, `src/Game/BkWingSmallAI.cpp`, `src/Game/FlyerCommonAI.cpp`, `src/Game/FlyerCommonBase.cpp` |
| 0x80193720 | `IsInAttackRange__15FlyerCommonBaseFv` | `fn_80193720__15FlyerCommonBaseFv` | g | `include/Game/EnemyFlyer.h`, `src/Game/BkWingSmallAI.cpp`, `src/Game/FlyerCommonAI.cpp`, `src/Game/FlyerCommonBase.cpp` |
| 0x80194484 | `GetFieldEC__13GunBeetleBaseFv` | `fn_80194484__13GunBeetleBaseFv` | g | `include/Game/GunBeetle.h`, `src/Game/GunBeetle.cpp` |
| 0x801966C8 | `GetWaitLabel<PCc>__FP22UnkLabelQuery_800CBC20PPCc` | `fn_801966C8<PCc>__FP22UnkLabelQuery_800CBC20PPCc` | g | `src/Game/GunRobot.cpp` |
| 0x8019CC04 | `GetRecoverState__11EnemyBaseAIFv` | `fn_8019CC04__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019CCB0 | `vfAI_0x5C__11EnemyBaseAIFv` | `fn_8019CCB0__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019CD64 | `GetDeadState__11EnemyBaseAIFv` | `fn_8019CD64__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019CE10 | `vfAI_0x54__11EnemyBaseAIFv` | `fn_8019CE10__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019CEC0 | `GetWaitFinishDamagedState__11EnemyBaseAIFv` | `fn_8019CEC0__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019D01C | `GetGuardState__11EnemyBaseAIFv` | `fn_8019D01C__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019D0C8 | `vfAI_0x4C__11EnemyBaseAIFv` | `fn_8019D0C8__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019D378 | `vfAI_0x40__11EnemyBaseAIFv` | `fn_8019D378__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019D504 | `vfAI_0x34__11EnemyBaseAIFv` | `fn_8019D504__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019D5B4 | `GetIdleState__11EnemyBaseAIFv` | `fn_8019D5B4__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019E5B8 | `GetCaptureWaitState__11EnemyBaseAIFv` | `fn_8019E5B8__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019E664 | `GetWarpWaitState__11EnemyBaseAIFv` | `fn_8019E664__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019E794 | `vfAI_0x30__11EnemyBaseAIFv` | `fn_8019E794__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019EA5C | `GetWaitFinishFallingState__11EnemyBaseAIFv` | `fn_8019EA5C__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019F228 | `GetNoneState__11EnemyBaseAIFv` | `fn_8019F228__11EnemyBaseAIFv` | g | `include/Game/EnemyAI.h`, `src/Game/EnemyBaseAI.cpp` |
| 0x8019FEF8 | `CallCommandCallback__FRCQ25boost70function1<v,R11CharCommand,Q23std34allocator<Q25boost13function_base>>R11CharCommand` | `fn_8019FEF8__FRCQ25boost70function1<v,R11CharCommand,Q23std34allocator<Q25boost13function_base>>R11CharCommand` | g | `src/Game/CharCommandManagerTask.cpp`, `src/Game/EnemyCharInfo.cpp` |
| 0x801A4430 | `Rotation__18UnkMotion_801A4D28FPC5Vec3f` | `fn_801A4430__18UnkMotion_801A4D28FPC5Vec3f` | g | `src/Game/EnemyMotion.cpp` |
| 0x801A5758 | `IsTouching__23UnkEnemyGround_801A5EA8Fv` | `fn_801A5758__23UnkEnemyGround_801A5EA8Fv` | g | `include/Game/Enemy.h`, `src/Game/EnemyMoveCommon.cpp` |
| 0x801A5CB4 | `GetPush__23UnkEnemyGround_801A5EA8Fv` | `fn_801A5CB4__23UnkEnemyGround_801A5EA8Fv` | g | `include/Game/Enemy.h`, `src/Game/EnemyMoveCommon.cpp` |
| 0x801A642C | `EnemyTypeOf__FP5Enemy` | `fn_801A642C__FP5Enemy` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x801A7C04 | `BreakOff__23UnkEnemyShield_801A7E1CFv` | `fn_801A7C04__23UnkEnemyShield_801A7E1CFv` | g | `src/Game/EnemyShield.cpp` |
| 0x801A7C4C | `Hit__23UnkEnemyShield_801A7E1CFRQ412SonicteamUSA6System10CharaColli19AttackCallbackParam` | `fn_801A7C4C__23UnkEnemyShield_801A7E1CFRQ412SonicteamUSA6System10CharaColli19AttackCallbackParam` | g | `src/Game/EnemyShield.cpp` |
| 0x801A8258 | `vfStat_0xD0__17EnemyStatusCommonFR20EnemyColliDetectArgs` | `fn_801A8258__17EnemyStatusCommonFR20EnemyColliDetectArgs` | g | `include/Game/Enemy.h`, `src/Game/EnemyStatusCommon.cpp` |
| 0x801AC918 | `CreateCannon__FPv` | `fn_801AC918__FPv` | g | `src/Game/VehicleWalker.cpp` |
| 0x801AC9E4 | `CreateWalker__FPv` | `fn_801AC9E4__FPv` | g | `src/Game/VehicleWalker.cpp` |
| 0x801AD158 | `StateDrop__Q27Vehicle6WalkerFf` | `fn_801AD158__Q27Vehicle6WalkerFf` | g | `src/Game/VehicleWalker.cpp` |
| 0x801AD228 | `StateFlinch__Q27Vehicle6WalkerFf` | `fn_801AD228__Q27Vehicle6WalkerFf` | g | `src/Game/VehicleWalker.cpp` |
| 0x801AD2AC | `StateLand__Q27Vehicle6WalkerFf` | `fn_801AD2AC__Q27Vehicle6WalkerFf` | g | `src/Game/VehicleWalker.cpp` |
| 0x801AD338 | `StateFall__Q27Vehicle6WalkerFf` | `fn_801AD338__Q27Vehicle6WalkerFf` | g | `src/Game/VehicleWalker.cpp` |
| 0x801AD3BC | `StateJump__Q27Vehicle6WalkerFf` | `fn_801AD3BC__Q27Vehicle6WalkerFf` | g | `src/Game/VehicleWalker.cpp` |
| 0x801AD59C | `StateWalk__Q27Vehicle6WalkerFf` | `fn_801AD59C__Q27Vehicle6WalkerFf` | g | `src/Game/VehicleWalker.cpp` |
| 0x801ADCA8 | `LoadClumps__Q27Vehicle6WalkerFv` | `fn_801ADCA8__Q27Vehicle6WalkerFv` | g | `src/Game/VehicleWalker.cpp` |
| 0x801B006C | `UpdatePathSpeed__Q27Vehicle9AirSaucerFf` | `fn_801B006C__Q27Vehicle9AirSaucerFf` | g | `src/Game/VehicleAirSaucer.cpp` |
| 0x801B0154 | `FollowPath__Q27Vehicle9AirSaucerFf` | `fn_801B0154__Q27Vehicle9AirSaucerFf` | g | `src/Game/VehicleAirSaucer.cpp` |
| 0x801B04AC | `TiltToGround__Q27Vehicle9AirSaucerFf` | `fn_801B04AC__Q27Vehicle9AirSaucerFf` | g | `src/Game/VehicleAirSaucer.cpp` |
| 0x801B05FC | `TiltToTarget__Q27Vehicle9AirSaucerFf` | `fn_801B05FC__Q27Vehicle9AirSaucerFf` | g | `src/Game/VehicleAirSaucer.cpp` |
| 0x801B4724 | `RotateFrame__Q27Vehicle8BirdBaseFP5Vec3fP5Vec3fPC5Vec3f` | `fn_801B4724__Q27Vehicle8BirdBaseFP5Vec3fP5Vec3fPC5Vec3f` | g | `src/Game/VehicleBirdPath.cpp` |
| 0x801B483C | `IsBirdPath__Q27Vehicle8BirdBaseFPC22UnkPathRecord_8001CDA0` | `fn_801B483C__Q27Vehicle8BirdBaseFPC22UnkPathRecord_8001CDA0` | g | `src/Game/VehicleBirdPath.cpp` |
| 0x801B50C4 | `ClearAttackedCallback__Q27Vehicle10AttackImplFv` | `fn_801B50C4__Q27Vehicle10AttackImplFv` | g | `src/Game/VehicleAttack.cpp` |
| 0x801B5108 | `SetAttackedCallback__Q27Vehicle10AttackImplFRCQ25boost113function1<v,RQ412SonicteamUSA6System10CharaColli19AttackCallbackParam,Q23std34allocator<Q25boost13function_base>>` | `fn_801B5108__Q27Vehicle10AttackImplFRCQ25boost113function1<v,RQ412SonicteamUSA6System10CharaColli19AttackCallbackParam,Q23std34allocator<Q25boost13function_base>>` | g | `src/Game/VehicleAttack.cpp` |
| 0x801B545C | `ClearCallbacks__Q27Vehicle10AttackImplFv` | `fn_801B545C__Q27Vehicle10AttackImplFv` | g | `src/Game/VehicleAttack.cpp` |
| 0x801B5828 | `ResetCollider__Q27Vehicle10AttackImplFv` | `fn_801B5828__Q27Vehicle10AttackImplFv` | g | `src/Game/VehicleAttack.cpp` |
| 0x801B641C | `SetClump__Q27Vehicle12TVehicleBaseFPv` | `fn_801B641C__Q27Vehicle12TVehicleBaseFPv` | g | `include/Game/TVehicleBase.h`, `src/Game/GunLift.cpp`, `src/Game/TVehicleBase.cpp`, `src/Game/VehicleAirBolt.cpp` +5 more |
| 0x801B6504 | `SetField98Float__Q27Vehicle12TVehicleBaseFf` | `fn_801B6504__Q27Vehicle12TVehicleBaseFf` | g | `include/Game/TVehicleBase.h`, `src/Game/GunLift.cpp`, `src/Game/TVehicleBase.cpp`, `src/Game/TVehicleCarMove.cpp` +6 more |
| 0x801B66EC | `GetShooter__Q27Vehicle12TVehicleBaseFv` | `fn_801B66EC__Q27Vehicle12TVehicleBaseFv` | g | `include/Game/TVehicleBase.h`, `src/Game/GunLift.cpp`, `src/Game/TVehicleBase.cpp`, `src/Game/VehicleAirBolt.cpp` +3 more |
| 0x801B67C4 | `GetRider__Q27Vehicle12TVehicleBaseFv` | `fn_801B67C4__Q27Vehicle12TVehicleBaseFv` | g | `include/Game/TVehicleBase.h`, `src/Game/BirdBase.cpp`, `src/Game/GunLift.cpp`, `src/Game/PlayerBehaviorDriveVehicle.cpp` +12 more |
| 0x801B6CF0 | `ReleaseCollider2__Q27Vehicle15VehicleBaseImplFv` | `fn_801B6CF0__Q27Vehicle15VehicleBaseImplFv` | g | `src/Game/TVehicleBase.cpp` |
| 0x801B6D30 | `CreateCollider2__Q27Vehicle15VehicleBaseImplFPQ27Vehicle12TVehicleBasePv` | `fn_801B6D30__Q27Vehicle15VehicleBaseImplFPQ27Vehicle12TVehicleBasePv` | g | `src/Game/TVehicleBase.cpp` |
| 0x801B6F30 | `GetCollider__Q27Vehicle15VehicleBaseImplCFv` | `fn_801B6F30__Q27Vehicle15VehicleBaseImplCFv` | g | `src/Game/TVehicleBase.cpp` |
| 0x801B6F54 | `SetCollider2__Q27Vehicle15VehicleBaseImplFQ25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>` | `fn_801B6F54__Q27Vehicle15VehicleBaseImplFQ25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>` | g | `src/Game/TVehicleBase.cpp` |
| 0x801B6F78 | `GetCollider2__Q27Vehicle15VehicleBaseImplCFv` | `fn_801B6F78__Q27Vehicle15VehicleBaseImplCFv` | g | `src/Game/TVehicleBase.cpp` |
| 0x801B878C | `CreateCar__Fi` | `fn_801B878C__Fi` | g | `src/Game/TVehicleCar.cpp` |
| 0x801B8878 | `FinalizeBike__Fv` | `fn_801B8878__Fv` | g | `src/Game/TVehicleCar.cpp` |
| 0x801B889C | `FinalizeArmedCar__Fv` | `fn_801B889C__Fv` | g | `src/Game/TVehicleCar.cpp` |
| 0x801B88C0 | `FinalizeOpenCar__Fv` | `fn_801B88C0__Fv` | g | `src/Game/TVehicleCar.cpp` |
| 0x801B88E4 | `FinalizeNormalCar__Fv` | `fn_801B88E4__Fv` | g | `src/Game/TVehicleCar.cpp` |
| 0x801B8A4C | `InitializeBike__Fv` | `fn_801B8A4C__Fv` | g | `src/Game/TVehicleCar.cpp` |
| 0x801B8A78 | `InitializeArmedCar__Fv` | `fn_801B8A78__Fv` | g | `src/Game/TVehicleCar.cpp` |
| 0x801B8AA4 | `InitializeOpenCar__Fv` | `fn_801B8AA4__Fv` | g | `src/Game/TVehicleCar.cpp` |
| 0x801B8AD0 | `InitializeNormalCar__Fv` | `fn_801B8AD0__Fv` | g | `src/Game/TVehicleCar.cpp` |
| 0x801B8AFC | `DestroyRow__Q27Vehicle11TVehicleCarFi` | `fn_801B8AFC__Q27Vehicle11TVehicleCarFi` | g | `include/Game/TVehicleCar.h`, `src/Game/TVehicleCar.cpp`, `src/Game/TVehicleCarMove.cpp` |
| 0x801B8C68 | `CreateRow__Q27Vehicle11TVehicleCarFi` | `fn_801B8C68__Q27Vehicle11TVehicleCarFi` | g | `include/Game/TVehicleCar.h`, `src/Game/TVehicleCar.cpp`, `src/Game/TVehicleCarMove.cpp` |
| 0x801B8CEC | `CreateRowPart__Q27Vehicle11TVehicleCarFii` | `fn_801B8CEC__Q27Vehicle11TVehicleCarFii` | g | `include/Game/TVehicleCar.h`, `src/Game/TVehicleCar.cpp` |
| 0x801B8E90 | `CreateParts__Q27Vehicle11TVehicleCarFv` | `fn_801B8E90__Q27Vehicle11TVehicleCarFv` | g | `include/Game/TVehicleCar.h`, `src/Game/TVehicleCar.cpp` |
| 0x801B9078 | `DestroyModel__Q27Vehicle11TVehicleCarFv` | `fn_801B9078__Q27Vehicle11TVehicleCarFv` | g | `include/Game/TVehicleCar.h`, `src/Game/TVehicleCar.cpp` |
| 0x801B982C | `GetFiles__23UnkCarResource_801B9950Fii` | `fn_801B982C__23UnkCarResource_801B9950Fii` | g | `include/Game/VehicleCarResource.h`, `src/Game/TVehicleCarMove.cpp`, `src/Game/VehicleCarResource.cpp` |
| 0x801B9BAC | `SweepWheel__Q27Vehicle15TVehicleCarMoveFP5Vec3fP5Vec3fPQ27Vehicle12TVehicleBaseP5Vec3fP5Vec3fPUlPC5Vec3ff` | `fn_801B9BAC__Q27Vehicle15TVehicleCarMoveFP5Vec3fP5Vec3fPQ27Vehicle12TVehicleBaseP5Vec3fP5Vec3fPUlPC5Vec3ff` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BA558 | `ToType__Q27Vehicle15TVehicleCarMoveFi` | `fn_801BA558__Q27Vehicle15TVehicleCarMoveFi` | g | `include/Game/TVehicleCarMove.h`, `src/Game/TVehicleCar.cpp`, `src/Game/TVehicleCarMove.cpp` |
| 0x801BA618 | `SetLamp__Q27Vehicle15TVehicleCarMoveCFb` | `fn_801BA618__Q27Vehicle15TVehicleCarMoveCFb` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BA770 | `UpdateWheelOffsets__Q27Vehicle15TVehicleCarMoveFv` | `fn_801BA770__Q27Vehicle15TVehicleCarMoveFv` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BA854 | `SetBodyCollider__Q27Vehicle15TVehicleCarMoveFiifff` | `fn_801BA854__Q27Vehicle15TVehicleCarMoveFiifff` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BB01C | `UpdateGround__Q27Vehicle15TVehicleCarMoveFv` | `fn_801BB01C__Q27Vehicle15TVehicleCarMoveFv` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BB3F0 | `UpdateStuck__Q27Vehicle15TVehicleCarMoveFf` | `fn_801BB3F0__Q27Vehicle15TVehicleCarMoveFf` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BB5F4 | `OnDamaged__Q27Vehicle15TVehicleCarMoveFRQ412SonicteamUSA6System10CharaColli19AttackCallbackParam` | `fn_801BB5F4__Q27Vehicle15TVehicleCarMoveFRQ412SonicteamUSA6System10CharaColli19AttackCallbackParam` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BB698 | `GetDamage__Q27Vehicle15TVehicleCarMoveCFv` | `fn_801BB698__Q27Vehicle15TVehicleCarMoveCFv` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BB750 | `UpdateSpring__Q27Vehicle15TVehicleCarMoveFv` | `fn_801BB750__Q27Vehicle15TVehicleCarMoveFv` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BBFB0 | `PushWheel__Q27Vehicle15TVehicleCarMoveFR18UnkSphere_80021C04R9CarVectorR18UnkSphere_80021C04` | `fn_801BBFB0__Q27Vehicle15TVehicleCarMoveFR18UnkSphere_80021C04R9CarVectorR18UnkSphere_80021C04` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BC0E0 | `MoveWheel__Q27Vehicle15TVehicleCarMoveFfRQ37Vehicle15TVehicleCarMove5WheelP5Vec3f` | `fn_801BC0E0__Q27Vehicle15TVehicleCarMoveFfRQ37Vehicle15TVehicleCarMove5WheelP5Vec3f` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BC224 | `UpdatePart__Q27Vehicle15TVehicleCarMoveFPv` | `fn_801BC224__Q27Vehicle15TVehicleCarMoveFPv` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BC284 | `CreateEffects__Q27Vehicle15TVehicleCarMoveFv` | `fn_801BC284__Q27Vehicle15TVehicleCarMoveFv` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BC3F8 | `CheckFall__Q27Vehicle15TVehicleCarMoveFv` | `fn_801BC3F8__Q27Vehicle15TVehicleCarMoveFv` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BCE58 | `GetSteerAngle__Q27Vehicle15TVehicleCarMoveFv` | `fn_801BCE58__Q27Vehicle15TVehicleCarMoveFv` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BCEF4 | `TurnWheel__Q27Vehicle15TVehicleCarMoveFfRQ37Vehicle15TVehicleCarMove5WheelRC5Vec3fRC5Vec3f` | `fn_801BCEF4__Q27Vehicle15TVehicleCarMoveFfRQ37Vehicle15TVehicleCarMove5WheelRC5Vec3fRC5Vec3f` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BD0C8 | `SlideWheel__Q27Vehicle15TVehicleCarMoveFfRQ37Vehicle15TVehicleCarMove5WheelRC5Vec3fRC5Vec3f` | `fn_801BD0C8__Q27Vehicle15TVehicleCarMoveFfRQ37Vehicle15TVehicleCarMove5WheelRC5Vec3fRC5Vec3f` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BD2F4 | `GetForce__Q27Vehicle15TVehicleCarMoveFRQ37Vehicle15TVehicleCarMove5WheelPC6Mtx34f` | `fn_801BD2F4__Q27Vehicle15TVehicleCarMoveFRQ37Vehicle15TVehicleCarMove5WheelPC6Mtx34f` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BD55C | `UpdateBoost__Q27Vehicle15TVehicleCarMoveFf` | `fn_801BD55C__Q27Vehicle15TVehicleCarMoveFf` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BD800 | `ReadInput__Q27Vehicle15TVehicleCarMoveFf` | `fn_801BD800__Q27Vehicle15TVehicleCarMoveFf` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BE730 | `RotateY__FP7RwFramefi` | `fn_801BE730__FP7RwFramefi` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BE7B0 | `RotateX__FP7RwFramefi` | `fn_801BE7B0__FP7RwFramefi` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BE830 | `RotateZ__FP7RwFramefi` | `fn_801BE830__FP7RwFramefi` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801BEE58 | `SetCamera__Q27Vehicle15TVehicleCarMoveFii` | `fn_801BEE58__Q27Vehicle15TVehicleCarMoveFii` | g | `include/Game/TVehicleCarMove.h`, `src/Game/TVehicleCar.cpp`, `src/Game/TVehicleCarMove.cpp` |
| 0x801BF4E8 | `ReleaseAttack__Q27Vehicle15TVehicleCarMoveFv` | `fn_801BF4E8__Q27Vehicle15TVehicleCarMoveFv` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x801C21D8 | `Frame__25UnkGeneralCamera_801C4594Ff` | `fn_801C21D8__25UnkGeneralCamera_801C4594Ff` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C2510 | `ScreenOffset__25UnkGeneralCamera_801C4594Ff` | `fn_801C2510__25UnkGeneralCamera_801C4594Ff` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C2BE8 | `Measure__25UnkGeneralCamera_801C4594Fv` | `fn_801C2BE8__25UnkGeneralCamera_801C4594Fv` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C2C24 | `Recover__25UnkGeneralCamera_801C4594Ff` | `fn_801C2C24__25UnkGeneralCamera_801C4594Ff` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C2DC8 | `TurnSight__25UnkGeneralCamera_801C4594Ff` | `fn_801C2DC8__25UnkGeneralCamera_801C4594Ff` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C3314 | `TurnAround__25UnkGeneralCamera_801C4594Ff` | `fn_801C3314__25UnkGeneralCamera_801C4594Ff` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C33CC | `TurnBehind__25UnkGeneralCamera_801C4594Fv` | `fn_801C33CC__25UnkGeneralCamera_801C4594Fv` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C3534 | `MoveBehind__25UnkGeneralCamera_801C4594FfPC5Vec3fPC5Vec3f` | `fn_801C3534__25UnkGeneralCamera_801C4594FfPC5Vec3fPC5Vec3f` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C36FC | `StickEye__25UnkGeneralCamera_801C4594FfP5Vec3f` | `fn_801C36FC__25UnkGeneralCamera_801C4594FfP5Vec3f` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C3AFC | `FollowEye__25UnkGeneralCamera_801C4594FfP5Vec3fPC5Vec3fPC5Vec3f` | `fn_801C3AFC__25UnkGeneralCamera_801C4594FfP5Vec3fPC5Vec3fPC5Vec3f` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C4070 | `SetUp__25UnkGeneralCamera_801C4594Fv` | `fn_801C4070__25UnkGeneralCamera_801C4594Fv` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C409C | `CheckUp__25UnkGeneralCamera_801C4594Fv` | `fn_801C409C__25UnkGeneralCamera_801C4594Fv` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C40EC | `UpdateLookAt__25UnkGeneralCamera_801C4594Fv` | `fn_801C40EC__25UnkGeneralCamera_801C4594Fv` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C424C | `ReadStick__25UnkGeneralCamera_801C4594Fv` | `fn_801C424C__25UnkGeneralCamera_801C4594Fv` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C4304 | `ResetFree__25UnkGeneralCamera_801C4594Fv` | `fn_801C4304__25UnkGeneralCamera_801C4594Fv` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C4758 | `IsOnScreen__FPC23UnkCameraState_8000AA70PC5Vec3fPC5Vec2fi` | `fn_801C4758__FPC23UnkCameraState_8000AA70PC5Vec3fPC5Vec2fi` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C47F4 | `StickRate__Ffffff` | `fn_801C47F4__Ffffff` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C48D8 | `PlaneNormal__FP5Vec3fPC5Vec3fPC5Vec3f` | `fn_801C48D8__FP5Vec3fPC5Vec3fPC5Vec3f` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C4928 | `LimitEye__FP5Vec3fPC5Vec3fPC5Vec3f` | `fn_801C4928__FP5Vec3fPC5Vec3fPC5Vec3f` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C49E8 | `MoveEye__FP5Vec3fPC5Vec3fPC5Vec3fff` | `fn_801C49E8__FP5Vec3fPC5Vec3fPC5Vec3fff` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C4AA4 | `SplitOffsetAcross__FPfPfP5Vec3fPC5Vec3fPC5Vec3fPC5Vec3f` | `fn_801C4AA4__FPfPfP5Vec3fPC5Vec3fPC5Vec3fPC5Vec3f` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C4B18 | `SplitOffset__FPfPfPC5Vec3fPC5Vec3fPC5Vec3f` | `fn_801C4B18__FPfPfPC5Vec3fPC5Vec3fPC5Vec3f` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x801C562C | `MoveFree__Q29PJSCamera20CameraModeSetCamEditFv` | `fn_801C562C__Q29PJSCamera20CameraModeSetCamEditFv` | g | `include/Game/CameraModeSetCamEdit.h`, `src/Game/CameraModeSetCamEdit.cpp` |
| 0x801C593C | `MoveEdit__Q29PJSCamera20CameraModeSetCamEditFv` | `fn_801C593C__Q29PJSCamera20CameraModeSetCamEditFv` | g | `include/Game/CameraModeSetCamEdit.h`, `src/Game/CameraModeSetCamEdit.cpp` |
| 0x801C8D64 | `GetBlend__27UnkStageCameraSlot_801C9200CFv` | `fn_801C8D64__27UnkStageCameraSlot_801C9200CFv` | g | `src/Game/PlayerMotion.cpp`, `src/Game/StageCameraManager.cpp` |
| 0x801C8D94 | `GetBlendKind__27UnkStageCameraSlot_801C9200CFv` | `fn_801C8D94__27UnkStageCameraSlot_801C9200CFv` | g | `src/Game/StageCameraManager.cpp` |
| 0x801C8E14 | `SetDefault__27UnkStageCameraSlot_801C9200FRCQ25boost54shared_ptr<Q412SonicteamUSA6System6Camera10CameraMode>iPC23UnkCameraBlend_8000B2C0Ul` | `fn_801C8E14__27UnkStageCameraSlot_801C9200FRCQ25boost54shared_ptr<Q412SonicteamUSA6System6Camera10CameraMode>iPC23UnkCameraBlend_8000B2C0Ul` | g | `src/Game/StageCameraManager.cpp` |
| 0x801C8E9C | `ReleaseExternal__27UnkStageCameraSlot_801C9200FQ25boost54shared_ptr<Q412SonicteamUSA6System6Camera10CameraMode>` | `fn_801C8E9C__27UnkStageCameraSlot_801C9200FQ25boost54shared_ptr<Q412SonicteamUSA6System6Camera10CameraMode>` | g | `src/Game/StageCameraManager.cpp` |
| 0x801C8F54 | `ReleaseArea__27UnkStageCameraSlot_801C9200Fv` | `fn_801C8F54__27UnkStageCameraSlot_801C9200Fv` | g | `src/Game/StageCameraManager.cpp` |
| 0x801C9018 | `SetExternal__27UnkStageCameraSlot_801C9200FQ25boost54shared_ptr<Q412SonicteamUSA6System6Camera10CameraMode>iPC23UnkCameraBlend_8000B2C0Uli` | `fn_801C9018__27UnkStageCameraSlot_801C9200FQ25boost54shared_ptr<Q412SonicteamUSA6System6Camera10CameraMode>iPC23UnkCameraBlend_8000B2C0Uli` | g | `src/Game/StageCameraManager.cpp` |
| 0x801C9110 | `SetArea__27UnkStageCameraSlot_801C9200FPC13SetCameraDatai` | `fn_801C9110__27UnkStageCameraSlot_801C9200FPC13SetCameraDatai` | g | `src/Game/EggLastMechArea.cpp`, `src/Game/StageCameraManager.cpp` |
| 0x801C98D8 | `ClearAreas__23UnkStageCamera_801CBB30Fv` | `fn_801C98D8__23UnkStageCamera_801CBB30Fv` | g | `src/Game/StageCameraManager.cpp` |
| 0x801C9B00 | `SetupAreas__23UnkStageCamera_801CBB30Fv` | `fn_801C9B00__23UnkStageCamera_801CBB30Fv` | g | `src/Game/StageCameraManager.cpp` |
| 0x801C9D14 | `GetNum__20SetCameraDataManagerFv` | `fn_801C9D14__20SetCameraDataManagerFv` | g | `include/Game/SetCameraData.h`, `src/Game/StageCameraManager.cpp` |
| 0x801C9D38 | `FindOrderArea__23UnkStageCamera_801CBB30FQ25boost21shared_ptr<8CharInfo>ib` | `fn_801C9D38__23UnkStageCamera_801CBB30FQ25boost21shared_ptr<8CharInfo>ib` | g | `src/Game/StageCameraManager.cpp` |
| 0x801C9DF0 | `FindPriorityArea__23UnkStageCamera_801CBB30FQ25boost21shared_ptr<8CharInfo>ib` | `fn_801C9DF0__23UnkStageCamera_801CBB30FQ25boost21shared_ptr<8CharInfo>ib` | g | `src/Game/StageCameraManager.cpp` |
| 0x801CA918 | `SelectArea__23UnkStageCamera_801CBB30FQ25boost21shared_ptr<8CharInfo>ibPQ29PJSCamera21ExternalCameraRequest` | `fn_801CA918__23UnkStageCamera_801CBB30FQ25boost21shared_ptr<8CharInfo>ibPQ29PJSCamera21ExternalCameraRequest` | g | `src/Game/StageCameraManager.cpp` |
| 0x801CA9D8 | `UpdateHandleTime__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | `fn_801CA9D8__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | g | `src/Game/StageCameraManager.cpp` |
| 0x801CABEC | `UpdateHandle__23UnkStageCamera_801CBB30Fv` | `fn_801CABEC__23UnkStageCamera_801CBB30Fv` | g | `src/Game/StageCameraManager.cpp` |
| 0x801CB028 | `UpdateArea__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | `fn_801CB028__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | g | `src/Game/StageCameraManager.cpp` |
| 0x801CB174 | `UpdateDefault__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | `fn_801CB174__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | g | `src/Game/StageCameraManager.cpp` |
| 0x801CB330 | `UpdateExternal__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | `fn_801CB330__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | g | `src/Game/StageCameraManager.cpp` |
| 0x801CB394 | `UpdateNone__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | `fn_801CB394__23UnkStageCamera_801CBB30FfQ25boost21shared_ptr<8CharInfo>` | g | `src/Game/StageCameraManager.cpp` |
| 0x801CB408 | `CheckInput__23UnkStageCamera_801CBB30Fv` | `fn_801CB408__23UnkStageCamera_801CBB30Fv` | g | `src/Game/StageCameraManager.cpp` |
| 0x801CE644 | `GetStageCamera__25UnkCameraManager_80099954Fi` | `fn_801CE644__25UnkCameraManager_80099954Fi` | g | `include/Game/StageCameraList.h`, `src/Game/StageCameraList.cpp` |
| 0x801CE838 | `DisableCameraUnit__FP25UnkCameraManager_80009548i` | `fn_801CE838__FP25UnkCameraManager_80009548i` | g | `src/Game/StageCameraList.cpp` |
| 0x801CF04C | `ResetStageCamera__25UnkCameraManager_80099954Fi` | `fn_801CF04C__25UnkCameraManager_80099954Fi` | g | `include/Game/StageCameraList.h`, `src/Game/PlayerCommands.cpp`, `src/Game/StageCameraList.cpp` |
| 0x801CFEEC | `StopTimer__Fi` | `fn_801CFEEC__Fi` | g | `src/Game/CameraRender.cpp` |
| 0x801CFFDC | `StartTimer__Fi` | `fn_801CFFDC__Fi` | g | `include/Game/GadgetCharCollision.h`, `src/Game/CameraRender.cpp`, `src/Game/Helicopter.cpp` |
| 0x801D03FC | `CreateTarget__Q29PJSCamera16PJSCameraFactoryFv` | `fn_801D03FC__Q29PJSCamera16PJSCameraFactoryFv` | g | `include/Game/CameraManagerUnit.h`, `include/Game/PJSCameraFactory.h`, `src/Game/CameraManagerUnit.cpp`, `src/Game/PJSCameraFactory.cpp` |
| 0x801D3174 | `GetCard__Fv` | `fn_801D3174__Fv` | g | `src/Game/Advertise.cpp` |
| 0x801D3CFC | `GetLoopSounds__Fv` | `fn_801D3CFC__Fv` | g | `src/Game/AudioLoopManagerTask.cpp` |
| 0x801D5288 | `ApplyFlags__17UnkSound_80053164FP24UnkSoundChannel_801D98FCRUs` | `fn_801D5288__17UnkSound_80053164FP24UnkSoundChannel_801D98FCRUs` | g | `include/Game/SoundManager.h`, `src/Game/AudioManagerTask.cpp` |
| 0x801D5678 | `FindFreeChannel__17UnkSound_80053164FP17UnkSoundBankEntryUc` | `fn_801D5678__17UnkSound_80053164FP17UnkSoundBankEntryUc` | g | `include/Game/SoundManager.h`, `src/Game/AudioManagerTask.cpp` |
| 0x801D5A64 | `FindChannel__17UnkSound_80053164FUsPv` | `fn_801D5A64__17UnkSound_80053164FUsPv` | g | `include/Game/SoundManager.h`, `src/Game/AudioManagerTask.cpp` |
| 0x801D5B74 | `AllocChannel__17UnkSound_80053164FiUcPv` | `fn_801D5B74__17UnkSound_80053164FiUcPv` | g | `include/Game/SoundManager.h`, `src/Game/AudioManagerTask.cpp` |
| 0x801D5ED0 | `UpdateChannels__17UnkSound_80053164Fv` | `fn_801D5ED0__17UnkSound_80053164Fv` | g | `include/Game/SoundManager.h`, `src/Game/AudioManagerTask.cpp` |
| 0x801D6644 | `LoadBanks__17UnkSound_80053164Fv` | `fn_801D6644__17UnkSound_80053164Fv` | g | `include/Game/SoundManager.h`, `src/Game/AudioManagerTask.cpp`, `src/Game/GameSystem.cpp` |
| 0x801D6A4C | `DeleteLoop__FP19UnkBgmLoop_801D6914` | `fn_801D6A4C__FP19UnkBgmLoop_801D6914` | g | `src/Game/TObjBGM.cpp` |
| 0x801D7194 | `SetName__7TObjBGMFPCc` | `fn_801D7194__7TObjBGMFPCc` | g | `src/Game/TObjBGM.cpp` |
| 0x801D8498 | `GetGroup__21UnkSoundBank_801D8890Fi` | `fn_801D8498__21UnkSoundBank_801D8890Fi` | g | `include/Game/SoundManager.h`, `src/Game/AudioDataBank.cpp` |
| 0x801D9F3C | `Send__30UnkCharCommandManager_8009978CFP11CharCommandQ25boost29shared_ptr<15CharCommandUnit>UcUc` | `fn_801D9F3C__30UnkCharCommandManager_8009978CFP11CharCommandQ25boost29shared_ptr<15CharCommandUnit>UcUc` | g | `src/Game/CharCommand.cpp`, `src/Game/CharCommandManagerTask.cpp` |
| 0x801DA204 | `Dispatch__30UnkCharCommandManager_8009978CFf` | `fn_801DA204__30UnkCharCommandManager_8009978CFf` | g | `src/Game/CharCommandManagerTask.cpp` |
| 0x801DCAF4 | `IsFree__21UnkCharEntry_801DD004CFv` | `fn_801DCAF4__21UnkCharEntry_801DD004CFv` | g | `src/Game/CommonBomb.cpp` |
| 0x801DCC28 | `FindFree__23UnkCharManager_800DDF20FP21UnkCharEntry_801DD004i` | `fn_801DCC28__23UnkCharManager_800DDF20FP21UnkCharEntry_801DD004i` | g | `src/Game/CommonBomb.cpp` |
| 0x801DED34 | `OptArea__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DED34__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DEE34 | `OptRegion__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DEE34__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DEF34 | `OptMipmapK__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DEF34__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DEFC0 | `OptCheckSize__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DEFC0__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF030 | `OptMissionCountHard__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF030__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF058 | `OptMissionCountD__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF058__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF080 | `OptMissionCountN__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF080__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF0A8 | `OptMissionCountH__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF0A8__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF0D0 | `SetMissionCount__17TGameDefaultParamFii` | `fn_801DF0D0__17TGameDefaultParamFii` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF1E8 | `OptStart2P__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF1E8__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF2A4 | `OptGoalEventPosX__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF2A4__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF360 | `OptGoalEventPosD__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF360__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF388 | `OptGoalEventPosN__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF388__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF3B0 | `OptGoalEventPosH__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF3B0__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF3D8 | `SetGoalEventPos__17TGameDefaultParamFii` | `fn_801DF3D8__17TGameDefaultParamFii` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF4A0 | `OptRankD__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF4A0__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF4C8 | `OptRankN__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF4C8__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF4F0 | `OptRankH__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF4F0__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF518 | `SetRank__17TGameDefaultParamFii` | `fn_801DF518__17TGameDefaultParamFii` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF5A8 | `OptSpeech__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF5A8__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF6F8 | `OptLanguage__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF6F8__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF898 | `OptStartDemo__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF898__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF914 | `OptStartSpd__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF914__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF9DC | `OptLogReport__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF9DC__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DF9E0 | `OptLogFile__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DF9E0__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DFA44 | `OptHeapInfo__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DFA44__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DFAA8 | `OptPreDvdList__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DFAA8__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DFB0C | `OptPlayer__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DFB0C__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DFC28 | `OptDebugWho__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DFC28__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DFC2C | `OptRom__17TGameDefaultParamFP17TGameDefaultParam` | `fn_801DFC2C__17TGameDefaultParamFP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DFDEC | `GetInts__17TGameDefaultParamFPii` | `fn_801DFDEC__17TGameDefaultParamFPii` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DFE78 | `ParseInt__17TGameDefaultParamFPiPc` | `fn_801DFE78__17TGameDefaultParamFPiPc` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801DFFB4 | `ParseLine__17TGameDefaultParamFv` | `fn_801DFFB4__17TGameDefaultParamFv` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801E0168 | `CallHandler__FR24TGameDefaultParamHandlerRP17TGameDefaultParam` | `fn_801E0168__FR24TGameDefaultParamHandlerRP17TGameDefaultParam` | g | `src/Game/TGameDefaultParam.cpp` |
| 0x801E2C0C | `DeleteLineTarget__FP10LineTarget` | `fn_801E2C0C__FP10LineTarget` | g | `src/Game/LineTarget.cpp` |
| 0x801E4210 | `CallGrabCallback__FRCQ214PickupCharInfo12GrabCallbackRQ214PickupCharInfo19SetGrabPositionArgs` | `fn_801E4210__FRCQ214PickupCharInfo12GrabCallbackRQ214PickupCharInfo19SetGrabPositionArgs` | g | `src/Game/PickupCharInfo.cpp` |
| 0x801E423C | `IsGrabCallbackEmpty__FRCQ214PickupCharInfo12GrabCallback` | `fn_801E423C__FRCQ214PickupCharInfo12GrabCallback` | g | `src/Game/PickupCharInfo.cpp` |
| 0x801E45A4 | `Split__16UnkTime_801E46E4Ff` | `fn_801E45A4__16UnkTime_801E46E4Ff` | g | `src/Game/GoalAction.cpp`, `src/Game/TGiScoreDisplay.cpp`, `src/Game/UnkSaveData_800BB74C.cpp`, `src/Game/UnkTime_801E46E4.cpp` |
| 0x801E7370 | `DeleteTarget__FP6Target` | `fn_801E7370__FP6Target` | g | `src/Game/GiMissionTarget.cpp`, `src/Game/Target.cpp` |
| 0x801E7410 | `Position__6TargetFv` | `fn_801E7410__6TargetFv` | g | `include/Game/AdvStaffRoll.h`, `include/Game/Target.h`, `src/Game/AdvStaffRollMovie.cpp`, `src/Game/AdvStaffRollText.cpp` +2 more |
| 0x801E784C | `DrawTarget__FQ25boost17weak_ptr<6Target>` | `fn_801E784C__FQ25boost17weak_ptr<6Target>` | g | `src/Game/TargetManageTask.cpp` |
| 0x801E8C74 | `IsOwnedBy__FPCQ25boost17weak_ptr<6Target>RCQ25boost21shared_ptr<8CharInfo>` | `fn_801E8C74__FPCQ25boost17weak_ptr<6Target>RCQ25boost21shared_ptr<8CharInfo>` | g | `src/Game/TargetManageTask.cpp` |
| 0x801E8D5C | `IsTarget__FPCQ25boost17weak_ptr<6Target>RCQ25boost17weak_ptr<6Target>` | `fn_801E8D5C__FPCQ25boost17weak_ptr<6Target>RCQ25boost17weak_ptr<6Target>` | g | `src/Game/TargetManageTask.cpp` |
| 0x801E8DE0 | `IsOutsideCone__FPCQ25boost17weak_ptr<6Target>RC7Vector3RC7Vector3f` | `fn_801E8DE0__FPCQ25boost17weak_ptr<6Target>RC7Vector3RC7Vector3f` | g | `src/Game/TargetManageTask.cpp` |
| 0x801E8E94 | `IsNotOfKind__FPCQ25boost17weak_ptr<6Target>i` | `fn_801E8E94__FPCQ25boost17weak_ptr<6Target>i` | g | `src/Game/TargetManageTask.cpp` |
| 0x801E8F5C | `LacksFlags__FPCQ25boost17weak_ptr<6Target>Ul` | `fn_801E8F5C__FPCQ25boost17weak_ptr<6Target>Ul` | g | `src/Game/TargetManageTask.cpp` |
| 0x801E8FBC | `HasFlags__FPCQ25boost17weak_ptr<6Target>Ul` | `fn_801E8FBC__FPCQ25boost17weak_ptr<6Target>Ul` | g | `src/Game/TargetManageTask.cpp` |
| 0x801E9120 | `IsBeyond__FPCQ25boost17weak_ptr<6Target>f` | `fn_801E9120__FPCQ25boost17weak_ptr<6Target>f` | g | `src/Game/TargetManageTask.cpp`, `src/Game/Vine.cpp` |
| 0x801E9188 | `IsInactive__FPCQ25boost17weak_ptr<6Target>` | `fn_801E9188__FPCQ25boost17weak_ptr<6Target>` | g | `src/Game/TargetManageTask.cpp` |
| 0x801E91D8 | `StoreDistance__FPCQ25boost17weak_ptr<6Target>RC7Vector3` | `fn_801E91D8__FPCQ25boost17weak_ptr<6Target>RC7Vector3` | g | `src/Game/TargetManageTask.cpp` |
| 0x801EB194 | `InitGameLayers__22UnkTaskLayers_801EB424Fv` | `fn_801EB194__22UnkTaskLayers_801EB424Fv` | g | `src/Game/UnkTaskLayers_801EB424.cpp` |
| 0x801EB22C | `InitSystemLayers__22UnkTaskLayers_801EB424Fv` | `fn_801EB22C__22UnkTaskLayers_801EB424Fv` | g | `src/Game/UnkTaskLayers_801EB424.cpp` |
| 0x801ED890 | `GetLight__27UnkLightColliState_801E6500FQ25boost19weak_ptr<8CharInfo>` | `fn_801ED890__27UnkLightColliState_801E6500FQ25boost19weak_ptr<8CharInfo>` | g | `include/Game/LightColliState.h`, `include/Game/UnkRenderer_800289B0.h`, `src/Game/LightColli.cpp`, `src/Game/UnkSnnAnim_80048A44.cpp` |
| 0x801EDA0C | `GetDefaultLight__27UnkLightColliState_801E6500FQ25boost19weak_ptr<8CharInfo>` | `fn_801EDA0C__27UnkLightColliState_801E6500FQ25boost19weak_ptr<8CharInfo>` | g | `include/Game/LightColliState.h`, `src/Game/LightColli.cpp` |
| 0x801EDA60 | `SetDefaultLight__27UnkLightColliState_801E6500FQ25boost19weak_ptr<8CharInfo>i` | `fn_801EDA60__27UnkLightColliState_801E6500FQ25boost19weak_ptr<8CharInfo>i` | g | `include/Game/LightColliState.h`, `src/Game/LightColli.cpp` |
| 0x801F1E88 | `Shift__22UnkAudioState_801F1E24Fv` | `fn_801F1E88__22UnkAudioState_801F1E24Fv` | g | `include/Game/IAudio.h`, `src/Game/AudioGCN.cpp` |
| 0x801F34EC | `UpdateGoal__Q231@unnamed@NpcControlFlyType_cpp@10NpcFlyTypeFv` | `fn_801F34EC__Q231@unnamed@NpcControlFlyType_cpp@10NpcFlyTypeFv` | g | `src/Game/NpcControlFlyType.cpp` |
| 0x801F4614 | `UpdateFrameScales__15ElecCoreProgramFv` | `fn_801F4614__15ElecCoreProgramFv` | g | `src/Game/ElecCoreProgram.cpp` |
| 0x801F493C | `UpdateRings__15ElecCoreProgramFf` | `fn_801F493C__15ElecCoreProgramFf` | g | `src/Game/ElecCoreProgram.cpp` |
| 0x801F4E60 | `UpdateBreak__15ElecCoreProgramFf` | `fn_801F4E60__15ElecCoreProgramFf` | g | `src/Game/ElecCoreProgram.cpp` |
| 0x801F6488 | `BKBatteryEffect__FPC5Vec3f` | `fn_801F6488__FPC5Vec3f` | g | `src/Game/GunBattery.cpp` |
| 0x801F653C | `GunBatteryEffect__FPC5Vec3f` | `fn_801F653C__FPC5Vec3f` | g | `src/Game/GunBattery.cpp` |
| 0x801F6BDC | `UpdateFrameScale__12ElecFireWallFv` | `fn_801F6BDC__12ElecFireWallFv` | g | `src/Game/ElecFireWall.cpp` |
| 0x801F8040 | `GetCirclePoint__FPfPfff` | `fn_801F8040__FPfPfff` | g | `src/Game/EggMecaCtrlUnit.cpp`, `src/Game/EggMecaModeCtrlUnit.cpp`, `src/Game/ElecCircuitEntrance.cpp`, `src/Game/ElecFan.cpp` |
| 0x801FB7E4 | `InsertN__40UnkHintListBase<21UnkHintEntry_801FB180>FP21UnkHintEntry_801FB180UlRC21UnkHintEntry_801FB180` | `fn_801FB7E4__40UnkHintListBase<21UnkHintEntry_801FB180>FP21UnkHintEntry_801FB180UlRC21UnkHintEntry_801FB180` | g | `include/Game/UnkHintManager.h` |
| 0x801FBB14 | `Swap__40UnkHintListBase<21UnkHintEntry_801FB180>FR40UnkHintListBase<21UnkHintEntry_801FB180>` | `fn_801FBB14__40UnkHintListBase<21UnkHintEntry_801FB180>FR40UnkHintListBase<21UnkHintEntry_801FB180>` | g | `include/Game/UnkHintManager.h` |
| 0x801FCBC0 | `IsEventReady__Q36Player8Behavior9FirstMeetFv` | `fn_801FCBC0__Q36Player8Behavior9FirstMeetFv` | g | `src/Game/PlayerBehaviorFirstMeet.cpp` |
| 0x801FCFD4 | `DestroyPart__Q36Player3Npc9NpcMotionFP24UnkClumpUpdater_80015A7C` | `fn_801FCFD4__Q36Player3Npc9NpcMotionFP24UnkClumpUpdater_80015A7C` | g | `include/Game/NpcMotion.h`, `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcDoomsEyeMotion.cpp` +10 more |
| 0x801FD130 | `MoveByRoot__Q36Player3Npc9NpcMotionFRC5Vec3f` | `fn_801FD130__Q36Player3Npc9NpcMotionFRC5Vec3f` | g | `include/Game/NpcMotion.h`, `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcDoomsEyeMotion.cpp` +10 more |
| 0x801FD1C4 | `PlaceOnNpc__Q36Player3Npc9NpcMotionFRC5Vec3f` | `fn_801FD1C4__Q36Player3Npc9NpcMotionFRC5Vec3f` | g | `include/Game/NpcMotion.h`, `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcDoomsEyeMotion.cpp` +10 more |
| 0x801FE09C | `UpdateWindow__20TGiCommandWindowImplFPQ34Chao3CSD8CProjectP22UnkPlayerInfo_80178B5CP15TGiCommandState` | `fn_801FE09C__20TGiCommandWindowImplFPQ34Chao3CSD8CProjectP22UnkPlayerInfo_80178B5CP15TGiCommandState` | g | `src/Game/TGiCommandWindow.cpp` |
| 0x801FE72C | `GetCarCommand__20TGiCommandWindowImplFP22UnkPlayerInfo_80178B5C` | `fn_801FE72C__20TGiCommandWindowImplFP22UnkPlayerInfo_80178B5C` | g | `src/Game/TGiCommandWindow.cpp` |
| 0x801FE84C | `GetWeaponCommand__20TGiCommandWindowImplFP22UnkPlayerInfo_80178B5C` | `fn_801FE84C__20TGiCommandWindowImplFP22UnkPlayerInfo_80178B5C` | g | `src/Game/TGiCommandWindow.cpp` |
| 0x801FECE8 | `InitProject__20TGiCommandWindowImplFPQ34Chao3CSD8CProject` | `fn_801FECE8__20TGiCommandWindowImplFPQ34Chao3CSD8CProject` | g | `src/Game/TGiCommandWindow.cpp` |
| 0x8020114C | `UpdateTime__19TGiScoreDisplayImplFQ25boost30shared_ptr<16TGiNumberDisplay>16UnkTime_801E46E4` | `fn_8020114C__19TGiScoreDisplayImplFQ25boost30shared_ptr<16TGiNumberDisplay>16UnkTime_801E46E4` | g | `src/Game/TGiScoreDisplay.cpp` |
| 0x802026EC | `ComputeTotal__10ResultTaskFv` | `fn_802026EC__10ResultTaskFv` | g | `src/Game/ResultTask.cpp` |
| 0x802028D0 | `ShowRank__10ResultTaskFv` | `fn_802028D0__10ResultTaskFv` | g | `src/Game/ResultTask.cpp` |
| 0x80204D00 | `SaveResult__Q211StageAction10GoalActionFv` | `fn_80204D00__Q211StageAction10GoalActionFv` | g | `include/Game/StageAction.h`, `src/Game/GoalAction.cpp` |
| 0x80206AD4 | `GetTurn__Q26Player16PlayerTargetBaseFv` | `fn_80206AD4__Q26Player16PlayerTargetBaseFv` | g | `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerShadowTarget.cpp`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerTargetBase.cpp` |
| 0x8020AAD0 | `CreatePickup__13ThrowBombImplFv` | `fn_8020AAD0__13ThrowBombImplFv` | g | `src/Game/ThrowBomb.cpp` |
| 0x8020B37C | `TickTimer__13ThrowBombImplFf` | `fn_8020B37C__13ThrowBombImplFf` | g | `src/Game/ThrowBomb.cpp` |
| 0x8020BA20 | `GetGravity__13ThrowBombImplFv` | `fn_8020BA20__13ThrowBombImplFv` | g | `src/Game/ThrowBomb.cpp` |
| 0x8020C0A0 | `StartHitTest__13ThrowBombImplFv` | `fn_8020C0A0__13ThrowBombImplFv` | g | `src/Game/ThrowBomb.cpp` |
| 0x8020C11C | `RandomSpin__13ThrowBombImplFv` | `fn_8020C11C__13ThrowBombImplFv` | g | `src/Game/ThrowBomb.cpp` |
| 0x8020CBFC | `HitFilter__13ThrowBombImplFP30UnkCollisionCandidate_80021934` | `fn_8020CBFC__13ThrowBombImplFP30UnkCollisionCandidate_80021934` | g | `src/Game/ThrowBomb.cpp` |
| 0x8020E6D0 | `UpdateLeave__Q27Vehicle15WalkerModelImplFf` | `fn_8020E6D0__Q27Vehicle15WalkerModelImplFf` | g | `src/Game/WalkerModel.cpp` |
| 0x8020ED30 | `UpdateStop__Q27Vehicle15WalkerModelImplFf` | `fn_8020ED30__Q27Vehicle15WalkerModelImplFf` | g | `src/Game/WalkerModel.cpp` |
| 0x8020EDDC | `UpdateWalk__Q27Vehicle15WalkerModelImplFf` | `fn_8020EDDC__Q27Vehicle15WalkerModelImplFf` | g | `src/Game/WalkerModel.cpp` |
| 0x8021BD74 | `Roll__8ElecCubeFf` | `fn_8021BD74__8ElecCubeFf` | g | `src/Game/ElecCube.cpp` |
| 0x8021FE5C | `AcceptObstacle__FP30UnkCollisionCandidate_80021934` | `fn_8021FE5C__FP30UnkCollisionCandidate_80021934` | g | `src/Game/MeteorsHolder.cpp` |
| 0x80220178 | `CreateLaser4__FRCQ26Weapon8ShotInfo` | `fn_80220178__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletLaser.cpp` |
| 0x802201BC | `CreateLaser3__FRCQ26Weapon8ShotInfo` | `fn_802201BC__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletLaser.cpp` |
| 0x80220200 | `CreateLaser2__FRCQ26Weapon8ShotInfo` | `fn_80220200__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletLaser.cpp` |
| 0x80220244 | `CreateLaser1__FRCQ26Weapon8ShotInfo` | `fn_80220244__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletLaser.cpp` |
| 0x80220288 | `CreateLaser0__FRCQ26Weapon8ShotInfo` | `fn_80220288__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletLaser.cpp` |
| 0x80221C20 | `PushOutOfGround__FP5Vec3fP5Vec3fPC5Vec3f` | `fn_80221C20__FP5Vec3fP5Vec3fPC5Vec3f` | g | `src/Game/ScatteringWeapon.cpp` |
| 0x80221D94 | `DotProduct__FRC5Vec3fRC5Vec3f` | `fn_80221D94__FRC5Vec3fRC5Vec3f` | g | `include/Game/VectorDot.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/ScatteringWeapon.cpp` |
| 0x80221DB4 | `AcceptGround__FP25UnkLineCandidate_80021FE4` | `fn_80221DB4__FP25UnkLineCandidate_80021FE4` | g | `src/Game/ScatteringWeapon.cpp` |
| 0x80221DD0 | `Drop__Q230@unnamed@ScatteringWeapon_cpp@4ImplFv` | `fn_80221DD0__Q230@unnamed@ScatteringWeapon_cpp@4ImplFv` | g | `src/Game/GunBeetle.cpp`, `src/Game/ScatteringWeapon.cpp` |
| 0x80225E14 | `PlayReleaseEffect__Q26Weapon9VacuumPodFv` | `fn_80225E14__Q26Weapon9VacuumPodFv` | g | `src/Game/WeaponVacuumPod.cpp` |
| 0x8022BCB0 | `UpdateFooting__Q210PopFooting13SetPopFootingFv` | `fn_8022BCB0__Q210PopFooting13SetPopFootingFv` | g | `src/Game/PopFooting.cpp` |
| 0x8022C4F8 | `FindSound__Q213SecurityLaser16SetSecurityLaserFv` | `fn_8022C4F8__Q213SecurityLaser16SetSecurityLaserFv` | g | `src/Game/SecurityLaser.cpp` |
| 0x8022D864 | `IsNotSelf__13SecurityLaserFP21UnkCollision_80021E24` | `fn_8022D864__13SecurityLaserFP21UnkCollision_80021E24` | g | `src/Game/SecurityLaser.cpp` |
| 0x8022DB34 | `SetDamageStage__Q213SuperComputer16SetSuperComputerFi` | `fn_8022DB34__Q213SuperComputer16SetSuperComputerFi` | g | `src/Game/SuperComputer.cpp` |
| 0x8022F7BC | `ProcessEvents__Q218UnkMotion_8022F0584ImplFP14_stMtnPlayWork` | `fn_8022F7BC__Q218UnkMotion_8022F0584ImplFP14_stMtnPlayWork` | g | `src/Game/UnkMotion_8022F058.cpp` |
| 0x8022F9CC | `UpdateRider__Q218UnkMotion_8022F0584ImplFv` | `fn_8022F9CC__Q218UnkMotion_8022F0584ImplFv` | g | `src/Game/UnkMotion_8022F058.cpp` |
| 0x8023800C | `GetProgress__12VacuumObjectFv` | `fn_8023800C__12VacuumObjectFv` | g | `include/Game/VacuumObject.h`, `src/Game/Balloon.cpp`, `src/Game/EnemyVacuumObject.cpp`, `src/Game/VacuumBomb.cpp` +2 more |
| 0x802380AC | `GetKind__12VacuumObjectFv` | `fn_802380AC__12VacuumObjectFv` | g | `include/Game/CharInfo.h`, `include/Game/VacuumObject.h`, `src/Game/BirdBase.cpp`, `src/Game/BombServer.cpp` +17 more |
| 0x80239C28 | `SetObject__Q26Weapon16WeaponVacuumBaseFRCQ25boost24weak_ptr<12VacuumObject>` | `fn_80239C28__Q26Weapon16WeaponVacuumBaseFRCQ25boost24weak_ptr<12VacuumObject>` | g | `include/Game/WeaponVacuumBase.h`, `src/Game/VacuumObject.cpp`, `src/Game/WeaponVacuumBase.cpp` |
| 0x80239E5C | `HasObject__Q26Weapon16WeaponVacuumBaseFv` | `fn_80239E5C__Q26Weapon16WeaponVacuumBaseFv` | g | `include/Game/WeaponVacuumBase.h`, `src/Game/PlayerShadowWeaponVacuum.cpp`, `src/Game/WeaponSpecialVacuumEgg.cpp`, `src/Game/WeaponVacuumBase.cpp` +1 more |
| 0x8023A10C | `RemoveWeapon__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023A10C__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023A248 | `SetWeaponType__Q36Player6Shadow12ShadowWeaponFii` | `fn_8023A248__Q36Player6Shadow12ShadowWeaponFii` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023AAB4 | `HasAmmo__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AAB4__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponCannon.cpp`, `src/Game/PlayerShadowWeaponGun.cpp` +3 more |
| 0x8023AB30 | `AddAmmo__Q36Player6Shadow12ShadowWeaponFi` | `fn_8023AB30__Q36Player6Shadow12ShadowWeaponFi` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponCannon.cpp`, `src/Game/PlayerShadowWeaponGun.cpp` +3 more |
| 0x8023ABA0 | `SetAmmo__Q36Player6Shadow12ShadowWeaponFi` | `fn_8023ABA0__Q36Player6Shadow12ShadowWeaponFi` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023ABF0 | `GetAmmo__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023ABF0__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponVacuum.cpp` |
| 0x8023AC40 | `LowerArm__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AC40__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponCannon.cpp`, `src/Game/PlayerShadowWeaponGun.cpp` +2 more |
| 0x8023ACA4 | `RaiseArm__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023ACA4__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponCannon.cpp`, `src/Game/PlayerShadowWeaponGun.cpp` +2 more |
| 0x8023AD08 | `ThrowWeapon__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AD08__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023AEB4 | `IsFlag4__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AEB4__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023AEDC | `IsFiring__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AEDC__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerBehaviorAirAttack.cpp`, `src/Game/PlayerBehaviorGrind.cpp` +4 more |
| 0x8023AF04 | `IsFlag2__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AF04__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerBehaviorAirAttack.cpp`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023AF2C | `CanUse__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AF2C__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerControlUserInput.cpp`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023AF34 | `ShowWeapon__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AF34__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerShadowMotion.cpp`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023AF6C | `HideWeapon__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AF6C__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerShadowMotion.cpp`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023AFA4 | `DiscardWeapon__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AFA4__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerCommands.cpp`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023AFF0 | `DropWeapon__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023AFF0__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerBehaviorDead.cpp`, `src/Game/PlayerBehaviorDriveVehicle.cpp` +9 more |
| 0x8023B054 | `EndUse__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023B054__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerMotion.cpp`, `src/Game/PlayerShadowExecuter.cpp` +1 more |
| 0x8023B098 | `BeginAltUse__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023B098__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerShadowExecuter.cpp`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023B0E8 | `BeginUse__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023B0E8__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerBehaviorAirAttack.cpp`, `src/Game/PlayerCommands.cpp` +3 more |
| 0x8023B138 | `GetWeaponValue__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023B138__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerShadowTarget.cpp`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023B178 | `GetWeaponKind__Q36Player6Shadow12ShadowWeaponFv` | `fn_8023B178__Q36Player6Shadow12ShadowWeaponFv` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerBehaviorAirAttack.cpp`, `src/Game/PlayerBehaviorDriveVehicle.cpp` +8 more |
| 0x8023B29C | `GiveWeaponType__Q36Player6Shadow12ShadowWeaponFii` | `fn_8023B29C__Q36Player6Shadow12ShadowWeaponFii` | g | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerCommands.cpp`, `src/Game/PlayerShadowWeapon.cpp` |
| 0x8023B734 | `CreateControlCannon__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | `fn_8023B734__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponCannon.cpp` |
| 0x8023B784 | `UpdateSight__Q238@unnamed@PlayerShadowWeaponCannon_cpp@13ControlCannonFv` | `fn_8023B784__Q238@unnamed@PlayerShadowWeaponCannon_cpp@13ControlCannonFv` | g | `src/Game/PlayerShadowWeaponCannon.cpp` |
| 0x8023B998 | `CreateSight__Q238@unnamed@PlayerShadowWeaponCannon_cpp@13ControlCannonFv` | `fn_8023B998__Q238@unnamed@PlayerShadowWeaponCannon_cpp@13ControlCannonFv` | g | `src/Game/PlayerShadowWeaponCannon.cpp` |
| 0x8023BEDC | `CreateControlGun__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | `fn_8023BEDC__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponGun.cpp` |
| 0x8023BF2C | `OnHitHoming__Q235@unnamed@PlayerShadowWeaponGun_cpp@10ControlGunFRQ36Weapon6Bullet21LaserReflectEventArgs` | `fn_8023BF2C__Q235@unnamed@PlayerShadowWeaponGun_cpp@10ControlGunFRQ36Weapon6Bullet21LaserReflectEventArgs` | g | `src/Game/PlayerShadowWeaponGun.cpp` |
| 0x8023C260 | `OnHitBounce__Q235@unnamed@PlayerShadowWeaponGun_cpp@10ControlGunFRQ36Weapon6Bullet21LaserReflectEventArgs` | `fn_8023C260__Q235@unnamed@PlayerShadowWeaponGun_cpp@10ControlGunFRQ36Weapon6Bullet21LaserReflectEventArgs` | g | `src/Game/PlayerShadowWeaponGun.cpp` |
| 0x8023CDE8 | `SetHitCallback__Q26Weapon15WeaponLaserBaseFRCQ25boost127function1<Q36Weapon6Bullet14BulletPosition,RQ36Weapon6Bullet21LaserReflectEventArgs,Q23std34allocator<Q25boost13function_base>>` | `fn_8023CDE8__Q26Weapon15WeaponLaserBaseFRCQ25boost127function1<Q36Weapon6Bullet14BulletPosition,RQ36Weapon6Bullet21LaserReflectEventArgs,Q23std34allocator<Q25boost13function_base>>` | g | `include/Game/WeaponBase.h`, `src/Game/PlayerShadowWeaponGun.cpp` |
| 0x8023D150 | `CreateControlLockon__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | `fn_8023D150__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponLockon.cpp` |
| 0x8023D560 | `CreateControlStick__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | `fn_8023D560__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponStick.cpp` |
| 0x8023D7D0 | `CreateControlVacuum__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | `fn_8023D7D0__Q26Player6ShadowFPQ36Player6Shadow12ShadowWeaponRCQ25boost33shared_ptr<Q26Weapon10WeaponBase>` | g | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/PlayerShadowWeaponVacuum.cpp` |
| 0x8023E13C | `DropCollider__Q225@unnamed@WeaponTorch_cpp@5TorchFv` | `fn_8023E13C__Q225@unnamed@WeaponTorch_cpp@5TorchFv` | g | `src/Game/WeaponTorch.cpp` |
| 0x8024AE34 | `OnNozzle__23HeavyDogCtrlUnit_EngineFR19_stMtnCallbackParam` | `fn_8024AE34__23HeavyDogCtrlUnit_EngineFR19_stMtnCallbackParam` | g | `include/Game/HeavyDogCtrlUnits.h`, `src/Game/HeavyDogCtrlUnit.cpp` |
| 0x8024AFD4 | `OnExhaust__23HeavyDogCtrlUnit_EngineFR19_stMtnCallbackParam` | `fn_8024AFD4__23HeavyDogCtrlUnit_EngineFR19_stMtnCallbackParam` | g | `include/Game/HeavyDogCtrlUnits.h`, `src/Game/HeavyDogCtrlUnit.cpp` |
| 0x8024B128 | `OnEngine__23HeavyDogCtrlUnit_EngineFR19_stMtnCallbackParam` | `fn_8024B128__23HeavyDogCtrlUnit_EngineFR19_stMtnCallbackParam` | g | `include/Game/HeavyDogCtrlUnits.h`, `src/Game/HeavyDogCtrlUnit.cpp` |
| 0x8024B33C | `OnBody__23HeavyDogCtrlUnit_EngineFR19_stMtnCallbackParam` | `fn_8024B33C__23HeavyDogCtrlUnit_EngineFR19_stMtnCallbackParam` | g | `include/Game/HeavyDogCtrlUnits.h`, `src/Game/HeavyDogCtrlUnit.cpp` |
| 0x802552A4 | `ClearFrames__Q211EscapePlane14SetEscapePlaneFv` | `fn_802552A4__Q211EscapePlane14SetEscapePlaneFv` | g | `src/Game/EggBalloon.cpp`, `src/Game/EscapePlane.cpp` |
| 0x802567EC | `ReleaseModels__Q24Door11SetBaseDoorFv` | `fn_802567EC__Q24Door11SetBaseDoorFv` | g | `src/Game/BaseDoor.cpp` |
| 0x802589F8 | `ApplyRadius__16DarkSpinEntranceFv` | `fn_802589F8__16DarkSpinEntranceFv` | g | `src/Game/DarkSpinEntrance.cpp` |
| 0x80259310 | `GetGravityAttitude__FP6Mtx34fPC5Vec3f` | `fn_80259310__FP6Mtx34fPC5Vec3f` | g | `src/Game/GravitySignBoard.cpp` |
| 0x80259514 | `NextColor__9ElecPanelFv` | `fn_80259514__9ElecPanelFv` | g | `include/Game/ElecPanel.h`, `src/Game/ElecPanel.cpp` |
| 0x80259974 | `OnColliLeave__9ElecPanelFR15ColliDetectArgs` | `fn_80259974__9ElecPanelFR15ColliDetectArgs` | g | `include/Game/ElecPanel.h`, `src/Game/ElecPanel.cpp` |
| 0x8025BAA8 | `SetChanged__27UnkElecPanelTables_801E6114FUc` | `fn_8025BAA8__27UnkElecPanelTables_801E6114FUc` | g | `include/Game/ElecPanel.h`, `src/Game/ElecPanel.cpp`, `src/Game/ElecPanelManagerTask.cpp` |
| 0x8025BB94 | `RemoveOwner__27UnkElecPanelTables_801E6114FP21UnkPlacement_800C9CD0` | `fn_8025BB94__27UnkElecPanelTables_801E6114FP21UnkPlacement_800C9CD0` | g | `include/Game/ElecPanel.h`, `src/Game/ElecPanel.cpp`, `src/Game/ElecPanelManagerTask.cpp` |
| 0x8025BD5C | `RemovePanel__27UnkElecPanelTables_801E6114FP9ElecPanel` | `fn_8025BD5C__27UnkElecPanelTables_801E6114FP9ElecPanel` | g | `include/Game/ElecPanel.h`, `src/Game/ElecPanel.cpp`, `src/Game/ElecPanelManagerTask.cpp` |
| 0x8025BDE0 | `AddPanel__27UnkElecPanelTables_801E6114FP9ElecPanel` | `fn_8025BDE0__27UnkElecPanelTables_801E6114FP9ElecPanel` | g | `include/Game/ElecPanel.h`, `src/Game/ElecPanel.cpp`, `src/Game/ElecPanelManagerTask.cpp` |
| 0x80261DE8 | `OnFloatCommand__12FootingBreakFR11CharCommand` | `fn_80261DE8__12FootingBreakFR11CharCommand` | g | `src/Game/FootingBreak.cpp` |
| 0x80261ED0 | `ChangeModels__12FootingBreakFii` | `fn_80261ED0__12FootingBreakFii` | g | `src/Game/FootingBreak.cpp` |
| 0x80262654 | `RebuildFloatTransform__12FootingBreakFv` | `fn_80262654__12FootingBreakFv` | g | `src/Game/FootingBreak.cpp` |
| 0x80264DF8 | `SetMorphValues__FP8RpAtomicPv` | `fn_80264DF8__FP8RpAtomicPv` | g | `src/Game/ElecCoreWall.cpp` |
| 0x80266734 | `Blow__7ElecFanFv` | `fn_80266734__7ElecFanFv` | g | `src/Game/ElecFan.cpp` |
| 0x80267ED8 | `SetSearching__Q211WatchCamera5SightFv` | `fn_80267ED8__Q211WatchCamera5SightFv` | g | `src/Game/WatchCamera.cpp` |
| 0x80267F24 | `SetLocked__Q211WatchCamera5SightFv` | `fn_80267F24__Q211WatchCamera5SightFv` | g | `src/Game/WatchCamera.cpp` |
| 0x802684D0 | `UpdateSearch__Q211WatchCamera14SetWatchCameraFv` | `fn_802684D0__Q211WatchCamera14SetWatchCameraFv` | g | `src/Game/WatchCamera.cpp` |
| 0x80268804 | `CanSeePlayer__Q211WatchCamera14SetWatchCameraFv` | `fn_80268804__Q211WatchCamera14SetWatchCameraFv` | g | `src/Game/WatchCamera.cpp` |
| 0x80268998 | `StopCamera__Q211WatchCamera14SetWatchCameraFv` | `fn_80268998__Q211WatchCamera14SetWatchCameraFv` | g | `src/Game/WatchCamera.cpp` |
| 0x8026A388 | `IsSolid__11WatchCameraFP21UnkCollision_80021E24` | `fn_8026A388__11WatchCameraFP21UnkCollision_80021E24` | g | `src/Game/CharaColliBody.cpp`, `src/Game/CharaColliGeneral.cpp`, `src/Game/WatchCamera.cpp` |
| 0x8026EF38 | `PushOut__FP11SweepVectorP19CollisionResultList` | `fn_8026EF38__FP11SweepVectorP19CollisionResultList` | g | `src/Game/SweepMove.cpp` |
| 0x8026F878 | `DeleteRequest__FPQ412SonicteamUSA6System6Camera13CameraRequest` | `fn_8026F878__FPQ412SonicteamUSA6System6Camera13CameraRequest` | g | `src/Game/CameraManagerUnit.cpp` |
| 0x8026F8DC | `DeleteMode__FPQ412SonicteamUSA6System6Camera10CameraMode` | `fn_8026F8DC__FPQ412SonicteamUSA6System6Camera10CameraMode` | g | `src/Game/CameraManagerUnit.cpp` |
| 0x8027041C | `PruneModes__Q412SonicteamUSA6System6Camera17CameraManagerUnitFv` | `fn_8027041C__Q412SonicteamUSA6System6Camera17CameraManagerUnitFv` | g | `include/Game/CameraManagerUnit.h`, `src/Game/CameraManagerUnit.cpp` |
| 0x802709D8 | `GetCurrentMode__Q412SonicteamUSA6System6Camera17CameraManagerUnitFv` | `fn_802709D8__Q412SonicteamUSA6System6Camera17CameraManagerUnitFv` | g | `include/Game/CameraManagerUnit.h`, `src/Game/CameraManager.cpp`, `src/Game/CameraManagerUnit.cpp` |
| 0x8027195C | `PlaceCamera__24UnkScreenHolder_8000DCC0Fv` | `fn_8027195C__24UnkScreenHolder_8000DCC0Fv` | g | `include/Game/ScreenHolder.h`, `src/Game/CameraRender.cpp`, `src/Game/CameraScreenSet.cpp` |
| 0x80271A68 | `ReadCamera__24UnkScreenHolder_8000DCC0Fv` | `fn_80271A68__24UnkScreenHolder_8000DCC0Fv` | g | `include/Game/ScreenHolder.h`, `src/Game/CameraRender.cpp`, `src/Game/CameraScreenSet.cpp` |
| 0x80271B58 | `SameWindow__FPC5Vec2fPC5Vec2f` | `fn_80271B58__FPC5Vec2fPC5Vec2f` | g | `src/Game/CameraScreenSet.cpp` |
| 0x80271BA8 | `PlaceCameraFor__24UnkScreenHolder_8000DCC0Fi` | `fn_80271BA8__24UnkScreenHolder_8000DCC0Fi` | g | `include/Game/ScreenHolder.h`, `src/Game/CameraScreenSet.cpp`, `src/Game/RenderStatic.cpp` |
| 0x80271D28 | `SetViewport__24UnkScreenHolder_8000DCC0Fi` | `fn_80271D28__24UnkScreenHolder_8000DCC0Fi` | g | `include/Game/ScreenHolder.h`, `src/Game/CameraScreenSet.cpp`, `src/Game/RenderStatic.cpp` |
| 0x80271D8C | `GetViewport__24UnkScreenHolder_8000DCC0Fi` | `fn_80271D8C__24UnkScreenHolder_8000DCC0Fi` | g | (symbols.txt only) |
| 0x80271DB0 | `CreateScreens__24UnkScreenHolder_8000DCC0Fv` | `fn_80271DB0__24UnkScreenHolder_8000DCC0Fv` | g | `include/Game/ScreenHolder.h`, `src/Game/CameraManager.cpp`, `src/Game/CameraScreenSet.cpp` |
| 0x80274E04 | `BigFireEffect__FPC6Mtx34f` | `fn_80274E04__FPC6Mtx34f` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80274E94 | `BigCreateItem__Fv` | `fn_80274E94__Fv` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80274ED4 | `BigInstantiate__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80274ED4__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80274F34 | `BigFinalize__Fv` | `fn_80274F34__Fv` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80274F6C | `BigInitialize__Fv` | `fn_80274F6C__Fv` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80274FDC | `WideFireEffect__FPC6Mtx34f` | `fn_80274FDC__FPC6Mtx34f` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x8027502C | `WideCreateItem__Fv` | `fn_8027502C__Fv` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x8027506C | `WideInstantiate__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_8027506C__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x802750CC | `WideFinalize__Fv` | `fn_802750CC__Fv` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80275104 | `WideInitialize__Fv` | `fn_80275104__Fv` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80275174 | `WormFireEffect__FPC6Mtx34f` | `fn_80275174__FPC6Mtx34f` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x802751C4 | `WormCreateItem__Fv` | `fn_802751C4__Fv` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80275204 | `WormInstantiate__FRCQ25boost19weak_ptr<8CharInfo>` | `fn_80275204__FRCQ25boost19weak_ptr<8CharInfo>` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80275264 | `WormFinalize__Fv` | `fn_80275264__Fv` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x8027529C | `WormInitialize__Fv` | `fn_8027529C__Fv` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x80275E50 | `FireShot__Q233@unnamed@WeaponSpecialKatana_cpp@6KatanaFv` | `fn_80275E50__Q233@unnamed@WeaponSpecialKatana_cpp@6KatanaFv` | g | `src/Game/WeaponSpecialKatana.cpp` |
| 0x80277FF4 | `Shortfall__Fii` | `fn_80277FF4__Fii` | g | `src/Game/WeaponSpecialVacuumEgg.cpp` |
| 0x8027A5CC | `FinalizeDoomsEye__Fv` | `fn_8027A5CC__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A5F0 | `FinalizeEggman__Fv` | `fn_8027A5F0__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A614 | `FinalizeCharmy__Fv` | `fn_8027A614__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A638 | `FinalizeMaria__Fv` | `fn_8027A638__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A65C | `FinalizeEspio__Fv` | `fn_8027A65C__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A680 | `FinalizeVector__Fv` | `fn_8027A680__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A6A4 | `FinalizeOmega__Fv` | `fn_8027A6A4__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A6C8 | `FinalizeRouge__Fv` | `fn_8027A6C8__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A6EC | `FinalizeAmy__Fv` | `fn_8027A6EC__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A710 | `FinalizeKnuckles__Fv` | `fn_8027A710__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A734 | `FinalizeTails__Fv` | `fn_8027A734__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A758 | `FinalizeSonic__Fv` | `fn_8027A758__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A77C | `InitializeDoomsEye__Fv` | `fn_8027A77C__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A7A0 | `InitializeEggman__Fv` | `fn_8027A7A0__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A7C4 | `InitializeCharmy__Fv` | `fn_8027A7C4__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A7E8 | `InitializeMaria__Fv` | `fn_8027A7E8__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A80C | `InitializeEspio__Fv` | `fn_8027A80C__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A830 | `InitializeVector__Fv` | `fn_8027A830__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A854 | `InitializeOmega__Fv` | `fn_8027A854__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A878 | `InitializeRouge__Fv` | `fn_8027A878__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A89C | `InitializeAmy__Fv` | `fn_8027A89C__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A8C0 | `InitializeKnuckles__Fv` | `fn_8027A8C0__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A8E4 | `InitializeTails__Fv` | `fn_8027A8E4__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A908 | `InitializeSonic__Fv` | `fn_8027A908__Fv` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A92C | `ReleaseCharacter__Fi` | `fn_8027A92C__Fi` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A960 | `AcquireCharacter__Fi` | `fn_8027A960__Fi` | g | `src/Game/CharacterFiles.cpp` |
| 0x8027A9A8 | `ReleaseAll__20CharacterFileManagerFv` | `fn_8027A9A8__20CharacterFileManagerFv` | g | `include/Game/CharacterFiles.h`, `src/Game/CharacterFiles.cpp`, `src/Game/GoalAction.cpp` |
| 0x8027AE9C | `CreateLarge__FRCQ26Weapon8ShotInfo` | `fn_8027AE9C__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletSatelliteLaser.cpp` |
| 0x8027AEE0 | `CreateSmall__FRCQ26Weapon8ShotInfo` | `fn_8027AEE0__FRCQ26Weapon8ShotInfo` | g | `src/Game/BulletSatelliteLaser.cpp` |
| 0x8027AF24 | `Strike__Q220BulletSatelliteLaser14SatelliteLaserFv` | `fn_8027AF24__Q220BulletSatelliteLaser14SatelliteLaserFv` | g | `src/Game/BulletSatelliteLaser.cpp` |
| 0x8027CD50 | `GetThrower__11ThrowObjectFv` | `fn_8027CD50__11ThrowObjectFv` | g | `include/Game/ThrowObject.h`, `src/Game/ThrowContainer.cpp`, `src/Game/ThrowObject.cpp`, `src/Game/ThrowVacuumBomb.cpp` |
| 0x8027E3E0 | `RemoveAllFromWorld__Q46Player6Shadow5Super4ImplFv` | `fn_8027E3E0__Q46Player6Shadow5Super4ImplFv` | g | `src/Game/PlayerShadowSuper.cpp` |
| 0x8027E4D8 | `GetClump__24UnkClumpUpdater_80015A7CFv` | `fn_8027E4D8__24UnkClumpUpdater_80015A7CFv` | g | `include/Game/PjsEventActionScene.h`, `src/Game/PlayerShadowSuper.cpp`, `src/Game/UnkEventModel_80170A9C.cpp` |
| 0x8027E4E0 | `AddAllToWorld__Q46Player6Shadow5Super4ImplFv` | `fn_8027E4E0__Q46Player6Shadow5Super4ImplFv` | g | `src/Game/PlayerShadowSuper.cpp` |
| 0x8027EAA0 | `DestroyModels__Q46Player6Shadow5Super4ImplFv` | `fn_8027EAA0__Q46Player6Shadow5Super4ImplFv` | g | `src/Game/PlayerShadowSuper.cpp` |
| 0x8027EB78 | `CreateModels__Q46Player6Shadow5Super4ImplFv` | `fn_8027EB78__Q46Player6Shadow5Super4ImplFv` | g | `src/Game/PlayerShadowSuper.cpp` |
| 0x80280B68 | `UpdateMatrices__22BlackDoomCtrlUnit_DiskFv` | `fn_80280B68__22BlackDoomCtrlUnit_DiskFv` | g | `include/Game/BlackDoomCtrlUnit.h`, `src/Game/BlackDoomCtrlUnit.cpp` |
| 0x802875C8 | `ResetTube__Q210GunBigfoot10GunBigfootFv` | `fn_802875C8__Q210GunBigfoot10GunBigfootFv` | g | `include/Game/GunBigfoot.h`, `src/Game/GunBigfoot.cpp`, `src/Game/GunBigfootAI.cpp` |
| 0x802879A0 | `FireVulcan__Q210GunBigfoot10GunBigfootFv` | `fn_802879A0__Q210GunBigfoot10GunBigfootFv` | g | `include/Game/GunBigfoot.h`, `src/Game/GunBigfoot.cpp` |
| 0x802883DC | `GetAimPoint__Q210GunBigfoot10GunBigfootFv` | `fn_802883DC__Q210GunBigfoot10GunBigfootFv` | g | `include/Game/GunBigfoot.h`, `src/Game/GunBigfoot.cpp` |
| 0x80289CA4 | `IsBallWeak__Q210EggPierrot10EggPierrotFv` | `fn_80289CA4__Q210EggPierrot10EggPierrotFv` | g | `include/Game/EggPierrot.h`, `src/Game/EggPierrot.cpp`, `src/Game/EggPierrotAI.cpp` |
| 0x80289CD4 | `StartBakudan__Q210EggPierrot10EggPierrotFv` | `fn_80289CD4__Q210EggPierrot10EggPierrotFv` | g | `include/Game/EggPierrot.h`, `src/Game/EggPierrot.cpp`, `src/Game/EggPierrotAI.cpp` |
| 0x80289D08 | `StopBakudan__Q210EggPierrot10EggPierrotFv` | `fn_80289D08__Q210EggPierrot10EggPierrotFv` | g | `include/Game/EggPierrot.h`, `src/Game/EggPierrot.cpp`, `src/Game/EggPierrotAI.cpp` |
| 0x8028B268 | `Burst__Q210EggPierrot11PierrotBallFv` | `fn_8028B268__Q210EggPierrot11PierrotBallFv` | g | `src/Game/EggPierrot.cpp` |
| 0x8028C42C | `RemoveAll__Q210EggPierrot14BakudanManagerFv` | `fn_8028C42C__Q210EggPierrot14BakudanManagerFv` | g | `src/Game/EggPierrot.cpp` |
| 0x8028E7A8 | `GetStickAttackState__7BkGiantFv` | `fn_8028E7A8__7BkGiantFv` | g | `src/Game/BkGiantAI.cpp` |
| 0x8028EB84 | `GetRejectAttackState__7BkGiantFv` | `fn_8028EB84__7BkGiantFv` | g | `src/Game/BkGiantAI.cpp` |
| 0x8028FA4C | `GetBakudanAttackState__10EggPierrotFv` | `fn_8028FA4C__10EggPierrotFv` | g | `src/Game/EggPierrotAI.cpp` |
| 0x8028FBA4 | `GetOttotoState__10EggPierrotFv` | `fn_8028FBA4__10EggPierrotFv` | g | `src/Game/EggPierrotAI.cpp` |
| 0x802914B0 | `SetChara__Q29PJSCamera21CameraModeFixLookCharFRCQ25boost19weak_ptr<8CharInfo>` | `fn_802914B0__Q29PJSCamera21CameraModeFixLookCharFRCQ25boost19weak_ptr<8CharInfo>` | g | `include/Game/CameraModeFixLookChar.h`, `src/Game/BossCtrlUnit.cpp` |
| 0x802937E4 | `IsLandable__Q29Parachute9ParachuteFP21UnkCollision_80021E24` | `fn_802937E4__Q29Parachute9ParachuteFP21UnkCollision_80021E24` | g | `src/Game/Parachute.cpp` |
| 0x802949EC | `MoveToDestination__Q232@unnamed@BossSonicControlAI_cpp@9ControlAIFv` | `fn_802949EC__Q232@unnamed@BossSonicControlAI_cpp@9ControlAIFv` | g | `src/Game/BossSonicControlAI.cpp` |
| 0x80294AD8 | `TurnToTarget__Q232@unnamed@BossSonicControlAI_cpp@9ControlAIFf` | `fn_80294AD8__Q232@unnamed@BossSonicControlAI_cpp@9ControlAIFf` | g | `src/Game/BossSonicControlAI.cpp` |
| 0x80294BF0 | `TickDesires__Q232@unnamed@BossSonicControlAI_cpp@9ControlAIFf` | `fn_80294BF0__Q232@unnamed@BossSonicControlAI_cpp@9ControlAIFf` | g | `src/Game/BossSonicControlAI.cpp` |
| 0x80294C18 | `InitDesires__Q232@unnamed@BossSonicControlAI_cpp@9ControlAIFv` | `fn_80294C18__Q232@unnamed@BossSonicControlAI_cpp@9ControlAIFv` | g | `src/Game/BossSonicControlAI.cpp` |
| 0x80297798 | `PostManage__Fv` | `fn_80297798__Fv` | g | `src/Game/PlayerPostManager.cpp` |
| 0x802979D0 | `SetCameraTarget__FP25UnkCameraManager_80009548iPQ29PJSCamera19PJSCameraTargetInfo` | `fn_802979D0__FP25UnkCameraManager_80009548iPQ29PJSCamera19PJSCameraTargetInfo` | g | `src/Game/PlayerPostManager.cpp` |
| 0x80297AB0 | `Crypt__7CardDesFPCcPci` | `fn_80297AB0__7CardDesFPCcPci` | g | `include/Game/MemoryCardCrypt.h`, `src/Game/MemoryCardCrypt.cpp`, `src/Game/MemoryCardCtrl.cpp` |
| 0x80297FF4 | `Final__7CardMd5FPUc` | `fn_80297FF4__7CardMd5FPUc` | g | `include/Game/MemoryCardCrypt.h`, `src/Game/MemoryCardCrypt.cpp`, `src/Game/MemoryCardCtrl.cpp` |
| 0x802982F8 | `Transform__7CardMd5FPUlPUl` | `fn_802982F8__7CardMd5FPUlPUl` | g | `include/Game/MemoryCardCrypt.h`, `src/Game/MemoryCardCrypt.cpp`, `src/Game/PlayerShadowTarget.cpp` |
| 0x80298D88 | `RebuildFile__15TMemoryCardCtrlFv` | `fn_80298D88__15TMemoryCardCtrlFv` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x80298ECC | `SetRequest__15TMemoryCardCtrlFii` | `fn_80298ECC__15TMemoryCardCtrlFii` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x80298F98 | `StepVerify__15TMemoryCardCtrlFi` | `fn_80298F98__15TMemoryCardCtrlFi` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x802990AC | `StepDelete__15TMemoryCardCtrlFi` | `fn_802990AC__15TMemoryCardCtrlFi` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x80299130 | `StepSave__15TMemoryCardCtrlFi` | `fn_80299130__15TMemoryCardCtrlFi` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x8029937C | `StepLoadChecked__15TMemoryCardCtrlFi` | `fn_8029937C__15TMemoryCardCtrlFi` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x802994A0 | `StepLoad__15TMemoryCardCtrlFi` | `fn_802994A0__15TMemoryCardCtrlFi` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x80299598 | `StepFormat__15TMemoryCardCtrlFi` | `fn_80299598__15TMemoryCardCtrlFi` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x80299618 | `StepReadSlot__15TMemoryCardCtrlFi` | `fn_80299618__15TMemoryCardCtrlFi` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x80299780 | `StepSearch__15TMemoryCardCtrlFi` | `fn_80299780__15TMemoryCardCtrlFi` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x8029986C | `StepCreate__15TMemoryCardCtrlFi` | `fn_8029986C__15TMemoryCardCtrlFi` | g | `include/Game/MemoryCardCtrl.h`, `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A078 | `CheckSaveData__FP20UnkSaveData_800BB74C` | `fn_8029A078__FP20UnkSaveData_800BB74C` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A104 | `SignSaveData__FP20UnkSaveData_800BB74C` | `fn_8029A104__FP20UnkSaveData_800BB74C` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A164 | `CryptSaveData__FPvi` | `fn_8029A164__FPvi` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A228 | `SetGameCode__10MemoryCardFPCcPCc` | `fn_8029A228__10MemoryCardFPCcPCc` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A278 | `PollSearch__10MemoryCardFv` | `fn_8029A278__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A39C | `StartSearch__10MemoryCardFv` | `fn_8029A39C__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A3E4 | `PollSetStatus__10MemoryCardFv` | `fn_8029A3E4__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A468 | `StartSetStatus__10MemoryCardFv` | `fn_8029A468__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A4DC | `PollFreeBlocks__10MemoryCardFv` | `fn_8029A4DC__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A578 | `StartFreeBlocks__10MemoryCardFv` | `fn_8029A578__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A5C0 | `PollWrite__10MemoryCardFv` | `fn_8029A5C0__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A728 | `StartWrite__10MemoryCardFv` | `fn_8029A728__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A7A0 | `PollRead__10MemoryCardFv` | `fn_8029A7A0__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A824 | `StartRead__10MemoryCardFv` | `fn_8029A824__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A89C | `PollDelete__10MemoryCardFv` | `fn_8029A89C__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A920 | `StartDelete__10MemoryCardFv` | `fn_8029A920__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029A990 | `PollCreate__10MemoryCardFv` | `fn_8029A990__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029AA70 | `StartCreate__10MemoryCardFv` | `fn_8029AA70__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029AAE8 | `PollFormat__10MemoryCardFv` | `fn_8029AAE8__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029AB6C | `StartFormat__10MemoryCardFv` | `fn_8029AB6C__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029ABD4 | `PollGetStatus__10MemoryCardFv` | `fn_8029ABD4__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029AD00 | `StartGetStatus__10MemoryCardFv` | `fn_8029AD00__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029AD94 | `PollOpen__10MemoryCardFv` | `fn_8029AD94__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029AE7C | `StartOpen__10MemoryCardFv` | `fn_8029AE7C__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029AF10 | `PollCheck__10MemoryCardFv` | `fn_8029AF10__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B020 | `StartCheck__10MemoryCardFv` | `fn_8029B020__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B088 | `PollMount__10MemoryCardFv` | `fn_8029B088__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B15C | `StartMount__10MemoryCardFv` | `fn_8029B15C__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B1D0 | `PollError__10MemoryCardFv` | `fn_8029B1D0__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B278 | `PollReady__10MemoryCardFv` | `fn_8029B278__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B320 | `PollIdle__10MemoryCardFv` | `fn_8029B320__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B3E0 | `CheckCard__10MemoryCardFv` | `fn_8029B3E0__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B498 | `SetError__10MemoryCardFl` | `fn_8029B498__10MemoryCardFl` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B540 | `Fail__10MemoryCardFv` | `fn_8029B540__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B62C | `SetCommand__10MemoryCardFl` | `fn_8029B62C__10MemoryCardFl` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B868 | `RequestFreeBlocks__10MemoryCardFv` | `fn_8029B868__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B8BC | `RequestSearch__10MemoryCardFPCc` | `fn_8029B8BC__10MemoryCardFPCc` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B93C | `RequestWrite__10MemoryCardFPCclPvP14MemoryCardFile` | `fn_8029B93C__10MemoryCardFPCclPvP14MemoryCardFile` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029B9B8 | `RequestRead__10MemoryCardFPCclPv` | `fn_8029B9B8__10MemoryCardFPCclPv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BA34 | `RequestDelete__10MemoryCardFPCc` | `fn_8029BA34__10MemoryCardFPCc` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BAA0 | `RequestCreate__10MemoryCardFPCclPvP14MemoryCardFile` | `fn_8029BAA0__10MemoryCardFPCclPvP14MemoryCardFile` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BB24 | `RequestFormat__10MemoryCardFv` | `fn_8029BB24__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BB78 | `BeginRequest__10MemoryCardFl` | `fn_8029BB78__10MemoryCardFl` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BBDC | `HasRoom__10MemoryCardFl` | `fn_8029BBDC__10MemoryCardFl` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BC04 | `GetMatchCount__10MemoryCardFv` | `fn_8029BC04__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BC18 | `IsBusy__10MemoryCardFv` | `fn_8029BC18__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BC20 | `GetStatus__10MemoryCardFv` | `fn_8029BC20__10MemoryCardFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BE10 | `GetIconAnim__14MemoryCardFileFv` | `fn_8029BE10__14MemoryCardFileFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BE2C | `GetIconSpeed__14MemoryCardFileFv` | `fn_8029BE2C__14MemoryCardFileFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BE5C | `GetIconFormat__14MemoryCardFileFv` | `fn_8029BE5C__14MemoryCardFileFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029BE70 | `GetBannerFormat__14MemoryCardFileFv` | `fn_8029BE70__14MemoryCardFileFv` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029C16C | `MemoryCardFile_Create__FPvPvPvPvlllPCcPCc` | `fn_8029C16C__FPvPvPvPvlllPCcPCc` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x8029C750 | `GetAcceleration__5EnemyFv` | `fn_8029C750__5EnemyFv` | g | `include/Game/Enemy.h`, `src/Game/EggShadowAndroid.cpp`, `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029C75C | `WasHit__Q216EggShadowAndroid16EggShadowAndroidFv` | `fn_8029C75C__Q216EggShadowAndroid16EggShadowAndroidFv` | g | `include/Game/EggShadowAndroid.h`, `src/Game/EggShadowAndroid.cpp`, `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029C764 | `StopBoostEffect__Q216EggShadowAndroid16EggShadowAndroidFv` | `fn_8029C764__Q216EggShadowAndroid16EggShadowAndroidFv` | g | `include/Game/EggShadowAndroid.h`, `src/Game/EggShadowAndroid.cpp`, `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029C7D0 | `StartBoostEffect__Q216EggShadowAndroid16EggShadowAndroidFv` | `fn_8029C7D0__Q216EggShadowAndroid16EggShadowAndroidFv` | g | `include/Game/EggShadowAndroid.h`, `src/Game/EggShadowAndroid.cpp`, `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029C870 | `StopJetEffect__Q216EggShadowAndroid16EggShadowAndroidFv` | `fn_8029C870__Q216EggShadowAndroid16EggShadowAndroidFv` | g | `include/Game/EggShadowAndroid.h`, `src/Game/EggShadowAndroid.cpp`, `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029C8DC | `StartJetEffect__Q216EggShadowAndroid16EggShadowAndroidFv` | `fn_8029C8DC__Q216EggShadowAndroid16EggShadowAndroidFv` | g | `include/Game/EggShadowAndroid.h`, `src/Game/EggShadowAndroid.cpp`, `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029C97C | `DeleteBelt__Q216EggShadowAndroid16EggShadowAndroidFv` | `fn_8029C97C__Q216EggShadowAndroid16EggShadowAndroidFv` | g | `include/Game/EggShadowAndroid.h`, `src/Game/EggShadowAndroid.cpp`, `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029C9BC | `CreateBelt__Q216EggShadowAndroid16EggShadowAndroidFv` | `fn_8029C9BC__Q216EggShadowAndroid16EggShadowAndroidFv` | g | `include/Game/EggShadowAndroid.h`, `src/Game/EggShadowAndroid.cpp`, `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029CDD0 | `ClearLockon__Q216EggShadowAndroid16EggShadowAndroidFv` | `fn_8029CDD0__Q216EggShadowAndroid16EggShadowAndroidFv` | g | `include/Game/EggShadowAndroid.h`, `src/Game/EggShadowAndroid.cpp`, `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029CE00 | `Lockon__Q216EggShadowAndroid16EggShadowAndroidFv` | `fn_8029CE00__Q216EggShadowAndroid16EggShadowAndroidFv` | g | `include/Game/EggShadowAndroid.h`, `src/Game/EggShadowAndroid.cpp` |
| 0x8029E0B8 | `GetFallingState__16EggShadowAndroidFv` | `fn_8029E0B8__16EggShadowAndroidFv` | g | `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029E5D0 | `GetHomingJumpState__16EggShadowAndroidFv` | `fn_8029E5D0__16EggShadowAndroidFv` | g | `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029EAB0 | `GetRejectHomingState__16EggShadowAndroidFv` | `fn_8029EAB0__16EggShadowAndroidFv` | g | `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029EEBC | `GetMissileAttackState__16EggShadowAndroidFv` | `fn_8029EEBC__16EggShadowAndroidFv` | g | `src/Game/EggShadowAndroidAI.cpp` |
| 0x8029F0FC | `GetJumpState__16EggShadowAndroidFv` | `fn_8029F0FC__16EggShadowAndroidFv` | g | `src/Game/EggShadowAndroidAI.cpp` |
| 0x802A3018 | `PlaceHitEffect__21EggMecaCtrlUnit_LaserFQ25boost43shared_ptr<Q36Effect6System13EffectElement>b` | `fn_802A3018__21EggMecaCtrlUnit_LaserFQ25boost43shared_ptr<Q36Effect6System13EffectElement>b` | g | `include/Game/EggMecaCtrlUnit.h`, `src/Game/EggMecaCtrlUnit.cpp` |
| 0x802A3070 | `GetAngles__21EggMecaCtrlUnit_LaserFv` | `fn_802A3070__21EggMecaCtrlUnit_LaserFv` | g | `include/Game/EggMecaCtrlUnit.h`, `src/Game/EggMecaCtrlUnit.cpp` |
| 0x802A31A4 | `UpdateMuzzle__21EggMecaCtrlUnit_LaserFv` | `fn_802A31A4__21EggMecaCtrlUnit_LaserFv` | g | `include/Game/EggMecaCtrlUnit.h`, `src/Game/EggMecaCtrlUnit.cpp` |
| 0x802A3490 | `GetThrowVelocity__24EggMecaCtrlUnit_IronBallFPC5Vec3fPC5Vec3fP5Vec3fff` | `fn_802A3490__24EggMecaCtrlUnit_IronBallFPC5Vec3fPC5Vec3fP5Vec3fff` | g | `include/Game/EggMecaCtrlUnit.h`, `src/Game/EggMecaCtrlUnit.cpp` |
| 0x802A4780 | `AcceptIronBallHit__FPC30UnkCollisionCandidate_80021934` | `fn_802A4780__FPC30UnkCollisionCandidate_80021934` | g | `src/Game/EggMecaCtrlUnit.cpp` |
| 0x802A5F48 | `GetCameraRequest__FR30BossCtrlUnit_FixLookCharCamera` | `fn_802A5F48__FR30BossCtrlUnit_FixLookCharCamera` | g | `src/Game/EggMecaCtrlUnit.cpp` |
| 0x802A9800 | `Tick511__24EggMecaModeCtrlUnit_WAITFv` | `fn_802A9800__24EggMecaModeCtrlUnit_WAITFv` | g | `src/Game/EggMecaModeCtrlUnit.cpp` |
| 0x802A9938 | `CanShoot__24EggMecaModeCtrlUnit_WAITFv` | `fn_802A9938__24EggMecaModeCtrlUnit_WAITFv` | g | `src/Game/EggMecaModeCtrlUnit.cpp` |
| 0x802A9AF0 | `IsFacing2__24EggMecaModeCtrlUnit_WAITFv` | `fn_802A9AF0__24EggMecaModeCtrlUnit_WAITFv` | g | `src/Game/EggMecaModeCtrlUnit.cpp` |
| 0x802A9B60 | `Tick310__24EggMecaModeCtrlUnit_WAITFv` | `fn_802A9B60__24EggMecaModeCtrlUnit_WAITFv` | g | `src/Game/EggMecaModeCtrlUnit.cpp` |
| 0x802AB15C | `CalcJump__28EggMecaModeCtrlUnit_ATK_JUMPFffffP5Vec3f` | `fn_802AB15C__28EggMecaModeCtrlUnit_ATK_JUMPFffffP5Vec3f` | g | `src/Game/EggMecaModeCtrlUnit.cpp` |
| 0x802AC26C | `IsAttacking__Q27BkNinja7BkNinjaFv` | `fn_802AC26C__Q27BkNinja7BkNinjaFv` | g | `include/Game/BkNinja.h`, `src/Game/BkNinja.cpp` |
| 0x802AC9A4 | `GetWaitMotion__Q27BkNinja7BkNinjaFv` | `fn_802AC9A4__Q27BkNinja7BkNinjaFv` | g | `include/Game/BkNinja.h`, `src/Game/BkNinja.cpp`, `src/Game/BkNinjaAI.cpp` |
| 0x802AD404 | `FindWarpPoint__Q27BkNinja7BkNinjaFPC5Vec3ff` | `fn_802AD404__Q27BkNinja7BkNinjaFPC5Vec3ff` | g | `include/Game/BkNinja.h`, `src/Game/BkNinja.cpp`, `src/Game/BkNinjaAI.cpp` |
| 0x802AD62C | `IsFloor__7BkNinjaFPC22UnkLineObject_8005B5A0` | `fn_802AD62C__7BkNinjaFPC22UnkLineObject_8005B5A0` | g | `src/Game/BkNinja.cpp` |
| 0x802AD778 | `NextWarpPoint__Q27BkNinja7BkNinjaFv` | `fn_802AD778__Q27BkNinja7BkNinjaFv` | g | `include/Game/BkNinja.h`, `src/Game/BkNinja.cpp`, `src/Game/BkNinjaAI.cpp` |
| 0x802AD798 | `GetDisappearTime__Q27BkNinja7BkNinjaFv` | `fn_802AD798__Q27BkNinja7BkNinjaFv` | g | `include/Game/BkNinja.h`, `src/Game/BkNinja.cpp`, `src/Game/BkNinjaAI.cpp` |
| 0x802AE208 | `GetMoveDisappearState__7BkNinjaFv` | `fn_802AE208__7BkNinjaFv` | g | `src/Game/BkNinjaAI.cpp` |
| 0x802AEB94 | `GetWaitInterval__Q27BkNinja7BkNinjaFv` | `fn_802AEB94__Q27BkNinja7BkNinjaFv` | g | `include/Game/BkNinja.h`, `src/Game/BkNinjaAI.cpp` |
| 0x802AEE94 | `GetWaitWarpState__7BkNinjaFv` | `fn_802AEE94__7BkNinjaFv` | g | `src/Game/BkNinjaAI.cpp` |
| 0x802AF7D4 | `UpdateSize__Q27BkChaos7BkChaosFv` | `fn_802AF7D4__Q27BkChaos7BkChaosFv` | g | `include/Game/BkChaos.h`, `src/Game/BkChaos.cpp` |
| 0x802AF888 | `GetCorePosition__Q27BkChaos7BkChaosFv` | `fn_802AF888__Q27BkChaos7BkChaosFv` | g | `include/Game/BkChaos.h`, `src/Game/BkChaos.cpp` |
| 0x802AF8E0 | `ReleaseChibis__Q27BkChaos7BkChaosFv` | `fn_802AF8E0__Q27BkChaos7BkChaosFv` | g | `include/Game/BkChaos.h`, `src/Game/BkChaos.cpp`, `src/Game/BkChaosAI.cpp` |
| 0x802AFA44 | `Gather__Q27BkChaos7BkChaosFv` | `fn_802AFA44__Q27BkChaos7BkChaosFv` | g | `include/Game/BkChaos.h`, `src/Game/BkChaos.cpp`, `src/Game/BkChaosAI.cpp` |
| 0x802AFC0C | `IsTargetNear__Q27BkChaos7BkChaosFv` | `fn_802AFC0C__Q27BkChaos7BkChaosFv` | g | `include/Game/BkChaos.h`, `src/Game/BkChaos.cpp`, `src/Game/BkChaosAI.cpp` |
| 0x802AFD14 | `GetChibiLife__Q27BkChaos7BkChaosFv` | `fn_802AFD14__Q27BkChaos7BkChaosFv` | g | `include/Game/BkChaos.h`, `src/Game/BkChaos.cpp` |
| 0x802AFD80 | `TakeHit__Q27BkChaos7BkChaosFQ25boost21shared_ptr<8CharInfo>` | `fn_802AFD80__Q27BkChaos7BkChaosFQ25boost21shared_ptr<8CharInfo>` | g | `include/Game/BkChaos.h`, `src/Game/BkChaos.cpp` |
| 0x802B0DC8 | `StretchCallback__7BkChaosFP19_stMtnCallbackParam` | `fn_802B0DC8__7BkChaosFP19_stMtnCallbackParam` | g | `src/Game/BkChaos.cpp` |
| 0x802B10C4 | `FollowCallback__7BkChaosFP19_stMtnCallbackParam` | `fn_802B10C4__7BkChaosFP19_stMtnCallbackParam` | g | `src/Game/BkChaos.cpp` |
| 0x802B112C | `ScaleCallback__7BkChaosFP19_stMtnCallbackParam` | `fn_802B112C__7BkChaosFP19_stMtnCallbackParam` | g | `src/Game/BkChaos.cpp` |
| 0x802B1C94 | `Scatter__Q27BkChaos12BkChibiChaosFv` | `fn_802B1C94__Q27BkChaos12BkChibiChaosFv` | g | `src/Game/BkChaos.cpp` |
| 0x802B1D20 | `RandomPoint__Q27BkChaos12BkChibiChaosFv` | `fn_802B1D20__Q27BkChaos12BkChibiChaosFv` | g | `src/Game/BkChaos.cpp` |
| 0x802B39E0 | `GetAttackStrechState__7BkChaosFv` | `fn_802B39E0__7BkChaosFv` | g | `src/Game/BkChaosAI.cpp` |
| 0x802B3A8C | `GetAttackRollingState__7BkChaosFv` | `fn_802B3A8C__7BkChaosFv` | g | `src/Game/BkChaosAI.cpp` |
| 0x802B3BC0 | `GetWaitChibiState__7BkChaosFv` | `fn_802B3BC0__7BkChaosFv` | g | `src/Game/BkChaosAI.cpp` |
| 0x802B7F30 | `SetupMenu__Q37AdvReal6Option4ImplFv` | `fn_802B7F30__Q37AdvReal6Option4ImplFv` | g | `src/Game/AdvOption.cpp` |
| 0x802B840C | `IsChanged__Q37AdvReal6Option4ImplFv` | `fn_802B840C__Q37AdvReal6Option4ImplFv` | g | `src/Game/AdvOption.cpp` |
| 0x802B87A8 | `DrawList__Q37AdvReal6Option4ImplFib` | `fn_802B87A8__Q37AdvReal6Option4ImplFib` | g | `src/Game/AdvOption.cpp` |
| 0x802B8E14 | `ChangeLanguage__Q37AdvReal6Option4ImplFv` | `fn_802B8E14__Q37AdvReal6Option4ImplFv` | g | `src/Game/AdvOption.cpp` |
| 0x802B8F14 | `Commit__Q37AdvReal6Option10OptionDataFv` | `fn_802B8F14__Q37AdvReal6Option10OptionDataFv` | g | `src/Game/AdvOption.cpp` |
| 0x802B8F78 | `LoadData__Q37AdvReal6Option4ImplFv` | `fn_802B8F78__Q37AdvReal6Option4ImplFv` | g | `src/Game/AdvOption.cpp` |
| 0x802B9230 | `UpdateList__Q37AdvReal6Option4ImplFv` | `fn_802B9230__Q37AdvReal6Option4ImplFv` | g | `src/Game/AdvOption.cpp` |
| 0x802B95D4 | `Revert__Q37AdvReal6Option10OptionDataFv` | `fn_802B95D4__Q37AdvReal6Option10OptionDataFv` | g | `src/Game/AdvOption.cpp` |
| 0x802B9638 | `UpdateGrid__Q37AdvReal6Option4ImplFv` | `fn_802B9638__Q37AdvReal6Option4ImplFv` | g | `src/Game/AdvOption.cpp` |
| 0x802BA0B0 | `DrawEndings__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BA0B0__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BA1CC | `ShowPageNumbers__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BA1CC__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BA738 | `CountEndings__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BA738__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BA838 | `ShowEndingRoute__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BA838__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BAA2C | `ShowLastRoute__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BAA2C__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BABD4 | `ShowRouteMap__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BABD4__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BB190 | `ShowMenu__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BB190__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BB3E4 | `HasLastStory__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BB3E4__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BB408 | `HasLibrary__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BB408__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BB430 | `CanContinue__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BB430__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BB45C | `StartLastStory__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BB45C__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BB4C4 | `StartEnding__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BB4C4__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BB584 | `StartNewStory__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BB584__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BBB2C | `ShowSynopsis__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BBB2C__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BBD48 | `UpdateLibrary__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BBD48__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BC468 | `UpdateMenu__Q37AdvReal12StoryLibrary4ImplFv` | `fn_802BC468__Q37AdvReal12StoryLibrary4ImplFv` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x802BCC8C | `CanPlay2P__Q37AdvReal5Title6ScreenFv` | `fn_802BCC8C__Q37AdvReal5Title6ScreenFv` | g | `src/Game/AdvTitle.cpp` |
| 0x802BD2C4 | `StartHard__Q37AdvReal5Title6ScreenFb` | `fn_802BD2C4__Q37AdvReal5Title6ScreenFb` | g | `src/Game/AdvTitle.cpp` |
| 0x802BD464 | `Play2P__Q37AdvReal5Title6ScreenFv` | `fn_802BD464__Q37AdvReal5Title6ScreenFv` | g | `src/Game/AdvTitle.cpp` |
| 0x802BD4E8 | `Demo__Q37AdvReal5Title6ScreenFv` | `fn_802BD4E8__Q37AdvReal5Title6ScreenFv` | g | `src/Game/AdvTitle.cpp` |
| 0x802BD510 | `HardMenu__Q37AdvReal5Title6ScreenFv` | `fn_802BD510__Q37AdvReal5Title6ScreenFv` | g | `src/Game/AdvTitle.cpp` |
| 0x802BD808 | `StoryMenu__Q37AdvReal5Title6ScreenFv` | `fn_802BD808__Q37AdvReal5Title6ScreenFv` | g | `src/Game/AdvTitle.cpp` |
| 0x802BDB18 | `MainMenu__Q37AdvReal5Title6ScreenFv` | `fn_802BDB18__Q37AdvReal5Title6ScreenFv` | g | `src/Game/AdvTitle.cpp` |
| 0x802BDE90 | `TitleScreen__Q37AdvReal5Title6ScreenFv` | `fn_802BDE90__Q37AdvReal5Title6ScreenFv` | g | `src/Game/AdvTitle.cpp` |
| 0x802BE08C | `WaitCard__Q37AdvReal5Title6ScreenFv` | `fn_802BE08C__Q37AdvReal5Title6ScreenFv` | g | `src/Game/AdvTitle.cpp` |
| 0x802BF494 | `PlaceMeteorPoints__26BlackDoomCtrlUnit_AlterEgoFv` | `fn_802BF494__26BlackDoomCtrlUnit_AlterEgoFv` | g | `include/Game/BlackDoomCtrlUnit.h`, `src/Game/BlackDoomCtrlUnitAlterEgo.cpp` |
| 0x802BF5F0 | `PlaceDiskPoints__26BlackDoomCtrlUnit_AlterEgoFv` | `fn_802BF5F0__26BlackDoomCtrlUnit_AlterEgoFv` | g | `include/Game/BlackDoomCtrlUnit.h`, `src/Game/BlackDoomCtrlUnitAlterEgo.cpp` |
| 0x802C0F94 | `StartBattle__Q37AdvReal10BattleMode6ScreenFv` | `fn_802C0F94__Q37AdvReal10BattleMode6ScreenFv` | g | `src/Game/AdvBattleMode.cpp` |
| 0x802C1024 | `Values__Q37AdvReal10BattleMode9Cursor<3>Fv` | `fn_802C1024__Q37AdvReal10BattleMode9Cursor<3>Fv` | g | `src/Game/AdvBattleMode.cpp` |
| 0x802C1028 | `UpdateDisplay__Q37AdvReal10BattleMode6ScreenFv` | `fn_802C1028__Q37AdvReal10BattleMode6ScreenFv` | g | `src/Game/AdvBattleMode.cpp` |
| 0x802C1A14 | `MoveCursor__Q37AdvReal10BattleMode6ScreenFPli` | `fn_802C1A14__Q37AdvReal10BattleMode6ScreenFPli` | g | `src/Game/AdvBattleMode.cpp` |
| 0x802C1BA0 | `SelectArena__Q37AdvReal10BattleMode6ScreenFv` | `fn_802C1BA0__Q37AdvReal10BattleMode6ScreenFv` | g | `src/Game/AdvBattleMode.cpp` |
| 0x802C2238 | `SelectCharacters__Q37AdvReal10BattleMode6ScreenFv` | `fn_802C2238__Q37AdvReal10BattleMode6ScreenFv` | g | `src/Game/AdvBattleMode.cpp` |
| 0x802C4828 | `Back__Q37AdvReal10SelectMode6ScreenFv` | `fn_802C4828__Q37AdvReal10SelectMode6ScreenFv` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C485C | `DrawTexts__Q37AdvReal10SelectMode6ScreenFv` | `fn_802C485C__Q37AdvReal10SelectMode6ScreenFv` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C4F28 | `ShowIcons__Q37AdvReal10SelectMode6ScreenFbb` | `fn_802C4F28__Q37AdvReal10SelectMode6ScreenFbb` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C5304 | `ShowKeys__Q37AdvReal10SelectMode6ScreenFi` | `fn_802C5304__Q37AdvReal10SelectMode6ScreenFi` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C54A0 | `ShowStage__Q37AdvReal10SelectMode6ScreenFilbb` | `fn_802C54A0__Q37AdvReal10SelectMode6ScreenFilbb` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C5F60 | `ShowStage2__Q37AdvReal10SelectMode6ScreenFilbb` | `fn_802C5F60__Q37AdvReal10SelectMode6ScreenFilbb` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C6784 | `ShowBoss__Q37AdvReal10SelectMode6ScreenFilibb` | `fn_802C6784__Q37AdvReal10SelectMode6ScreenFilibb` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C6FB0 | `UpdateMap__Q37AdvReal10SelectMode6ScreenFb` | `fn_802C6FB0__Q37AdvReal10SelectMode6ScreenFb` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C7300 | `Select__Q37AdvReal10SelectMode6ScreenFv` | `fn_802C7300__Q37AdvReal10SelectMode6ScreenFv` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C7E9C | `ResetCursor__Q27AdvReal10SelectModeFv` | `fn_802C7E9C__Q27AdvReal10SelectModeFv` | g | `src/Game/AdvSelectMode.cpp` |
| 0x802C8F14 | `SetMotionArg__Q37Vehicle8BirdBase13BirdModelBaseFPv` | `fn_802C8F14__Q37Vehicle8BirdBase13BirdModelBaseFPv` | g | `include/Game/BirdModelBase.h`, `src/Game/BirdBase.cpp`, `src/Game/BirdModelBase.cpp` |
| 0x802C8F60 | `RequestPause__Q37Vehicle8BirdBase13BirdModelBaseFv` | `fn_802C8F60__Q37Vehicle8BirdBase13BirdModelBaseFv` | g | `include/Game/BirdModelBase.h`, `src/Game/BirdBase.cpp`, `src/Game/BirdModelBase.cpp`, `src/Game/WalkerModel.cpp` |
| 0x802C92B4 | `UpdateTurn__Q47Vehicle8BirdBase13BirdModelBase4ImplFf` | `fn_802C92B4__Q47Vehicle8BirdBase13BirdModelBase4ImplFf` | g | `src/Game/BirdModelBase.cpp` |
| 0x802C9308 | `UpdateSteer__Q47Vehicle8BirdBase13BirdModelBase4ImplFf` | `fn_802C9308__Q47Vehicle8BirdBase13BirdModelBase4ImplFf` | g | `src/Game/BirdModelBase.cpp` |
| 0x802C93EC | `UpdateFly__Q47Vehicle8BirdBase13BirdModelBase4ImplFf` | `fn_802C93EC__Q47Vehicle8BirdBase13BirdModelBase4ImplFf` | g | `src/Game/BirdModelBase.cpp` |
| 0x802CA11C | `UpdateDrift__Q37Vehicle8BirdBase8BirdBaseFf` | `fn_802CA11C__Q37Vehicle8BirdBase8BirdBaseFf` | g | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp` |
| 0x802CA2C0 | `ClampToPath__Q37Vehicle8BirdBase8BirdBaseFv` | `fn_802CA2C0__Q37Vehicle8BirdBase8BirdBaseFv` | g | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp` |
| 0x802CA378 | `AlignToPath__Q37Vehicle8BirdBase8BirdBaseFv` | `fn_802CA378__Q37Vehicle8BirdBase8BirdBaseFv` | g | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp` |
| 0x802CA4C0 | `GetPathMatrix__Q37Vehicle8BirdBase8BirdBaseFv` | `fn_802CA4C0__Q37Vehicle8BirdBase8BirdBaseFv` | g | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp` |
| 0x802CA594 | `UpdatePathMove__Q37Vehicle8BirdBase8BirdBaseFf` | `fn_802CA594__Q37Vehicle8BirdBase8BirdBaseFf` | g | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp` |
| 0x802CA898 | `UpdateMove__Q37Vehicle8BirdBase8BirdBaseFf` | `fn_802CA898__Q37Vehicle8BirdBase8BirdBaseFf` | g | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp` |
| 0x802CB3F4 | `UpdateLaunch__Q37Vehicle8BirdBase8BirdBaseFf` | `fn_802CB3F4__Q37Vehicle8BirdBase8BirdBaseFf` | g | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp` |
| 0x802CC364 | `ReleaseWeapon__Q37Vehicle8BirdBase7AirBoltFv` | `fn_802CC364__Q37Vehicle8BirdBase7AirBoltFv` | g | `src/Game/VehicleAirBolt.cpp` |
| 0x802CC464 | `UpdateMuzzles__Q37Vehicle8BirdBase7AirBoltFv` | `fn_802CC464__Q37Vehicle8BirdBase7AirBoltFv` | g | `src/Game/VehicleAirBolt.cpp` |
| 0x802CC588 | `UpdateWeapon__Q37Vehicle8BirdBase7AirBoltFf` | `fn_802CC588__Q37Vehicle8BirdBase7AirBoltFf` | g | `src/Game/VehicleAirBolt.cpp` |
| 0x802CCDDC | `PlayShotSound__Q36Weapon7AirBolt7AirBoltFPC6Mtx34f` | `fn_802CCDDC__Q36Weapon7AirBolt7AirBoltFPC6Mtx34f` | g | `include/Game/WeaponAirBolt.h`, `src/Game/WeaponAirBolt.cpp` |
| 0x802CF1D4 | `GetCurrent__Q213StageSequence7ManagerFv` | `fn_802CF1D4__Q213StageSequence7ManagerFv` | g | `include/Game/StageSequence.h`, `src/Game/AdvFolder.cpp`, `src/Game/StageSequenceManager.cpp` |
| 0x802CF1DC | `SetNext__Q213StageSequence7ManagerFl` | `fn_802CF1DC__Q213StageSequence7ManagerFl` | g | `include/Game/StageSequence.h`, `src/Game/AdvBattleMode.cpp`, `src/Game/AdvSelectMode.cpp`, `src/Game/AdvStoryLibrary.cpp` +4 more |
| 0x802D0F70 | `GetEnding__Q313StageSequence9PlayStory9phaseImplFPi` | `fn_802D0F70__Q313StageSequence9PlayStory9phaseImplFPi` | g | `src/Game/StageSequencePlayStory.cpp` |
| 0x802D1118 | `StartSave__Q313StageSequence9PlayStory9phaseImplFv` | `fn_802D1118__Q313StageSequence9PlayStory9phaseImplFv` | g | `src/Game/StageSequencePlayStory.cpp` |
| 0x802D13A8 | `PlayEvents__Q313StageSequence9PlayStory9phaseImplFv` | `fn_802D13A8__Q313StageSequence9PlayStory9phaseImplFv` | g | `src/Game/StageSequencePlayStory.cpp` |
| 0x802D1970 | `ChooseNext__Q313StageSequence9PlayStory9phaseImplFi` | `fn_802D1970__Q313StageSequence9PlayStory9phaseImplFi` | g | `src/Game/StageSequencePlayStory.cpp` |
| 0x802D1C5C | `PlayRouteEvents__Q313StageSequence9PlayStory9phaseImplFv` | `fn_802D1C5C__Q313StageSequence9PlayStory9phaseImplFv` | g | `src/Game/StageSequencePlayStory.cpp` |
| 0x802D1F60 | `ShowRoute__Q313StageSequence9PlayStory9phaseImplFv` | `fn_802D1F60__Q313StageSequence9PlayStory9phaseImplFv` | g | `src/Game/StageSequencePlayStory.cpp` |
| 0x802D2D38 | `GetMovieStatus__Fv` | `fn_802D2D38__Fv` | g | `src/Game/StageMovie.cpp` |
| 0x802D3934 | `PlaceCharacters__Q44Boss7Diablon8Behavior5EventFv` | `fn_802D3934__Q44Boss7Diablon8Behavior5EventFv` | g | `src/Game/DiablonBehaviorEvent.cpp` |
| 0x802D49D0 | `IsOtherAlive__Q44Boss7Diablon8Behavior5EventFv` | `fn_802D49D0__Q44Boss7Diablon8Behavior5EventFv` | g | `src/Game/DiablonBehaviorEvent.cpp` |
| 0x802D53A0 | `IsTargetOnRight__Q44Boss7Diablon8Behavior4IdleFv` | `fn_802D53A0__Q44Boss7Diablon8Behavior4IdleFv` | g | `src/Game/DiablonBehaviorIdle.cpp` |
| 0x802D5BB8 | `AddDesires__Q44Boss7Diablon10Controller4ImplFv` | `fn_802D5BB8__Q44Boss7Diablon10Controller4ImplFv` | g | `src/Game/DiablonController.cpp` |
| 0x802D5F24 | `SendAction__Q44Boss7Diablon5Parts9PartsBaseFRCQ44Boss7Diablon5Parts6Action` | `fn_802D5F24__Q44Boss7Diablon5Parts9PartsBaseFRCQ44Boss7Diablon5Parts6Action` | g | `include/Game/Diablon.h`, `src/Game/DiablonExecuter.cpp`, `src/Game/DiablonPartsBase.cpp` |
| 0x802D5FB0 | `TickChildren__Q44Boss7Diablon5Parts9PartsBaseFf` | `fn_802D5FB0__Q44Boss7Diablon5Parts9PartsBaseFf` | g | `include/Game/Diablon.h`, `src/Game/DiablonExecuter.cpp`, `src/Game/DiablonPartsBase.cpp` |
| 0x802D6444 | `SetAttackKinds__Q44Boss7Diablon5Parts4BodyFi` | `fn_802D6444__Q44Boss7Diablon5Parts4BodyFi` | g | `src/Game/DiablonPartsBody.cpp` |
| 0x802D6C18 | `CreateCapsules__Q44Boss7Diablon5Parts4BodyFv` | `fn_802D6C18__Q44Boss7Diablon5Parts4BodyFv` | g | `src/Game/DiablonPartsBody.cpp` |
| 0x802D6ED8 | `UpdateColliders__Q44Boss7Diablon5Parts4BodyFv` | `fn_802D6ED8__Q44Boss7Diablon5Parts4BodyFv` | g | `src/Game/DiablonPartsBody.cpp` |
| 0x802D70B0 | `HandleMotionEvents__Q44Boss7Diablon5Parts4BodyFv` | `fn_802D70B0__Q44Boss7Diablon5Parts4BodyFv` | g | `src/Game/DiablonPartsBody.cpp` |
| 0x802D8044 | `InstantiateRight__Q44Boss7Diablon5Parts11ChargeMeterFPQ44Boss7Diablon5Parts9PartsBaseRCQ25boost35shared_ptr<Q34Boss7Diablon7Diablon>PC6Mtx34f` | `fn_802D8044__Q44Boss7Diablon5Parts11ChargeMeterFPQ44Boss7Diablon5Parts9PartsBaseRCQ25boost35shared_ptr<Q34Boss7Diablon7Diablon>PC6Mtx34f` | g | `src/Game/DiablonPartsBody.cpp`, `src/Game/DiablonPartsChargeMeter.cpp` |
| 0x802D80A0 | `InstantiateLeft__Q44Boss7Diablon5Parts11ChargeMeterFPQ44Boss7Diablon5Parts9PartsBaseRCQ25boost35shared_ptr<Q34Boss7Diablon7Diablon>PC6Mtx34f` | `fn_802D80A0__Q44Boss7Diablon5Parts11ChargeMeterFPQ44Boss7Diablon5Parts9PartsBaseRCQ25boost35shared_ptr<Q34Boss7Diablon7Diablon>PC6Mtx34f` | g | `src/Game/DiablonPartsBody.cpp`, `src/Game/DiablonPartsChargeMeter.cpp` |
| 0x802D8CAC | `ReleaseBoss__Q228@unnamed@DiablonSetData_cpp@10DiablonSetFv` | `fn_802D8CAC__Q228@unnamed@DiablonSetData_cpp@10DiablonSetFv` | g | `src/Game/DiablonSetData.cpp` |
| 0x802D8F54 | `CreateBoss__Q228@unnamed@DiablonSetData_cpp@10DiablonSetFv` | `fn_802D8F54__Q228@unnamed@DiablonSetData_cpp@10DiablonSetFv` | g | `src/Game/DiablonSetData.cpp` |
| 0x802D911C | `SetOtherCharacter__Q228@unnamed@DiablonSetData_cpp@10DiablonSetFv` | `fn_802D911C__Q228@unnamed@DiablonSetData_cpp@10DiablonSetFv` | g | `src/Game/DiablonSetData.cpp` |
| 0x802DA29C | `SwitchBehavior__Q44Boss7Diablon8Executer4ImplFRCQ44Boss7Diablon8Behavior14InitializeArgs` | `fn_802DA29C__Q44Boss7Diablon8Executer4ImplFRCQ44Boss7Diablon8Behavior14InitializeArgs` | g | `src/Game/DiablonExecuter.cpp` |
| 0x802DA5D8 | `CreateBehavior__Q44Boss7Diablon8Executer4ImplFi` | `fn_802DA5D8__Q44Boss7Diablon8Executer4ImplFi` | g | `src/Game/DiablonExecuter.cpp` |
| 0x802DA7AC | `GetModelFlags__Q44Boss7Diablon5Parts9ModelBaseFv` | `fn_802DA7AC__Q44Boss7Diablon5Parts9ModelBaseFv` | g | `include/Game/Diablon.h`, `src/Game/DiablonPartsBody.cpp`, `src/Game/DiablonPartsModelBase.cpp` |
| 0x802DA7DC | `SetParentMatrix__Q44Boss7Diablon5Parts9ModelBaseFPC6Mtx34f` | `fn_802DA7DC__Q44Boss7Diablon5Parts9ModelBaseFPC6Mtx34f` | g | `include/Game/Diablon.h`, `src/Game/DiablonPartsModelBase.cpp` |
| 0x802DA7E8 | `GetParentMatrix__Q44Boss7Diablon5Parts9ModelBaseFv` | `fn_802DA7E8__Q44Boss7Diablon5Parts9ModelBaseFv` | g | `include/Game/Diablon.h`, `src/Game/DiablonPartsChargeMeter.cpp`, `src/Game/DiablonPartsHead.cpp`, `src/Game/DiablonPartsModelBase.cpp` |
| 0x802DA800 | `GetMotionIndex__Q44Boss7Diablon5Parts9ModelBaseFv` | `fn_802DA800__Q44Boss7Diablon5Parts9ModelBaseFv` | g | `include/Game/Diablon.h`, `src/Game/DiablonPartsModelBase.cpp`, `src/Game/DiablonPartsShoulder.cpp` |
| 0x802DA80C | `SetMotionSpeed__Q44Boss7Diablon5Parts9ModelBaseFf` | `fn_802DA80C__Q44Boss7Diablon5Parts9ModelBaseFf` | g | `include/Game/Diablon.h`, `src/Game/DiablonPartsBody.cpp`, `src/Game/DiablonPartsModelBase.cpp` |
| 0x802DABEC | `StoreNodes__Q44Boss7Diablon5Parts17UnkModel_802DB4D0Fv` | `fn_802DABEC__Q44Boss7Diablon5Parts17UnkModel_802DB4D0Fv` | g | `src/Game/DiablonPartsModelBase.cpp` |
| 0x802DAE5C | `SetupMotion__Q44Boss7Diablon5Parts17UnkModel_802DB4D0FPCQ44Boss7Diablon5Parts9ModelDesc` | `fn_802DAE5C__Q44Boss7Diablon5Parts17UnkModel_802DB4D0FPCQ44Boss7Diablon5Parts9ModelDesc` | g | `src/Game/DiablonPartsModelBase.cpp` |
| 0x802DBBE0 | `PlayEntry__Q26Player9SoundBaseFPC22UnkSoundEntry_80305C50i` | `fn_802DBBE0__Q26Player9SoundBaseFPC22UnkSoundEntry_80305C50i` | g | `include/Game/PlayerSoundBase.h`, `src/Game/PlayerSoundBase.cpp` |
| 0x802DDCC8 | `AddPosition__Q24Test7EffBeltFRC5Vec3f` | `fn_802DDCC8__Q24Test7EffBeltFRC5Vec3f` | g | `include/Game/EffBelt.h`, `src/Game/EffBelt.cpp`, `src/Game/EggShadowAndroid.cpp`, `src/Game/PlayerEffect.cpp` |
| 0x802DEECC | `Alpha__Q24Test12LocusHistoryFi` | `fn_802DEECC__Q24Test12LocusHistoryFi` | g | `src/Game/EffLocusMultiVtx.cpp` |
| 0x802DEEDC | `Vertices__Q24Test12LocusHistoryFv` | `fn_802DEEDC__Q24Test12LocusHistoryFv` | g | `src/Game/EffLocusMultiVtx.cpp` |
| 0x802E0548 | `GetCache__Fv` | `fn_802E0548__Fv` | g | `src/Game/TextureRasterCache.cpp` |
| 0x802E06A8 | `ReleaseTexture__FP9RwTexturePv` | `fn_802E06A8__FP9RwTexturePv` | g | `src/Game/TextureRasterCache.cpp` |
| 0x802E06E0 | `AddTexture__FP9RwTexturePv` | `fn_802E06E0__FP9RwTexturePv` | g | `src/Game/TextureRasterCache.cpp` |
| 0x802E12B8 | `pop_front__13DebugDispListFv` | `fn_802E12B8__13DebugDispListFv` | g | `src/Game/DebugDisp.cpp` |
| 0x802E1594 | `DrawLayer2__Q312SonicteamUSA6System9DebugDispFPv` | `fn_802E1594__Q312SonicteamUSA6System9DebugDispFPv` | g | `src/Game/DebugDisp.cpp` |
| 0x802E1780 | `DrawLayer1__Q312SonicteamUSA6System9DebugDispFPv` | `fn_802E1780__Q312SonicteamUSA6System9DebugDispFPv` | g | `src/Game/DebugDisp.cpp` |
| 0x802E192C | `DrawLayer0__Q312SonicteamUSA6System9DebugDispFPv` | `fn_802E192C__Q312SonicteamUSA6System9DebugDispFPv` | g | `src/Game/DebugDisp.cpp` |
| 0x802E2A2C | `SetAtomicSettings__24UnkClumpManager_800144C8FP8RpAtomicPv` | `fn_802E2A2C__24UnkClumpManager_800144C8FP8RpAtomicPv` | g | `src/Game/UnkClumpManager_800144C8.cpp` |
| 0x802E2A60 | `SetSettings__24UnkClumpManager_800144C8FP7RpClumpi` | `fn_802E2A60__24UnkClumpManager_800144C8FP7RpClumpi` | g | `src/Game/UnkClumpManager_800144C8.cpp` |
| 0x802E2B98 | `RednerDraw__10GiGameOverFR14RednerDrawArgs` | `fn_802E2B98__10GiGameOverFR14RednerDrawArgs` | g | `src/Game/GiGameOver.cpp` |
| 0x802E477C | `SetResult__22UnkMemoryCard_802E472CFi` | `fn_802E477C__22UnkMemoryCard_802E472CFi` | g | `include/Game/SaveCycle.h`, `include/Game/StageAction.h`, `src/Game/GoalAction.cpp`, `src/Game/Result2PAction.cpp` +6 more |
| 0x802E478C | `SetCardUsable__22UnkMemoryCard_802E472CFUc` | `fn_802E478C__22UnkMemoryCard_802E472CFUc` | g | `include/Game/SaveCycle.h`, `src/Game/SaveCycle.cpp`, `src/Game/SaveCycleCheck.cpp`, `src/Game/SaveCycleCheckModule.cpp` +2 more |
| 0x802E4C58 | `DrawWindow__23UnkSaveMessage_802E5B74CFv` | `fn_802E4C58__23UnkSaveMessage_802E5B74CFv` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x802E4F60 | `DrawText__23UnkSaveMessage_802E5B74Fv` | `fn_802E4F60__23UnkSaveMessage_802E5B74Fv` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x802E5220 | `Input__23UnkSaveMessage_802E5B74Fv` | `fn_802E5220__23UnkSaveMessage_802E5B74Fv` | g | `src/Game/SaveCycleMessage.cpp`, `src/Game/TVehicleCarMove.cpp` |
| 0x802EC130 | `ShowOnState__7MissionFQ25boost36shared_ptr<Q27Mission12BasicMessage>iQ27Mission12MissionState` | `fn_802EC130__7MissionFQ25boost36shared_ptr<Q27Mission12BasicMessage>iQ27Mission12MissionState` | g | `src/Game/BasicMessage.cpp` |
| 0x802ED870 | `CompareCount__7MissionFQ25boost36shared_ptr<Q27Mission12CountMessage>Q25boost36shared_ptr<Q27Mission12CountMessage>` | `fn_802ED870__7MissionFQ25boost36shared_ptr<Q27Mission12CountMessage>Q25boost36shared_ptr<Q27Mission12CountMessage>` | g | `src/Game/CountMessage.cpp` |
| 0x802EEB9C | `GetMessageCount__7MissionFi` | `fn_802EEB9C__7MissionFi` | g | `src/Game/MissionMessage.cpp` |
| 0x802EEBF8 | `GetMessageInfos__7MissionFi` | `fn_802EEBF8__7MissionFi` | g | `src/Game/MissionMessage.cpp` |
| 0x802EF60C | `CompareTime__7MissionFQ25boost36shared_ptr<Q27Mission12TimerMessage>Q25boost36shared_ptr<Q27Mission12TimerMessage>` | `fn_802EF60C__7MissionFQ25boost36shared_ptr<Q27Mission12TimerMessage>Q25boost36shared_ptr<Q27Mission12TimerMessage>` | g | `src/Game/TimerMessage.cpp` |
| 0x802F08F8 | `StopChargeEffect__Q36Weapon10ChaosSpear10ChaosSpearFv` | `fn_802F08F8__Q36Weapon10ChaosSpear10ChaosSpearFv` | g | `src/Game/WeaponChaosSpear.cpp` |
| 0x802F0974 | `StartChargeEffect__Q36Weapon10ChaosSpear10ChaosSpearFv` | `fn_802F0974__Q36Weapon10ChaosSpear10ChaosSpearFv` | g | `src/Game/WeaponChaosSpear.cpp` |
| 0x802F28A8 | `ShowLevelUpHint__FRCQ25boost29shared_ptr<Q36Player3Npc3Npc>ii` | `fn_802F28A8__FRCQ25boost29shared_ptr<Q36Player3Npc3Npc>ii` | g | `src/Game/NpcCommand.cpp`, `src/Game/NpcHint.cpp` |
| 0x802F2B40 | `ShowGreeting__FRCQ25boost31weak_ptr<Q26Player10PlayerBase>` | `fn_802F2B40__FRCQ25boost31weak_ptr<Q26Player10PlayerBase>` | g | `src/Game/NpcCommand.cpp`, `src/Game/NpcHint.cpp` |
| 0x802F2C1C | `ShowLevelHint__FRCQ25boost31weak_ptr<Q26Player10PlayerBase>` | `fn_802F2C1C__FRCQ25boost31weak_ptr<Q26Player10PlayerBase>` | g | `src/Game/Npc.cpp`, `src/Game/NpcHint.cpp` |
| 0x802F68C4 | `SetModel__10CityGadgetFv` | `fn_802F68C4__10CityGadgetFv` | g | `src/Game/CityGadget.cpp` |
| 0x802F75F8 | `CatchPlayer__10HelicopterFR15ColliDetectArgsb` | `fn_802F75F8__10HelicopterFR15ColliDetectArgsb` | g | `src/Game/Helicopter.cpp` |
| 0x802F7880 | `OnColliDetectBack__10HelicopterFR15ColliDetectArgs` | `fn_802F7880__10HelicopterFR15ColliDetectArgs` | g | `src/Game/Helicopter.cpp` |
| 0x802F78A4 | `OnColliDetectFront__10HelicopterFR15ColliDetectArgs` | `fn_802F78A4__10HelicopterFR15ColliDetectArgs` | g | `src/Game/Helicopter.cpp` |
| 0x802F78C8 | `HangCharacter__10HelicopterFQ25boost21shared_ptr<8CharInfo>` | `fn_802F78C8__10HelicopterFQ25boost21shared_ptr<8CharInfo>` | g | `src/Game/Helicopter.cpp` |
| 0x802F79A4 | `UpdateTilt__10HelicopterFf` | `fn_802F79A4__10HelicopterFf` | g | `src/Game/Helicopter.cpp` |
| 0x802F7C28 | `UpdateCircle__10HelicopterFf` | `fn_802F7C28__10HelicopterFf` | g | `src/Game/Helicopter.cpp` |
| 0x802F7CF8 | `UpdateStraight__10HelicopterFf` | `fn_802F7CF8__10HelicopterFf` | g | `src/Game/Helicopter.cpp` |
| 0x802FAA58 | `ShowEntry__Fi` | `fn_802FAA58__Fi` | g | `src/Game/EnemyHint.cpp` |
| 0x802FAAB8 | `GetEntry__Fi` | `fn_802FAAB8__Fi` | g | `src/Game/EnemyHint.cpp`, `src/Game/StageManager.cpp` |
| 0x802FAB88 | `ShowBossHint__9EnemyHintFi` | `fn_802FAB88__9EnemyHintFi` | g | `include/Game/EnemyHint.h`, `src/Game/EggLastMech.cpp`, `src/Game/EggLastMechAIState.cpp`, `src/Game/EggLastMechSlotSwitch.cpp` +1 more |
| 0x802FAC7C | `IsStopped__Q211EggLastMech11EggLastMechFv` | `fn_802FAC7C__Q211EggLastMech11EggLastMechFv` | g | `include/Effect/System/EffectElement.h`, `include/Game/EggLastMech.h`, `src/Game/EffectCommandExec.cpp`, `src/Game/EggLastMech.cpp` +1 more |
| 0x802FACE8 | `SpawnEffect__Q211EggLastMech11EggLastMechFi` | `fn_802FACE8__Q211EggLastMech11EggLastMechFi` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp`, `src/Game/EggLastMechAIState.cpp` |
| 0x802FB430 | `GetWeakPtr__Q211EggLastMech11EggLastMechFv` | `fn_802FB430__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp`, `src/Game/EggLastMechArea.cpp`, `src/Game/EggLastMechCamera.cpp` |
| 0x802FB504 | `GetPlayerOffset__Q211EggLastMech11EggLastMechFv` | `fn_802FB504__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp`, `src/Game/EggLastMechAIState.cpp` |
| 0x802FB644 | `StopSound__Q211EggLastMech11EggLastMechFi` | `fn_802FB644__Q211EggLastMech11EggLastMechFi` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp`, `src/Game/EggLastMechAIState.cpp` |
| 0x802FB670 | `OnMotionEvent__Q211EggLastMech11EggLastMechFR19EnemyMotionEventArg` | `fn_802FB670__Q211EggLastMech11EggLastMechFR19EnemyMotionEventArg` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp` |
| 0x802FBDE4 | `SetupCollider__Q211EggLastMech11EggLastMechFv` | `fn_802FBDE4__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp` |
| 0x802FC574 | `SetupRender__Q211EggLastMech11EggLastMechFv` | `fn_802FC574__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp` |
| 0x802FCB10 | `SetupCommand__Q211EggLastMech11EggLastMechFv` | `fn_802FCB10__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp` |
| 0x802FCE30 | `GetSharedPtr__Q211EggLastMech11EggLastMechFv` | `fn_802FCE30__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp` |
| 0x802FCE60 | `IsReady__Q211EggLastMech11EggLastMechFv` | `fn_802FCE60__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp`, `src/Game/EggLastMechSlot.cpp` |
| 0x802FCEDC | `StartFever__Q211EggLastMech11EggLastMechFi` | `fn_802FCEDC__Q211EggLastMech11EggLastMechFi` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp` |
| 0x802FCFBC | `UnlockState__Q211EggLastMech11EggLastMechFv` | `fn_802FCFBC__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp`, `src/Game/EggLastMechAIState.cpp` |
| 0x802FCFD0 | `LockState__Q211EggLastMech11EggLastMechFv` | `fn_802FCFD0__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp`, `src/Game/EggLastMechAIState.cpp` |
| 0x802FD2F8 | `CheckDeath__Q211EggLastMech11EggLastMechFv` | `fn_802FD2F8__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp` |
| 0x802FD384 | `OnSlotStop__Q211EggLastMech11EggLastMechFv` | `fn_802FD384__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMech.cpp`, `src/Game/EggLastMechSlot.cpp` |
| 0x802FDAC8 | `ShowResultHint__11EggLastMechFi` | `fn_802FDAC8__11EggLastMechFi` | g | `src/Game/EggLastMech.cpp` |
| 0x8030152C | `AttachParticle__Q28BAShield8BAShieldFv` | `fn_8030152C__Q28BAShield8BAShieldFv` | g | `src/Game/BAShield.cpp` |
| 0x80301674 | `Lower__Q28BAShield8BAShieldFv` | `fn_80301674__Q28BAShield8BAShieldFv` | g | `src/Game/BAShield.cpp` |
| 0x803028B0 | `Toggle__Q28BASwitch8BASwitchFv` | `fn_803028B0__Q28BASwitch8BASwitchFv` | g | `src/Game/BASwitch.cpp` |
| 0x80305260 | `DeleteLauncher__Q26Effect3PJSFPQ36Effect3PJS8Launcher` | `fn_80305260__Q26Effect3PJSFPQ36Effect3PJS8Launcher` | g | `src/Game/EffectPJS.cpp` |
| 0x80305AF0 | `SetEnabled__28UnkVibrationSetting_80305AD8Fb` | `fn_80305AF0__28UnkVibrationSetting_80305AD8Fb` | g | `src/Game/AdvOption.cpp`, `src/Game/SaveCycleCheck.cpp`, `src/Game/SaveCycleLoad.cpp`, `src/Game/SystemSettings.cpp` |
| 0x80306FEC | `GetWingAngle__29DevilDoomCtrlUnit_WingControlFv` | `fn_80306FEC__29DevilDoomCtrlUnit_WingControlFv` | g | `include/Game/DevilDoomCtrlUnit.h`, `src/Game/DevilDoomCtrlUnit.cpp` |
| 0x803102A8 | `GetObject14__Q211EggLastMech16UnkPart_80334C78Fv` | `fn_803102A8__Q211EggLastMech16UnkPart_80334C78Fv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMechAIState.cpp` |
| 0x803102B0 | `GetPartF8__Q211EggLastMech11EggLastMechFv` | `fn_803102B0__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMechAIState.cpp` |
| 0x803102B8 | `GetTimer__Q211EggLastMech11EggLastMechFv` | `fn_803102B8__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMechAIState.cpp` |
| 0x80311710 | `GetSlot__Q211EggLastMech11EggLastMechFv` | `fn_80311710__Q211EggLastMech11EggLastMechFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMechAIState.cpp`, `src/Game/EggLastMechSlotSwitch.cpp` |
| 0x80311900 | `UpdateMoveMotion__11EggLastMechFPQ211EggLastMech11EggLastMech` | `fn_80311900__11EggLastMechFPQ211EggLastMech11EggLastMech` | g | `src/Game/EggLastMechAIState.cpp` |
| 0x80312090 | `PlayEventSound__11EggLastMechFPQ211EggLastMech11EggLastMech` | `fn_80312090__11EggLastMechFPQ211EggLastMech11EggLastMech` | g | `src/Game/EggLastMechAIState.cpp` |
| 0x80312584 | `StartPlayerEffect2__11EggLastMechFRCQ25boost21shared_ptr<8CharInfo>` | `fn_80312584__11EggLastMechFRCQ25boost21shared_ptr<8CharInfo>` | g | `src/Game/EggLastMechAIState.cpp` |
| 0x803125B4 | `StartPlayerEffect__11EggLastMechFRQ25boost21shared_ptr<8CharInfo>` | `fn_803125B4__11EggLastMechFRQ25boost21shared_ptr<8CharInfo>` | g | `src/Game/EggLastMechAIState.cpp` |
| 0x80312600 | `AddScore__11EggLastMechFv` | `fn_80312600__11EggLastMechFv` | g | `src/Game/EggLastMechAIState.cpp` |
| 0x803127CC | `GetTimeLeft__Q211EggLastMech17EggLastMechCameraFv` | `fn_803127CC__Q211EggLastMech17EggLastMechCameraFv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMechAIState.cpp`, `src/Game/EggLastMechCamera.cpp` |
| 0x80314190 | `IsAllDifferent__Q211EggLastMech20UnkSlotLine_803141C4Fv` | `fn_80314190__Q211EggLastMech20UnkSlotLine_803141C4Fv` | g | `include/Game/EggLastMech.h`, `src/Game/EggLastMechAIState.cpp`, `src/Game/EggLastMechSlot.cpp` |
| 0x8031601C | `CreateLocal__FPv` | `fn_8031601C__FPv` | g | `src/Game/GunLift.cpp` |
| 0x80316068 | `CreateExpress__FPv` | `fn_80316068__FPv` | g | `src/Game/GunLift.cpp` |
| 0x8031641C | `UpdateTransforms__Q27Vehicle7GunLiftFf` | `fn_8031641C__Q27Vehicle7GunLiftFf` | g | `src/Game/GunLift.cpp` |
| 0x8031675C | `IsGunLiftPath__FPC22UnkPathRecord_8001CDA0` | `fn_8031675C__FPC22UnkPathRecord_8001CDA0` | g | `src/Game/GunLift.cpp` |
| 0x8031A058 | `SetPitchLimits__Q211EggLastMech22UnkCameraCtrl_8031A268Fff` | `fn_8031A058__Q211EggLastMech22UnkCameraCtrl_8031A268Fff` | g | `include/Game/EggLastMech.h`, `src/Game/BossCameraLamborghini.cpp`, `src/Game/DiablonPartsCameraControl.cpp` |
| 0x8031A95C | `Limit__Q34Boss6Camera15LamborghiniImplFRC5Vec3fRC5Vec3fRC5Vec2f` | `fn_8031A95C__Q34Boss6Camera15LamborghiniImplFRC5Vec3fRC5Vec3fRC5Vec2f` | g | `src/Game/BossCameraLamborghini.cpp` |
| 0x8031AA4C | `SetBossRange__Q34Boss6Camera15LamborghiniImplFPC5Vec2f` | `fn_8031AA4C__Q34Boss6Camera15LamborghiniImplFPC5Vec2f` | g | `src/Game/BossCameraLamborghini.cpp` |
| 0x8031AA60 | `SetBossOffset__Q34Boss6Camera15LamborghiniImplFPC5Vec3f` | `fn_8031AA60__Q34Boss6Camera15LamborghiniImplFPC5Vec3f` | g | `src/Game/BossCameraLamborghini.cpp` |
| 0x8031AAA0 | `SetPlayerRange__Q34Boss6Camera15LamborghiniImplFPC5Vec2f` | `fn_8031AAA0__Q34Boss6Camera15LamborghiniImplFPC5Vec2f` | g | `src/Game/BossCameraLamborghini.cpp` |
| 0x8031AAB4 | `SetPlayerOffset__Q34Boss6Camera15LamborghiniImplFPC5Vec3f` | `fn_8031AAB4__Q34Boss6Camera15LamborghiniImplFPC5Vec3f` | g | `src/Game/BossCameraLamborghini.cpp` |
| 0x8031BB70 | `GetFrontDistance__Q44Boss7Diablon8Behavior4MoveFv` | `fn_8031BB70__Q44Boss7Diablon8Behavior4MoveFv` | g | `src/Game/DiablonBehaviorMove.cpp` |
| 0x8031C240 | `IsTargetOutOfRange__Q44Boss7Diablon6Desire4MoveFv` | `fn_8031C240__Q44Boss7Diablon6Desire4MoveFv` | g | `src/Game/DiablonDesireMove.cpp` |
| 0x8031C61C | `StopHitEffect__Q44Boss7Diablon5Parts4BeamFv` | `fn_8031C61C__Q44Boss7Diablon5Parts4BeamFv` | g | `src/Game/DiablonPartsBeam.cpp` |
| 0x8031C698 | `UpdateHitEffect__Q44Boss7Diablon5Parts4BeamFPC5Vec3fPC5Vec3f` | `fn_8031C698__Q44Boss7Diablon5Parts4BeamFPC5Vec3fPC5Vec3f` | g | `src/Game/DiablonPartsBeam.cpp` |
| 0x8031C74C | `StopCharge__Q44Boss7Diablon5Parts4BeamFv` | `fn_8031C74C__Q44Boss7Diablon5Parts4BeamFv` | g | `src/Game/DiablonPartsBeam.cpp` |
| 0x8031D4CC | `StartBeam__Q44Boss7Diablon5Parts4BeamFv` | `fn_8031D4CC__Q44Boss7Diablon5Parts4BeamFv` | g | `src/Game/DiablonPartsBeam.cpp` |
| 0x8031E3B0 | `StartGroundEffect__Q44Boss7Diablon5Parts4BombFv` | `fn_8031E3B0__Q44Boss7Diablon5Parts4BombFv` | g | `src/Game/DiablonPartsBomb.cpp` |
| 0x80322B0C | `Float__30DevilDoomCtrlUnit_PsychoObjectFf` | `fn_80322B0C__30DevilDoomCtrlUnit_PsychoObjectFf` | g | `src/Game/DevilDoomCtrlUnitPsychoObject.cpp` |
| 0x80322BCC | `GetHome__30DevilDoomCtrlUnit_PsychoObjectFv` | `fn_80322BCC__30DevilDoomCtrlUnit_PsychoObjectFv` | g | `src/Game/BkChaos.cpp`, `src/Game/DevilDoomCtrlUnitPsychoObject.cpp`, `src/Game/EggPierrotAI.cpp` |
| 0x80324070 | `UpdateAngles__37DevilDoomCtrlUnit_PsychoObjectControlFv` | `fn_80324070__37DevilDoomCtrlUnit_PsychoObjectControlFv` | g | `include/Game/DevilDoomCtrlUnit.h`, `src/Game/DevilDoomCtrlUnitPsychoObject.cpp` |
| 0x80325734 | `Vanish__21DevilDoomCtrlUnit_BitFv` | `fn_80325734__21DevilDoomCtrlUnit_BitFv` | g | `src/Game/DevilDoomCtrlUnitBit.cpp` |
| 0x80325A3C | `EndCharge__21DevilDoomCtrlUnit_BitFv` | `fn_80325A3C__21DevilDoomCtrlUnit_BitFv` | g | `src/Game/DevilDoomCtrlUnitBit.cpp` |
| 0x80327680 | `ResetGroups__34DevilDoomCtrlUnit_BitAttackControlFv` | `fn_80327680__34DevilDoomCtrlUnit_BitAttackControlFv` | g | `include/Game/DevilDoomCtrlUnit.h`, `src/Game/DevilDoomCtrlUnitBit.cpp` |
| 0x803281B0 | `AttachFrame__24UnkFrameEffects_803284B4FP7RwFramePv` | `fn_803281B0__24UnkFrameEffects_803284B4FP7RwFramePv` | g | `src/Game/ClumpFrameEffects.cpp` |
| 0x8032DE1C | `ShowResult__Q311EggLastMech21EggLastMechSlotDisp2D4ImplFii` | `fn_8032DE1C__Q311EggLastMech21EggLastMechSlotDisp2D4ImplFii` | g | `src/Game/EggLastMechSlotDisp2D.cpp` |
| 0x80330E54 | `CountSavePoints__15SavePointSelectFP21UnkPlacement_800C9CD0Pv` | `fn_80330E54__15SavePointSelectFP21UnkPlacement_800C9CD0Pv` | g | `src/Game/SavePointSelect.cpp` |
| 0x80330FAC | `GetSelected__Q215SavePointSelect19SavePointSelectImplFv` | `fn_80330FAC__Q215SavePointSelect19SavePointSelectImplFv` | g | `src/Game/SavePointSelect.cpp` |
| 0x803311D4 | `IsInterrupted__Q215SavePointSelect19SavePointSelectImplFv` | `fn_803311D4__Q215SavePointSelect19SavePointSelectImplFv` | g | `src/Game/SavePointSelect.cpp` |
| 0x803312B0 | `UpdateClose__Q215SavePointSelect19SavePointSelectImplFf` | `fn_803312B0__Q215SavePointSelect19SavePointSelectImplFf` | g | `src/Game/SavePointSelect.cpp` |
| 0x80331388 | `UpdateSelect__Q215SavePointSelect19SavePointSelectImplFf` | `fn_80331388__Q215SavePointSelect19SavePointSelectImplFf` | g | `src/Game/SavePointSelect.cpp` |
| 0x80332FC4 | `GetPadState__FP20UnkPadState_8040DD24` | `fn_80332FC4__FP20UnkPadState_8040DD24` | g | `src/Game/ProgressiveModeCheck.cpp` |
| 0x803334F0 | `IsLineDrawn__28UnkVehicleColliMove_8033377CFv` | `fn_803334F0__28UnkVehicleColliMove_8033377CFv` | g | `src/Game/VehicleAirSaucer.cpp`, `src/Game/VehicleColliMove.cpp`, `src/Game/VehicleWalker.cpp` |
| 0x80333540 | `IsLanding__28UnkVehicleColliMove_8033377CFv` | `fn_80333540__28UnkVehicleColliMove_8033377CFv` | g | `src/Game/VehicleAirSaucer.cpp`, `src/Game/VehicleColliMove.cpp` |
| 0x80333568 | `ClearOnGround__28UnkVehicleColliMove_8033377CFv` | `fn_80333568__28UnkVehicleColliMove_8033377CFv` | g | `src/Game/VehicleAirSaucer.cpp`, `src/Game/VehicleColliMove.cpp`, `src/Game/VehicleWalker.cpp` |
| 0x80333700 | `SetTrackGround__28UnkVehicleColliMove_8033377CFUc` | `fn_80333700__28UnkVehicleColliMove_8033377CFUc` | g | `src/Game/VehicleAirSaucer.cpp`, `src/Game/VehicleColliMove.cpp` |
| 0x80333708 | `TickGround__28UnkVehicleColliMove_8033377CFf` | `fn_80333708__28UnkVehicleColliMove_8033377CFf` | g | `src/Game/VehicleAirSaucer.cpp`, `src/Game/VehicleColliMove.cpp`, `src/Game/VehicleWalker.cpp` |
| 0x803337EC | `Settle__FRC5Vec3fRC5Vec3ff` | `fn_803337EC__FRC5Vec3fRC5Vec3ff` | g | `src/Game/VehicleColliMove.cpp` |
| 0x80334734 | `GetPlacement__25UnkPathMoverImpl_803348C8FP5Vec3fP5Vec3fP5Vec3f` | `fn_80334734__25UnkPathMoverImpl_803348C8FP5Vec3fP5Vec3fP5Vec3f` | g | `src/Game/TEnemySetTask.cpp`, `src/Game/VehiclePathMove.cpp` |
| 0x803348FC | `IsVehiclePath__FPCUl` | `fn_803348FC__FPCUl` | g | `src/Game/VehiclePathMove.cpp` |
| 0x80335A80 | `GetDamageCallback__23AttackCallbackContainerFv` | `fn_80335A80__23AttackCallbackContainerFv` | g | `include/Game/BossCtrlUnit.h`, `src/Game/BlackBullCtrlUnit.cpp`, `src/Game/BlackDoomCtrlUnit.cpp`, `src/Game/BossCallbackContainer.cpp` +5 more |
| 0x80335D6C | `GetEndCallback__23AttackCallbackContainerFv` | `fn_80335D6C__23AttackCallbackContainerFv` | g | `include/Game/BossCtrlUnit.h`, `src/Game/BossCallbackContainer.cpp` |
| 0x80335FFC | `GetHitCallback__23AttackCallbackContainerFv` | `fn_80335FFC__23AttackCallbackContainerFv` | g | `include/Game/BossCtrlUnit.h`, `src/Game/BlackBull0412ModeCtrlUnit.cpp`, `src/Game/BlackBullCtrlUnit.cpp`, `src/Game/BlackDoomCtrlUnit.cpp` +5 more |
| 0x8033637C | `GetCallback__23MotionCallbackContainerFv` | `fn_8033637C__23MotionCallbackContainerFv` | g | `include/Game/BossCtrlUnit.h`, `src/Game/BlackBull0412ModeCtrlUnit.cpp`, `src/Game/BlackBullCtrlUnit.cpp`, `src/Game/BossCallbackContainer.cpp` +2 more |
| 0x80337300 | `SetFlag__Q34Boss6Desire13DesireManagerFib` | `fn_80337300__Q34Boss6Desire13DesireManagerFib` | g | `include/Game/BossDesireManager.h`, `include/Game/Mission.h`, `src/Game/BossDesireManager.cpp`, `src/Game/DebugMissionClearCollision.cpp` +4 more |
| 0x80338560 | `KeepAway__Q56Player3Npc9BossSonic6Desire4MoveFv` | `fn_80338560__Q56Player3Npc9BossSonic6Desire4MoveFv` | g | `src/Game/BossSonicDesireMove.cpp` |
| 0x80338C74 | `Nearest__Q46Player3Npc9BossSonic6DesireFRCQ25boost29shared_ptr<Q36Player3Npc3Npc>PC5Vec3fi` | `fn_80338C74__Q46Player3Npc9BossSonic6DesireFRCQ25boost29shared_ptr<Q36Player3Npc3Npc>PC5Vec3fi` | g | `src/Game/BossSonicDesireMove.cpp` |
| 0x80338D38 | `Offset__Q46Player3Npc9BossSonic6DesireFRCQ25boost21shared_ptr<8CharInfo>RC5Vec3f` | `fn_80338D38__Q46Player3Npc9BossSonic6DesireFRCQ25boost21shared_ptr<8CharInfo>RC5Vec3f` | g | `src/Game/BossSonicDesireMove.cpp` |
| 0x80338DAC | `Distance__Q46Player3Npc9BossSonic6DesireFRCQ25boost21shared_ptr<8CharInfo>RCQ25boost21shared_ptr<8CharInfo>` | `fn_80338DAC__Q46Player3Npc9BossSonic6DesireFRCQ25boost21shared_ptr<8CharInfo>RCQ25boost21shared_ptr<8CharInfo>` | g | `include/Game/RangeBase.h`, `src/Game/BossSonicDesireMove.cpp` |
| 0x80339D8C | `EndDodge__Q36Player3Npc9BossSonicFRCQ25boost50shared_ptr<Q46Player3Npc9BossSonic13BossSonicWork>` | `fn_80339D8C__Q36Player3Npc9BossSonicFRCQ25boost50shared_ptr<Q46Player3Npc9BossSonic13BossSonicWork>` | g | `src/Game/BossSonicSubControlDodge.cpp` |
| 0x80339DF0 | `StartDodge__Q36Player3Npc9BossSonicFRCQ25boost50shared_ptr<Q46Player3Npc9BossSonic13BossSonicWork>` | `fn_80339DF0__Q36Player3Npc9BossSonicFRCQ25boost50shared_ptr<Q46Player3Npc9BossSonic13BossSonicWork>` | g | `src/Game/BossSonicSubControlDodge.cpp` |
| 0x8033A1CC | `CanAttack__Q56Player3Npc9BossSonic6Desire6AttackFv` | `fn_8033A1CC__Q56Player3Npc9BossSonic6Desire6AttackFv` | g | `src/Game/BossSonicDesireAttack.cpp` |
| 0x8033AE90 | `PlaceInViewport__16VehicleArrowImplFQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>l` | `fn_8033AE90__16VehicleArrowImplFQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>l` | g | `src/Game/VehicleArrow.cpp` |
| 0x8033D7E4 | `GetRestartPoint__FP5Vec3fPQ237@unnamed@BossSonicControlRestart_cpp@14ControlRestart` | `fn_8033D7E4__FP5Vec3fPQ237@unnamed@BossSonicControlRestart_cpp@14ControlRestart` | g | `src/Game/BossSonicControlRestart.cpp` |
| 0x8033DE98 | `EndGuard__Q26Player11BarrierImplFv` | `fn_8033DE98__Q26Player11BarrierImplFv` | g | `include/Game/PlayerBarrier.h`, `src/Game/PlayerBarrier.cpp` |
| 0x8033DF68 | `StartGuard__Q26Player11BarrierImplFv` | `fn_8033DF68__Q26Player11BarrierImplFv` | g | `include/Game/PlayerBarrier.h`, `src/Game/PlayerBarrier.cpp` |
| 0x8033E09C | `RemoveEffect__Q26Player11BarrierImplFv` | `fn_8033E09C__Q26Player11BarrierImplFv` | g | `include/Game/PlayerBarrier.h`, `src/Game/PlayerBarrier.cpp` |
| 0x8033FC58 | `RemoveCollider__Q237@unnamed@PlayerBarrierHeatEffect_cpp@10HeatEffectFv` | `fn_8033FC58__Q237@unnamed@PlayerBarrierHeatEffect_cpp@10HeatEffectFv` | g | `src/Game/PlayerBarrierHeatEffect.cpp` |
| 0x80340EFC | `BuildLines__Q37AdvReal8Synopsis4ImplFv` | `fn_80340EFC__Q37AdvReal8Synopsis4ImplFv` | g | `src/Game/AdvSynopsis.cpp` |
| 0x803413D0 | `UpdatePattern__Q37AdvReal8Synopsis4ImplFv` | `fn_803413D0__Q37AdvReal8Synopsis4ImplFv` | g | `src/Game/AdvSynopsis.cpp` |
| 0x80341E00 | `Scroll__Q37AdvReal9StaffRoll13StaffRollTaskFf` | `fn_80341E00__Q37AdvReal9StaffRoll13StaffRollTaskFf` | g | `src/Game/AdvStaffRoll.cpp` |
| 0x803424B0 | `ParseEscape__Q37AdvReal9StaffRoll4FontFPCc` | `fn_803424B0__Q37AdvReal9StaffRoll4FontFPCc` | g | `include/Game/AdvStaffRoll.h`, `src/Game/AdvStaffRollFont.cpp` |
| 0x80342794 | `DrawLogo__Q37AdvReal9StaffRoll4FontFllPCc` | `fn_80342794__Q37AdvReal9StaffRoll4FontFllPCc` | g | `include/Game/AdvStaffRoll.h`, `src/Game/AdvStaffRollFont.cpp` |
| 0x80342960 | `DrawGlyph__Q37AdvReal9StaffRoll4FontFPllUc` | `fn_80342960__Q37AdvReal9StaffRoll4FontFPllUc` | g | `include/Game/AdvStaffRoll.h`, `src/Game/AdvStaffRollFont.cpp` |
| 0x80342B94 | `DrawLine__Q37AdvReal9StaffRoll4FontFPCQ37AdvReal9StaffRoll4Line` | `fn_80342B94__Q37AdvReal9StaffRoll4FontFPCQ37AdvReal9StaffRoll4Line` | g | `include/Game/AdvStaffRoll.h`, `src/Game/AdvStaffRollFont.cpp`, `src/Game/AdvStaffRollText.cpp` |
| 0x80342CDC | `BindTexture__Q37AdvReal9StaffRoll4FontFv` | `fn_80342CDC__Q37AdvReal9StaffRoll4FontFv` | g | `include/Game/AdvStaffRoll.h`, `src/Game/AdvStaffRollFont.cpp`, `src/Game/AdvStaffRollText.cpp` |
| 0x80342E90 | `BuildList__Q37AdvReal9StaffRoll5MovieFPCQ37AdvReal9StaffRoll7Context` | `fn_80342E90__Q37AdvReal9StaffRoll5MovieFPCQ37AdvReal9StaffRoll7Context` | g | `include/Game/AdvStaffRoll.h`, `src/Game/AdvStaffRollMovie.cpp` |
| 0x8034306C | `DrawFade__Q37AdvReal9StaffRoll5MovieFllf` | `fn_8034306C__Q37AdvReal9StaffRoll5MovieFllf` | g | `include/Game/AdvStaffRoll.h`, `src/Game/AdvStaffRollMovie.cpp` |
| 0x80343228 | `DrawFrame__Q37AdvReal9StaffRoll5MovieFllf` | `fn_80343228__Q37AdvReal9StaffRoll5MovieFllf` | g | `include/Game/AdvStaffRoll.h`, `src/Game/AdvStaffRollMovie.cpp` |
| 0x80343568 | `UpdateMovie__Q37AdvReal9StaffRoll5MovieFPQ37AdvReal9StaffRoll7Context` | `fn_80343568__Q37AdvReal9StaffRoll5MovieFPQ37AdvReal9StaffRoll7Context` | g | `include/Game/AdvStaffRoll.h`, `src/Game/AdvStaffRollMovie.cpp` |
| 0x80344140 | `WaitFade__Q37AdvReal4Logo4ImplFv` | `fn_80344140__Q37AdvReal4Logo4ImplFv` | g | `src/Game/AdvLogo.cpp` |
| 0x80344E78 | `ShowItem__Q28ItemIcon7ManagerFiii` | `fn_80344E78__Q28ItemIcon7ManagerFiii` | g | `src/Game/ItemIconManagerTask.cpp`, `src/Game/PlayerCommands.cpp` |
| 0x80344F70 | `CreateTask__Q28ItemIcon7ManagerFv` | `fn_80344F70__Q28ItemIcon7ManagerFv` | g | `src/Game/ItemIconManagerTask.cpp`, `src/Game/TGameInfomation.cpp` |
| 0x8034781C | `ShowAlways__22UnkVehicleGun_80347A18Fv` | `fn_8034781C__22UnkVehicleGun_80347A18Fv` | g | `src/Game/VehicleGun.cpp`, `src/Game/VehicleWalker.cpp` |
| 0x8034785C | `HideWithCamera__22UnkVehicleGun_80347A18Fv` | `fn_8034785C__22UnkVehicleGun_80347A18Fv` | g | `src/Game/VehicleGun.cpp`, `src/Game/VehicleWalker.cpp` |
| 0x80347888 | `StopAim__22UnkVehicleGun_80347A18Fv` | `fn_80347888__22UnkVehicleGun_80347A18Fv` | g | `src/Game/VehicleGun.cpp`, `src/Game/VehicleWalker.cpp` |
| 0x803478B4 | `StartAim__22UnkVehicleGun_80347A18Fv` | `fn_803478B4__22UnkVehicleGun_80347A18Fv` | g | `src/Game/VehicleGun.cpp`, `src/Game/VehicleWalker.cpp` |
| 0x803478E0 | `StopFire__22UnkVehicleGun_80347A18Fv` | `fn_803478E0__22UnkVehicleGun_80347A18Fv` | g | `src/Game/VehicleGun.cpp`, `src/Game/VehicleWalker.cpp` |
| 0x8034790C | `StartFire__22UnkVehicleGun_80347A18Fv` | `fn_8034790C__22UnkVehicleGun_80347A18Fv` | g | `src/Game/VehicleGun.cpp`, `src/Game/VehicleWalker.cpp` |
| 0x803481C0 | `TurnGun__FP19_stMtnCallbackParam` | `fn_803481C0__FP19_stMtnCallbackParam` | g | `src/Game/VehicleGun.cpp` |
| 0x80348388 | `ReadBarrel__FP19_stMtnCallbackParam` | `fn_80348388__FP19_stMtnCallbackParam` | g | `src/Game/VehicleGun.cpp` |
| 0x80348404 | `MoveSlide__FP19_stMtnCallbackParam` | `fn_80348404__FP19_stMtnCallbackParam` | g | `src/Game/VehicleGun.cpp` |
| 0x803484BC | `FindAim__FPC6Mtx34f` | `fn_803484BC__FPC6Mtx34f` | g | `src/Game/VehicleGun.cpp` |
| 0x80348F40 | `GetTask__23UnkEventHolder_801723E0Fv` | `fn_80348F40__23UnkEventHolder_801723E0Fv` | g | `include/Game/PjsEventAction.h`, `src/Game/GoalAction.cpp`, `src/Game/PjsEventActionFade.cpp`, `src/Game/PjsEventActionManager.cpp` +3 more |
| 0x80349800 | `IsRepeated__16UnkPads_80051734FUlUlii` | `fn_80349800__16UnkPads_80051734FUlUlii` | g | `src/Game/GamePeripheralTask.cpp`, `src/Game/PadButtons.cpp` |
| 0x8034A1D4 | `GetMouse__Fv` | `fn_8034A1D4__Fv` | g | `src/Game/GamePeripheralTask.cpp` |
| 0x8034A6E4 | `AddRequestWithPos__28UnkVibrationManager_80177F38FfQ25boost39shared_ptr<Q29Vibration13RequestHandle>iiPCQ29Vibration7PatternPC5Vec3fii` | `fn_8034A6E4__28UnkVibrationManager_80177F38FfQ25boost39shared_ptr<Q29Vibration13RequestHandle>iiPCQ29Vibration7PatternPC5Vec3fii` | g | `src/Game/VibrationManagerTask.cpp` |
| 0x8034B214 | `IsValidPlayer__28UnkVibrationManager_80177F38Fi` | `fn_8034B214__28UnkVibrationManager_80177F38Fi` | g | `src/Game/VibrationManagerTask.cpp` |
| 0x8034B25C | `GetUnit__28UnkVibrationManager_80177F38Fi` | `fn_8034B25C__28UnkVibrationManager_80177F38Fi` | g | `src/Game/VibrationManagerTask.cpp` |
| 0x8034B280 | `GetPad__28UnkVibrationManager_80177F38Fi` | `fn_8034B280__28UnkVibrationManager_80177F38Fi` | g | `src/Game/VibrationManagerTask.cpp` |
| 0x8034D0D4 | `Falloff__Q29Vibration15ManagerUnitImplFPC5Vec3fPC5Vec3f` | `fn_8034D0D4__Q29Vibration15ManagerUnitImplFPC5Vec3fPC5Vec3f` | g | `src/Game/VibrationManagerUnit.cpp` |
| 0x8034D144 | `IsEnded__Q29Vibration15ManagerUnitImplFRCQ25boost32shared_ptr<Q29Vibration7Request>` | `fn_8034D144__Q29Vibration15ManagerUnitImplFRCQ25boost32shared_ptr<Q29Vibration7Request>` | g | `src/Game/VibrationManagerUnit.cpp` |
| 0x8034F01C | `SetLevel__Q29Vibration8ServerGCFff` | `fn_8034F01C__Q29Vibration8ServerGCFff` | g | `include/Game/VibrationServer.h`, `src/Game/VibrationManagerUnit.cpp`, `src/Game/VibrationServerGC.cpp`, `src/Game/gcaxSndVoice.c` |
| 0x8034F1D0 | `StartBurst__Q27Vehicle6EffectFPv` | `fn_8034F1D0__Q27Vehicle6EffectFPv` | g | `include/Game/VehicleEffect.h`, `src/Game/BirdBase.cpp`, `src/Game/TVehicleCarMove.cpp`, `src/Game/VehicleAirSaucer.cpp` +2 more |
| 0x80350870 | `OnProjectLoaded__11StageActionFP15Result2PRequest` | `fn_80350870__11StageActionFP15Result2PRequest` | g | `src/Game/Result2PAction.cpp` |
| 0x803546C0 | `Front__26UnkFlashbackQueue_803546C0Fv` | `fn_803546C0__26UnkFlashbackQueue_803546C0Fv` | g | `include/Game/FlashbackQueue.h`, `src/Game/FlashbackAction.cpp`, `src/Game/FlashbackQueue.cpp`, `src/Game/StageSequencePlayFlashback.cpp` |
| 0x8035562C | `Is__21UnkAttackHit_803556FCCFRCQ25boost63weak_ptr<Q412SonicteamUSA6System10CharaColli16CharaColliAttack>` | `fn_8035562C__21UnkAttackHit_803556FCCFRCQ25boost63weak_ptr<Q412SonicteamUSA6System10CharaColli16CharaColliAttack>` | g | `src/Game/UnkAttackHitList_803555CC.cpp` |
| 0x80355DAC | `Bind__Q27AdvReal12AdvCsdEffectF21UnkCsdHandle_80042DF0` | `fn_80355DAC__Q27AdvReal12AdvCsdEffectF21UnkCsdHandle_80042DF0` | g | `include/Game/AdvCsdEffect.h`, `src/Game/AdvCsdEffect.cpp` |
| 0x80358908 | `GetStickRange__Q213PJSPeripheral12ManagerImpGcFiPQ49Sonicteam6System10Peripheral10StickRange` | `fn_80358908__Q213PJSPeripheral12ManagerImpGcFiPQ49Sonicteam6System10Peripheral10StickRange` | g | `include/Game/SonicteamPeripheral.h`, `src/Game/ManagerImpGc.cpp`, `src/Game/SonicteamPadManager.cpp` |
| 0x80358AE8 | `GetPadCount__Q213PJSPeripheral12ManagerImpGcFv` | `fn_80358AE8__Q213PJSPeripheral12ManagerImpGcFv` | g | `include/Game/SonicteamPeripheral.h`, `src/Game/ManagerImpGc.cpp`, `src/Game/SonicteamPadManager.cpp` |
| 0x80358B64 | `ConvertSticks__13PJSPeripheralFPQ49Sonicteam6System10Peripheral8PadStatePC21UnkPadStatus_803801FC` | `fn_80358B64__13PJSPeripheralFPQ49Sonicteam6System10Peripheral8PadStatePC21UnkPadStatus_803801FC` | g | `src/Game/ManagerImpGc.cpp` |
| 0x803591BC | `ThreadMain__Q212SonicteamUSA6SystemFPv` | `fn_803591BC__Q212SonicteamUSA6SystemFPv` | g | `src/Game/Thread.cpp` |
| 0x8035925C | `OnExit__Q312SonicteamUSA6System6ThreadFv` | `fn_8035925C__Q312SonicteamUSA6System6ThreadFv` | g | `include/Game/Thread.h`, `src/Game/Thread.cpp` |
| 0x8035947C | `Reap__22UnkThreadList_801E2178Fv` | `fn_8035947C__22UnkThreadList_801E2178Fv` | g | `include/Game/Thread.h`, `src/Game/GameSystem.cpp`, `src/Game/Thread.cpp` |
| 0x80359510 | `Unregister__22UnkThreadList_801E2178Fl` | `fn_80359510__22UnkThreadList_801E2178Fl` | g | `include/Game/Thread.h`, `src/Game/Thread.cpp` |
| 0x8035B014 | `ShowUnlocks__Q39SaveCycle4Save4ImplFv` | `fn_8035B014__Q39SaveCycle4Save4ImplFv` | g | `src/Game/SaveCycleSave.cpp` |
| 0x8035BA0C | `PackFloat2__Q24Chao3CSDFff` | `fn_8035BA0C__Q24Chao3CSDFff` | g | `src/Game/csdAccess.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x8035BA28 | `FindIndex__Q24Chao3CSDFPCQ34Chao3CSD10SNameIndexlPCc` | `fn_8035BA28__Q24Chao3CSDFPCQ34Chao3CSD10SNameIndexlPCc` | g | `src/Game/csdAccess.cpp`, `src/Game/csdMotionPalette.cpp` |
| 0x8035BA84 | `FindNode__Q24Chao3CSDFPcPCQ34Chao3CSD10SSceneNode` | `fn_8035BA84__Q24Chao3CSDFPcPCQ34Chao3CSD10SSceneNode` | g | `src/Game/MotionPlayWork.cpp`, `src/Game/csdAccess.cpp` |
| 0x8035BEDC | `HasSeparator__Q24Chao3CSDFPCc` | `fn_8035BEDC__Q24Chao3CSDFPCc` | g | `src/Game/csdAccess.cpp` |
| 0x8035BF94 | `CopyHead__Q24Chao3CSDFPcPCc` | `fn_8035BF94__Q24Chao3CSDFPcPCc` | g | `src/Game/csdAccess.cpp` |
| 0x8035C294 | `InitCast__Q24Chao3CSDFPv` | `fn_8035C294__Q24Chao3CSDFPv` | g | `src/Game/csdAccess.cpp`, `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x8035C3C4 | `CompareName__Q24Chao3CSDFPCvPCv` | `fn_8035C3C4__Q24Chao3CSDFPCvPCv` | g | `include/Game/CsdLib.h`, `src/Game/csdAccess.cpp`, `src/Game/csdLoader.cpp` |
| 0x8035C3EC | `CompareName2__Q24Chao3CSDFPCvPCv` | `fn_8035C3EC__Q24Chao3CSDFPCvPCv` | g | `src/Game/csdAccess.cpp` |
| 0x8035C414 | `GetAttribute__Q24Chao3CSDFPQ34Chao3CSD6CValuelUlPCQ34Chao3CSD6CValue` | `fn_8035C414__Q24Chao3CSDFPQ34Chao3CSD6CValuelUlPCQ34Chao3CSD6CValue` | g | `include/Game/CsdLib.h`, `src/Game/csdAccess.cpp`, `src/Game/csdLoader.cpp`, `src/Game/csdmNode.cpp` |
| 0x8035C574 | `GetAllAttributes__Q24Chao3CSDFv` | `fn_8035C574__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdAccess.cpp`, `src/Game/csdLoader.cpp`, `src/Game/csdmNode.cpp` |
| 0x8035C5CC | `SplitPatternFrame__Q24Chao3CSDFfPlPlPf` | `fn_8035C5CC__Q24Chao3CSDFfPlPlPf` | g | `include/Game/CsdScene.h`, `src/Game/csdLoader.cpp` |
| 0x8035C770 | `MakePatternFrame__Q24Chao3CSDFllf` | `fn_8035C770__Q24Chao3CSDFllf` | g | `include/Game/CsdScene.h`, `src/Game/csdLoader.cpp`, `src/Game/csdmNode.cpp` |
| 0x8035C7D4 | `InterpolateColor__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | `fn_8035C7D4__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | g | `src/Game/csdLoader.cpp` |
| 0x8035C8D8 | `InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | `fn_8035C8D8__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | g | `src/Game/csdLoader.cpp` |
| 0x8035C9D4 | `InterpolateLinear__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | `fn_8035C9D4__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | g | `src/Game/csdLoader.cpp` |
| 0x8035CA64 | `InterpolateConst__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | `fn_8035CA64__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | g | `src/Game/csdLoader.cpp` |
| 0x8035CA70 | `Interpolate__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | `fn_8035CA70__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey` | g | `src/Game/ElecCoreProgram.cpp`, `src/Game/csdLoader.cpp` |
| 0x8035CAE0 | `EvaluateTrack__Q24Chao3CSDFffPQ34Chao3CSD6CValuePCQ34Chao3CSD6STracklPl` | `fn_8035CAE0__Q24Chao3CSDFffPQ34Chao3CSD6CValuePCQ34Chao3CSD6STracklPl` | g | `src/Game/csdLoader.cpp` |
| 0x8035D2C8 | `TransformCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfo` | `fn_8035D2C8__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfo` | g | `src/Game/csdLoader.cpp` |
| 0x8035D464 | `ApplyCastColor__Q24Chao3CSDFPQ34Chao3CSD5SCast` | `fn_8035D464__Q24Chao3CSDFPQ34Chao3CSD5SCast` | g | `src/Game/csdLoader.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x8035D5A8 | `SetCornerColors__Q24Chao3CSDFPQ34Chao3CSD5SCast` | `fn_8035D5A8__Q24Chao3CSDFPQ34Chao3CSD5SCast` | g | `src/Game/csdLoader.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x8035D66C | `UpdateCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfo` | `fn_8035D66C__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfo` | g | `src/Game/csdLoader.cpp` |
| 0x8035DAA8 | `EvaluateCast__Q24Chao3CSDFffPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD11SCastMotionPCQ34Chao3CSD10SSceneInfo` | `fn_8035DAA8__Q24Chao3CSDFffPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD11SCastMotionPCQ34Chao3CSD10SSceneInfo` | g | `src/Game/csdLoader.cpp` |
| 0x8035DC68 | `UpdateCastFrame__Q24Chao3CSDFffPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD11SCastMotionPCQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfol` | `fn_8035DC68__Q24Chao3CSDFffPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD11SCastMotionPCQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfol` | g | `src/Game/csdLoader.cpp` |
| 0x8035DE60 | `UpdateCastTree__Q24Chao3CSDFffPQ34Chao3CSD6SLayerlPCQ34Chao3CSD10SLayerInfoPCQ34Chao3CSD12SLayerMotionPvPQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfoll` | `fn_8035DE60__Q24Chao3CSDFffPQ34Chao3CSD6SLayerlPCQ34Chao3CSD10SLayerInfoPCQ34Chao3CSD12SLayerMotionPvPQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfoll` | g | `src/Game/csdLoader.cpp` |
| 0x8035E104 | `FindMotionIndex__Q24Chao3CSDFPCQ34Chao3CSD7SScene2PCc` | `fn_8035E104__Q24Chao3CSDFPCQ34Chao3CSD7SScene2PCc` | g | `include/Game/CsdScene.h`, `src/Game/csdLoader.cpp`, `src/Game/csdmScene.cpp` |
| 0x8035E15C | `UpdateScene__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfoPCQ34Chao3CSD7SMotionPvPQ34Chao3CSD5SCastf` | `fn_8035E15C__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfoPCQ34Chao3CSD7SMotionPvPQ34Chao3CSD5SCastf` | g | `include/Game/CsdScene.h`, `src/Game/csdLoader.cpp`, `src/Game/csdmScene.cpp` |
| 0x8035E528 | `SwapEndian__Q24Chao3CSDFPvl` | `fn_8035E528__Q24Chao3CSDFPvl` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp` |
| 0x8035E564 | `DrawQuads__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPCQ34Chao3CSD5SCast` | `fn_8035E564__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPCQ34Chao3CSD5SCast` | g | `src/Game/csdLoader.cpp` |
| 0x8035E7F8 | `DrawSprite__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PCQ34Chao3CSD5SCast` | `fn_8035E7F8__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PCQ34Chao3CSD5SCast` | g | `src/Game/csdLoader.cpp` |
| 0x8035E9B4 | `TransformVertex__Q24Chao3CSDFPQ34Chao3CSD5SVec2PCQ34Chao3CSD5SCastPCQ34Chao3CSD5SVec2` | `fn_8035E9B4__Q24Chao3CSDFPQ34Chao3CSD5SVec2PCQ34Chao3CSD5SCastPCQ34Chao3CSD5SVec2` | g | `src/Game/csdLoader.cpp` |
| 0x8035E9F8 | `DrawCast__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD5SCast` | `fn_8035E9F8__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD5SCast` | g | `src/Game/csdLoader.cpp` |
| 0x8035EAEC | `DrawScene__Q24Chao3CSDFPQ34Chao3CSD10SSceneInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD11SSceneState` | `fn_8035EAEC__Q24Chao3CSDFPQ34Chao3CSD10SSceneInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD11SSceneState` | g | `include/Game/CsdScene.h`, `src/Game/csdLoader.cpp`, `src/Game/csdmScene.cpp` |
| 0x8035EE80 | `Invalidate__Q34Chao3CSD12SRenderStateFv` | `fn_8035EE80__Q34Chao3CSD12SRenderStateFv` | g | `src/Game/csdLoader.cpp` |
| 0x8035EF3C | `SetTextured__Q34Chao3CSD12SRenderStateFl` | `fn_8035EF3C__Q34Chao3CSD12SRenderStateFl` | g | `src/Game/csdLoader.cpp` |
| 0x8035F25C | `GetRenderState__Q24Chao3CSDFv` | `fn_8035F25C__Q24Chao3CSDFv` | g | `include/Game/CsdProject.h`, `src/Game/csdLoader.cpp`, `src/Game/csdmProject.cpp` |
| 0x8035F394 | `Shutdown__Q24Chao3CSDFv` | `fn_8035F394__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatform.cpp` |
| 0x8035F574 | `RelocateFile__Q24Chao3CSDFPPvPv` | `fn_8035F574__Q24Chao3CSDFPPvPv` | g | `src/Game/csdLoader.cpp` |
| 0x8035F6C8 | `PrepareLayer__Q24Chao3CSDFPQ34Chao3CSD10SLayerInfo` | `fn_8035F6C8__Q24Chao3CSDFPQ34Chao3CSD10SLayerInfo` | g | `src/Game/csdLoader.cpp` |
| 0x8035F724 | `PrepareScene__Q24Chao3CSDFPQ34Chao3CSD10SSceneInfo` | `fn_8035F724__Q24Chao3CSDFPQ34Chao3CSD10SSceneInfo` | g | `src/Game/csdLoader.cpp` |
| 0x8035F778 | `PrepareTree__Q24Chao3CSDFPQ34Chao3CSD12SProjectNode` | `fn_8035F778__Q24Chao3CSDFPQ34Chao3CSD12SProjectNode` | g | `src/Game/csdLoader.cpp` |
| 0x8035F7F8 | `PrepareProject__Q24Chao3CSDFPQ34Chao3CSD12SProjectRoot` | `fn_8035F7F8__Q24Chao3CSDFPQ34Chao3CSD12SProjectRoot` | g | `include/Game/CsdProject.h`, `src/Game/csdLoader.cpp` |
| 0x8035F84C | `Top__Q34Chao3CSD28CStack<PQ34Chao3CSD7SMatrix>Fv` | `fn_8035F84C__Q34Chao3CSD28CStack<PQ34Chao3CSD7SMatrix>Fv` | g | `src/Game/SonicteamMotionMatrix.cpp`, `src/Game/csdMatrix.cpp` |
| 0x8035F8A4 | `ScaleMatrix__Q24Chao3CSDFff` | `fn_8035F8A4__Q24Chao3CSDFff` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x8035FA00 | `RotateMatrix__Q24Chao3CSDFf` | `fn_8035FA00__Q24Chao3CSDFf` | g | `include/Game/CsdLib.h`, `src/Game/VehicleBatteryArmy.cpp`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp` +1 more |
| 0x8035FBFC | `TranslateMatrix1__Q24Chao3CSDFff` | `fn_8035FBFC__Q24Chao3CSDFff` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp` |
| 0x8035FD58 | `TranslateMatrix2__Q24Chao3CSDFff` | `fn_8035FD58__Q24Chao3CSDFff` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp` |
| 0x8035FEB4 | `TranslateMatrix0__Q24Chao3CSDFff` | `fn_8035FEB4__Q24Chao3CSDFff` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp` |
| 0x80360000 | `TranslateMatrix3__Q24Chao3CSDFff` | `fn_80360000__Q24Chao3CSDFff` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x80360144 | `LoadMatrix__Q24Chao3CSDFv` | `fn_80360144__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x80360200 | `PopMatrix__Q24Chao3CSDFv` | `fn_80360200__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x8036025C | `PushMatrix__Q24Chao3CSDFPQ34Chao3CSD7SMatrix` | `fn_8036025C__Q24Chao3CSDFPQ34Chao3CSD7SMatrix` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x803602F8 | `ShutdownMatrix__Q24Chao3CSDFv` | `fn_803602F8__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp` |
| 0x803603F4 | `InitMatrix__Q24Chao3CSDFv` | `fn_803603F4__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMatrix.cpp` |
| 0x803605E8 | `ResetMatrixPool__Q24Chao3CSDFv` | `fn_803605E8__Q24Chao3CSDFv` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPalette.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x803605F8 | `SetMatrixPool__Q24Chao3CSDFPfl` | `fn_803605F8__Q24Chao3CSDFPfl` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPalette.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x80360614 | `MarkCastTree__Q24Chao3CSDFPQ34Chao3CSD6SLayerlPCQ34Chao3CSD10SLayerInfoPQ34Chao3CSD5SCast` | `fn_80360614__Q24Chao3CSDFPQ34Chao3CSD6SLayerlPCQ34Chao3CSD10SLayerInfoPQ34Chao3CSD5SCast` | g | `src/Game/csdMotionPalette.cpp` |
| 0x80360804 | `MarkLayer__Q24Chao3CSDFPQ34Chao3CSD6SLayerPCQ34Chao3CSD10SLayerInfo` | `fn_80360804__Q24Chao3CSDFPQ34Chao3CSD6SLayerPCQ34Chao3CSD10SLayerInfo` | g | `src/Game/csdMotionPalette.cpp` |
| 0x80360838 | `CountMatrices__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfo` | `fn_80360838__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfo` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPalette.cpp` |
| 0x803609D4 | `ClearCastDone__Q24Chao3CSDFPQ34Chao3CSD5SCast` | `fn_803609D4__Q24Chao3CSDFPQ34Chao3CSD5SCast` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x80360A6C | `DestroyCast__Q24Chao3CSDFPQ34Chao3CSD5SCast` | `fn_80360A6C__Q24Chao3CSDFPQ34Chao3CSD5SCast` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x80360ADC | `DestroyScene__Q24Chao3CSDFPQ34Chao3CSD11SSceneState` | `fn_80360ADC__Q24Chao3CSDFPQ34Chao3CSD11SSceneState` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPalette.cpp` |
| 0x80360BB4 | `AllocMatrices__Q24Chao3CSDFPQ34Chao3CSD5SCast` | `fn_80360BB4__Q24Chao3CSDFPQ34Chao3CSD5SCast` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x80360C18 | `InitCastTree__Q24Chao3CSDFPQ34Chao3CSD6SLayerlPCQ34Chao3CSD10SLayerInfoPQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfoPv` | `fn_80360C18__Q24Chao3CSDFPQ34Chao3CSD6SLayerlPCQ34Chao3CSD10SLayerInfoPQ34Chao3CSD5SCastPCQ34Chao3CSD10SSceneInfoPv` | g | `src/Game/csdMotionPalette.cpp` |
| 0x80360D18 | `InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv` | `fn_80360D18__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv` | g | `src/Game/csdMotionPalette.cpp` |
| 0x8036127C | `InitSpriteCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfo` | `fn_8036127C__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfo` | g | `src/Game/csdMotionPalette.cpp` |
| 0x80361380 | `InitCastFromInfo__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv` | `fn_80361380__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp` |
| 0x803613D8 | `InitLayerTree__Q24Chao3CSDFPQ34Chao3CSD6SLayerPCQ34Chao3CSD10SLayerInfoPCQ34Chao3CSD10SSceneInfoPv` | `fn_803613D8__Q24Chao3CSDFPQ34Chao3CSD6SLayerPCQ34Chao3CSD10SLayerInfoPCQ34Chao3CSD10SSceneInfoPv` | g | `src/Game/csdMotionPalette.cpp` |
| 0x80361418 | `InitLayers__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfoPv` | `fn_80361418__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfoPv` | g | `include/Game/CsdScene.h`, `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPalette.cpp`, `src/Game/csdmScene.cpp` |
| 0x803614D8 | `InitScene__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfoPv` | `fn_803614D8__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfoPv` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPalette.cpp` |
| 0x80361674 | `GetSceneStateSize__Q24Chao3CSDFPCQ34Chao3CSD10SSceneInfo` | `fn_80361674__Q24Chao3CSDFPCQ34Chao3CSD10SSceneInfo` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdmMotionPalette.cpp` |
| 0x803616B4 | `CompareInt__Q24Chao3CSDFPClPCl` | `fn_803616B4__Q24Chao3CSDFPClPCl` | g | `src/Game/csdMotionPalette.cpp` |
| 0x803616E4 | `GetWrapT__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | `fn_803616E4__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp` |
| 0x803616F0 | `GetWrapS__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | `fn_803616F0__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp` |
| 0x803616FC | `IsFlipY__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | `fn_803616FC__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp` |
| 0x80361708 | `IsFlipX__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | `fn_80361708__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp` |
| 0x80361714 | `GetFilter__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | `fn_80361714__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp` |
| 0x80361720 | `GetAlphaMode__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | `fn_80361720__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp` |
| 0x8036172C | `GetBlendMode__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | `fn_8036172C__Q24Chao3CSDFPCQ34Chao3CSD9SCastInfo` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp` |
| 0x803618F0 | `MakePath__Q34Chao3CSD11CFileSystemFPcPCc` | `fn_803618F0__Q34Chao3CSD11CFileSystemFPcPCc` | g | `include/Game/CsdFileSystem.h`, `src/Game/csdFileSystem.cpp` |
| 0x803619F8 | `SetFileSystem__Q24Chao3CSDFPQ34Chao3CSD11CFileSystem` | `fn_803619F8__Q24Chao3CSDFPQ34Chao3CSD11CFileSystem` | g | `src/Game/csdFileSystem.cpp`, `src/Game/csdRW.cpp` |
| 0x80361A24 | `GetScreenAspect__Q24Chao3CSDFv` | `fn_80361A24__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdScreen.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x80361A34 | `ScaleToScreen__Q24Chao3CSDFPfPf` | `fn_80361A34__Q24Chao3CSDFPfPf` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdScreen.cpp`, `src/Game/csdmMotionPattern.cpp` |
| 0x80361A5C | `GetLayoutOffset__Q24Chao3CSDFPfPf` | `fn_80361A5C__Q24Chao3CSDFPfPf` | g | `src/Game/csdScreen.cpp` |
| 0x80361A78 | `GetScreenOffset__Q24Chao3CSDFPfPf` | `fn_80361A78__Q24Chao3CSDFPfPf` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp`, `src/Game/csdScreen.cpp` +1 more |
| 0x80361AB4 | `GetScreenBase__Q24Chao3CSDFPfPf` | `fn_80361AB4__Q24Chao3CSDFPfPf` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp`, `src/Game/csdScreen.cpp` +1 more |
| 0x80361ACC | `GetScreenSize__Q24Chao3CSDFPfPf` | `fn_80361ACC__Q24Chao3CSDFPfPf` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdMotionPalette.cpp`, `src/Game/csdScreen.cpp` +1 more |
| 0x80361AE4 | `GetCharSize__Q24Chao3CSDFPfPf` | `fn_80361AE4__Q24Chao3CSDFPfPf` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdScreen.cpp` |
| 0x80361B30 | `ToLayout__Q24Chao3CSDFPfPf` | `fn_80361B30__Q24Chao3CSDFPfPf` | g | `include/Game/CsdScene.h`, `src/Game/csdScreen.cpp`, `src/Game/csdmNode.cpp`, `src/Game/csdmScene.cpp` |
| 0x80361B7C | `ScaleCorner__Q24Chao3CSDFPfPf` | `fn_80361B7C__Q24Chao3CSDFPfPf` | g | `src/Game/csdMotionPalette.cpp`, `src/Game/csdScreen.cpp` |
| 0x80361BB8 | `FromLayout__Q24Chao3CSDFPfPf` | `fn_80361BB8__Q24Chao3CSDFPfPf` | g | `include/Game/CsdScene.h`, `src/Game/csdScreen.cpp`, `src/Game/csdmNode.cpp` |
| 0x80361BF4 | `SetScreen__Q24Chao3CSDFff` | `fn_80361BF4__Q24Chao3CSDFff` | g | `src/Game/csdScreen.cpp` |
| 0x80361C6C | `SetScreenSize__Q24Chao3CSDFff` | `fn_80361C6C__Q24Chao3CSDFff` | g | `src/Game/csdRW.cpp`, `src/Game/csdScreen.cpp` |
| 0x80361CF8 | `Terminate__Q24Chao3CSDFv` | `fn_80361CF8__Q24Chao3CSDFv` | g | `src/Game/RwSkeleton.cpp`, `src/Game/TCsdSystem.cpp`, `src/Game/csdPlatform.cpp` |
| 0x80361E80 | `EndPlatform__Q24Chao3CSDFPQ34Chao3CSD9CPlatform` | `fn_80361E80__Q24Chao3CSDFPQ34Chao3CSD9CPlatform` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatform.cpp`, `src/Game/csdmScene.cpp` |
| 0x80361EC4 | `BeginPlatform__Q24Chao3CSDFPQ34Chao3CSD9CPlatform` | `fn_80361EC4__Q24Chao3CSDFPQ34Chao3CSD9CPlatform` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatform.cpp`, `src/Game/csdmScene.cpp` |
| 0x80361F14 | `GetPlatform__Q24Chao3CSDFv` | `fn_80361F14__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatform.cpp`, `src/Game/csdmProject.cpp` +1 more |
| 0x80361F24 | `SetPlatform__Q24Chao3CSDFPQ34Chao3CSD9CPlatform` | `fn_80361F24__Q24Chao3CSDFPQ34Chao3CSD9CPlatform` | g | `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x80361F30 | `LoadTexList__Q24Chao3CSDFPQ34Chao3CSD8CTexListPCvUlPCc` | `fn_80361F30__Q24Chao3CSDFPQ34Chao3CSD8CTexListPCvUlPCc` | g | `src/Game/Result2PAction.cpp`, `src/Game/csdTexList.cpp` |
| 0x80362220 | `RegisterTexList__Q24Chao3CSDFPQ34Chao3CSD8CTexList` | `fn_80362220__Q24Chao3CSDFPQ34Chao3CSD8CTexList` | g | `src/Game/csdRW.cpp`, `src/Game/csdTexList.cpp` |
| 0x80362328 | `ShutdownTexList__Q24Chao3CSDFv` | `fn_80362328__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdTexList.cpp` |
| 0x80362444 | `InitTexList__Q24Chao3CSDFv` | `fn_80362444__Q24Chao3CSDFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdTexList.cpp` |
| 0x80362E74 | `BeginTextured__Q34Chao3CSD11CPlatformRWFPCvl` | `fn_80362E74__Q34Chao3CSD11CPlatformRWFPCvl` | g | `include/Game/CsdLib.h`, `include/Game/CsdPlatformRW.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatformRW.cpp` |
| 0x80362E78 | `BeginColored__Q34Chao3CSD11CPlatformRWFPCvl` | `fn_80362E78__Q34Chao3CSD11CPlatformRWFPCvl` | g | `include/Game/CsdLib.h`, `include/Game/CsdPlatformRW.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatformRW.cpp` |
| 0x80362E7C | `Print__Q34Chao3CSD11CPlatformRWFPCc` | `fn_80362E7C__Q34Chao3CSD11CPlatformRWFPCc` | g | `include/Game/CsdLib.h`, `include/Game/CsdPlatformRW.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdPlatformRW.cpp` |
| 0x80363198 | `SetAlphaTestOff__Q34Chao3CSD11CPlatformRWFlPCvl` | `fn_80363198__Q34Chao3CSD11CPlatformRWFlPCvl` | g | `include/Game/CsdLib.h`, `include/Game/CsdPlatformRW.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatformRW.cpp` |
| 0x803631DC | `DrawTextured__Q34Chao3CSD11CPlatformRWFPCvlPCvl` | `fn_803631DC__Q34Chao3CSD11CPlatformRWFPCvlPCvl` | g | `include/Game/CsdLib.h`, `include/Game/CsdPlatformRW.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatformRW.cpp` |
| 0x803632A0 | `SetAlphaTest__Q34Chao3CSD11CPlatformRWFlPCvl` | `fn_803632A0__Q34Chao3CSD11CPlatformRWFlPCvl` | g | `include/Game/CsdLib.h`, `include/Game/CsdPlatformRW.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatformRW.cpp` |
| 0x80363B54 | `CollectRaster__Q34Chao3CSD12CRasterArrayFPQ34Chao3CSD9RwTexturePv` | `fn_80363B54__Q34Chao3CSD12CRasterArrayFPQ34Chao3CSD9RwTexturePv` | g | `include/Game/CsdTexListRW.h`, `src/Game/csdTexListRW.cpp` |
| 0x80363B70 | `CountTexture__Q34Chao3CSD12CRasterArrayFPQ34Chao3CSD9RwTexturePv` | `fn_80363B70__Q34Chao3CSD12CRasterArrayFPQ34Chao3CSD9RwTexturePv` | g | `include/Game/CsdTexListRW.h`, `src/Game/csdTexListRW.cpp` |
| 0x80363BE8 | `IsSwapped__Q34Chao3CSD13CPlatformRWGCFv` | `fn_80363BE8__Q34Chao3CSD13CPlatformRWGCFv` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdRW.cpp`, `src/Game/csdmProject.cpp` |
| 0x80363BF0 | `InitializeRW__Q24Chao3CSDFff` | `fn_80363BF0__Q24Chao3CSDFff` | g | `src/Game/TCsdSystem.cpp`, `src/Game/csdRW.cpp` |
| 0x80364474 | `GetMotionEndFrame__Q34Chao3CSD6CSceneFl` | `fn_80364474__Q34Chao3CSD6CSceneFl` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x803644E4 | `GetMotionStartFrame__Q34Chao3CSD6CSceneFl` | `fn_803644E4__Q34Chao3CSD6CSceneFl` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x8036450C | `RebuildState__Q34Chao3CSD6CSceneFv` | `fn_8036450C__Q34Chao3CSD6CSceneFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp`, `src/Game/csdmScene.cpp` |
| 0x803649F8 | `SetFrameTime__Q34Chao3CSD6CSceneFf` | `fn_803649F8__Q34Chao3CSD6CSceneFf` | g | `include/Game/CsdScene.h`, `include/Game/Player.h`, `src/Game/GameSystem.cpp`, `src/Game/PlayerOption.cpp` +2 more |
| 0x80365424 | `GetFrameCount__Q34Chao3CSD6CSceneFv` | `fn_80365424__Q34Chao3CSD6CSceneFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmProject.cpp`, `src/Game/csdmScene.cpp` |
| 0x80365958 | `Detach__Q34Chao3CSD56CSubject<Q34Chao3CSD6CScene,Q34Chao3CSD14CSceneObserver>FPQ34Chao3CSD14CSceneObserver` | `fn_80365958__Q34Chao3CSD56CSubject<Q34Chao3CSD6CScene,Q34Chao3CSD14CSceneObserver>FPQ34Chao3CSD14CSceneObserver` | g | `include/Game/CsdScene.h`, `src/Game/EnemyModel.cpp`, `src/Game/PlayerEffect.cpp`, `src/Game/PlayerShadowMotionHand.cpp` +3 more |
| 0x803659D4 | `GetEndMode__Q34Chao3CSD6CSceneFv` | `fn_803659D4__Q34Chao3CSD6CSceneFv` | g | `include/Game/CsdScene.h`, `src/Game/TPjsCsd.cpp`, `src/Game/csdmScene.cpp` |
| 0x80365B74 | `SetHide__Q34Chao3CSD14CMotionPatternFl` | `fn_80365B74__Q34Chao3CSD14CMotionPatternFl` | g | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp`, `src/Game/csdmScene.cpp` |
| 0x80365BA0 | `GetAspect__Q34Chao3CSD6CSceneFv` | `fn_80365BA0__Q34Chao3CSD6CSceneFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp`, `src/Game/csdmScene.cpp` |
| 0x8036635C | `IsParentVisible__Q34Chao3CSD6CSceneFv` | `fn_8036635C__Q34Chao3CSD6CSceneFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x80366640 | `FindNodeEntry__Q34Chao3CSD6CSceneFPCc` | `fn_80366640__Q34Chao3CSD6CSceneFPCc` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x80366730 | `GetStartFrame__Q34Chao3CSD6CSceneFv` | `fn_80366730__Q34Chao3CSD6CSceneFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp`, `src/Game/csdmScenePlayMode.cpp` |
| 0x8036674C | `InitFrames__Q34Chao3CSD6CSceneFv` | `fn_8036674C__Q34Chao3CSD6CSceneFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x8036679C | `GetInfo__Q34Chao3CSD6CSceneFv` | `fn_8036679C__Q34Chao3CSD6CSceneFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x80366F78 | `GetObserverCount__Q34Chao3CSD54CSubject<Q34Chao3CSD5CNode,Q34Chao3CSD13CNodeObserver>Fv` | `fn_80366F78__Q34Chao3CSD54CSubject<Q34Chao3CSD5CNode,Q34Chao3CSD13CNodeObserver>Fv` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x80366FD0 | `InitState__Q34Chao3CSD6CSceneFv` | `fn_80366FD0__Q34Chao3CSD6CSceneFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x80367148 | `FindMotion__Q34Chao3CSD6CSceneFPCc` | `fn_80367148__Q34Chao3CSD6CSceneFPCc` | g | `include/Game/CsdScene.h`, `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcDoomsEyeMotion.cpp` +10 more |
| 0x80367A70 | `OnSubjectDestroyed__Q34Chao3CSD29CObserver<Q34Chao3CSD6CScene>FPQ34Chao3CSD6CScene` | `fn_80367A70__Q34Chao3CSD29CObserver<Q34Chao3CSD6CScene>FPQ34Chao3CSD6CScene` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x803687C0 | `CreatePattern__Q34Chao3CSD14CMotionPaletteFPvPCQ34Chao3CSD11SNameIndex2` | `fn_803687C0__Q34Chao3CSD14CMotionPaletteFPvPCQ34Chao3CSD11SNameIndex2` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPalette.cpp`, `src/Game/csdmNode.cpp` |
| 0x80368B9C | `SetDealloc__Q44Chao3CSD9RCPtr<Uc>12RCObject<Uc>FQ34Chao3CSD14RCFreeFunc<Uc>` | `fn_80368B9C__Q44Chao3CSD9RCPtr<Uc>12RCObject<Uc>FQ34Chao3CSD14RCFreeFunc<Uc>` | g | `include/Game/CsdRCPtr.h` |
| 0x80368C34 | `DeleteState__Q24Chao3CSDFPUc` | `fn_80368C34__Q24Chao3CSDFPUc` | g | `src/Game/csdmMotionPalette.cpp` |
| 0x80368C70 | `OverrideScaleY__Q34Chao3CSD14CMotionPatternFf` | `fn_80368C70__Q34Chao3CSD14CMotionPatternFf` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp` |
| 0x80368D2C | `OverrideScaleX__Q34Chao3CSD14CMotionPatternFf` | `fn_80368D2C__Q34Chao3CSD14CMotionPatternFf` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp` |
| 0x80368DE8 | `OverrideY__Q34Chao3CSD14CMotionPatternFf` | `fn_80368DE8__Q34Chao3CSD14CMotionPatternFf` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x80368EA4 | `OverrideX__Q34Chao3CSD14CMotionPatternFf` | `fn_80368EA4__Q34Chao3CSD14CMotionPatternFf` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x80368F60 | `OverrideParam__Q34Chao3CSD14CMotionPatternFll` | `fn_80368F60__Q34Chao3CSD14CMotionPatternFll` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp` |
| 0x8036908C | `ClearCornerColorOverride__Q34Chao3CSD14CMotionPatternFl` | `fn_8036908C__Q34Chao3CSD14CMotionPatternFl` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x803690E8 | `OverrideCornerColor__Q34Chao3CSD14CMotionPatternFlRCUl` | `fn_803690E8__Q34Chao3CSD14CMotionPatternFlRCUl` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x80369230 | `OverridePattern__Q34Chao3CSD14CMotionPatternFf` | `fn_80369230__Q34Chao3CSD14CMotionPatternFf` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp` |
| 0x80369368 | `ClearColorOverride__Q34Chao3CSD14CMotionPatternFv` | `fn_80369368__Q34Chao3CSD14CMotionPatternFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x803693B8 | `OverrideColor__Q34Chao3CSD14CMotionPatternFRCUl` | `fn_803693B8__Q34Chao3CSD14CMotionPatternFRCUl` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x803694C0 | `GetScale__Q34Chao3CSD14CMotionPatternCFv` | `fn_803694C0__Q34Chao3CSD14CMotionPatternCFv` | g | `include/Game/CsdScene.h`, `src/Game/EnemyRender.cpp`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x80369574 | `OverrideRotation__Q34Chao3CSD14CMotionPatternFf` | `fn_80369574__Q34Chao3CSD14CMotionPatternFf` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp` |
| 0x803696F0 | `ClearHideOverride__Q34Chao3CSD14CMotionPatternFv` | `fn_803696F0__Q34Chao3CSD14CMotionPatternFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x80369740 | `OverrideHide__Q34Chao3CSD14CMotionPatternFl` | `fn_80369740__Q34Chao3CSD14CMotionPatternFl` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp` |
| 0x803697E0 | `OverridePosition__Q34Chao3CSD14CMotionPatternFff` | `fn_803697E0__Q34Chao3CSD14CMotionPatternFff` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x8036A1CC | `DeleteCast__Q24Chao3CSDFPUc` | `fn_8036A1CC__Q24Chao3CSDFPUc` | g | `src/Game/csdmMotionPattern.cpp` |
| 0x8036A29C | `GetScaleY__Q34Chao3CSD5CNodeCFv` | `fn_8036A29C__Q34Chao3CSD5CNodeCFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp` |
| 0x8036A2F0 | `GetScaleX__Q34Chao3CSD5CNodeCFv` | `fn_8036A2F0__Q34Chao3CSD5CNodeCFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp` |
| 0x8036A320 | `SetY__Q34Chao3CSD5CNodeFf` | `fn_8036A320__Q34Chao3CSD5CNodeFf` | g | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp` |
| 0x8036A370 | `GetY__Q34Chao3CSD5CNodeCFv` | `fn_8036A370__Q34Chao3CSD5CNodeCFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp` |
| 0x8036A3B8 | `SetX__Q34Chao3CSD5CNodeFf` | `fn_8036A3B8__Q34Chao3CSD5CNodeFf` | g | `include/Game/CsdScene.h`, `src/Game/GiHPGaugeEnemy.cpp`, `src/Game/csdmNode.cpp` |
| 0x8036A408 | `GetX__Q34Chao3CSD5CNodeCFv` | `fn_8036A408__Q34Chao3CSD5CNodeCFv` | g | `include/Game/CsdScene.h`, `src/Game/GiHPGaugeEnemy.cpp`, `src/Game/csdmNode.cpp` |
| 0x8036A44C | `ApplyLink__Q34Chao3CSD5CNodeFRQ23std71__tree_iterator<Q23std46pair<Cl,Q34Chao3CSD24RCPtr<Q34Chao3CSD5CNode>>>` | `fn_8036A44C__Q34Chao3CSD5CNodeFRQ23std71__tree_iterator<Q23std46pair<Cl,Q34Chao3CSD24RCPtr<Q34Chao3CSD5CNode>>>` | g | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp` |
| 0x8036A954 | `NotifyObservers__Q34Chao3CSD5CNodeFv` | `fn_8036A954__Q34Chao3CSD5CNodeFv` | g | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp`, `src/Game/csdmScene.cpp` |
| 0x8036ADC0 | `GetNodeAttribute__Q24Chao3CSDFPQ34Chao3CSD6CValuePCQ34Chao3CSD5CNodel` | `fn_8036ADC0__Q24Chao3CSDFPQ34Chao3CSD6CValuePCQ34Chao3CSD5CNodel` | g | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| 0x8036C3AC | `ProcessRemovals__Q34Chao3CSD8CProjectFv` | `fn_8036C3AC__Q34Chao3CSD8CProjectFv` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036C8E0 | `Reorder__Q34Chao3CSD8CProjectFRQ23std37__list_iterator<Q34Chao3CSD8SReorder>` | `fn_8036C8E0__Q34Chao3CSD8CProjectFRQ23std37__list_iterator<Q34Chao3CSD8SReorder>` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036CB58 | `ProcessReorders__Q34Chao3CSD8CProjectFv` | `fn_8036CB58__Q34Chao3CSD8CProjectFv` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036CDB0 | `RemoveOrder__Q34Chao3CSD8CProjectFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | `fn_8036CDB0__Q34Chao3CSD8CProjectFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036CE94 | `RemoveName__Q34Chao3CSD8CProjectFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | `fn_8036CE94__Q34Chao3CSD8CProjectFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036D054 | `RemoveScene__Q34Chao3CSD8CProjectFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | `fn_8036D054__Q34Chao3CSD8CProjectFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036D0BC | `AddScene__Q34Chao3CSD8CProjectFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | `fn_8036D0BC__Q34Chao3CSD8CProjectFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036D1B0 | `AddListScene__Q34Chao3CSD8CProjectFPQ34Chao3CSD10SSceneInfoPCcRC21UnkCsdHandle_80042DF0PQ34Chao3CSD13CSceneFactory` | `fn_8036D1B0__Q34Chao3CSD8CProjectFPQ34Chao3CSD10SSceneInfoPCcRC21UnkCsdHandle_80042DF0PQ34Chao3CSD13CSceneFactory` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036D238 | `AddListScenes__Q34Chao3CSD8CProjectFPQ34Chao3CSD10SSceneNodeRC21UnkCsdHandle_80042DF0PQ34Chao3CSD13CSceneFactory` | `fn_8036D238__Q34Chao3CSD8CProjectFPQ34Chao3CSD10SSceneNodeRC21UnkCsdHandle_80042DF0PQ34Chao3CSD13CSceneFactory` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036D700 | `RequestRemove__Q34Chao3CSD8CProjectFPQ34Chao3CSD6CScene` | `fn_8036D700__Q34Chao3CSD8CProjectFPQ34Chao3CSD6CScene` | g | `include/Game/CsdProject.h`, `src/Game/csdmProject.cpp` |
| 0x8036DEB0 | `SetData<Q34Chao3CSD9RCFreeTag>__Q34Chao3CSD8CProjectFPQ34Chao3CSD12SProjectRootPUcQ34Chao3CSD9RCFreeTag` | `fn_8036DEB0<Q34Chao3CSD9RCFreeTag>__Q34Chao3CSD8CProjectFPQ34Chao3CSD12SProjectRootPUcQ34Chao3CSD9RCFreeTag` | g | `include/Game/CsdProject.h` |
| 0x8036F970 | `OnPostUpdate__Q34Chao3CSD14CSceneObserverFPQ34Chao3CSD6CScene` | `fn_8036F970__Q34Chao3CSD14CSceneObserverFPQ34Chao3CSD6CScene` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x8036F974 | `OnDraw__Q34Chao3CSD14CSceneObserverFPQ34Chao3CSD6CScene` | `fn_8036F974__Q34Chao3CSD14CSceneObserverFPQ34Chao3CSD6CScene` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x8036F978 | `OnPostDraw__Q34Chao3CSD14CSceneObserverFPQ34Chao3CSD6CScene` | `fn_8036F978__Q34Chao3CSD14CSceneObserverFPQ34Chao3CSD6CScene` | g | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp` |
| 0x803CFCB8 | `sfxcnv_ExecCopyAlphaByCbFunc` | `fn_803CFCB8` | g | `src/CRI/sfxcnv.c` |
| 0x803CFE18 | `sfxcnv_MakeCftSrcBuf` | `fn_803CFE18` | g | `src/CRI/sfxcnv.c` |
| 0x80406F64 | `mwPlyPause` | `fn_80406F64` | g | `src/CRI/mwsfply.c`, `src/CRI/mwsfsvr.c`, `src/Game/TMovieManager.cpp` |
| 0x8040AC40 | `GetFreeSize__Q39Sonicteam6System4HeapFv` | `fn_8040AC40__Q39Sonicteam6System4HeapFv` | g | `include/Game/IHeap.h`, `src/Game/SonicteamHeap.cpp`, `src/Game/gcaxSndMemory.c` |
| 0x8040AC68 | `Reallocate__Q39Sonicteam6System4HeapFPvUl` | `fn_8040AC68__Q39Sonicteam6System4HeapFPvUl` | g | `include/Game/IHeap.h`, `src/Game/SonicteamHeap.cpp` |
| 0x8040AD38 | `GetLargestFreeSize__Q39Sonicteam6System4HeapFv` | `fn_8040AD38__Q39Sonicteam6System4HeapFv` | g | `include/Game/IHeap.h`, `src/Game/SonicteamHeap.cpp` |
| 0x8040AE10 | `AllocateZeroed__Q39Sonicteam6System4HeapFUl` | `fn_8040AE10__Q39Sonicteam6System4HeapFUl` | g | `include/Game/IHeap.h`, `src/Game/SonicteamHeap.cpp` |
| 0x8040D20C | `Virtual10__Q49Sonicteam6System11Diagnostics20DefaultDebugListenerFPCc` | `fn_8040D20C__Q49Sonicteam6System11Diagnostics20DefaultDebugListenerFPCc` | g | `src/Game/DebugListener.cpp`, `src/Game/DefaultDebugListener.cpp`, `src/Game/TOneFileAsync.cpp` |
| 0x8040D230 | `Virtual0C__Q49Sonicteam6System11Diagnostics20DefaultDebugListenerFPCc` | `fn_8040D230__Q49Sonicteam6System11Diagnostics20DefaultDebugListenerFPCc` | g | `src/Game/DebugListener.cpp`, `src/Game/DefaultDebugListener.cpp`, `src/Game/TOneFileAsync.cpp` |
| 0x8040E310 | `SetModifier__Q59Sonicteam6System10Peripheral12Pad2Keyboard3KeyFUl` | `fn_8040E310__Q59Sonicteam6System10Peripheral12Pad2Keyboard3KeyFUl` | g | `src/Game/SonicteamPad2KeyboardImplementor.cpp` |
| 0x8040E3A0 | `SetDefaults__Q59Sonicteam6System10Peripheral12Pad2Keyboard11ImplementorFv` | `fn_8040E3A0__Q59Sonicteam6System10Peripheral12Pad2Keyboard11ImplementorFv` | g | `src/Game/SonicteamPad2KeyboardImplementor.cpp`, `src/Game/csdAccess.cpp` |
| 0x8040E454 | `BindModifier__Q59Sonicteam6System10Peripheral12Pad2Keyboard11ImplementorFiUl` | `fn_8040E454__Q59Sonicteam6System10Peripheral12Pad2Keyboard11ImplementorFiUl` | g | `src/Game/SonicteamPad2KeyboardImplementor.cpp` |
| 0x8040E488 | `BindKey__Q59Sonicteam6System10Peripheral12Pad2Keyboard11ImplementorFiUs` | `fn_8040E488__Q59Sonicteam6System10Peripheral12Pad2Keyboard11ImplementorFiUs` | g | `src/Game/SonicteamPad2KeyboardImplementor.cpp` |
| 0x8040EABC | `GetInt__Q38SonicUSA6System6RandomFUl` | `fn_8040EABC__Q38SonicUSA6System6RandomFUl` | g | `src/Game/SonicUSARandom.cpp` |
| 0x8040EB10 | `GetFloat__Q38SonicUSA6System6RandomFv` | `fn_8040EB10__Q38SonicUSA6System6RandomFv` | g | `src/Game/SonicUSARandom.cpp` |
| 0x8040ED20 | `GetFloatClosed__Q38SonicUSA6System6RandomFv` | `fn_8040ED20__Q38SonicUSA6System6RandomFv` | g | `src/Game/SonicUSARandom.cpp` |
| 0x804220CC | `CountCommands__Q36Effect6System17EffectCommandExecFPCUc` | `fn_804220CC__Q36Effect6System17EffectCommandExecFPCUc` | g | `include/Effect/System/EffectCommandExec.h`, `src/Game/EffectCommandExec.cpp`, `src/Game/EffectParticle.cpp`, `src/Game/EffectRay.cpp` |
| 0x80425860 | `Relocate__Q36Effect6System13EffectManagerFPQ36Effect6System22UnkEffectData_80425860` | `fn_80425860__Q36Effect6System13EffectManagerFPQ36Effect6System22UnkEffectData_80425860` | g | `include/Effect/System/EffectManager.h`, `src/Game/EffectManager.cpp` |
| 0x8042A444 | `PoolFree__Q36Effect6System12EffectSystemFPv` | `fn_8042A444__Q36Effect6System12EffectSystemFPv` | g | `include/Effect/System/EffectCommandExec.h`, `include/Effect/System/EffectParticle.h`, `include/Effect/System/EffectRay.h`, `include/Effect/System/EffectSystem.h` +2 more |
| 0x8042A50C | `PoolAlloc__Q36Effect6System12EffectSystemFv` | `fn_8042A50C__Q36Effect6System12EffectSystemFv` | g | `include/Effect/System/EffectCommandExec.h`, `include/Effect/System/EffectParticle.h`, `include/Effect/System/EffectRay.h`, `include/Effect/System/EffectSystem.h` +2 more |
| 0x8042A5C0 | `SetPool__Q36Effect6System12EffectSystemFPQ36Effect6System22UnkEffectPool_8042A344` | `fn_8042A5C0__Q36Effect6System12EffectSystemFPQ36Effect6System22UnkEffectPool_8042A344` | g | `include/Effect/System/EffectSystem.h`, `src/Game/EffectArranger.cpp`, `src/Game/EffectLocus.cpp`, `src/Game/EffectObject.cpp` +4 more |
| 0x8042B938 | `AddPoints__Q36Effect6System11EffectLocusFf` | `fn_8042B938__Q36Effect6System11EffectLocusFf` | g | `include/Game/EffectManagerPJS.h`, `src/Game/EffectLocus.cpp` |
| 0x8042BD8C | `StartCommands__Q36Effect6System11EffectLocusFv` | `fn_8042BD8C__Q36Effect6System11EffectLocusFv` | g | `include/Game/EffectManagerPJS.h`, `src/Game/EffectLocus.cpp` |
| 0x8042F29C | `Blur__17UnkGlare_80430524FPP17RwRaster_8042E208Plllf` | `fn_8042F29C__17UnkGlare_80430524FPP17RwRaster_8042E208Plllf` | g | `src/Game/EffectGlareRW3.cpp` |
| 0x8042F800 | `SetQuad__17UnkGlare_80430524Fffffffff` | `fn_8042F800__17UnkGlare_80430524Fffffffff` | g | `src/Game/EffectGlareRW3.cpp` |
| 0x80431310 | `Layout__21UnkLensFlare_80431FDCFv` | `fn_80431310__21UnkLensFlare_80431FDCFv` | g | `src/Game/EffectLensFlareRW3.cpp` |
| 0x80431D18 | `SetParts__21UnkLensFlare_80431FDCFP24RwTexDictionary_80430DE8P25UnkLensFlarePart_8053C9C0i` | `fn_80431D18__21UnkLensFlare_80431FDCFP24RwTexDictionary_80430DE8P25UnkLensFlarePart_8053C9C0i` | g | `src/Game/EffectLensFlareRW3.cpp` |
| 0x804364A0 | `BuildGrid__25UnkScreenShimmer_80436D48Fv` | `fn_804364A0__25UnkScreenShimmer_80436D48Fv` | g | `src/Game/EffectShimmerRW3.cpp` |
| 0x80439B18 | `BuildVertices__Q36Effect3RW314EffectLocusRW3Fv` | `fn_80439B18__Q36Effect3RW314EffectLocusRW3Fv` | g | `include/Game/EffectManagerPJS.h`, `src/Game/EffectLocusRW3.cpp` |
| 0x804AA5C0 | `s_kinds` | `lbl_804AA5C0` | f | `src/Game/CameraShake.cpp` |
| 0x804AAEA8 | `s_zeroTriple` | `lbl_804AAEA8` | g | `src/Game/RangeBox.cpp` |
| 0x804AB138 | `s_movieTypes` | `lbl_804AB138` | g | `src/Game/TMovieManager.cpp` |
| 0x804AB7B0 | `s_logoPositions` | `lbl_804AB7B0` | g | `src/Game/FadeTask.cpp` |
| 0x804AB7D0 | `s_logoUVs` | `lbl_804AB7D0` | g | `src/Game/FadeTask.cpp` |
| 0x804ACA4C | `s_effectSet` | `lbl_804ACA4C` | f | `src/Game/WeaponAntiAircraftRifle.cpp` |
| 0x804ACA5C | `s_itemEffects` | `lbl_804ACA5C` | f | `src/Game/WeaponAntiAircraftRifle.cpp` |
| 0x804ACA74 | `s_itemEffectSet` | `lbl_804ACA74` | f | `src/Game/WeaponAntiAircraftRifle.cpp` |
| 0x804ACB30 | `s_sounds` | `lbl_804ACB30` | f | `src/Game/WeaponAntiTankMissile.cpp` |
| 0x804ACB3C | `s_effectSet` | `lbl_804ACB3C` | f | `src/Game/WeaponAntiTankMissile.cpp` |
| 0x804ACB4C | `s_itemEffects` | `lbl_804ACB4C` | f | `src/Game/WeaponAntiTankMissile.cpp` |
| 0x804ACB7C | `s_itemEffectSet` | `lbl_804ACB7C` | f | `src/Game/WeaponAntiTankMissile.cpp` |
| 0x804ACC1C | `s_effectSet` | `lbl_804ACC1C` | f | `src/Game/WeaponAutoRifle.cpp` |
| 0x804ACC2C | `s_itemEffects` | `lbl_804ACC2C` | f | `src/Game/WeaponAutoRifle.cpp` |
| 0x804ACC44 | `s_itemEffectSet` | `lbl_804ACC44` | f | `src/Game/WeaponAutoRifle.cpp` |
| 0x804ACD00 | `s_effectSet` | `lbl_804ACD00` | f | `src/Game/WeaponBazooka.cpp` |
| 0x804ACD10 | `s_itemEffects` | `lbl_804ACD10` | f | `src/Game/WeaponBazooka.cpp` |
| 0x804ACD40 | `s_itemEffectSet` | `lbl_804ACD40` | f | `src/Game/WeaponBazooka.cpp` |
| 0x804ACDBC | `s_effectSubs` | `lbl_804ACDBC` | f | `src/Game/WeaponBigBarrel.cpp` |
| 0x804ACE28 | `s_effectSet` | `lbl_804ACE28` | f | `src/Game/WeaponBigBarrel.cpp` |
| 0x804ACE38 | `s_itemEffects` | `lbl_804ACE38` | f | `src/Game/WeaponBigBarrel.cpp` |
| 0x804ACE98 | `s_itemEffectSet` | `lbl_804ACE98` | f | `src/Game/WeaponBigBarrel.cpp` |
| 0x804ACF1C | `s_effectSubs` | `lbl_804ACF1C` | f | `src/Game/WeaponBlackBarrel.cpp` |
| 0x804ACF88 | `s_effectSet` | `lbl_804ACF88` | f | `src/Game/WeaponBlackBarrel.cpp` |
| 0x804ACF98 | `s_itemEffects` | `lbl_804ACF98` | f | `src/Game/WeaponBlackBarrel.cpp` |
| 0x804ACFF8 | `s_itemEffectSet` | `lbl_804ACFF8` | f | `src/Game/WeaponBlackBarrel.cpp` |
| 0x804AD0AC | `s_effectSet` | `lbl_804AD0AC` | f | `src/Game/WeaponBlackSword.cpp` |
| 0x804AD0BC | `s_itemEffects` | `lbl_804AD0BC` | f | `src/Game/WeaponBlackSword.cpp` |
| 0x804AD0EC | `s_itemEffectSet` | `lbl_804AD0EC` | f | `src/Game/WeaponBlackSword.cpp` |
| 0x804AD1DC | `s_effectSubs` | `lbl_804AD1DC` | f | `src/Game/WeaponFlashShot.cpp` |
| 0x804AD230 | `s_effectSet` | `lbl_804AD230` | f | `src/Game/WeaponFlashShot.cpp` |
| 0x804AD240 | `s_itemEffects` | `lbl_804AD240` | f | `src/Game/WeaponFlashShot.cpp` |
| 0x804AD288 | `s_itemEffectSet` | `lbl_804AD288` | f | `src/Game/WeaponFlashShot.cpp` |
| 0x804AD310 | `s_effectSet` | `lbl_804AD310` | f | `src/Game/WeaponGrenade.cpp` |
| 0x804AD320 | `s_itemEffects` | `lbl_804AD320` | f | `src/Game/WeaponGrenade.cpp` |
| 0x804AD338 | `s_itemEffectSet` | `lbl_804AD338` | f | `src/Game/WeaponGrenade.cpp` |
| 0x804AD3D8 | `s_effectSubs` | `lbl_804AD3D8` | f | `src/Game/WeaponHandGun.cpp` |
| 0x804AD408 | `s_effectSet` | `lbl_804AD408` | f | `src/Game/WeaponHandGun.cpp` |
| 0x804AD418 | `s_itemEffects` | `lbl_804AD418` | f | `src/Game/WeaponHandGun.cpp` |
| 0x804AD430 | `s_itemEffectSet` | `lbl_804AD430` | f | `src/Game/WeaponHandGun.cpp` |
| 0x804AD4BC | `s_effectSubs` | `lbl_804AD4BC` | f | `src/Game/WeaponLightShot.cpp` |
| 0x804AD4F8 | `s_effectSet` | `lbl_804AD4F8` | f | `src/Game/WeaponLightShot.cpp` |
| 0x804AD508 | `s_itemEffects` | `lbl_804AD508` | f | `src/Game/WeaponLightShot.cpp` |
| 0x804AD538 | `s_itemEffectSet` | `lbl_804AD538` | f | `src/Game/WeaponLightShot.cpp` |
| 0x804AD8C8 | `s_effectSet` | `lbl_804AD8C8` | f | `src/Game/WeaponRingShot.cpp` |
| 0x804AD8D8 | `s_itemEffects` | `lbl_804AD8D8` | f | `src/Game/WeaponRingShot.cpp` |
| 0x804AD920 | `s_itemEffectSet` | `lbl_804AD920` | f | `src/Game/WeaponRingShot.cpp` |
| 0x804AD9AC | `s_effects4` | `lbl_804AD9AC` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804AD9DC | `s_sounds4` | `lbl_804AD9DC` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804AD9F4 | `s_effectSet4` | `lbl_804AD9F4` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804ADA04 | `s_itemEffects4` | `lbl_804ADA04` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804ADA34 | `s_itemEffectSet4` | `lbl_804ADA34` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804ADA54 | `s_effects8` | `lbl_804ADA54` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804ADA84 | `s_sounds8` | `lbl_804ADA84` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804ADAAC | `s_effectSet8` | `lbl_804ADAAC` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804ADABC | `s_itemEffects8` | `lbl_804ADABC` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804ADAEC | `s_itemEffectSet8` | `lbl_804ADAEC` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x804ADB84 | `s_effectsSurvivalKnife` | `lbl_804ADB84` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADB9C | `s_effectSetSurvivalKnife` | `lbl_804ADB9C` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADBAC | `s_itemEffectsSurvivalKnife` | `lbl_804ADBAC` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADBC4 | `s_itemEffectSetSurvivalKnife` | `lbl_804ADBC4` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADBE0 | `s_effectsEggSpear` | `lbl_804ADBE0` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADBF8 | `s_effectSetEggSpear` | `lbl_804ADBF8` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADC08 | `s_itemEffectsEggSpear` | `lbl_804ADC08` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADC20 | `s_itemEffectSetEggSpear` | `lbl_804ADC20` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADC3C | `s_effectsStick0100` | `lbl_804ADC3C` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADC54 | `s_effectSetStick0100` | `lbl_804ADC54` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADC64 | `s_itemEffectsStick0100` | `lbl_804ADC64` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADC7C | `s_itemEffectSetStick0100` | `lbl_804ADC7C` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADC98 | `s_effectsStick0200` | `lbl_804ADC98` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADCC8 | `s_effectSetStick0200` | `lbl_804ADCC8` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADCD8 | `s_itemEffectsStick0200` | `lbl_804ADCD8` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADD08 | `s_itemEffectSetStick0200` | `lbl_804ADD08` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADD24 | `s_effectsStick0201` | `lbl_804ADD24` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADD3C | `s_effectSetStick0201` | `lbl_804ADD3C` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADD4C | `s_itemEffectsStick0201` | `lbl_804ADD4C` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADD64 | `s_itemEffectSetStick0201` | `lbl_804ADD64` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADD80 | `s_effectsStick0202` | `lbl_804ADD80` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADD98 | `s_effectSetStick0202` | `lbl_804ADD98` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADDA8 | `s_itemEffectsStick0202` | `lbl_804ADDA8` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADDC0 | `s_itemEffectSetStick0202` | `lbl_804ADDC0` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADDDC | `s_effectsStick0301` | `lbl_804ADDDC` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADE0C | `s_effectSetStick0301` | `lbl_804ADE0C` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADE1C | `s_itemEffectsStick0301` | `lbl_804ADE1C` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADE4C | `s_itemEffectSetStick0301` | `lbl_804ADE4C` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADE68 | `s_effectsStick0302` | `lbl_804ADE68` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADE80 | `s_effectSetStick0302` | `lbl_804ADE80` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADE90 | `s_itemEffectsStick0302` | `lbl_804ADE90` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADEA8 | `s_itemEffectSetStick0302` | `lbl_804ADEA8` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADEC4 | `s_effectsStick0400` | `lbl_804ADEC4` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADEDC | `s_effectSetStick0400` | `lbl_804ADEDC` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADEEC | `s_itemEffectsStick0400` | `lbl_804ADEEC` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADF04 | `s_itemEffectSetStick0400` | `lbl_804ADF04` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADF20 | `s_effectsStick0401` | `lbl_804ADF20` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADF50 | `s_effectSetStick0401` | `lbl_804ADF50` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADF60 | `s_itemEffectsStick0401` | `lbl_804ADF60` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADF90 | `s_itemEffectSetStick0401` | `lbl_804ADF90` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADFAC | `s_effectsStick0402` | `lbl_804ADFAC` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADFC4 | `s_effectSetStick0402` | `lbl_804ADFC4` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADFD4 | `s_itemEffectsStick0402` | `lbl_804ADFD4` | g | `src/Game/WeaponStick.cpp` |
| 0x804ADFEC | `s_itemEffectSetStick0402` | `lbl_804ADFEC` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE008 | `s_effectsStick0403` | `lbl_804AE008` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE038 | `s_effectSetStick0403` | `lbl_804AE038` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE048 | `s_itemEffectsStick0403` | `lbl_804AE048` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE078 | `s_itemEffectSetStick0403` | `lbl_804AE078` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE094 | `s_effectsStick0404` | `lbl_804AE094` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE0C4 | `s_effectSetStick0404` | `lbl_804AE0C4` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE0D4 | `s_itemEffectsStick0404` | `lbl_804AE0D4` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE104 | `s_itemEffectSetStick0404` | `lbl_804AE104` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE120 | `s_effectsStick0501` | `lbl_804AE120` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE138 | `s_effectSetStick0501` | `lbl_804AE138` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE148 | `s_itemEffectsStick0501` | `lbl_804AE148` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE160 | `s_itemEffectSetStick0501` | `lbl_804AE160` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE17C | `s_effectsStick0502` | `lbl_804AE17C` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE194 | `s_effectSetStick0502` | `lbl_804AE194` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE1A4 | `s_itemEffectsStick0502` | `lbl_804AE1A4` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE1BC | `s_itemEffectSetStick0502` | `lbl_804AE1BC` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE1D8 | `s_effectsStick0503` | `lbl_804AE1D8` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE208 | `s_effectSetStick0503` | `lbl_804AE208` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE218 | `s_itemEffectsStick0503` | `lbl_804AE218` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE248 | `s_itemEffectSetStick0503` | `lbl_804AE248` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE264 | `s_effectsStick0504` | `lbl_804AE264` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE294 | `s_effectSetStick0504` | `lbl_804AE294` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE2A4 | `s_itemEffectsStick0504` | `lbl_804AE2A4` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE2D4 | `s_itemEffectSetStick0504` | `lbl_804AE2D4` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE2F0 | `s_effectsStick0600` | `lbl_804AE2F0` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE308 | `s_effectSetStick0600` | `lbl_804AE308` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE318 | `s_itemEffectsStick0600` | `lbl_804AE318` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE330 | `s_itemEffectSetStick0600` | `lbl_804AE330` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE34C | `s_effectsStick0601` | `lbl_804AE34C` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE364 | `s_effectSetStick0601` | `lbl_804AE364` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE374 | `s_itemEffectsStick0601` | `lbl_804AE374` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE38C | `s_itemEffectSetStick0601` | `lbl_804AE38C` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE3A8 | `s_effectsStick0602` | `lbl_804AE3A8` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE3C0 | `s_effectSetStick0602` | `lbl_804AE3C0` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE3D0 | `s_itemEffectsStick0602` | `lbl_804AE3D0` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE3E8 | `s_itemEffectSetStick0602` | `lbl_804AE3E8` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE404 | `s_effectsStick0603` | `lbl_804AE404` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE434 | `s_effectSetStick0603` | `lbl_804AE434` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE444 | `s_itemEffectsStick0603` | `lbl_804AE444` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE474 | `s_itemEffectSetStick0603` | `lbl_804AE474` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE490 | `s_effectsStick0604` | `lbl_804AE490` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE4A8 | `s_effectSetStick0604` | `lbl_804AE4A8` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE4B8 | `s_itemEffectsStick0604` | `lbl_804AE4B8` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE4D0 | `s_itemEffectSetStick0604` | `lbl_804AE4D0` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE4EC | `s_effectsStick0700` | `lbl_804AE4EC` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE504 | `s_effectSetStick0700` | `lbl_804AE504` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE514 | `s_itemEffectsStick0700` | `lbl_804AE514` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE52C | `s_itemEffectSetStick0700` | `lbl_804AE52C` | g | `src/Game/WeaponStick.cpp` |
| 0x804AE6E8 | `s_effectSet` | `lbl_804AE6E8` | f | `src/Game/WeaponSubMachineGun.cpp` |
| 0x804AE6F8 | `s_itemEffects` | `lbl_804AE6F8` | f | `src/Game/WeaponSubMachineGun.cpp` |
| 0x804AE710 | `s_itemEffectSet` | `lbl_804AE710` | f | `src/Game/WeaponSubMachineGun.cpp` |
| 0x804AE7C4 | `s_effectSet` | `lbl_804AE7C4` | f | `src/Game/WeaponTankCannon.cpp` |
| 0x804AE7D4 | `s_itemEffects` | `lbl_804AE7D4` | f | `src/Game/WeaponTankCannon.cpp` |
| 0x804AE7EC | `s_itemEffectSet` | `lbl_804AE7EC` | f | `src/Game/WeaponTankCannon.cpp` |
| 0x804AE860 | `s_subs` | `lbl_804AE860` | g | `src/Game/WeaponVulcan.cpp` |
| 0x804AE890 | `s_effectSet` | `lbl_804AE890` | f | `src/Game/WeaponVulcan.cpp` |
| 0x804AE8A0 | `s_itemEffects` | `lbl_804AE8A0` | f | `src/Game/WeaponVulcan.cpp` |
| 0x804AE8B8 | `s_itemEffectSet` | `lbl_804AE8B8` | f | `src/Game/WeaponVulcan.cpp` |
| 0x804B18DC | `s_names__6Player` | `lbl_804B18DC__6Player` | g | `src/Game/PlayerCommands.cpp`, `src/Game/SetItem.cpp` |
| 0x804B25B0 | `s_cameraMotions__26@unnamed@PlayerEffect_cpp@` | `lbl_804B25B0__26@unnamed@PlayerEffect_cpp@` | g | `src/Game/PlayerEffect.cpp` |
| 0x804B25BC | `s_jetNodes__26@unnamed@PlayerEffect_cpp@` | `lbl_804B25BC__26@unnamed@PlayerEffect_cpp@` | g | `src/Game/PlayerEffect.cpp` |
| 0x804B25CC | `s_defaultGroundEffects` | `lbl_804B25CC` | g | `src/Game/PlayerEffect.cpp` |
| 0x804B26CC | `s_rangeKinds__26@unnamed@PlayerEffect_cpp@` | `lbl_804B26CC__26@unnamed@PlayerEffect_cpp@` | g | `src/Game/PlayerEffect.cpp` |
| 0x804B2904 | `s_awakeKinds__26@unnamed@PlayerEffect_cpp@` | `lbl_804B2904__26@unnamed@PlayerEffect_cpp@` | g | `src/Game/PlayerEffect.cpp` |
| 0x804B2B30 | `sButtonMasks` | `lbl_804B2B30` | g | `src/Game/PlayerPadInput.cpp` |
| 0x804B2CB0 | `sWeaponEffects__6Player` | `lbl_804B2CB0__6Player` | g | `src/Game/PlayerMotion.cpp` |
| 0x804B36A0 | `s_handModels` | `lbl_804B36A0` | g | `src/Game/PlayerShadowMotionHand.cpp` |
| 0x804B36C8 | `s_poses` | `lbl_804B36C8` | g | `src/Game/PlayerShadowMotionHand.cpp` |
| 0x804B377C | `s_slotModels` | `lbl_804B377C` | g | `src/Game/PlayerShadowMotionHand.cpp` |
| 0x804B4738 | `s_stages` | `lbl_804B4738` | f | `src/Game/folderStoryRoute.cpp` |
| 0x804B4AE0 | `s_lines` | `lbl_804B4AE0` | g | `src/Game/folderStoryRoute.cpp` |
| 0x804B5174 | `s_files` | `lbl_804B5174` | f | `src/Game/TGiHdGage.cpp` |
| 0x804B6728 | `s_zeros` | `lbl_804B6728` | f | `src/Game/FleetHolder.cpp` |
| 0x804B67F4 | `s_battleNodes` | `lbl_804B67F4` | g | `src/Game/FleetHolder.cpp` |
| 0x804B6800 | `s_battleSmoke` | `lbl_804B6800` | g | `src/Game/FleetHolder.cpp` |
| 0x804B680C | `s_motherNodes` | `lbl_804B680C` | g | `src/Game/FleetHolder.cpp` |
| 0x804B682C | `s_motherSmoke` | `lbl_804B682C` | g | `src/Game/FleetHolder.cpp` |
| 0x804B7198 | `s_particleIds` | `lbl_804B7198` | g | `src/Game/PowerDeviceNaked.cpp` |
| 0x804B7424 | `s_objHealth` | `lbl_804B7424` | g | `src/Game/RollCircle.cpp` |
| 0x804B7918 | `s_flatNodes` | `lbl_804B7918` | g | `src/Game/PoleHolder.cpp` |
| 0x804B792C | `s_slopeNodes` | `lbl_804B792C` | g | `src/Game/PoleHolder.cpp` |
| 0x804B7940 | `s_airNodes` | `lbl_804B7940` | g | `src/Game/PoleHolder.cpp` |
| 0x804B8438 | `s_descs` | `lbl_804B8438` | g | `src/Game/FallBuilding.cpp` |
| 0x804B8CE8 | `s_xAxis` | `lbl_804B8CE8` | f | `src/Game/VehicleBatteryArmy.cpp` |
| 0x804B8CF4 | `s_yAxis` | `lbl_804B8CF4` | f | `src/Game/VehicleBatteryArmy.cpp` |
| 0x804B8D0C | `s_frameIds` | `lbl_804B8D0C` | f | `src/Game/VehicleBatteryArmy.cpp` |
| 0x804B8F74 | `s_frameIds` | `lbl_804B8F74` | f | `src/Game/VehicleBatteryBlackKiller.cpp` |
| 0x804BB98C | `s_xAxis` | `lbl_804BB98C` | f | `src/Game/HintRing.cpp` |
| 0x804BB998 | `s_yAxis` | `lbl_804BB998` | f | `src/Game/HintRing.cpp` |
| 0x804BB9A4 | `s_zAxis` | `lbl_804BB9A4` | f | `src/Game/HintRing.cpp` |
| 0x804BB9B0 | `s_zeros` | `lbl_804BB9B0` | f | `src/Game/HintRing.cpp` |
| 0x804C1684 | `s_vineSequences` | `lbl_804C1684` | g | `src/Game/Vine.cpp` |
| 0x804C16AC | `s_seedSequences` | `lbl_804C16AC` | g | `src/Game/Vine.cpp` |
| 0x804C27B8 | `s_zeros` | `lbl_804C27B8` | f | `src/Game/GadgetModelInfo.cpp` |
| 0x804C2844 | `s_xAxis` | `lbl_804C2844` | f | `src/Game/GadgetModelInfo.cpp` |
| 0x804C2850 | `s_yAxis` | `lbl_804C2850` | f | `src/Game/GadgetModelInfo.cpp` |
| 0x804C285C | `s_zAxis` | `lbl_804C285C` | f | `src/Game/GadgetModelInfo.cpp` |
| 0x804C2874 | `s_colliderKinds` | `lbl_804C2874` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x804C2880 | `s_colliderGroups` | `lbl_804C2880` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x804C28AC | `s_renderLayers` | `lbl_804C28AC` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x804C28EC | `s_partAreas` | `lbl_804C28EC` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x804C5CD0 | `s_zeros` | `lbl_804C5CD0` | f | `src/Game/StageManager.cpp` |
| 0x804C5D90 | `s_zeros3` | `lbl_804C5D90` | g | `src/Game/StageManager.cpp` |
| 0x804C60A0 | `s_zeros` | `lbl_804C60A0` | f | `src/Game/EggPawn.cpp` |
| 0x804C8380 | `s_zeros` | `lbl_804C8380` | f | `src/Game/BkLarva.cpp` |
| 0x804C882C | `s_zeros` | `lbl_804C882C` | f | `src/Game/BkSoldier.cpp` |
| 0x804C88B8 | `s_xAxis` | `lbl_804C88B8` | f | `src/Game/BkSoldier.cpp` |
| 0x804C88C4 | `s_yAxis` | `lbl_804C88C4` | f | `src/Game/BkSoldier.cpp` |
| 0x804C88D0 | `s_zAxis` | `lbl_804C88D0` | f | `src/Game/BkSoldier.cpp` |
| 0x804C88DC | `s_zeroVector` | `lbl_804C88DC` | g | `src/Game/BkLarva.cpp`, `src/Game/BkSoldier.cpp`, `src/Game/FleetHolder.cpp`, `src/Game/GunRobot.cpp` |
| 0x804CC01C | `s_typeCounts` | `lbl_804CC01C` | g | `src/Game/EnemyTypeData.cpp` |
| 0x804CC260 | `s_kinds` | `lbl_804CC260` | f | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC29C | `s_bones` | `lbl_804CC29C` | f | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC2BC | `s_bodies` | `lbl_804CC2BC` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC5C8 | `s_values` | `lbl_804CC5C8` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC6B8 | `s_hitBonesGunSoldier` | `lbl_804CC6B8` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC6C8 | `s_hitBonesBkSoldier` | `lbl_804CC6C8` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC6D8 | `s_hitBonesEggPawn` | `lbl_804CC6D8` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC6E8 | `s_hitBonesGunBeetle` | `lbl_804CC6E8` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC6F8 | `s_hitBonesBkWingsmall` | `lbl_804CC6F8` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC708 | `s_hitBonesBkWinglarge` | `lbl_804CC708` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC718 | `s_hitBonesBkLarva` | `lbl_804CC718` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC728 | `s_hitBonesGunRobot` | `lbl_804CC728` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC740 | `s_hitBonesGunBigfoot` | `lbl_804CC740` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC758 | `s_hitBonesBkWorm` | `lbl_804CC758` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC770 | `s_hitBonesBkGiant` | `lbl_804CC770` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC788 | `s_hitBonesBkChaos` | `lbl_804CC788` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC798 | `s_hitBonesBkNinja` | `lbl_804CC798` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC7B0 | `s_hitBonesEggPierrot` | `lbl_804CC7B0` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC7C0 | `s_hitBonesEggShadowandroid` | `lbl_804CC7C0` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x804CC9A0 | `s_sphereShapes` | `lbl_804CC9A0` | g | `src/Game/EnemyStatusCommon.cpp` |
| 0x804CD08C | `s_effectSubs` | `lbl_804CD08C` | f | `src/Game/VehicleAirSaucer.cpp` |
| 0x804CD0C8 | `s_effectSet` | `lbl_804CD0C8` | f | `src/Game/VehicleAirSaucer.cpp` |
| 0x804CE270 | `s_files` | `lbl_804CE270` | f | `src/Game/VehicleCarResource.cpp` |
| 0x804CE3C4 | `s_axisX` | `lbl_804CE3C4` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x804CE3D0 | `s_axisY` | `lbl_804CE3D0` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x804CE3DC | `s_axisZ` | `lbl_804CE3DC` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x804CF480 | `s_zeros` | `lbl_804CF480` | f | `src/Game/PJSCameraFactory.cpp` |
| 0x804D0294 | `s_effectFiles` | `lbl_804D0294` | g | `src/Game/EffectLauncherTable.cpp` |
| 0x804D04E0 | `s_voiceIds` | `lbl_804D04E0` | g | `src/Game/AudioManagerTask.cpp` |
| 0x804D0C98 | `s_collisionTable` | `lbl_804D0C98` | g | `src/Game/DeltaMorphAnimManagerTask.cpp` |
| 0x804D1424 | `s_levels` | `lbl_804D1424` | g | `src/Game/RenderStatic.cpp` |
| 0x804EB3D4 | `s_effectSet` | `lbl_804EB3D4` | f | `src/Game/WeaponEggBazooka.cpp` |
| 0x804EB3E4 | `s_itemEffects` | `lbl_804EB3E4` | f | `src/Game/WeaponEggBazooka.cpp` |
| 0x804EB414 | `s_itemEffectSet` | `lbl_804EB414` | f | `src/Game/WeaponEggBazooka.cpp` |
| 0x804EB4B8 | `s_effectSet` | `lbl_804EB4B8` | f | `src/Game/WeaponEggGun.cpp` |
| 0x804EB4C8 | `s_itemEffects` | `lbl_804EB4C8` | f | `src/Game/WeaponEggGun.cpp` |
| 0x804EB4F8 | `s_itemEffectSet` | `lbl_804EB4F8` | f | `src/Game/WeaponEggGun.cpp` |
| 0x804EBE00 | `s_cameraPaths__Q26Player8Behavior` | `lbl_804EBE00__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorFirstMeet.cpp` |
| 0x804ECE6C | `s_timeColors` | `lbl_804ECE6C` | g | `src/Game/TGiScoreDisplay.cpp` |
| 0x804EE3B8 | `s_kind5Sets__7Vehicle` | `lbl_804EE3B8__7Vehicle` | g | `src/Game/WalkerModel.cpp` |
| 0x804EE408 | `s_kind5Ids__7Vehicle` | `lbl_804EE408__7Vehicle` | g | `src/Game/WalkerModel.cpp` |
| 0x804EE420 | `s_kind5Table__7Vehicle` | `lbl_804EE420__7Vehicle` | g | `src/Game/WalkerModel.cpp` |
| 0x804EE43C | `s_otherSets__7Vehicle` | `lbl_804EE43C__7Vehicle` | g | `src/Game/WalkerModel.cpp` |
| 0x804EE48C | `s_otherIds__7Vehicle` | `lbl_804EE48C__7Vehicle` | g | `src/Game/WalkerModel.cpp` |
| 0x804EE4A4 | `s_otherTable__7Vehicle` | `lbl_804EE4A4__7Vehicle` | g | `src/Game/WalkerModel.cpp` |
| 0x804EF174 | `s_runTailStates__Q36Player3Npc5Tails` | `lbl_804EF174__Q36Player3Npc5Tails` | g | `src/Game/NpcTailsMotion.cpp` |
| 0x804F0FB4 | `s_debris10500` | `lbl_804F0FB4` | g | `src/Game/DefenseSystem.cpp` |
| 0x804F0FF8 | `s_debris10503` | `lbl_804F0FF8` | g | `src/Game/DefenseSystem.cpp` |
| 0x804F11DC | `s_effectSubs` | `lbl_804F11DC` | f | `src/Game/WeaponReflector.cpp` |
| 0x804F1230 | `s_effectSet` | `lbl_804F1230` | f | `src/Game/WeaponReflector.cpp` |
| 0x804F1240 | `s_itemEffects` | `lbl_804F1240` | f | `src/Game/WeaponReflector.cpp` |
| 0x804F1288 | `s_itemEffectSet` | `lbl_804F1288` | f | `src/Game/WeaponReflector.cpp` |
| 0x804F1334 | `s_effectSubs` | `lbl_804F1334` | f | `src/Game/WeaponSplitter.cpp` |
| 0x804F1388 | `s_effectSet` | `lbl_804F1388` | f | `src/Game/WeaponSplitter.cpp` |
| 0x804F1398 | `s_itemEffects` | `lbl_804F1398` | f | `src/Game/WeaponSplitter.cpp` |
| 0x804F13E0 | `s_itemEffectSet` | `lbl_804F13E0` | f | `src/Game/WeaponSplitter.cpp` |
| 0x804F148C | `s_effectSubs0` | `lbl_804F148C` | g | `src/Game/WeaponVacuumPod.cpp` |
| 0x804F14B0 | `s_effectSubs1` | `lbl_804F14B0` | g | `src/Game/WeaponVacuumPod.cpp` |
| 0x804F1534 | `s_effectSet` | `lbl_804F1534` | f | `src/Game/WeaponVacuumPod.cpp` |
| 0x804F1544 | `s_itemEffects` | `lbl_804F1544` | f | `src/Game/WeaponVacuumPod.cpp` |
| 0x804F15A4 | `s_itemEffectSet` | `lbl_804F15A4` | f | `src/Game/WeaponVacuumPod.cpp` |
| 0x804F2458 | `s_sounds` | `lbl_804F2458` | f | `src/Game/UnkMotion_8022F058.cpp` |
| 0x804F26B0 | `s_bodyShapes` | `lbl_804F26B0` | f | `src/Game/BlackBull0210.cpp` |
| 0x804F26D0 | `s_eyeShapes` | `lbl_804F26D0` | f | `src/Game/BlackBull0210.cpp` |
| 0x804F26F0 | `s_otherShapes` | `lbl_804F26F0` | f | `src/Game/BlackBull0210.cpp` |
| 0x804F34CC | `s_effectSet` | `lbl_804F34CC` | f | `src/Game/WeaponTorch.cpp` |
| 0x804F34DC | `s_itemEffects` | `lbl_804F34DC` | f | `src/Game/WeaponTorch.cpp` |
| 0x804F34F4 | `s_itemSounds` | `lbl_804F34F4` | f | `src/Game/WeaponTorch.cpp` |
| 0x804F3500 | `s_itemEffectSet` | `lbl_804F3500` | f | `src/Game/WeaponTorch.cpp` |
| 0x804F3830 | `s_bodyShapes` | `lbl_804F3830` | f | `src/Game/BlackBull0412.cpp` |
| 0x804F3850 | `s_eyeShapes` | `lbl_804F3850` | f | `src/Game/BlackBull0412.cpp` |
| 0x804F3870 | `s_otherShapes` | `lbl_804F3870` | f | `src/Game/BlackBull0412.cpp` |
| 0x804F4290 | `s_bodyShapes` | `lbl_804F4290` | f | `src/Game/HeavyDog0410.cpp` |
| 0x804F42B0 | `s_canopyShapes` | `lbl_804F42B0` | f | `src/Game/HeavyDog0410.cpp` |
| 0x804F47E8 | `s_bodyShapes` | `lbl_804F47E8` | f | `src/Game/HeavyDog0510.cpp` |
| 0x804F4808 | `s_canopyShapes` | `lbl_804F4808` | f | `src/Game/HeavyDog0510.cpp` |
| 0x804F6E08 | `s_wormMarkEffects` | `lbl_804F6E08` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6E20 | `s_wormMarkEffectSet` | `lbl_804F6E20` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6E30 | `s_wormEffects` | `lbl_804F6E30` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6E78 | `s_wormSounds` | `lbl_804F6E78` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6E84 | `s_wormEffectSet` | `lbl_804F6E84` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6E94 | `s_wormItemEffects` | `lbl_804F6E94` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6EDC | `s_wormItemEffectSet` | `lbl_804F6EDC` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6EFC | `s_wideMarkEffects` | `lbl_804F6EFC` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6F14 | `s_wideMarkEffectSet` | `lbl_804F6F14` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6F24 | `s_wideEffects` | `lbl_804F6F24` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6F6C | `s_wideSounds` | `lbl_804F6F6C` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6F88 | `s_wideEffectSet` | `lbl_804F6F88` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6F98 | `s_wideItemEffects` | `lbl_804F6F98` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F6FE0 | `s_wideItemEffectSet` | `lbl_804F6FE0` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F7000 | `s_bigMarkEffects` | `lbl_804F7000` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F7018 | `s_bigMarkEffectSet` | `lbl_804F7018` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F7028 | `s_bigEffects` | `lbl_804F7028` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F7070 | `s_bigSounds` | `lbl_804F7070` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F707C | `s_bigEffectSet` | `lbl_804F707C` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F708C | `s_bigItemEffects` | `lbl_804F708C` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F70D4 | `s_bigItemEffectSet` | `lbl_804F70D4` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x804F71B0 | `s_effectSet` | `lbl_804F71B0` | f | `src/Game/WeaponSpecialHealCannon.cpp` |
| 0x804F71C0 | `s_itemEffects` | `lbl_804F71C0` | f | `src/Game/WeaponSpecialHealCannon.cpp` |
| 0x804F7208 | `s_itemEffectSet` | `lbl_804F7208` | f | `src/Game/WeaponSpecialHealCannon.cpp` |
| 0x804F72D0 | `s_effectSet` | `lbl_804F72D0` | f | `src/Game/WeaponSpecialKatana.cpp` |
| 0x804F72E0 | `s_itemEffects` | `lbl_804F72E0` | f | `src/Game/WeaponSpecialKatana.cpp` |
| 0x804F7310 | `s_itemEffectSet` | `lbl_804F7310` | f | `src/Game/WeaponSpecialKatana.cpp` |
| 0x804F73A8 | `s_effectSet` | `lbl_804F73A8` | f | `src/Game/WeaponSpecialOmochaoGun.cpp` |
| 0x804F73B8 | `s_itemEffects` | `lbl_804F73B8` | f | `src/Game/WeaponSpecialOmochaoGun.cpp` |
| 0x804F73D0 | `s_itemEffectSet` | `lbl_804F73D0` | f | `src/Game/WeaponSpecialOmochaoGun.cpp` |
| 0x804F74A8 | `s_effectSet` | `lbl_804F74A8` | f | `src/Game/WeaponSpecialSatelliteLaser.cpp` |
| 0x804F74B8 | `s_itemEffects` | `lbl_804F74B8` | f | `src/Game/WeaponSpecialSatelliteLaser.cpp` |
| 0x804F74E8 | `s_itemEffectSet` | `lbl_804F74E8` | f | `src/Game/WeaponSpecialSatelliteLaser.cpp` |
| 0x804F758C | `s_effectSubs` | `lbl_804F758C` | f | `src/Game/WeaponSpecialShadowRifle.cpp` |
| 0x804F75F8 | `s_effectSet` | `lbl_804F75F8` | f | `src/Game/WeaponSpecialShadowRifle.cpp` |
| 0x804F7608 | `s_itemEffects` | `lbl_804F7608` | f | `src/Game/WeaponSpecialShadowRifle.cpp` |
| 0x804F7668 | `s_itemEffectSet` | `lbl_804F7668` | f | `src/Game/WeaponSpecialShadowRifle.cpp` |
| 0x804F7708 | `s_effectSet` | `lbl_804F7708` | f | `src/Game/WeaponSpecialVacuumEgg.cpp` |
| 0x804F7718 | `s_itemEffects` | `lbl_804F7718` | f | `src/Game/WeaponSpecialVacuumEgg.cpp` |
| 0x804F7748 | `s_itemEffectSet` | `lbl_804F7748` | f | `src/Game/WeaponSpecialVacuumEgg.cpp` |
| 0x804F8100 | `s_partModels` | `lbl_804F8100` | g | `src/Game/PlayerShadowSuper.cpp` |
| 0x804F8110 | `s_models` | `lbl_804F8110` | f | `src/Game/PlayerShadowSuper.cpp` |
| 0x804F82F0 | `s_colliShapes` | `lbl_804F82F0` | f | `src/Game/BlackDoom.cpp` |
| 0x804F8DB0 | `s_zeros` | `lbl_804F8DB0` | f | `src/Game/EggPierrot.cpp` |
| 0x804FAB98 | `s_initialPermL` | `lbl_804FAB98` | g | `src/Game/MemoryCardCrypt.cpp` |
| 0x804FAC18 | `s_initialPermR` | `lbl_804FAC18` | g | `src/Game/MemoryCardCrypt.cpp` |
| 0x804FAC98 | `s_finalPerm` | `lbl_804FAC98` | g | `src/Game/MemoryCardCrypt.cpp` |
| 0x804FAD98 | `s_expansion` | `lbl_804FAD98` | g | `src/Game/MemoryCardCrypt.cpp` |
| 0x804FAE58 | `s_perm` | `lbl_804FAE58` | g | `src/Game/MemoryCardCrypt.cpp` |
| 0x804FAED8 | `s_sbox` | `lbl_804FAED8` | g | `src/Game/MemoryCardCrypt.cpp` |
| 0x804FB6D8 | `s_keyChoice1` | `lbl_804FB6D8` | g | `src/Game/MemoryCardCrypt.cpp` |
| 0x804FB7B8 | `s_keyChoice2` | `lbl_804FB7B8` | g | `src/Game/MemoryCardCrypt.cpp` |
| 0x804FB878 | `s_keyRotation` | `lbl_804FB878` | g | `src/Game/MemoryCardCrypt.cpp` |
| 0x804FB8FC | `s_digits` | `lbl_804FB8FC` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x804FC00C | `s_jumpMotions__16EggShadowAndroid` | `lbl_804FC00C__16EggShadowAndroid` | g | `src/Game/EggShadowAndroidAI.cpp` |
| 0x804FE688 | `s_languageValues` | `lbl_804FE688` | g | `src/Game/AdvOption.cpp` |
| 0x804FE6B4 | `s_soundValues` | `lbl_804FE6B4` | g | `src/Game/AdvOption.cpp` |
| 0x804FE6D8 | `s_itemGrid` | `lbl_804FE6D8` | g | `src/Game/AdvOption.cpp` |
| 0x804FF688 | `s_storyStages` | `lbl_804FF688` | g | `src/Game/AdvStageTable.cpp` |
| 0x804FF700 | `s_storyStages2` | `lbl_804FF700` | g | `src/Game/AdvStageTable.cpp` |
| 0x804FF778 | `s_bossStages` | `lbl_804FF778` | g | `src/Game/AdvStageTable.cpp` |
| 0x804FF7F4 | `s_matchStages` | `lbl_804FF7F4` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805015B4 | `g_eventInfo__Q34Boss7Diablon8Behavior` | `lbl_805015B4__Q34Boss7Diablon8Behavior` | g | `src/Game/DiablonBehaviorEvent.cpp`, `src/Game/DiablonExecuter.cpp` |
| 0x80501798 | `g_idleInfo__Q34Boss7Diablon8Behavior` | `lbl_80501798__Q34Boss7Diablon8Behavior` | g | `src/Game/DiablonBehaviorIdle.cpp`, `src/Game/DiablonExecuter.cpp` |
| 0x805019CC | `s_colliders__Q34Boss7Diablon5Parts` | `lbl_805019CC__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsBody.cpp` |
| 0x80501B38 | `s_modelDesc__Q34Boss7Diablon5Parts` | `lbl_80501B38__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsBody.cpp` |
| 0x80501D38 | `s_leftEffects__Q34Boss7Diablon5Parts` | `lbl_80501D38__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsChargeMeter.cpp` |
| 0x80501D50 | `s_rightEffects__Q34Boss7Diablon5Parts` | `lbl_80501D50__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsChargeMeter.cpp` |
| 0x80501D68 | `s_leftModel__Q34Boss7Diablon5Parts` | `lbl_80501D68__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsChargeMeter.cpp` |
| 0x80501D80 | `s_rightModel__Q34Boss7Diablon5Parts` | `lbl_80501D80__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsChargeMeter.cpp` |
| 0x80501E08 | `s_headModel__Q34Boss7Diablon5Parts` | `lbl_80501E08__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsHead.cpp` |
| 0x80501E80 | `s_shoulderNodes__Q34Boss7Diablon5Parts` | `lbl_80501E80__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsShoulder.cpp` |
| 0x80501E90 | `s_shoulderModel__Q34Boss7Diablon5Parts` | `lbl_80501E90__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsShoulder.cpp` |
| 0x805020F8 | `s_vectorSounds` | `lbl_805020F8` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80502200 | `s_vectorVoices` | `lbl_80502200` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80502500 | `s_amySounds` | `lbl_80502500` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80502608 | `s_amyVoices` | `lbl_80502608` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80502908 | `s_beeSounds` | `lbl_80502908` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80502A10 | `s_beeVoices` | `lbl_80502A10` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80502D10 | `s_doomsEyeSounds` | `lbl_80502D10` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80502E18 | `s_doomsEyeVoices` | `lbl_80502E18` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80503118 | `s_eggMonitorSounds` | `lbl_80503118` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80503220 | `s_eggMonitorVoices` | `lbl_80503220` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80503520 | `s_espioSounds` | `lbl_80503520` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80503628 | `s_espioVoices` | `lbl_80503628` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80503928 | `s_knucklesSounds` | `lbl_80503928` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80503A30 | `s_knucklesVoices` | `lbl_80503A30` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80503D30 | `s_mariaSounds` | `lbl_80503D30` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80503E38 | `s_mariaVoices` | `lbl_80503E38` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80504138 | `s_omegaSounds` | `lbl_80504138` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80504240 | `s_omegaVoices` | `lbl_80504240` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80504540 | `s_rougeSounds` | `lbl_80504540` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80504648 | `s_rougeVoices` | `lbl_80504648` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80504948 | `s_sonicSounds` | `lbl_80504948` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80504A50 | `s_sonicVoices` | `lbl_80504A50` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80504D50 | `s_tailsSounds` | `lbl_80504D50` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80504E58 | `s_tailsVoices` | `lbl_80504E58` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80505158 | `s_shadowSounds` | `lbl_80505158` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x80505260 | `s_shadowVoices` | `lbl_80505260` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805055A8 | `s_shape` | `lbl_805055A8` | f | `src/Game/EnemyAttack.cpp` |
| 0x80505A00 | `s_unused` | `lbl_80505A00` | f | `src/Game/DebugDispCapsule.cpp` |
| 0x80506388 | `s_unused` | `lbl_80506388` | f | `src/Game/SaveCycleMessage.cpp` |
| 0x805063C8 | `s_messages` | `lbl_805063C8` | f | `src/Game/SaveCycleMessage.cpp` |
| 0x80507018 | `g_beamInfo__Q34Boss7Diablon8Behavior` | `lbl_80507018__Q34Boss7Diablon8Behavior` | g | `src/Game/DiablonBehaviorBeam.cpp`, `src/Game/DiablonExecuter.cpp` |
| 0x80507140 | `g_bombInfo__Q34Boss7Diablon8Behavior` | `lbl_80507140__Q34Boss7Diablon8Behavior` | g | `src/Game/DiablonBehaviorBomb.cpp`, `src/Game/DiablonExecuter.cpp` |
| 0x80507268 | `g_wipeInfo__Q34Boss7Diablon8Behavior` | `lbl_80507268__Q34Boss7Diablon8Behavior` | g | `src/Game/DiablonBehaviorWipe.cpp`, `src/Game/DiablonExecuter.cpp` |
| 0x805079F8 | `s_bodyShapes` | `lbl_805079F8` | f | `src/Game/EggMeca511.cpp` |
| 0x80507A80 | `s_bodyShapes` | `lbl_80507A80` | f | `src/Game/EggMeca411.cpp` |
| 0x80507AE8 | `s_bodyShapes` | `lbl_80507AE8` | f | `src/Game/EggMeca310.cpp` |
| 0x80507EF8 | `s_mission1Hints__7Mission` | `lbl_80507EF8__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80507F88 | `s_mission12Hints__7Mission` | `lbl_80507F88__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508018 | `s_mission6Hints__7Mission` | `lbl_80508018__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508048 | `s_mission14Hints__7Mission` | `lbl_80508048__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x805082D0 | `s_mission13Hints__7Mission` | `lbl_805082D0__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x805083D8 | `s_mission4Hints__7Mission` | `lbl_805083D8__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508450 | `s_mission18Hints__7Mission` | `lbl_80508450__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508528 | `s_mission17Hints__7Mission` | `lbl_80508528__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508600 | `s_mission3Hints__7Mission` | `lbl_80508600__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508618 | `s_mission20Hints__7Mission` | `lbl_80508618__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508678 | `s_mission19Hints__7Mission` | `lbl_80508678__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x805086F0 | `s_mission7Hints__7Mission` | `lbl_805086F0__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508768 | `s_mission10Hints__7Mission` | `lbl_80508768__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x805087E0 | `s_mission26Hints__7Mission` | `lbl_805087E0__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508810 | `s_mission16Hints__7Mission` | `lbl_80508810__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508900 | `s_mission22Hints__7Mission` | `lbl_80508900__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508960 | `s_mission28Hints__7Mission` | `lbl_80508960__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x805089F0 | `s_mission27Hints__7Mission` | `lbl_805089F0__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508A98 | `s_mission34Hints__7Mission` | `lbl_80508A98__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508B40 | `s_mission33Hints__7Mission` | `lbl_80508B40__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508BD0 | `s_mission23Hints__7Mission` | `lbl_80508BD0__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508C00 | `s_mission30Hints__7Mission` | `lbl_80508C00__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508C48 | `s_mission32Hints__7Mission` | `lbl_80508C48__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508CC0 | `s_messageTable__7Mission` | `lbl_80508CC0__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508E08 | `s_mission7HintsMode5__7Mission` | `lbl_80508E08__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x80508E38 | `s_messageTableMode5__7Mission` | `lbl_80508E38__7Mission` | g | `src/Game/MissionMessage.cpp` |
| 0x8050922C | `s_effectSubs` | `lbl_8050922C` | f | `src/Game/WeaponDarkHammer.cpp` |
| 0x80509268 | `s_effectSet` | `lbl_80509268` | f | `src/Game/WeaponDarkHammer.cpp` |
| 0x80509278 | `s_itemEffects` | `lbl_80509278` | f | `src/Game/WeaponDarkHammer.cpp` |
| 0x805092A8 | `s_itemEffectSet` | `lbl_805092A8` | f | `src/Game/WeaponDarkHammer.cpp` |
| 0x80509324 | `s_effectSubs` | `lbl_80509324` | f | `src/Game/WeaponHeavyShot.cpp` |
| 0x80509360 | `s_effectSet` | `lbl_80509360` | f | `src/Game/WeaponHeavyShot.cpp` |
| 0x80509370 | `s_itemEffects` | `lbl_80509370` | f | `src/Game/WeaponHeavyShot.cpp` |
| 0x805093A0 | `s_itemEffectSet` | `lbl_805093A0` | f | `src/Game/WeaponHeavyShot.cpp` |
| 0x805095A8 | `s_hintSets` | `lbl_805095A8` | g | `src/Game/NpcHint.cpp` |
| 0x80509D08 | `s_levelHints` | `lbl_80509D08` | g | `src/Game/NpcHint.cpp` |
| 0x8050A230 | `s_types` | `lbl_8050A230` | f | `src/Game/CityGadget.cpp` |
| 0x8050A7E8 | `s_stage5` | `lbl_8050A7E8` | g | `src/Game/EnemyHint.cpp` |
| 0x8050A810 | `s_stage7` | `lbl_8050A810` | g | `src/Game/EnemyHint.cpp` |
| 0x8050A838 | `s_stage8` | `lbl_8050A838` | g | `src/Game/EnemyHint.cpp` |
| 0x8050A860 | `s_stage12` | `lbl_8050A860` | g | `src/Game/EnemyHint.cpp` |
| 0x8050A888 | `s_stage13` | `lbl_8050A888` | g | `src/Game/EnemyHint.cpp` |
| 0x8050A8B0 | `s_stage16` | `lbl_8050A8B0` | g | `src/Game/EnemyHint.cpp` |
| 0x8050A8D8 | `s_stage18` | `lbl_8050A8D8` | g | `src/Game/EnemyHint.cpp` |
| 0x8050A900 | `s_stage21` | `lbl_8050A900` | g | `src/Game/EnemyHint.cpp` |
| 0x8050A928 | `s_stage22` | `lbl_8050A928` | g | `src/Game/EnemyHint.cpp` |
| 0x8050A9B0 | `s_resultEvents__11EggLastMech` | `lbl_8050A9B0__11EggLastMech` | g | `src/Game/EggLastMech.cpp` |
| 0x8050A9D0 | `s_resultHints__11EggLastMech` | `lbl_8050A9D0__11EggLastMech` | g | `src/Game/EggLastMech.cpp` |
| 0x8050AC48 | `s_shotBones__11EggLastMech` | `lbl_8050AC48__11EggLastMech` | g | `src/Game/EggLastMech.cpp` |
| 0x8050AE20 | `s_dataFile__11EggLastMech` | `lbl_8050AE20__11EggLastMech` | g | `src/Game/EggLastMechTask.cpp` |
| 0x8050BBB0 | `s_colliShapes` | `lbl_8050BBB0` | f | `src/Game/DevilDoom.cpp` |
| 0x8050C3B0 | `s_results0__11EggLastMech` | `lbl_8050C3B0__11EggLastMech` | g | `src/Game/EggLastMechSlot.cpp` |
| 0x8050C3C4 | `s_results1__11EggLastMech` | `lbl_8050C3C4__11EggLastMech` | g | `src/Game/EggLastMechSlot.cpp` |
| 0x8050C630 | `s_specs` | `lbl_8050C630` | g | `src/Game/GunLift.cpp` |
| 0x8050CCF0 | `g_moveInfo__Q34Boss7Diablon8Behavior` | `lbl_8050CCF0__Q34Boss7Diablon8Behavior` | g | `src/Game/DiablonBehaviorMove.cpp`, `src/Game/DiablonExecuter.cpp` |
| 0x8050D710 | `s_groupTypes` | `lbl_8050D710` | g | `src/Game/DevilDoomCtrlUnitPsychoObject.cpp` |
| 0x8050D7A8 | `s_heights` | `lbl_8050D7A8` | g | `src/Game/DevilDoomCtrlUnitBit.cpp` |
| 0x8050D7B4 | `s_radii` | `lbl_8050D7B4` | g | `src/Game/DevilDoomCtrlUnitBit.cpp` |
| 0x8050D7C0 | `s_closedHeights` | `lbl_8050D7C0` | g | `src/Game/DevilDoomCtrlUnitBit.cpp` |
| 0x8050D888 | `s_frameEffects` | `lbl_8050D888` | g | `src/Game/ClumpFrameEffects.cpp` |
| 0x8050E8E0 | `s_effectSubs` | `lbl_8050E8E0` | f | `src/Game/NpcTailsTail.cpp` |
| 0x8050E9F4 | `s_effectSet` | `lbl_8050E9F4` | f | `src/Game/NpcTailsTail.cpp` |
| 0x8050EA20 | `s_effectSubs` | `lbl_8050EA20` | f | `src/Game/NpcBeeFeather.cpp` |
| 0x8050EA44 | `s_effectSet` | `lbl_8050EA44` | f | `src/Game/NpcBeeFeather.cpp` |
| 0x8050EA70 | `s_symbolFrames` | `lbl_8050EA70` | g | `src/Game/EggLastMechSlotDisp2D.cpp` |
| 0x8050F038 | `s_animations` | `lbl_8050F038` | g | `src/Game/EggLastMechSlotSwitch.cpp` |
| 0x8050FD98 | `s_bones` | `lbl_8050FD98` | f | `src/Game/EggLastMechEffects.cpp` |
| 0x80510EEC | `s_songLengths` | `lbl_80510EEC` | g | `src/Game/AdvStaffRoll.cpp` |
| 0x80510F80 | `s_movieEvents` | `lbl_80510F80` | g | `src/Game/AdvStaffRollMovie.cpp` |
| 0x80510FF4 | `s_movieLengths` | `lbl_80510FF4` | g | `src/Game/AdvStaffRollMovie.cpp` |
| 0x805110C8 | `s_defaultEffects` | `lbl_805110C8` | g | `src/Game/GroundEffectTracker.cpp` |
| 0x8051124C | `s_corners` | `lbl_8051124C` | f | `src/Game/ItemIconManagerTask.cpp` |
| 0x80511618 | `s_repeatMasks` | `lbl_80511618` | g | `src/Game/GamePeripheralTask.cpp` |
| 0x80511B20 | `s_effectIds` | `lbl_80511B20` | g | `src/Game/VehicleEffect.cpp` |
| 0x80512C30 | `s_buttonMap__13PJSPeripheral` | `lbl_80512C30__13PJSPeripheral` | g | `src/Game/ManagerImpGc.cpp` |
| 0x80512C60 | `s_channelMasks__13PJSPeripheral` | `lbl_80512C60__13PJSPeripheral` | g | `src/Game/ManagerImpGc.cpp` |
| 0x80513038 | `g_noDirectory__Q24Chao3CSD` | `lbl_80513038__Q24Chao3CSD` | g | `include/Game/CsdFileSystem.h`, `src/Game/csdRW.cpp` |
| 0x80514558 | `adxt_build` | `lbl_80514558` | g | `src/CRI/adxt_init.c` |
| 0x805146A8 | `skg_banner` | `lbl_805146A8` | g | `src/CRI/adxb.c` |
| 0x805146D8 | `skg_prime` | `lbl_805146D8` | g | `src/CRI/adxb.c` |
| 0x80514ED8 | `skg_fmt` | `lbl_80514ED8` | g | `src/CRI/adxb.c` |
| 0x80514F24 | `skg_name` | `lbl_80514F24` | g | `src/CRI/adxb.c` |
| 0x80515A40 | `adxf_build` | `lbl_80515A40` | g | `src/CRI/adxf_init.c` |
| 0x80516100 | `cvfs_build` | `lbl_80516100` | g | `src/CRI/cvfs.c` |
| 0x80517690 | `mfci_build` | `lbl_80517690` | g | `src/CRI/mfci.c` |
| 0x805176C0 | `mfci_build_ptr` | `lbl_805176C0` | g | `src/CRI/mfci.c` |
| 0x80517928 | `gcci_build` | `lbl_80517928` | g | `src/CRI/gcci.c` |
| 0x80517B60 | `axrna_build` | `lbl_80517B60` | g | `src/CRI/axrna.c` |
| 0x80517B8C | `axrna_build_ptr` | `lbl_80517B8C` | g | `src/CRI/axrna.c` |
| 0x80517B98 | `axrna_onoff` | `lbl_80517B98` | g | `src/CRI/axrna.c` |
| 0x80517DA8 | `sud_build` | `lbl_80517DA8` | g | `src/CRI/sud.c` |
| 0x80517DDC | `sud_flag_d` | `lbl_80517DDC` | g | `src/CRI/sud.c` |
| 0x80517DE0 | `sud_flag_c` | `lbl_80517DE0` | g | `src/CRI/sud.c` |
| 0x80517DE4 | `sud_tag_start` | `lbl_80517DE4` | g | `src/CRI/sud.c` |
| 0x80517DE8 | `sud_tag` | `lbl_80517DE8` | g | `src/CRI/sud.c` |
| 0x80517DF8 | `sfx_tag_sfxz` | `lbl_80517DF8` | g | `src/CRI/sfxcnv.c`, `src/CRI/sfxtag.c` |
| 0x80517E00 | `sfx_tag_sfxinfe` | `lbl_80517E00` | g | `src/CRI/sfxcnv.c`, `src/CRI/sfxtag.c` |
| 0x80517FB8 | `sfx_build` | `lbl_80517FB8` | g | `src/CRI/sfx.c` |
| 0x80518270 | `mps_build` | `lbl_80518270` | g | `src/CRI/mps.c` |
| 0x805182C4 | `mps_endian` | `lbl_805182C4` | g | `src/CRI/mps.c` |
| 0x80519400 | `mwsfcre_trn_all` | `lbl_80519400` | g | `src/CRI/mwsfcre.c` |
| 0x80519424 | `mwsfcre_trn_vid` | `lbl_80519424` | g | `src/CRI/mwsfcre.c` |
| 0x80519448 | `mwsfcre_trn_sfd` | `lbl_80519448` | g | `src/CRI/mwsfcre.c` |
| 0x80519950 | `mwsfd_build` | `lbl_80519950` | g | `src/CRI/mwsfd.c` |
| 0x805199A4 | `mwsfd_trn` | `lbl_805199A4` | g | `src/CRI/mwsfd.c` |
| 0x805199E0 | `mwsfd_sfdcfg` | `lbl_805199E0` | g | `src/CRI/mwsfd.c` |
| 0x8051A258 | `cft_build` | `lbl_8051A258` | g | `src/CRI/cft.c` |
| 0x8051CB50 | `s_hitTable` | `lbl_8051CB50` | f | `src/Game/RangeCapsule.cpp` |
| 0x8051CBC8 | `s_hitTable` | `lbl_8051CBC8` | f | `src/Game/RangeCylinder.cpp` |
| 0x8051CC48 | `s_hitTable` | `lbl_8051CC48` | f | `src/Game/RangePlane.cpp` |
| 0x8051D3F8 | `s_xAxis` | `lbl_8051D3F8` | f | `src/Game/UnkRenderer_800289B0.cpp` |
| 0x8051D404 | `s_yAxis` | `lbl_8051D404` | f | `src/Game/UnkRenderer_800289B0.cpp` |
| 0x8051D410 | `s_defaultSetting` | `lbl_8051D410` | g | `src/Game/UnkRenderer_800289B0.cpp` |
| 0x8051D444 | `s_defaultSetting16` | `lbl_8051D444` | g | `src/Game/UnkRenderer_800289B0.cpp` |
| 0x8051DF38 | `s_types` | `lbl_8051DF38` | f | `src/Game/WeaponTable.cpp` |
| 0x8051E3B8 | `s_specialTypes` | `lbl_8051E3B8` | g | `src/Game/WeaponTable.cpp` |
| 0x8051FB1C | `s_turnSteps__Q36Player3Npc5Sonic` | `lbl_8051FB1C__Q36Player3Npc5Sonic` | g | `src/Game/NpcSonicMotion.cpp` |
| 0x805217E0 | `s_groundEffects` | `lbl_805217E0` | g | `src/Game/PlayerEffect.cpp` |
| 0x80521ED4 | `s_default__Q26Player6Shadow` | `lbl_80521ED4__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80521EF8 | `s_3AAC__Q26Player6Shadow` | `lbl_80521EF8__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80521F1C | `s_38C8__Q26Player6Shadow` | `lbl_80521F1C__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80521F40 | `s_36F8__Q26Player6Shadow` | `lbl_80521F40__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80521F64 | `s_3624__Q26Player6Shadow` | `lbl_80521F64__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80521F88 | `s_3538__Q26Player6Shadow` | `lbl_80521F88__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80521FAC | `s_34E0__Q26Player6Shadow` | `lbl_80521FAC__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80521FD0 | `s_33D8__Q26Player6Shadow` | `lbl_80521FD0__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80522000 | `s_334C__Q26Player6Shadow` | `lbl_80522000__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80522024 | `s_31E0__Q26Player6Shadow` | `lbl_80522024__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80522048 | `s_30F8__Q26Player6Shadow` | `lbl_80522048__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x8052206C | `s_2F48__Q26Player6Shadow` | `lbl_8052206C__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80522090 | `s_2EA4__Q26Player6Shadow` | `lbl_80522090__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x805220B4 | `s_2E28__Q26Player6Shadow` | `lbl_805220B4__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x805220D8 | `s_2D38__Q26Player6Shadow` | `lbl_805220D8__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x805220FC | `s_2C70__Q26Player6Shadow` | `lbl_805220FC__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80522120 | `s_2C0C__Q26Player6Shadow` | `lbl_80522120__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80522144 | `s_2B48__Q26Player6Shadow` | `lbl_80522144__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80522174 | `s_2A84__Q26Player6Shadow` | `lbl_80522174__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80522198 | `s_2A18__Q26Player6Shadow` | `lbl_80522198__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x805221BC | `s_2844__Q26Player6Shadow` | `lbl_805221BC__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x805221E0 | `s_2814__Q26Player6Shadow` | `lbl_805221E0__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x80522204 | `s_27E4__Q26Player6Shadow` | `lbl_80522204__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x8052221C | `s_none__Q26Player6Shadow` | `lbl_8052221C__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x805224C8 | `s_textLayout` | `lbl_805224C8` | g | `src/Game/folderPause.cpp` |
| 0x805224D8 | `s_iconNodes` | `lbl_805224D8` | f | `src/Game/folderStoryRoute.cpp` |
| 0x805224F0 | `s_panels` | `lbl_805224F0` | g | `src/Game/folderTargetWindow.cpp` |
| 0x80522CC8 | `s_types` | `lbl_80522CC8` | f | `src/Game/FleetHolder.cpp` |
| 0x80523370 | `s_debrisFiles` | `lbl_80523370` | f | `src/Game/RollCircle.cpp` |
| 0x80538338 | `s_stageNames` | `lbl_80538338` | g | `src/Game/GunSoldier.cpp` |
| 0x8053A3C8 | `s_typeNames` | `lbl_8053A3C8` | g | `src/Game/Enemy.cpp` |
| 0x8053AA40 | `s_hitBones` | `lbl_8053AA40` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x8053B788 | `s_vehicles` | `lbl_8053B788` | g | `src/Game/VehicleTable.cpp` |
| 0x8053C9C0 | `s_lensFlareParts` | `lbl_8053C9C0` | g | `src/Game/EffectTask.cpp` |
| 0x8053CCB8 | `s_bossEffectFiles` | `lbl_8053CCB8` | g | `src/Game/EffectLauncherTable.cpp` |
| 0x8053CD28 | `s_jingles` | `lbl_8053CD28` | g | `src/Game/ActStageController.cpp` |
| 0x8053CD58 | `s_stageSongs` | `lbl_8053CD58` | g | `src/Game/ActStageController.cpp` |
| 0x8053CE00 | `s_soundIds` | `lbl_8053CE00` | g | `src/Game/AudioManagerTask.cpp` |
| 0x8053CE14 | `s_pans` | `lbl_8053CE14` | g | `src/Game/AudioManagerTask.cpp` |
| 0x8053CEB0 | `s_loopPoints` | `lbl_8053CEB0` | g | `src/Game/TObjBGM.cpp` |
| 0x8053CF20 | `s_stageBanks` | `lbl_8053CF20` | g | `src/Game/AudioDataBank.cpp` |
| 0x8053DC18 | `s_layerNames` | `lbl_8053DC18` | g | `src/Game/UnkTaskLayers_801EB424.cpp` |
| 0x8053DC64 | `s_systemLayers` | `lbl_8053DC64` | g | `src/Game/UnkTaskLayers_801EB424.cpp` |
| 0x8053DC7C | `s_gameLayers` | `lbl_8053DC7C` | g | `src/Game/UnkTaskLayers_801EB424.cpp` |
| 0x8053E530 | `g_discFileList` | `lbl_8053E530` | g | `src/Game/DiscFileList.cpp`, `src/Game/GameSystem.cpp` |
| 0x80542690 | `s_layoutNormal` | `lbl_80542690` | g | `src/Game/MessageTask.cpp` |
| 0x805426A0 | `s_layoutB1` | `lbl_805426A0` | g | `src/Game/MessageTask.cpp` |
| 0x805426B0 | `s_layoutAlt` | `lbl_805426B0` | g | `src/Game/MessageTask.cpp` |
| 0x80542978 | `s_heroTable` | `lbl_80542978` | g | `src/Game/ResultTask.cpp` |
| 0x80542F98 | `s_darkTable` | `lbl_80542F98` | g | `src/Game/ResultTask.cpp` |
| 0x805435B8 | `s_normalTable` | `lbl_805435B8` | g | `src/Game/ResultTask.cpp` |
| 0x80543A50 | `s_bossTable` | `lbl_80543A50` | g | `src/Game/ResultTask.cpp` |
| 0x80543BD8 | `s_tables` | `lbl_80543BD8` | f | `src/Game/ResultTask.cpp` |
| 0x80543BE8 | `s_openMotions` | `lbl_80543BE8` | g | `src/Game/ResultTask.cpp` |
| 0x80543C30 | `s_files` | `lbl_80543C30` | f | `src/Game/NpcNameDisplay.cpp` |
| 0x80546768 | `s_charaNames` | `lbl_80546768` | g | `src/Game/PlayerCharaParam.cpp` |
| 0x80547068 | `s_colors` | `lbl_80547068` | f | `src/Game/MissionClearCollision.cpp` |
| 0x80547260 | `s_collis` | `lbl_80547260` | f | `src/Game/BlackBull0210.cpp` |
| 0x805472F0 | `s_targets` | `lbl_805472F0` | f | `src/Game/BlackBull0210.cpp` |
| 0x8054732C | `s_def` | `lbl_8054732C` | f | `src/Game/BlackBull0210.cpp` |
| 0x805482F0 | `s_collis` | `lbl_805482F0` | f | `src/Game/BlackBull0412.cpp` |
| 0x80548380 | `s_targets` | `lbl_80548380` | f | `src/Game/BlackBull0412.cpp` |
| 0x805483BC | `s_def` | `lbl_805483BC` | f | `src/Game/BlackBull0412.cpp` |
| 0x80549098 | `s_collis` | `lbl_80549098` | f | `src/Game/HeavyDog0410.cpp` |
| 0x80549104 | `s_targets` | `lbl_80549104` | f | `src/Game/HeavyDog0410.cpp` |
| 0x8054911C | `s_def` | `lbl_8054911C` | f | `src/Game/HeavyDog0410.cpp` |
| 0x80549968 | `s_collis` | `lbl_80549968` | f | `src/Game/HeavyDog0510.cpp` |
| 0x805499D4 | `s_targets` | `lbl_805499D4` | f | `src/Game/HeavyDog0510.cpp` |
| 0x805499EC | `s_def` | `lbl_805499EC` | f | `src/Game/HeavyDog0510.cpp` |
| 0x80549B10 | `s_frameIds` | `lbl_80549B10` | f | `src/Game/EscapePlane.cpp` |
| 0x8054A230 | `s_pairs` | `lbl_8054A230` | g | `src/Game/StageEventList.cpp` |
| 0x8054A388 | `s_stageEvents` | `lbl_8054A388` | g | `src/Game/StageEventList.cpp` |
| 0x8054B4CC | `s_voiceEvents` | `lbl_8054B4CC` | g | `src/Game/StageEventList.cpp` |
| 0x8054B66C | `s_bossVoiceEvents` | `lbl_8054B66C` | g | `src/Game/StageEventList.cpp` |
| 0x8054CCC0 | `s_layouts` | `lbl_8054CCC0` | g | `src/Game/ScreenViewport.cpp` |
| 0x8054E250 | `s_collis` | `lbl_8054E250` | f | `src/Game/BlackDoom.cpp` |
| 0x8054E298 | `s_targets` | `lbl_8054E298` | f | `src/Game/BlackDoom.cpp` |
| 0x8054E2B0 | `s_def` | `lbl_8054E2B0` | f | `src/Game/BlackDoom.cpp` |
| 0x805505B0 | `s_bombParts` | `lbl_805505B0` | g | `src/Game/EggPierrot.cpp` |
| 0x805528C0 | `s_iconNames` | `lbl_805528C0` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x80557838 | `s_items` | `lbl_80557838` | f | `src/Game/AdvOption.cpp` |
| 0x805578B0 | `s_textNodes` | `lbl_805578B0` | g | `src/Game/AdvOption.cpp` |
| 0x80557910 | `s_menuNodes__Q27AdvReal12StoryLibrary` | `lbl_80557910__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x80557940 | `s_mainItems__Q27AdvReal5Title` | `lbl_80557940__Q27AdvReal5Title` | g | `src/Game/AdvTitle.cpp` |
| 0x8055794C | `s_storyItems__Q27AdvReal5Title` | `lbl_8055794C__Q27AdvReal5Title` | g | `src/Game/AdvTitle.cpp` |
| 0x805579E0 | `s_colors` | `lbl_805579E0` | f | `src/Game/AdvMessage.cpp` |
| 0x80557A60 | `s_boxNames` | `lbl_80557A60` | g | `src/Game/AdvBattleMode.cpp` |
| 0x80557A98 | `s_rankNames__Q27AdvReal10SelectMode` | `lbl_80557A98__Q27AdvReal10SelectMode` | g | `src/Game/AdvSelectMode.cpp` |
| 0x80557B68 | `s_tracks` | `lbl_80557B68` | g | `src/Game/AdvBgm.cpp` |
| 0x80557BD4 | `s_lineTable` | `lbl_80557BD4` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x80557BE4 | `s_sphereColors` | `lbl_80557BE4` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x80557BF4 | `s_lineColors` | `lbl_80557BF4` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x80558710 | `g_params611__Q24Boss7Diablon` | `lbl_80558710__Q24Boss7Diablon` | g | `include/Game/Diablon.h`, `src/Game/BossSonicWork.cpp`, `src/Game/DiablonParam.cpp`, `src/Game/DiablonSetData.cpp` |
| 0x805587F4 | `g_params613__Q24Boss7Diablon` | `lbl_805587F4__Q24Boss7Diablon` | g | `include/Game/Diablon.h`, `src/Game/BossSonicWork.cpp`, `src/Game/DiablonParam.cpp`, `src/Game/DiablonSetData.cpp` |
| 0x805588D8 | `g_paramsDefault__Q24Boss7Diablon` | `lbl_805588D8__Q24Boss7Diablon` | g | `include/Game/Diablon.h`, `src/Game/BossSonicWork.cpp`, `src/Game/DiablonParam.cpp`, `src/Game/DiablonSetData.cpp` |
| 0x80558AF0 | `s_levelEffects__Q34Boss7Diablon5Parts` | `lbl_80558AF0__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsCharge.cpp` |
| 0x80559428 | `s_singleResults` | `lbl_80559428` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x80559458 | `s_choiceResults` | `lbl_80559458` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x80559740 | `s_collis` | `lbl_80559740` | f | `src/Game/EggMeca511.cpp` |
| 0x805597AC | `s_targets` | `lbl_805597AC` | f | `src/Game/EggMeca511.cpp` |
| 0x805597C4 | `s_def` | `lbl_805597C4` | f | `src/Game/EggMeca511.cpp` |
| 0x80559880 | `s_collis` | `lbl_80559880` | f | `src/Game/EggMeca411.cpp` |
| 0x805598EC | `s_targets` | `lbl_805598EC` | f | `src/Game/EggMeca411.cpp` |
| 0x80559904 | `s_def` | `lbl_80559904` | f | `src/Game/EggMeca411.cpp` |
| 0x805599A8 | `s_collis` | `lbl_805599A8` | f | `src/Game/EggMeca310.cpp` |
| 0x80559A14 | `s_targets` | `lbl_80559A14` | f | `src/Game/EggMeca310.cpp` |
| 0x80559A2C | `s_def` | `lbl_80559A2C` | f | `src/Game/EggMeca310.cpp` |
| 0x8055B6A8 | `s_collis` | `lbl_8055B6A8` | f | `src/Game/DevilDoom.cpp` |
| 0x8055B738 | `s_targets` | `lbl_8055B738` | f | `src/Game/DevilDoom.cpp` |
| 0x8055B75C | `s_def` | `lbl_8055B75C` | f | `src/Game/DevilDoom.cpp` |
| 0x8055C970 | `s_groupCounts` | `lbl_8055C970` | g | `src/Game/DevilDoomCtrlUnitPsychoObject.cpp` |
| 0x8055C9B0 | `s_widths` | `lbl_8055C9B0` | g | `src/Game/DevilDoomCtrlUnitPsychoObject.cpp` |
| 0x8055C9C0 | `s_objects` | `lbl_8055C9C0` | g | `src/Game/DevilDoomCtrlUnitPsychoObject.cpp` |
| 0x8055D130 | `s_english` | `lbl_8055D130` | g | `src/Game/DiscErrorHandler.cpp` |
| 0x8055D144 | `s_german` | `lbl_8055D144` | g | `src/Game/DiscErrorHandler.cpp` |
| 0x8055D158 | `s_french` | `lbl_8055D158` | g | `src/Game/DiscErrorHandler.cpp` |
| 0x8055D16C | `s_spanish` | `lbl_8055D16C` | g | `src/Game/DiscErrorHandler.cpp` |
| 0x8055D180 | `s_italian` | `lbl_8055D180` | g | `src/Game/DiscErrorHandler.cpp` |
| 0x8055D194 | `s_dutch` | `lbl_8055D194` | g | `src/Game/DiscErrorHandler.cpp` |
| 0x8055D220 | `s_iconNodes` | `lbl_8055D220` | f | `src/Game/EggLastMechSlotDisp2D.cpp` |
| 0x8055D22C | `s_reelScenes` | `lbl_8055D22C` | g | `src/Game/EggLastMechSlotDisp2D.cpp` |
| 0x8055DCC0 | `s_endingMessages` | `lbl_8055DCC0` | g | `src/Game/AdvSynopsis.cpp` |
| 0x8055DDAC | `s_stageEntries` | `lbl_8055DDAC` | g | `src/Game/AdvSynopsis.cpp` |
| 0x8055E0B8 | `s_messageEntries` | `lbl_8055E0B8` | g | `src/Game/AdvSynopsis.cpp` |
| 0x8055ED88 | `s_songs` | `lbl_8055ED88` | g | `src/Game/AdvStaffRoll.cpp` |
| 0x8055EDD8 | `s_movieFiles` | `lbl_8055EDD8` | g | `src/Game/AdvStaffRollMovie.cpp` |
| 0x8055EDF8 | `s_moviePositions` | `lbl_8055EDF8` | g | `src/Game/AdvStaffRollMovie.cpp` |
| 0x8055F020 | `s_textureNames` | `lbl_8055F020` | g | `src/Game/ItemIconManagerTask.cpp` |
| 0x8055F218 | `s_patterns__9Vibration` | `lbl_8055F218__9Vibration` | g | `src/Game/VibrationPattern.cpp` |
| 0x8055F600 | `s_stages` | `lbl_8055F600` | f | `src/Game/StageSequencePlayHard.cpp` |
| 0x8055F680 | `s_defaultButtons` | `lbl_8055F680` | g | `src/Game/PadButtons.cpp` |
| 0x8055FAB0 | `s_root__Q24Chao3CSD` | `lbl_8055FAB0__Q24Chao3CSD` | g | `src/Game/csdFileSystemRW.cpp` |
| 0x8055FCF8 | `s_frameTime__Q24Chao3CSD` | `lbl_8055FCF8__Q24Chao3CSD` | g | `src/Game/csdmScene.cpp` |
| 0x80568EA0 | `mfci_vtbl` | `lbl_80568EA0` | g | `src/CRI/mfci.c` |
| 0x80568F08 | `gcci_vtbl` | `lbl_80568F08` | g | `src/CRI/gcci.c` |
| 0x80568F70 | `gcci_sync` | `lbl_80568F70` | g | `src/CRI/gcci.c` |
| 0x80568F78 | `axrna_src_type` | `lbl_80568F78` | g | `src/CRI/axrna.c` |
| 0x80568F7C | `axrna_pan_tbl` | `lbl_80568F7C` | g | `src/CRI/axrna.c` |
| 0x80569E38 | `cft_mtx` | `lbl_80569E38` | g | `src/CRI/cft.c` |
| 0x8056B090 | `s_levelDecibels` | `lbl_8056B090` | g | `src/Game/gcaxSndUtil.c` |
| 0x8056D098 | `s_volumeSteps` | `lbl_8056D098` | g | `src/Game/gcaxSndVoice.c` |
| 0x8056D198 | `s_regionPans` | `lbl_8056D198` | g | `src/Game/gcaxSndVoice.c` |
| 0x8056D1B8 | `s_panSteps` | `lbl_8056D1B8` | g | `src/Game/gcaxSndVoice.c` |
| 0x8056D238 | `s_levelSteps` | `lbl_8056D238` | g | `src/Game/gcaxSndVoice.c` |
| 0x8056D278 | `s_panGains` | `lbl_8056D278` | g | `src/Game/gcaxSndVoice.c` |
| 0x8056D2F8 | `s_attackTimes` | `lbl_8056D2F8` | g | `src/Game/gcaxSndVoice.c` |
| 0x8056D3F8 | `s_decayTimes` | `lbl_8056D3F8` | g | `src/Game/gcaxSndVoice.c` |
| 0x8056D4F8 | `s_spanGains` | `lbl_8056D4F8` | g | `src/Game/gcaxSndVoice.c` |
| 0x8056ED40 | `s_padManagerRecord` | `lbl_8056ED40` | g | `src/Game/CameraModeMtnViewer.cpp` |
| 0x8056ED4C | `s_padManagerObject` | `lbl_8056ED4C` | g | `src/Game/CameraModeMtnViewer.cpp` |
| 0x8056EE08 | `s_cameraManagerRecord` | `lbl_8056EE08` | g | `src/Game/CameraModeStop.cpp` |
| 0x8056EE14 | `s_cameraManagerObject` | `lbl_8056EE14` | g | `src/Game/CameraModeStop.cpp` |
| 0x8056EE50 | `s_screenRecord` | `lbl_8056EE50` | g | `src/Game/CameraManager.cpp` |
| 0x8056EEF0 | `s_clumpManagerRecord` | `lbl_8056EEF0` | g | `src/Game/ResourceOneFile.cpp` |
| 0x8056EEFC | `s_adbManagerRecord` | `lbl_8056EEFC` | g | `src/Game/ResourceOneFile.cpp` |
| 0x8056EF08 | `s_taskRegistry` | `lbl_8056EF08` | g | `src/Game/ResourceOneFile.cpp` |
| 0x80570B10 | `s_clumpManager` | `lbl_80570B10` | g | `src/Game/ResourceOneFile.cpp` |
| 0x80570B40 | `s_adbManager` | `lbl_80570B40` | g | `src/Game/ResourceOneFile.cpp` |
| 0x80571188 | `s_player` | `lbl_80571188` | g | `src/Game/TMovieManager.cpp` |
| 0x805731E0 | `s_queues` | `lbl_805731E0` | g | `src/Game/TBGRead.cpp` |
| 0x80573220 | `s_texDicts` | `lbl_80573220` | g | `src/Game/LandManager.cpp` |
| 0x80573270 | `s_handlesRecord` | `lbl_80573270` | g | `src/Game/LandManager.cpp` |
| 0x8057327C | `s_handles` | `lbl_8057327C` | g | `src/Game/LandManager.cpp` |
| 0x80575CE0 | `s_memoryFunctions` | `lbl_80575CE0` | g | `src/Game/RwSkeleton.cpp` |
| 0x80575EA8 | `s_fade` | `lbl_80575EA8` | g | `src/Game/WeaponModel.cpp` |
| 0x80576780 | `s_rightHand__Q26Player8Behavior` | `lbl_80576780__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorDriveVehicle.cpp` |
| 0x80576798 | `s_leftHand__Q26Player8Behavior` | `lbl_80576798__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorDriveVehicle.cpp` |
| 0x805767B0 | `s_holdOffset__Q26Player8Behavior` | `lbl_805767B0__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorPickupObject.cpp` |
| 0x80576928 | `s_aimOffset__Q26Player6Shadow` | `lbl_80576928__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x8057A810 | `s_path` | `lbl_8057A810` | f | `src/Game/TGameInfomation.cpp` |
| 0x8057A868 | `s_setManagerRecord` | `lbl_8057A868` | g | `src/Game/SetAdapterState.cpp` |
| 0x8057D7F0 | `s_battleTarget` | `lbl_8057D7F0` | g | `src/Game/FleetHolder.cpp` |
| 0x8057D7FC | `s_motherTarget` | `lbl_8057D7FC` | g | `src/Game/FleetHolder.cpp` |
| 0x8057D808 | `s_coreColors` | `lbl_8057D808` | g | `src/Game/PowerDeviceNaked.cpp` |
| 0x8057D818 | `s_glowColors` | `lbl_8057D818` | g | `src/Game/PowerDeviceNaked.cpp` |
| 0x8057D840 | `s_unused` | `lbl_8057D840` | f | `src/Game/PoleHolder.cpp` |
| 0x8057FA20 | `s_colliSize` | `lbl_8057FA20` | g | `src/Game/ContainerBehavior.cpp` |
| 0x8057FFA8 | `s_unused` | `lbl_8057FFA8` | f | `src/Game/Weight.cpp` |
| 0x8057FFB4 | `s_modelSize` | `lbl_8057FFB4` | g | `src/Game/Weight.cpp` |
| 0x8057FFC0 | `s_triggerSize` | `lbl_8057FFC0` | g | `src/Game/Weight.cpp` |
| 0x8057FFCC | `s_pressSize` | `lbl_8057FFCC` | g | `src/Game/Weight.cpp` |
| 0x8057FFD8 | `s_unusedBlock` | `lbl_8057FFD8` | g | `src/Game/Weight.cpp` |
| 0x805800A0 | `s_flameOffset` | `lbl_805800A0` | g | `src/Game/CandleStick.cpp` |
| 0x805800AC | `s_flameDirection` | `lbl_805800AC` | f | `src/Game/CandleStick.cpp` |
| 0x805800F8 | `s_colliderSize` | `lbl_805800F8` | g | `src/Game/Monster.cpp` |
| 0x80580104 | `s_colliderOffset` | `lbl_80580104` | g | `src/Game/Monster.cpp` |
| 0x80580260 | `s_vibrationRecord` | `lbl_80580260` | g | `src/Game/StageManager.cpp` |
| 0x8058026C | `s_objectRecord` | `lbl_8058026C` | g | `src/Game/StageManager.cpp` |
| 0x80580278 | `s_vibrationObject` | `lbl_80580278` | g | `src/Game/StageManager.cpp` |
| 0x80580290 | `s_objectObject` | `lbl_80580290` | g | `src/Game/StageManager.cpp` |
| 0x80580530 | `s_unusedBss` | `lbl_80580530` | f | `src/Game/BkSoldierAI.cpp` |
| 0x80580B50 | `s_unknownBss0` | `lbl_80580B50` | g | `src/Game/BkWingLarge.cpp` |
| 0x80580C28 | `s_cutterPosition` | `lbl_80580C28` | g | `src/Game/BkWingLarge.cpp` |
| 0x80580C34 | `s_cutterRotation` | `lbl_80580C34` | g | `src/Game/BkWingLarge.cpp` |
| 0x80580C40 | `s_cutterParam` | `lbl_80580C40` | g | `src/Game/BkWingLarge.cpp` |
| 0x80580C78 | `s_unknownBss1` | `lbl_80580C78` | g | `src/Game/BkWingLarge.cpp` |
| 0x80581038 | `s_lineName` | `lbl_80581038` | g | `src/Game/SavedataAnalyzer.cpp` |
| 0x80581080 | `s_jeepAnchor` | `lbl_80581080` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x8058108C | `s_jeepSize` | `lbl_8058108C` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x80581098 | `s_jeepCamera` | `lbl_80581098` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805810A4 | `s_openAnchor` | `lbl_805810A4` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805810B0 | `s_openSize` | `lbl_805810B0` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805810BC | `s_openCamera` | `lbl_805810BC` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805810C8 | `s_gunAnchor` | `lbl_805810C8` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805810D4 | `s_gunSize` | `lbl_805810D4` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805810E0 | `s_gunCamera` | `lbl_805810E0` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805810EC | `s_bikeAnchor` | `lbl_805810EC` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805810F8 | `s_bikeSize` | `lbl_805810F8` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x80581104 | `s_bikeCamera` | `lbl_80581104` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x80581110 | `s_unusedBss` | `lbl_80581110` | f | `src/Game/TVehicleCarMove.cpp` |
| 0x80581394 | `s_launchers` | `lbl_80581394` | g | `src/Game/EffectLauncherTable.cpp` |
| 0x805813D0 | `s_song` | `lbl_805813D0` | g | `src/Game/ActStageController.cpp` |
| 0x80581430 | `s_partition` | `lbl_80581430` | g | `src/Game/TObjBGM.cpp` |
| 0x80583918 | `s_stageTitleRecord` | `lbl_80583918` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583924 | `s_lightColliStateRecord` | `lbl_80583924` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583930 | `s_elecPanelTablesRecord` | `lbl_80583930` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x8058393C | `s_csdCacheRecord` | `lbl_8058393C` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583948 | `s_phaseManagerRecord` | `lbl_80583948` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583954 | `s_manager801E5D48Record` | `lbl_80583954` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583960 | `s_pairRecord` | `lbl_80583960` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x8058396C | `s_stageTitle` | `lbl_8058396C` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805839C8 | `s_lightColliState` | `lbl_805839C8` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583A08 | `s_object801E64A8` | `lbl_80583A08` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583A14 | `s_object801E6488` | `lbl_80583A14` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583A44 | `s_elecPanelTables` | `lbl_80583A44` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583A74 | `s_object801E606C` | `lbl_80583A74` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583A80 | `s_buildDate` | `lbl_80583A80` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583AC0 | `s_csdCache` | `lbl_80583AC0` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583ACC | `s_phaseManager` | `lbl_80583ACC` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583ADC | `s_manager801E5D48` | `lbl_80583ADC` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583AE8 | `s_object801E5C34` | `lbl_80583AE8` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x80583B88 | `s_request` | `lbl_80583B88` | f | `src/Game/ResultTask.cpp` |
| 0x80583BA0 | `s_request` | `lbl_80583BA0` | f | `src/Game/NpcNameDisplay.cpp` |
| 0x80583BB8 | `s_unused` | `lbl_80583BB8` | f | `src/Game/BlackBull0210.cpp` |
| 0x80583BE8 | `s_bodySphere` | `lbl_80583BE8` | f | `src/Game/BlackBull0210.cpp` |
| 0x80583BF8 | `s_eyeSphere` | `lbl_80583BF8` | f | `src/Game/BlackBull0210.cpp` |
| 0x80583C08 | `s_otherSphere` | `lbl_80583C08` | f | `src/Game/BlackBull0210.cpp` |
| 0x80583C18 | `s_target` | `lbl_80583C18` | f | `src/Game/BlackBull0210.cpp` |
| 0x80583C24 | `s_focusPoint` | `lbl_80583C24` | f | `src/Game/BlackBull0210.cpp` |
| 0x80583C30 | `s_unused2` | `lbl_80583C30` | f | `src/Game/BlackBull0210.cpp` |
| 0x80583CC8 | `s_points` | `lbl_80583CC8` | g | `src/Game/BlackBull0210ModeCtrlUnit.cpp` |
| 0x80583D28 | `s_flameDirection` | `lbl_80583D28` | f | `src/Game/GiantLantern.cpp` |
| 0x80583D38 | `s_recoilLimit` | `lbl_80583D38` | g | `src/Game/PlayerShadowWeapon.cpp` |
| 0x80583D48 | `s_unused` | `lbl_80583D48` | f | `src/Game/BlackBull0412.cpp` |
| 0x80583D78 | `s_bodySphere` | `lbl_80583D78` | f | `src/Game/BlackBull0412.cpp` |
| 0x80583D88 | `s_eyeSphere` | `lbl_80583D88` | f | `src/Game/BlackBull0412.cpp` |
| 0x80583D98 | `s_otherSphere` | `lbl_80583D98` | f | `src/Game/BlackBull0412.cpp` |
| 0x80583DA8 | `s_target` | `lbl_80583DA8` | f | `src/Game/BlackBull0412.cpp` |
| 0x80583DB4 | `s_unused2` | `lbl_80583DB4` | f | `src/Game/BlackBull0412.cpp` |
| 0x80583E48 | `s_effectDirection` | `lbl_80583E48` | f | `src/Game/GravityChangeSwitch.cpp` |
| 0x80583E58 | `s_effectDirection` | `lbl_80583E58` | f | `src/Game/GravityChangeZone.cpp` |
| 0x80583E68 | `s_unused` | `lbl_80583E68` | f | `src/Game/HeavyDog0410.cpp` |
| 0x80583E98 | `s_bodySphere` | `lbl_80583E98` | f | `src/Game/HeavyDog0410.cpp` |
| 0x80583EA8 | `s_canopySphere` | `lbl_80583EA8` | f | `src/Game/HeavyDog0410.cpp` |
| 0x80583EB8 | `s_target` | `lbl_80583EB8` | f | `src/Game/HeavyDog0410.cpp` |
| 0x80583EC4 | `s_focusPoint` | `lbl_80583EC4` | f | `src/Game/HeavyDog0410.cpp` |
| 0x80583ED0 | `s_unused2` | `lbl_80583ED0` | f | `src/Game/HeavyDog0410.cpp` |
| 0x80583F68 | `s_unused` | `lbl_80583F68` | f | `src/Game/HeavyDog0510.cpp` |
| 0x80583F98 | `s_bodySphere` | `lbl_80583F98` | f | `src/Game/HeavyDog0510.cpp` |
| 0x80583FA8 | `s_canopySphere` | `lbl_80583FA8` | f | `src/Game/HeavyDog0510.cpp` |
| 0x80583FB8 | `s_target` | `lbl_80583FB8` | f | `src/Game/HeavyDog0510.cpp` |
| 0x80583FC4 | `s_unused2` | `lbl_80583FC4` | f | `src/Game/HeavyDog0510.cpp` |
| 0x80584058 | `s_pivot` | `lbl_80584058` | g | `src/Game/EscapePlane.cpp` |
| 0x80584078 | `s_path` | `lbl_80584078` | f | `src/Game/StageTriggerEventTask.cpp` |
| 0x805840B8 | `s_effectDirection` | `lbl_805840B8` | f | `src/Game/ArkLaser.cpp` |
| 0x80584104 | `s_viewports` | `lbl_80584104` | g | `src/Game/ScreenViewport.cpp` |
| 0x805841F4 | `s_unusedBss` | `lbl_805841F4` | f | `src/Game/ScreenViewport.cpp` |
| 0x80584268 | `s_noAcceleration` | `lbl_80584268` | f | `src/Game/ThrowContainer.cpp` |
| 0x80584288 | `s_corners` | `lbl_80584288` | f | `src/Game/BlackDoomCtrlUnit.cpp` |
| 0x805842B8 | `s_sphere` | `lbl_805842B8` | g | `src/Game/BlackDoom.cpp` |
| 0x805842C8 | `s_target` | `lbl_805842C8` | f | `src/Game/BlackDoom.cpp` |
| 0x805843B8 | `s_iconTextures` | `lbl_805843B8` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x805844C0 | `s_data` | `lbl_805844C0` | f | `src/Game/AdvOption.cpp` |
| 0x80584590 | `s_rotation` | `lbl_80584590` | g | `src/Game/ElecCircuitExit.cpp` |
| 0x805845A0 | `s_unused` | `lbl_805845A0` | f | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805845AC | `s_line0` | `lbl_805845AC` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805845C4 | `s_line1` | `lbl_805845C4` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805845DC | `s_line2` | `lbl_805845DC` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805845F4 | `s_line3` | `lbl_805845F4` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x8058460C | `s_unusedBss` | `lbl_8058460C` | f | `src/Game/DebugMissionClearCollision.cpp` |
| 0x80584974 | `s_newOpaque` | `lbl_80584974` | g | `src/Game/DebugDisp.cpp` |
| 0x8058498C | `s_newTranslucent` | `lbl_8058498C` | g | `src/Game/DebugDisp.cpp` |
| 0x805849A4 | `s_newLayer2` | `lbl_805849A4` | g | `src/Game/DebugDisp.cpp` |
| 0x805849BC | `s_keptOpaque` | `lbl_805849BC` | g | `src/Game/DebugDisp.cpp` |
| 0x805849D4 | `s_keptTranslucent` | `lbl_805849D4` | g | `src/Game/DebugDisp.cpp` |
| 0x805849EC | `s_keptLayer2` | `lbl_805849EC` | g | `src/Game/DebugDisp.cpp` |
| 0x80584A04 | `s_onceOpaque` | `lbl_80584A04` | g | `src/Game/DebugDisp.cpp` |
| 0x80584A1C | `s_onceTranslucent` | `lbl_80584A1C` | g | `src/Game/DebugDisp.cpp` |
| 0x80584A34 | `s_onceLayer2` | `lbl_80584A34` | g | `src/Game/DebugDisp.cpp` |
| 0x80584A40 | `s_unusedBss` | `lbl_80584A40` | f | `src/Game/DebugDisp.cpp` |
| 0x80584B18 | `s_bodySphere` | `lbl_80584B18` | f | `src/Game/EggMeca511.cpp` |
| 0x80584B28 | `s_target` | `lbl_80584B28` | f | `src/Game/EggMeca511.cpp` |
| 0x80584B38 | `s_bodySphere` | `lbl_80584B38` | f | `src/Game/EggMeca411.cpp` |
| 0x80584B48 | `s_target` | `lbl_80584B48` | f | `src/Game/EggMeca411.cpp` |
| 0x80584B58 | `s_bodySphere` | `lbl_80584B58` | f | `src/Game/EggMeca310.cpp` |
| 0x80584B68 | `s_target` | `lbl_80584B68` | f | `src/Game/EggMeca310.cpp` |
| 0x80584B78 | `s_unused` | `lbl_80584B78` | f | `src/Game/Helicopter.cpp` |
| 0x80584B84 | `s_frontSkid` | `lbl_80584B84` | g | `src/Game/Helicopter.cpp` |
| 0x80584B90 | `s_backSkid` | `lbl_80584B90` | g | `src/Game/Helicopter.cpp` |
| 0x80584B9C | `s_frontSegment` | `lbl_80584B9C` | g | `src/Game/Helicopter.cpp` |
| 0x80584BB4 | `s_backSegment` | `lbl_80584BB4` | g | `src/Game/Helicopter.cpp` |
| 0x80584BCC | `s_unusedBss` | `lbl_80584BCC` | f | `src/Game/Helicopter.cpp` |
| 0x80584CE0 | `s_switchStates` | `lbl_80584CE0` | g | `src/Game/BASwitch.cpp` |
| 0x80584D10 | `s_unused` | `lbl_80584D10` | f | `src/Game/DevilDoom.cpp` |
| 0x80584D40 | `s_smallSphere` | `lbl_80584D40` | g | `src/Game/DevilDoom.cpp` |
| 0x80584D50 | `s_largeSphere` | `lbl_80584D50` | g | `src/Game/DevilDoom.cpp` |
| 0x80584D60 | `s_target` | `lbl_80584D60` | f | `src/Game/DevilDoom.cpp` |
| 0x80584D6C | `s_unused2` | `lbl_80584D6C` | f | `src/Game/DevilDoom.cpp` |
| 0x80584E00 | `s_eventPosition__11EggLastMech` | `lbl_80584E00__11EggLastMech` | g | `src/Game/EggLastMechAIState.cpp` |
| 0x80584E0C | `s_eventRotation__11EggLastMech` | `lbl_80584E0C__11EggLastMech` | g | `src/Game/EggLastMechAIState.cpp` |
| 0x80584EF4 | `s_awayOffset__11EggLastMech` | `lbl_80584EF4__11EggLastMech` | g | `src/Game/EggLastMechCamera.cpp` |
| 0x80584F38 | `s_muzzle` | `lbl_80584F38` | g | `src/Game/GunLift.cpp` |
| 0x80584F44 | `s_eye` | `lbl_80584F44` | g | `src/Game/GunLift.cpp` |
| 0x80584F5C | `s_entries` | `lbl_80584F5C` | g | `src/Game/ClumpFrameEffects.cpp` |
| 0x805857B8 | `s_noAcceleration` | `lbl_805857B8` | f | `src/Game/ThrowVacuumBomb.cpp` |
| 0x805857C8 | `s_textures` | `lbl_805857C8` | g | `src/Game/ItemIconManagerTask.cpp` |
| 0x805857F0 | `s_vertices` | `lbl_805857F0` | g | `src/Game/ItemIconManagerTask.cpp` |
| 0x80585850 | `s_mouseRecord` | `lbl_80585850` | g | `src/Game/GamePeripheralTask.cpp` |
| 0x8058585C | `s_mouseObject` | `lbl_8058585C` | g | `src/Game/GamePeripheralTask.cpp` |
| 0x80585898 | `s_request` | `lbl_80585898` | f | `src/Game/CsdOneShot.cpp` |
| 0x805858B0 | `s_defaultsSet__Q24Chao3CSD` | `lbl_805858B0__Q24Chao3CSD` | g | `src/Game/csdAccess.cpp` |
| 0x805858F0 | `s_cachedIndex__Q24Chao3CSD` | `lbl_805858F0__Q24Chao3CSD` | g | `src/Game/csdAccess.cpp` |
| 0x805858F4 | `s_cachedAttribute__Q24Chao3CSD` | `lbl_805858F4__Q24Chao3CSD` | g | `src/Game/csdAccess.cpp` |
| 0x805858F8 | `s_cachedMask__Q24Chao3CSD` | `lbl_805858F8__Q24Chao3CSD` | g | `src/Game/csdAccess.cpp` |
| 0x805858FC | `s_allAttributes__Q24Chao3CSD` | `lbl_805858FC__Q24Chao3CSD` | g | `src/Game/csdAccess.cpp` |
| 0x80585958 | `s_stack__Q24Chao3CSD` | `lbl_80585958__Q24Chao3CSD` | g | `src/Game/csdMatrix.cpp` |
| 0x8058595C | `s_identity__Q24Chao3CSD` | `lbl_8058595C__Q24Chao3CSD` | g | `src/Game/csdMatrix.cpp` |
| 0x80585988 | `s_allocator` | `lbl_80585988` | g | `src/Game/csdBase.cpp`, `src/Game/csdRW.cpp` |
| 0x80585990 | `s_matrixPool__Q24Chao3CSD` | `lbl_80585990__Q24Chao3CSD` | g | `src/Game/csdMotionPalette.cpp` |
| 0x80585994 | `s_matrixPoolSize__Q24Chao3CSD` | `lbl_80585994__Q24Chao3CSD` | g | `src/Game/csdMotionPalette.cpp` |
| 0x80585998 | `s_matrixPoolUsed__Q24Chao3CSD` | `lbl_80585998__Q24Chao3CSD` | g | `src/Game/csdMotionPalette.cpp` |
| 0x805859E0 | `g_chunkInfo__Q24Chao3CSD` | `lbl_805859E0__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x805859E4 | `g_chunkTexList__Q24Chao3CSD` | `lbl_805859E4__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x805859E8 | `g_chunkObject__Q24Chao3CSD` | `lbl_805859E8__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x805859EC | `g_chunkMotion__Q24Chao3CSD` | `lbl_805859EC__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x805859F0 | `g_chunkMM__Q24Chao3CSD` | `lbl_805859F0__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x805859F4 | `g_chunkMC__Q24Chao3CSD` | `lbl_805859F4__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x805859F8 | `g_chunkML__Q24Chao3CSD` | `lbl_805859F8__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x805859FC | `g_chunkMA__Q24Chao3CSD` | `lbl_805859FC__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x80585A00 | `g_chunkLI__Q24Chao3CSD` | `lbl_80585A00__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x80585A04 | `g_chunkCA__Q24Chao3CSD` | `lbl_80585A04__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x80585A08 | `g_chunkMT__Q24Chao3CSD` | `lbl_80585A08__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x80585A0C | `g_chunkNN__Q24Chao3CSD` | `lbl_80585A0C__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x80585A10 | `g_chunkOffsets__Q24Chao3CSD` | `lbl_80585A10__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x80585A14 | `g_chunkEnd__Q24Chao3CSD` | `lbl_80585A14__Q24Chao3CSD` | g | `include/Game/CsdLib.h`, `src/Game/csdLoader.cpp`, `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x80585A18 | `s_platform__Q24Chao3CSD` | `lbl_80585A18__Q24Chao3CSD` | g | `src/Game/csdPlatform.cpp`, `src/Game/csdRW.cpp` |
| 0x80585A20 | `s_factories__Q24Chao3CSD` | `lbl_80585A20__Q24Chao3CSD` | g | (symbols.txt only) |
| 0x80585B50 | `s_freeTag__Q24Chao3CSD` | `lbl_80585B50__Q24Chao3CSD` | g | `src/Game/csdmMotionPattern.cpp` |
| 0x805B3608 | `adxf_init_cnt` | `lbl_805B3608` | g | `include/CRI/c2.h`, `src/CRI/adxf_init.c` |
| 0x805B360C | `adxf_ld_stat` | `lbl_805B360C` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3610 | `adxf_ld_ptid` | `lbl_805B3610` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3614 | `adxf_ld_hn` | `lbl_805B3614` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3618 | `adxf_ld_idx` | `lbl_805B3618` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B361C | `adxf_trc_idx` | `lbl_805B361C` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3620 | `adxf_trc_cnt` | `lbl_805B3620` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3640 | `adxf_trc` | `lbl_805B3640` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3740 | `adxf_dcinv` | `lbl_805B3740` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3744 | `adxf_ptinfo` | `lbl_805B3744` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3B44 | `adxf_hn` | `lbl_805B3B44` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3F84 | `adxf_build_ptr` | `lbl_805B3F84` | g | `include/CRI/c2.h`, `src/CRI/adxf_init.c` |
| 0x805B3F88 | `adxf_ld_tmpbuf` | `lbl_805B3F88` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3F8C | `adxf_ld_tbsize` | `lbl_805B3F8C` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B3F90 | `adxf_ldbuf` | `lbl_805B3F90` | g | `include/CRI/c2.h`, `src/CRI/adx_fs.c`, `src/CRI/adxf_init.c` |
| 0x805B6018 | `cvfs_curvol` | `lbl_805B6018` | g | `src/CRI/cvfs.c` |
| 0x805B601C | `cvfs_vol` | `lbl_805B601C` | g | `src/CRI/cvfs.c` |
| 0x805B6354 | `cvfs_hn` | `lbl_805B6354` | g | `src/CRI/cvfs.c` |
| 0x805B6494 | `cvfs_x484` | `lbl_805B6494` | g | `src/CRI/cvfs.c` |
| 0x805C00F8 | `mfci_err_func` | `lbl_805C00F8` | g | `src/CRI/mfci.c` |
| 0x805C00FC | `mfci_err_obj` | `lbl_805C00FC` | g | `src/CRI/mfci.c` |
| 0x805C0AF0 | `cri_nval` | `lbl_805C0AF0` | g | `src/CRI/cri_val.c` |
| 0x805C0AF4 | `cri_val` | `lbl_805C0AF4` | g | `src/CRI/cri_val.c` |
| 0x805C0AF8 | `gcci_stat` | `lbl_805C0AF8` | g | `src/CRI/gcci.c` |
| 0x805C0B04 | `gcci_err_obj` | `lbl_805C0B04` | g | `src/CRI/gcci.c` |
| 0x805C0B08 | `gcci_err_func` | `lbl_805C0B08` | g | `src/CRI/gcci.c` |
| 0x805C0B0C | `gcci_hn` | `lbl_805C0B0C` | g | `src/CRI/gcci.c` |
| 0x805C1AAC | `gcci_build_ptr` | `lbl_805C1AAC` | g | `src/CRI/gcci.c` |
| 0x805C1AB0 | `gcci_root` | `lbl_805C1AB0` | g | `src/CRI/gcci.c` |
| 0x805C1BB0 | `axrna_err_func` | `lbl_805C1BB0` | g | `src/CRI/axrna_err.c` |
| 0x805C1BB4 | `axrna_err_obj` | `lbl_805C1BB4` | g | `src/CRI/axrna_err.c` |
| 0x805C1BB8 | `axrna_err_msg` | `lbl_805C1BB8` | g | `src/CRI/axrna_err.c` |
| 0x805C1CB8 | `axrna_init_cnt` | `lbl_805C1CB8` | g | `src/CRI/axrna.c` |
| 0x805C1CBC | `axrna_zero` | `lbl_805C1CBC` | g | `src/CRI/axrna.c` |
| 0x805C1CC0 | `axrna_out_mode` | `lbl_805C1CC0` | g | `src/CRI/axrna.c` |
| 0x805C1CC4 | `axrna_unused` | `lbl_805C1CC4` | g | `src/CRI/axrna.c` |
| 0x805C1CC8 | `axrna_log_idx` | `lbl_805C1CC8` | g | `src/CRI/axrna.c` |
| 0x805C1CCC | `axrna_log` | `lbl_805C1CCC` | g | `src/CRI/axrna.c` |
| 0x805C1D4C | `axrna_zero_area` | `lbl_805C1D4C` | g | `src/CRI/axrna.c` |
| 0x805C2D8C | `axrna_hn` | `lbl_805C2D8C` | g | `src/CRI/axrna.c` |
| 0x805C3C50 | `axrna_res_cnt` | `lbl_805C3C50` | g | `src/CRI/rnares.c` |
| 0x805C3C54 | `axrna_res_ext` | `lbl_805C3C54` | g | `src/CRI/rnares.c` |
| 0x805C3C58 | `axrna_res_num` | `lbl_805C3C58` | g | `src/CRI/rnares.c` |
| 0x805C3C5C | `axrna_res_size` | `lbl_805C3C5C` | g | `src/CRI/rnares.c` |
| 0x805C3C60 | `axrna_res_aram` | `lbl_805C3C60` | g | `src/CRI/rnares.c` |
| 0x805C3C64 | `axrna_res` | `lbl_805C3C64` | g | `src/CRI/rnares.c` |
| 0x805C3DE8 | `sud_init_count` | `lbl_805C3DE8` | g | `src/CRI/sud.c` |
| 0x805C3DEC | `sud_version` | `lbl_805C3DEC` | g | `src/CRI/sud.c` |
| 0x805C3DF0 | `sfx_init_count` | `lbl_805C3DF0` | g | `src/CRI/sfx.c` |
| 0x805C3DF4 | `sfx_state` | `lbl_805C3DF4` | g | `src/CRI/sfx.c` |
| 0x805C3DF8 | `sfx_pool` | `lbl_805C3DF8` | g | `src/CRI/sfx.c` |
| 0x805C42E0 | `sfx_version` | `lbl_805C42E0` | g | `src/CRI/sfx.c` |
| 0x805C42E8 | `sfxa_pool` | `lbl_805C42E8` | g | `src/CRI/sfxa.c` |
| 0x805C4410 | `sfxz_pool` | `lbl_805C4410` | g | `src/CRI/sfxz.c` |
| 0x805C8C98 | `mps_cur` | `lbl_805C8C98` | g | `src/CRI/mps.c` |
| 0x805C8C9C | `mps_version` | `lbl_805C8C9C` | g | `src/CRI/mps.c` |
| 0x805C8CA0 | `mps_work` | `lbl_805C8CA0` | g | `src/CRI/mps.c` |
| 0x805DD808 | `mwsfcre_nUsrBuf` | `lbl_805DD808` | g | `src/CRI/mwsfcre.c` |
| 0x805DD80C | `mwsfcre_usrBufSize` | `lbl_805DD80C` | g | `src/CRI/mwsfcre.c` |
| 0x805DD810 | `mwsfcre_usrBuf` | `lbl_805DD810` | g | `src/CRI/mwsfcre.c` |
| 0x805DD850 | `mwsfcre_wk48` | `lbl_805DD850` | g | `src/CRI/mwsfcre.c` |
| 0x805DD854 | `mwsfcre_wk4C` | `lbl_805DD854` | g | `src/CRI/mwsfcre.c` |
| 0x805DD858 | `mwsfcre_wk50` | `lbl_805DD858` | g | `src/CRI/mwsfcre.c` |
| 0x805DD85C | `mwsfcre_wk54` | `lbl_805DD85C` | g | `src/CRI/mwsfcre.c` |
| 0x805DD860 | `mwsfcre_wk58` | `lbl_805DD860` | g | `src/CRI/mwsfcre.c` |
| 0x805DD864 | `mwsfcre_wk5C` | `lbl_805DD864` | g | `src/CRI/mwsfcre.c` |
| 0x805DD868 | `mwsfcre_wk60` | `lbl_805DD868` | g | `src/CRI/mwsfcre.c` |
| 0x805DD86C | `mwsfcre_wk64` | `lbl_805DD86C` | g | `src/CRI/mwsfcre.c` |
| 0x805DD870 | `mwsfcre_mpvWk` | `lbl_805DD870` | g | `src/CRI/mwsfcre.c` |
| 0x805DD874 | `mwsfcre_wk6C` | `lbl_805DD874` | g | `src/CRI/mwsfcre.c` |
| 0x805DD878 | `mwsfd_init_cnt` | `lbl_805DD878` | g | `src/CRI/mwsfd.c` |
| 0x805DD880 | `mwsfd_err_sfd` | `lbl_805DD880` | g | `src/CRI/mwsfd.c` |
| 0x805DD884 | `mwsfd_err_ply` | `lbl_805DD884` | g | `src/CRI/mwsfd.c` |
| 0x805DD888 | `mwsfd_err_msg` | `lbl_805DD888` | g | `src/CRI/mwsfd.c` |
| 0x805DD988 | `mwsfd_err_n` | `lbl_805DD988` | g | `src/CRI/mwsfd.c` |
| 0x805DD98C | `mwsfd_err_code` | `lbl_805DD98C` | g | `src/CRI/mwsfd.c` |
| 0x805DD9CC | `mwsfd_work` | `lbl_805DD9CC` | g | `src/CRI/mwsfd.c` |
| 0x805DEF78 | `mwsfd_version` | `lbl_805DEF78` | g | `src/CRI/mwsfd.c` |
| 0x805DEFA0 | `cft_coef` | `lbl_805DEFA0` | g | `src/CRI/cftcnv.c` |
| 0x805E03C0 | `cft_x` | `lbl_805E03C0` | g | `src/CRI/cft.c` |
| 0x805E03E4 | `cft_inv` | `lbl_805E03E4` | g | `src/CRI/cft.c` |
| 0x805E0408 | `cft_tbl2` | `lbl_805E0408` | g | `src/CRI/cft.c` |
| 0x805E040C | `cft_tbl1` | `lbl_805E040C` | g | `src/CRI/cft.c` |
| 0x805E0410 | `cft_tbl0` | `lbl_805E0410` | g | `src/CRI/cft.c` |
| 0x805E0414 | `cft_ramp2` | `lbl_805E0414` | g | `src/CRI/cft.c` |
| 0x805E0514 | `cft_ramp1` | `lbl_805E0514` | g | `src/CRI/cft.c` |
| 0x805E0614 | `cft_ramp0` | `lbl_805E0614` | g | `src/CRI/cft.c` |
| 0x805E0714 | `cft_y` | `lbl_805E0714` | g | `src/CRI/cft.c` |
| 0x805E0718 | `cft_build_ptr` | `lbl_805E0718` | g | `src/CRI/cft.c` |
| 0x805E1508 | `s_system__Q26Effect6System` | `lbl_805E1508__Q26Effect6System` | g | `src/Game/EffectSystem.cpp` |
| 0x805E36A0 | `s_hitTable` | `lbl_805E36A0` | f | `src/Game/RangeBox.cpp` |
| 0x805E36F0 | `s_hitTable` | `lbl_805E36F0` | f | `src/Game/RangeSphere.cpp` |
| 0x805E38B8 | `s_rwLightTypes` | `lbl_805E38B8` | g | `src/Game/UnkRenderer_800289B0.cpp` |
| 0x805E38C8 | `s_char` | `lbl_805E38C8` | g | `src/Game/TMessageDisp.cpp` |
| 0x805E39C0 | `s_defaultVideoMode` | `lbl_805E39C0` | g | `src/Game/RwSkeleton.cpp` |
| 0x805E39E8 | `s_step` | `lbl_805E39E8` | g | `src/Game/BulletCannon.cpp` |
| 0x805E3A60 | `s_turnRate` | `lbl_805E3A60` | f | `src/Game/BulletHoming.cpp` |
| 0x805E3A64 | `s_playerTurnRate` | `lbl_805E3A64` | g | `src/Game/BulletHoming.cpp` |
| 0x805E3A68 | `s_playerTurnAccel` | `lbl_805E3A68` | g | `src/Game/BulletHoming.cpp` |
| 0x805E3A6C | `s_fastTurnRate` | `lbl_805E3A6C` | g | `src/Game/BulletHoming.cpp` |
| 0x805E3A70 | `s_fastTurnAccel` | `lbl_805E3A70` | g | `src/Game/BulletHoming.cpp` |
| 0x805E3D18 | `s_reloadTime` | `lbl_805E3D18` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x805E3D1C | `s_name4` | `lbl_805E3D1C` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x805E3D20 | `s_ammo4` | `lbl_805E3D20` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x805E3D24 | `s_name8` | `lbl_805E3D24` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x805E3D28 | `s_ammo8` | `lbl_805E3D28` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x805E3D50 | `s_nameSurvivalKnife` | `lbl_805E3D50` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D54 | `s_nameEggSpear` | `lbl_805E3D54` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D58 | `s_nameStick0100` | `lbl_805E3D58` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D5C | `s_nameStick0200` | `lbl_805E3D5C` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D60 | `s_nameStick0201` | `lbl_805E3D60` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D64 | `s_nameStick0202` | `lbl_805E3D64` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D68 | `s_nameStick0301` | `lbl_805E3D68` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D6C | `s_nameStick0302` | `lbl_805E3D6C` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D70 | `s_nameStick0400` | `lbl_805E3D70` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D74 | `s_nameStick0401` | `lbl_805E3D74` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D78 | `s_nameStick0402` | `lbl_805E3D78` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D7C | `s_nameStick0403` | `lbl_805E3D7C` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D80 | `s_nameStick0404` | `lbl_805E3D80` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D84 | `s_nameStick0501` | `lbl_805E3D84` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D88 | `s_nameStick0502` | `lbl_805E3D88` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D8C | `s_nameStick0503` | `lbl_805E3D8C` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D90 | `s_nameStick0504` | `lbl_805E3D90` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D94 | `s_nameStick0600` | `lbl_805E3D94` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D98 | `s_nameStick0601` | `lbl_805E3D98` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3D9C | `s_nameStick0602` | `lbl_805E3D9C` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3DA0 | `s_nameStick0603` | `lbl_805E3DA0` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3DA4 | `s_nameStick0604` | `lbl_805E3DA4` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3DA8 | `s_nameStick0700` | `lbl_805E3DA8` | g | `src/Game/WeaponStick.cpp` |
| 0x805E3EEC | `s_clampLow__33@unnamed@NpcControlSonicType_cpp@` | `lbl_805E3EEC__33@unnamed@NpcControlSonicType_cpp@` | g | `src/Game/NpcControlSonicType.cpp` |
| 0x805E3EF0 | `s_clampHigh__33@unnamed@NpcControlSonicType_cpp@` | `lbl_805E3EF0__33@unnamed@NpcControlSonicType_cpp@` | g | `src/Game/NpcControlSonicType.cpp` |
| 0x805E4264 | `s_maxRatio__Q26Player8Behavior` | `lbl_805E4264__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorGround.cpp` |
| 0x805E43C4 | `s_maxStep__Q26Player8Behavior` | `lbl_805E43C4__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x805E4484 | `s_maxRollSpeed__Q26Player8Behavior` | `lbl_805E4484__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorSpinDash.cpp` |
| 0x805E4580 | `s_dragAcross` | `lbl_805E4580` | g | `src/Game/PlayerUtil.cpp` |
| 0x805E4584 | `s_dragAlong` | `lbl_805E4584` | g | `src/Game/PlayerUtil.cpp` |
| 0x805E4588 | `s_dragFrozen` | `lbl_805E4588` | g | `src/Game/PlayerUtil.cpp` |
| 0x805E458C | `s_dragState2` | `lbl_805E458C` | g | `src/Game/PlayerUtil.cpp` |
| 0x805E4590 | `s_dragState7` | `lbl_805E4590` | g | `src/Game/PlayerUtil.cpp` |
| 0x805E4594 | `s_maxSlope` | `lbl_805E4594` | g | `src/Game/PlayerUtil.cpp` |
| 0x805E4598 | `s_minTurnSpeed` | `lbl_805E4598` | g | `src/Game/PlayerUtil.cpp` |
| 0x805E459C | `s_maxTilt` | `lbl_805E459C` | g | `src/Game/PlayerUtil.cpp` |
| 0x805E4960 | `sMaxIdleTime` | `lbl_805E4960` | g | `src/Game/PlayerPadInput.cpp` |
| 0x805E4988 | `sBlendMin` | `lbl_805E4988` | g | `src/Game/PlayerMotion.cpp` |
| 0x805E498C | `sBlendMax` | `lbl_805E498C` | g | `src/Game/PlayerMotion.cpp` |
| 0x805E4990 | `sAlphaMin` | `lbl_805E4990` | g | `src/Game/PlayerMotion.cpp` |
| 0x805E4994 | `sAlphaMax` | `lbl_805E4994` | g | `src/Game/PlayerMotion.cpp` |
| 0x805E4BE8 | `s_smallScale` | `lbl_805E4BE8` | g | `src/Game/folderTargetWindow.cpp` |
| 0x805E4BEC | `s_players` | `lbl_805E4BEC` | g | `src/Game/folderTargetWindow.cpp` |
| 0x805E5058 | `s_debrisFiles` | `lbl_805E5058` | f | `src/Game/StoneStatue.cpp` |
| 0x805E61B4 | `s_crackSuffix__Q29BreakWall9BreakWall` | `lbl_805E61B4__Q29BreakWall9BreakWall` | g | `src/Game/BreakWall.cpp` |
| 0x805E625C | `s_clumpFile__Q24Door12SetMorphDoor` | `lbl_805E625C__Q24Door12SetMorphDoor` | g | `src/Game/Door.cpp` |
| 0x805E6260 | `s_animFile__Q24Door12SetMorphDoor` | `lbl_805E6260__Q24Door12SetMorphDoor` | g | `src/Game/Door.cpp` |
| 0x805E6368 | `s_renderName__Q212StretchGrass15SetStretchGrass` | `lbl_805E6368__Q212StretchGrass15SetStretchGrass` | g | `src/Game/StretchGrass.cpp` |
| 0x805E63AC | `s_vineName` | `lbl_805E63AC` | g | `src/Game/Vine.cpp` |
| 0x805E63B0 | `s_seedName` | `lbl_805E63B0` | g | `src/Game/Vine.cpp` |
| 0x805E640C | `s_typeLabels` | `lbl_805E640C` | f | `src/Game/ElecBar.cpp` |
| 0x805E6494 | `s_typeLabels` | `lbl_805E6494` | f | `src/Game/ElecSearchLight.cpp` |
| 0x805E83D4 | `s_walkerName` | `lbl_805E83D4` | g | `src/Game/VehicleWalker.cpp` |
| 0x805E83E0 | `s_cannonName` | `lbl_805E83E0` | g | `src/Game/VehicleWalker.cpp` |
| 0x805E84D8 | `s_warnTime` | `lbl_805E84D8` | g | `src/Game/TVehicleBase.cpp` |
| 0x805E84DC | `s_deleteTime` | `lbl_805E84DC` | g | `src/Game/TVehicleBase.cpp` |
| 0x805E84E8 | `s_noLife` | `lbl_805E84E8` | g | `src/Game/TVehicleBase.cpp` |
| 0x805E8528 | `s_follow__7Vehicle` | `lbl_805E8528__7Vehicle` | g | `src/Game/TVehicleCamera.cpp` |
| 0x805E8578 | `s_bounceScale` | `lbl_805E8578` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E857C | `s_bounceLimit` | `lbl_805E857C` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E8580 | `s_springDamp` | `lbl_805E8580` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E8584 | `s_springPull` | `lbl_805E8584` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E8588 | `s_bounceTime` | `lbl_805E8588` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E858C | `s_slowSpeed` | `lbl_805E858C` | f | `src/Game/TVehicleCarMove.cpp` |
| 0x805E8590 | `s_stuckTime` | `lbl_805E8590` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E8594 | `s_radiusMargin` | `lbl_805E8594` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E8598 | `s_pushScale` | `lbl_805E8598` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E859C | `s_steerRate` | `lbl_805E859C` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E85A0 | `s_accelRiseRate` | `lbl_805E85A0` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E85A4 | `s_accelFallRate` | `lbl_805E85A4` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E85A8 | `s_boostRiseRate` | `lbl_805E85A8` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E85AC | `s_boostFallRate` | `lbl_805E85AC` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E85B0 | `s_brakeRiseRate` | `lbl_805E85B0` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E85B4 | `s_brakeFallRate` | `lbl_805E85B4` | g | `src/Game/TVehicleCarMove.cpp` |
| 0x805E8B10 | `s_bgm` | `lbl_805E8B10` | g | `src/Game/TObjBGM.cpp` |
| 0x805E8B18 | `s_bgmWork` | `lbl_805E8B18` | g | `src/Game/TObjBGM.cpp` |
| 0x805E8B20 | `s_serif` | `lbl_805E8B20` | g | `src/Game/TObjBGM.cpp` |
| 0x805E8B28 | `s_serifWork` | `lbl_805E8B28` | g | `src/Game/TObjBGM.cpp` |
| 0x805E8B30 | `s_voiceSet` | `lbl_805E8B30` | g | `src/Game/TObjBGM.cpp` |
| 0x805E8B34 | `s_voiceFileJ` | `lbl_805E8B34` | g | `src/Game/TObjBGM.cpp` |
| 0x805E8B38 | `s_voiceFileE` | `lbl_805E8B38` | g | `src/Game/TObjBGM.cpp` |
| 0x805E8D1C | `s_firstChoice` | `lbl_805E8D1C` | g | `src/Game/TPauseManager.cpp` |
| 0x805E8D20 | `s_lastChoice` | `lbl_805E8D20` | g | `src/Game/TPauseManager.cpp` |
| 0x805E9298 | `s_fullTurnSpeed` | `lbl_805E9298` | g | `src/Game/PlayerTargetBase.cpp` |
| 0x805E9A28 | `s_debris` | `lbl_805E9A28` | g | `src/Game/DefenseSystem.cpp` |
| 0x805E9B08 | `s_pathFile` | `lbl_805E9B08` | g | `src/Game/GrindGadget.cpp` |
| 0x805E9D18 | `s_focus` | `lbl_805E9D18` | f | `src/Game/BlackBull0210.cpp` |
| 0x805EA290 | `s_focus` | `lbl_805EA290` | f | `src/Game/HeavyDog0410.cpp` |
| 0x805EA420 | `s_progressMin` | `lbl_805EA420` | f | `src/Game/VacuumContainer.cpp` |
| 0x805EA424 | `s_progressMax` | `lbl_805EA424` | f | `src/Game/VacuumContainer.cpp` |
| 0x805EA498 | `s_typeLabels` | `lbl_805EA498` | f | `src/Game/BaseDoor.cpp` |
| 0x805EAA38 | `s_wormName` | `lbl_805EAA38` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x805EAA3C | `s_wormAmmo` | `lbl_805EAA3C` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x805EAA40 | `s_wideName` | `lbl_805EAA40` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x805EAA44 | `s_wideAmmo` | `lbl_805EAA44` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x805EAA48 | `s_bigName` | `lbl_805EAA48` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x805EAA4C | `s_bigAmmo` | `lbl_805EAA4C` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x805EAA68 | `s_name01` | `lbl_805EAA68` | f | `src/Game/WeaponSpecialHealCannon.cpp` |
| 0x805EAA6C | `s_name02` | `lbl_805EAA6C` | f | `src/Game/WeaponSpecialHealCannon.cpp` |
| 0x805EAA88 | `s_name01` | `lbl_805EAA88` | f | `src/Game/WeaponSpecialKatana.cpp` |
| 0x805EAA8C | `s_name02` | `lbl_805EAA8C` | f | `src/Game/WeaponSpecialKatana.cpp` |
| 0x805EAAA8 | `s_name01` | `lbl_805EAAA8` | f | `src/Game/WeaponSpecialOmochaoGun.cpp` |
| 0x805EAAAC | `s_name02` | `lbl_805EAAAC` | f | `src/Game/WeaponSpecialOmochaoGun.cpp` |
| 0x805EAAD0 | `s_fireInterval` | `lbl_805EAAD0` | g | `src/Game/WeaponSpecialSatelliteLaser.cpp` |
| 0x805EAAD4 | `s_name01` | `lbl_805EAAD4` | f | `src/Game/WeaponSpecialSatelliteLaser.cpp` |
| 0x805EAAD8 | `s_name02` | `lbl_805EAAD8` | f | `src/Game/WeaponSpecialSatelliteLaser.cpp` |
| 0x805EAB28 | `s_name01` | `lbl_805EAB28` | f | `src/Game/WeaponSpecialVacuumEgg.cpp` |
| 0x805EAB2C | `s_name02` | `lbl_805EAB2C` | f | `src/Game/WeaponSpecialVacuumEgg.cpp` |
| 0x805EAC98 | `s_minAlpha` | `lbl_805EAC98` | g | `src/Game/PlayerShadowSuper.cpp` |
| 0x805EAFE8 | `s_type` | `lbl_805EAFE8` | f | `src/Game/EggPierrot.cpp` |
| 0x805EB160 | `s_levelMax` | `lbl_805EB160` | g | `src/Game/PlayerShadowElectric.cpp` |
| 0x805EB164 | `s_levelMin` | `lbl_805EB164` | g | `src/Game/PlayerShadowElectric.cpp` |
| 0x805EB800 | `s_rest` | `lbl_805EB800` | g | `src/Game/EggMecaCtrlUnit.cpp` |
| 0x805EB980 | `s_modelFile__Q215EscapePlaneRail15EscapePlaneRail` | `lbl_805EB980__Q215EscapePlaneRail15EscapePlaneRail` | g | `src/Game/EscapePlaneRail.cpp` |
| 0x805EBDB8 | `s_models` | `lbl_805EBDB8` | f | `src/Game/GiMissionTarget.cpp` |
| 0x805EBE98 | `s_csdFile` | `lbl_805EBE98` | f | `src/Game/AdvOption.cpp` |
| 0x805EBEC8 | `s_csdFile` | `lbl_805EBEC8` | f | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBECC | `s_disabledColor__Q27AdvReal12StoryLibrary` | `lbl_805EBECC__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBED8 | `s_lineColor__Q27AdvReal12StoryLibrary` | `lbl_805EBED8__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBEDC | `s_stageColor__Q27AdvReal12StoryLibrary` | `lbl_805EBEDC__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBEE0 | `s_endingColor__Q27AdvReal12StoryLibrary` | `lbl_805EBEE0__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBEE4 | `s_routeColor__Q27AdvReal12StoryLibrary` | `lbl_805EBEE4__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBEE8 | `s_lastLineColor__Q27AdvReal12StoryLibrary` | `lbl_805EBEE8__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBEEC | `s_clearedColor__Q27AdvReal12StoryLibrary` | `lbl_805EBEEC__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBEF0 | `s_keyColor__Q27AdvReal12StoryLibrary` | `lbl_805EBEF0__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBEF4 | `s_firstLeft__Q27AdvReal12StoryLibrary` | `lbl_805EBEF4__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBEF8 | `s_firstRight__Q27AdvReal12StoryLibrary` | `lbl_805EBEF8__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBEFC | `s_lastLeft__Q27AdvReal12StoryLibrary` | `lbl_805EBEFC__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBF00 | `s_lastRight__Q27AdvReal12StoryLibrary` | `lbl_805EBF00__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBF04 | `s_middleLeft__Q27AdvReal12StoryLibrary` | `lbl_805EBF04__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBF08 | `s_middleRight__Q27AdvReal12StoryLibrary` | `lbl_805EBF08__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBF0C | `s_onlyLeft__Q27AdvReal12StoryLibrary` | `lbl_805EBF0C__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBF10 | `s_onlyRight__Q27AdvReal12StoryLibrary` | `lbl_805EBF10__Q27AdvReal12StoryLibrary` | g | `src/Game/AdvStoryLibrary.cpp` |
| 0x805EBF2C | `s_hardItems__Q27AdvReal5Title` | `lbl_805EBF2C__Q27AdvReal5Title` | g | `src/Game/AdvTitle.cpp` |
| 0x805EBF48 | `s_clearColor` | `lbl_805EBF48` | g | `src/Game/NowLoading.cpp` |
| 0x805EBF84 | `s_select2pOff` | `lbl_805EBF84` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBF88 | `s_select2pShadowOff` | `lbl_805EBF88` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBF8C | `s_chosen1pOff` | `lbl_805EBF8C` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBF90 | `s_chosen2pOn` | `lbl_805EBF90` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBF94 | `s_chosen1pShadowOff` | `lbl_805EBF94` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBF98 | `s_chosen2pShadowOn` | `lbl_805EBF98` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBF9C | `s_cancel1pOn` | `lbl_805EBF9C` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFA0 | `s_cancel2pOff` | `lbl_805EBFA0` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFA4 | `s_cancel1pShadowOn` | `lbl_805EBFA4` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFA8 | `s_cancel2pShadowOff` | `lbl_805EBFA8` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFAC | `s_done1pOn` | `lbl_805EBFAC` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFB0 | `s_done2pOn` | `lbl_805EBFB0` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFB4 | `s_done1pShadowOn` | `lbl_805EBFB4` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFB8 | `s_done2pShadowOn` | `lbl_805EBFB8` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFBC | `s_arena1MatchOn` | `lbl_805EBFBC` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFC0 | `s_arena3MatchOn` | `lbl_805EBFC0` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFC4 | `s_shadowNames` | `lbl_805EBFC4` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFCC | `s_cursorNames` | `lbl_805EBFCC` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFD4 | `s_matchShown` | `lbl_805EBFD4` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFD8 | `s_matchHidden` | `lbl_805EBFD8` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFDC | `s_arenaHidden` | `lbl_805EBFDC` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EBFE0 | `s_arenaShown` | `lbl_805EBFE0` | g | `src/Game/AdvBattleMode.cpp` |
| 0x805EC000 | `s_bossColor__Q27AdvReal10SelectMode` | `lbl_805EC000__Q27AdvReal10SelectMode` | g | `src/Game/AdvSelectMode.cpp` |
| 0x805EC004 | `s_linesColor__Q27AdvReal10SelectMode` | `lbl_805EC004__Q27AdvReal10SelectMode` | g | `src/Game/AdvSelectMode.cpp` |
| 0x805EC170 | `s_next__13StageSequence` | `lbl_805EC170__13StageSequence` | g | `src/Game/StageSequenceManager.cpp` |
| 0x805EC5C0 | `s_prefix` | `lbl_805EC5C0` | g | `src/Game/UnkNameTable_802DFC7C.cpp` |
| 0x805EC644 | `s_yesChosen` | `lbl_805EC644` | g | `src/Game/GiGameOver.cpp` |
| 0x805EC648 | `s_noOther` | `lbl_805EC648` | g | `src/Game/GiGameOver.cpp` |
| 0x805EC64C | `s_yesOther` | `lbl_805EC64C` | g | `src/Game/GiGameOver.cpp` |
| 0x805EC650 | `s_noChosen` | `lbl_805EC650` | g | `src/Game/GiGameOver.cpp` |
| 0x805EC654 | `s_noShown` | `lbl_805EC654` | g | `src/Game/GiGameOver.cpp` |
| 0x805EC658 | `s_yesShown` | `lbl_805EC658` | g | `src/Game/GiGameOver.cpp` |
| 0x805EC6E0 | `s_textColor` | `lbl_805EC6E0` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x805EC6E4 | `s_choiceColor` | `lbl_805EC6E4` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x805EC6E8 | `s_selectedColor` | `lbl_805EC6E8` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x805EC6EC | `s_dimColor` | `lbl_805EC6EC` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x805EC6F0 | `s_windowColor` | `lbl_805EC6F0` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x805EC6F8 | `s_shadeColor` | `lbl_805EC6F8` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x805EC6FC | `s_lightColor` | `lbl_805EC6FC` | g | `src/Game/SaveCycleMessage.cpp` |
| 0x805ECA68 | `s_maxLevel` | `lbl_805ECA68` | g | `src/Game/NpcHint.cpp` |
| 0x805ED090 | `s_results__11EggLastMech` | `lbl_805ED090__11EggLastMech` | g | `src/Game/EggLastMechSlot.cpp` |
| 0x805ED0F8 | `s_expressName` | `lbl_805ED0F8` | g | `src/Game/GunLift.cpp` |
| 0x805ED0FC | `s_localName` | `lbl_805ED0FC` | g | `src/Game/GunLift.cpp` |
| 0x805ED330 | `s_heightMin` | `lbl_805ED330` | g | `src/Game/DiablonPartsCameraControl.cpp` |
| 0x805ED334 | `s_heightMax` | `lbl_805ED334` | g | `src/Game/DiablonPartsCameraControl.cpp` |
| 0x805ED4B0 | `s_boxScene` | `lbl_805ED4B0` | g | `src/Game/SavePointSelect.cpp` |
| 0x805ED4B4 | `s_iconScene` | `lbl_805ED4B4` | g | `src/Game/SavePointSelect.cpp` |
| 0x805ED4B8 | `s_shadowScene` | `lbl_805ED4B8` | g | `src/Game/SavePointSelect.cpp` |
| 0x805ED6CC | `s_ratioLow` | `lbl_805ED6CC` | g | `src/Game/SetSeLoop.cpp` |
| 0x805ED6D0 | `s_ratioHigh` | `lbl_805ED6D0` | g | `src/Game/SetSeLoop.cpp` |
| 0x805ED6D4 | `s_tLow` | `lbl_805ED6D4` | g | `src/Game/SetSeLoop.cpp` |
| 0x805ED6D8 | `s_tHigh` | `lbl_805ED6D8` | g | `src/Game/SetSeLoop.cpp` |
| 0x805ED6DC | `s_volumeLow` | `lbl_805ED6DC` | g | `src/Game/SetSeLoop.cpp` |
| 0x805ED6E0 | `s_volumeHigh` | `lbl_805ED6E0` | g | `src/Game/SetSeLoop.cpp` |
| 0x805ED798 | `s_progressMin` | `lbl_805ED798` | f | `src/Game/VacuumBomb.cpp` |
| 0x805ED79C | `s_progressMax` | `lbl_805ED79C` | f | `src/Game/VacuumBomb.cpp` |
| 0x805ED7F8 | `s_csdFile` | `lbl_805ED7F8` | f | `src/Game/AdvSynopsis.cpp` |
| 0x805ED840 | `s_txdName` | `lbl_805ED840` | g | `src/Game/ItemIconManagerTask.cpp` |
| 0x805EDA68 | `s_motion` | `lbl_805EDA68` | g | `src/Game/AdvCsdEffect.cpp` |
| 0x805EDD38 | `s_maxPads` | `lbl_805EDD38` | g | `src/Game/SonicteamPadManager.cpp` |
| 0x805EDF90 | `s_padManagerInitialized` | `lbl_805EDF90` | g | `src/Game/CameraModeMtnViewer.cpp` |
| 0x805EDFB0 | `s_screenGuard` | `lbl_805EDFB0` | g | `src/Game/CameraManager.cpp` |
| 0x805EDFE0 | `s_taskRegistryInitialized` | `lbl_805EDFE0` | g | `src/Game/ResourceOneFile.cpp` |
| 0x805EDFE4 | `s_texDictManager` | `lbl_805EDFE4` | g | `src/Game/ResourceOneFile.cpp` |
| 0x805EDFE5 | `s_clumpManagerInitialized` | `lbl_805EDFE5` | g | `src/Game/ResourceOneFile.cpp` |
| 0x805EDFE6 | `s_adbManagerInitialized` | `lbl_805EDFE6` | g | `src/Game/ResourceOneFile.cpp` |
| 0x805EDFE8 | `s_clumpManagerInstance` | `lbl_805EDFE8` | g | `src/Game/ResourceOneFile.cpp` |
| 0x805EDFEC | `s_adbManagerInstance` | `lbl_805EDFEC` | g | `src/Game/ResourceOneFile.cpp` |
| 0x805EDFF0 | `s_taskRegistryInstance` | `lbl_805EDFF0` | g | `src/Game/ResourceOneFile.cpp` |
| 0x805EDFF4 | `s_texDictManagerInstance` | `lbl_805EDFF4` | g | `src/Game/ResourceOneFile.cpp` |
| 0x805EE000 | `s_largeBounds` | `lbl_805EE000` | g | `src/Game/ClumpUpdater.cpp` |
| 0x805EE008 | `g_pathManager` | `lbl_805EE008` | g | `src/Game/PathCtrl.cpp`, `src/Game/PathData.cpp` |
| 0x805EE0A8 | `s_raster` | `lbl_805EE0A8` | f | `src/Game/TMovieManager.cpp` |
| 0x805EE0B4 | `s_movieType` | `lbl_805EE0B4` | g | `src/Game/TMovieManager.cpp` |
| 0x805EE0B8 | `s_initialized` | `lbl_805EE0B8` | f | `src/Game/TMovieManager.cpp` |
| 0x805EE0BC | `s_pal` | `lbl_805EE0BC` | g | `src/Game/TMovieManager.cpp` |
| 0x805EE0C0 | `s_volume` | `lbl_805EE0C0` | g | `src/Game/TMovieManager.cpp` |
| 0x805EE0C4 | `s_keepWork` | `lbl_805EE0C4` | g | `src/Game/TMovieManager.cpp` |
| 0x805EE12C | `s_fader` | `lbl_805EE12C` | g | `src/Game/FadeTask.cpp` |
| 0x805EE13C | `s_paused` | `lbl_805EE13C` | g | `src/Game/TBGRead.cpp` |
| 0x805EE158 | `s_screenPosition` | `lbl_805EE158` | g | `src/Game/ScreenRect.cpp` |
| 0x805EE160 | `s_screenSize` | `lbl_805EE160` | f | `src/Game/ScreenRect.cpp` |
| 0x805EE184 | `s_srcBlend` | `lbl_805EE184` | g | `src/Game/TMessageDisp.cpp` |
| 0x805EE188 | `s_destBlend` | `lbl_805EE188` | g | `src/Game/TMessageDisp.cpp` |
| 0x805EE18C | `s_vertexAlpha` | `lbl_805EE18C` | g | `src/Game/TMessageDisp.cpp` |
| 0x805EE1A0 | `s_busy__28TOneFileAsyncManagerT<4Task>` | `lbl_805EE1A0__28TOneFileAsyncManagerT<4Task>` | g | `src/Game/TOneFileAsync.cpp` |
| 0x805EE1AC | `s_position` | `lbl_805EE1AC` | g | `src/Game/UnkGlobals_8004DEDC.cpp` |
| 0x805EE1BC | `s_colors` | `lbl_805EE1BC` | f | `src/Game/UnkGlobals_8004DEDC.cpp` |
| 0x805EE1E8 | `s_paramCount` | `lbl_805EE1E8` | g | `src/Game/AdbManager.cpp` |
| 0x805EE1F0 | `s_heap` | `lbl_805EE1F0` | g | `src/Game/gcn.cpp` |
| 0x805EE224 | `s_slowSpeed` | `lbl_805EE224` | f | `src/Game/BulletCannon.cpp` |
| 0x805EE228 | `s_gravity` | `lbl_805EE228` | f | `src/Game/BulletCannon.cpp` |
| 0x805EE258 | `s_slowSpeed` | `lbl_805EE258` | f | `src/Game/BulletGun.cpp` |
| 0x805EE270 | `s_turnAccel` | `lbl_805EE270` | g | `src/Game/BulletHoming.cpp` |
| 0x805EE274 | `s_playerSpeed` | `lbl_805EE274` | g | `src/Game/BulletHoming.cpp` |
| 0x805EE2D4 | `s_segmentLength` | `lbl_805EE2D4` | g | `src/Game/WeaponStickBase.cpp` |
| 0x805EE35C | `s_jumpSpeed__Q26Player8Behavior` | `lbl_805EE35C__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorElectricCircuit.cpp` |
| 0x805EE390 | `s_maxScale__Q26Player8Behavior` | `lbl_805EE390__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorChaosBlast.cpp` |
| 0x805EE3B8 | `s_airKnockSpeed__Q26Player8Behavior` | `lbl_805EE3B8__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorDamage.cpp` |
| 0x805EE3CC | `s_drop__Q26Player8Behavior` | `lbl_805EE3CC__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorEdgeHang.cpp` |
| 0x805EE3E8 | `s_edgeDown__Q26Player8Behavior` | `lbl_805EE3E8__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorFall.cpp` |
| 0x805EE3EC | `s_edgeUp__Q26Player8Behavior` | `lbl_805EE3EC__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorFall.cpp` |
| 0x805EE3F8 | `s_sideReach__Q26Player8Behavior` | `lbl_805EE3F8__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorGrind.cpp` |
| 0x805EE3FC | `s_aheadReach__Q26Player8Behavior` | `lbl_805EE3FC__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorGrind.cpp` |
| 0x805EE410 | `s_stopSpeed__Q36Player8Behavior6Ground` | `lbl_805EE410__Q36Player8Behavior6Ground` | g | `src/Game/PlayerBehaviorGround.cpp` |
| 0x805EE418 | `s_slideSpeed__Q36Player8Behavior6Ground` | `lbl_805EE418__Q36Player8Behavior6Ground` | g | `src/Game/PlayerBehaviorGround.cpp` |
| 0x805EE468 | `s_levelUp__Q26Player8Behavior` | `lbl_805EE468__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x805EE46C | `s_levelAhead__Q26Player8Behavior` | `lbl_805EE46C__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x805EE470 | `s_uprightUp__Q26Player8Behavior` | `lbl_805EE470__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x805EE474 | `s_uprightAhead__Q26Player8Behavior` | `lbl_805EE474__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorLineHang.cpp` |
| 0x805EE4A8 | `s_handsUp__Q26Player8Behavior` | `lbl_805EE4A8__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorSomethingHang.cpp` |
| 0x805EE4AC | `s_handsBack__Q26Player8Behavior` | `lbl_805EE4AC__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorSomethingHang.cpp` |
| 0x805EE4DC | `s_wallReach__Q26Player8Behavior` | `lbl_805EE4DC__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorWallHang.cpp` |
| 0x805EE500 | `s_shadowScale` | `lbl_805EE500` | g | `src/Game/PlayerUtil.cpp` |
| 0x805EE504 | `s_shadowRange` | `lbl_805EE504` | g | `src/Game/PlayerUtil.cpp` |
| 0x805EE524 | `s_skin` | `lbl_805EE524` | f | `src/Game/PlayerCharaColliImpl.cpp` |
| 0x805EE528 | `s_standTime` | `lbl_805EE528` | g | `src/Game/PlayerCharaColliImpl.cpp` |
| 0x805EE544 | `s_itemIcons__22UnkSingletons_8009978C` | `lbl_805EE544__22UnkSingletons_8009978C` | g | `src/Game/PlayerCommands.cpp` |
| 0x805EE548 | `s_cameras__22UnkSingletons_8009978C` | `lbl_805EE548__22UnkSingletons_8009978C` | g | `src/Game/PlayerCommands.cpp` |
| 0x805EE54C | `s_commands__22UnkSingletons_8009978C` | `lbl_805EE54C__22UnkSingletons_8009978C` | g | `src/Game/PlayerCommands.cpp` |
| 0x805EE59C | `s_endRange` | `lbl_805EE59C` | g | `src/Game/PlayerPath.cpp` |
| 0x805EE5A0 | `s_startRange` | `lbl_805EE5A0` | g | `src/Game/PlayerPath.cpp` |
| 0x805EE5A4 | `s_jointRange` | `lbl_805EE5A4` | g | `src/Game/PlayerPath.cpp` |
| 0x805EE5B8 | `s_value274` | `lbl_805EE5B8` | f | `src/Game/PlayerShadow.cpp` |
| 0x805EE5E4 | `s_landHeight__Q26Player6Shadow` | `lbl_805EE5E4__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x805EE5F8 | `s_stageTable` | `lbl_805EE5F8` | g | `src/Game/PlayerShadowTarget.cpp` |
| 0x805EE630 | `s_raster` | `lbl_805EE630` | f | `src/Game/TGiNumberDisplay.cpp` |
| 0x805EE634 | `s_texture` | `lbl_805EE634` | g | `src/Game/TGiNumberDisplay.cpp` |
| 0x805EE659 | `s_show` | `lbl_805EE659` | g | `src/Game/TGiHPGaugeBoss.cpp` |
| 0x805EE65C | `s_ratio` | `lbl_805EE65C` | g | `src/Game/TGiHPGaugeBoss.cpp` |
| 0x805EE694 | `s_pause` | `lbl_805EE694` | g | `src/Game/TGameInfomation.cpp` |
| 0x805EE6C8 | `s_viewMargin` | `lbl_805EE6C8` | g | `src/Game/SetAdapterState.cpp` |
| 0x805EE6D0 | `s_setManagerInitialized` | `lbl_805EE6D0` | g | `src/Game/SetAdapterState.cpp` |
| 0x805EE6D4 | `s_setManagerObject` | `lbl_805EE6D4` | g | `src/Game/SetAdapterState.cpp` |
| 0x805EE6DC | `s_setManager` | `lbl_805EE6DC` | g | `src/Game/SetAdapterState.cpp` |
| 0x805EE6F8 | `s_switchBank` | `lbl_805EE6F8` | g | `src/Game/SetManagerTask.cpp` |
| 0x805EE70C | `s_battleHeight` | `lbl_805EE70C` | g | `src/Game/FleetHolder.cpp` |
| 0x805EE710 | `s_motherHeight` | `lbl_805EE710` | g | `src/Game/FleetHolder.cpp` |
| 0x805EE714 | `s_battleRadius` | `lbl_805EE714` | g | `src/Game/FleetHolder.cpp` |
| 0x805EE718 | `s_motherRadius` | `lbl_805EE718` | g | `src/Game/FleetHolder.cpp` |
| 0x805EE71C | `s_shotOffset` | `lbl_805EE71C` | g | `src/Game/FleetHolder.cpp` |
| 0x805EE720 | `s_shotRadius` | `lbl_805EE720` | g | `src/Game/FleetHolder.cpp` |
| 0x805EE724 | `s_shotSpeed` | `lbl_805EE724` | g | `src/Game/FleetHolder.cpp` |
| 0x805EE728 | `s_shotNear` | `lbl_805EE728` | g | `src/Game/FleetHolder.cpp` |
| 0x805EE72C | `s_shotRange` | `lbl_805EE72C` | g | `src/Game/FleetHolder.cpp` |
| 0x805EE774 | `s_soundHeight` | `lbl_805EE774` | f | `src/Game/PowerDeviceCage.cpp` |
| 0x805EE778 | `s_soundRange` | `lbl_805EE778` | f | `src/Game/PowerDeviceCage.cpp` |
| 0x805EE79C | `s_targetHeight` | `lbl_805EE79C` | f | `src/Game/PowerDeviceNaked.cpp` |
| 0x805EE7A0 | `s_soundHeight` | `lbl_805EE7A0` | f | `src/Game/PowerDeviceNaked.cpp` |
| 0x805EE7A4 | `s_soundRange` | `lbl_805EE7A4` | f | `src/Game/PowerDeviceNaked.cpp` |
| 0x805EE7DC | `s_stoneRadius` | `lbl_805EE7DC` | g | `src/Game/PoleHolder.cpp` |
| 0x805EE7E0 | `s_poleHeight` | `lbl_805EE7E0` | g | `src/Game/PoleHolder.cpp` |
| 0x805EE824 | `s_rangeOffset` | `lbl_805EE824` | g | `src/Game/StoneStatue.cpp` |
| 0x805EE858 | `s_beamTop` | `lbl_805EE858` | g | `src/Game/CityLaser.cpp` |
| 0x805EE85C | `s_pushDistance` | `lbl_805EE85C` | g | `src/Game/CityLaser.cpp` |
| 0x805EE860 | `s_beamLength` | `lbl_805EE860` | g | `src/Game/CityLaser.cpp` |
| 0x805EE864 | `s_beamRadius` | `lbl_805EE864` | f | `src/Game/CityLaser.cpp` |
| 0x805EE874 | `s_maxType` | `lbl_805EE874` | g | `src/Game/FallBuilding.cpp` |
| 0x805EE9CC | `s_angle` | `lbl_805EE9CC` | g | `src/Game/ContainerNormal.cpp` |
| 0x805EEB0C | `s_targetRadius` | `lbl_805EEB0C` | f | `src/Game/Fire.cpp` |
| 0x805EEC04 | `s_targetRadius` | `lbl_805EEC04` | f | `src/Game/PoisonGas.cpp` |
| 0x805EEC8C | `s_saveHeight` | `lbl_805EEC8C` | g | `src/Game/SavePoint.cpp` |
| 0x805EECF0 | `s_openRangeSq__10SecretDoor` | `lbl_805EECF0__10SecretDoor` | g | `src/Game/SecretDoor.cpp` |
| 0x805EEDC4 | `s_targetRadius` | `lbl_805EEDC4` | f | `src/Game/TurnOver.cpp` |
| 0x805EEDE4 | `s_returnStep` | `lbl_805EEDE4` | g | `src/Game/UpDownReel.cpp` |
| 0x805EEDE8 | `s_halfTurn` | `lbl_805EEDE8` | f | `src/Game/UpDownReel.cpp` |
| 0x805EEE28 | `s_cachedTable__8WarpHole` | `lbl_805EEE28__8WarpHole` | g | `src/Game/WarpHole.cpp` |
| 0x805EEE6C | `s_modelHeight` | `lbl_805EEE6C` | g | `src/Game/ChaoHolder.cpp` |
| 0x805EEE70 | `s_colliRadius` | `lbl_805EEE70` | g | `src/Game/ChaoHolder.cpp` |
| 0x805EEE74 | `s_soundHeight` | `lbl_805EEE74` | f | `src/Game/ChaoHolder.cpp` |
| 0x805EEE78 | `s_soundRange` | `lbl_805EEE78` | f | `src/Game/ChaoHolder.cpp` |
| 0x805EEE7C | `s_walkSpeed` | `lbl_805EEE7C` | g | `src/Game/ChaoHolder.cpp` |
| 0x805EEF54 | `s_frontDepth` | `lbl_805EEF54` | g | `src/Game/Monster.cpp` |
| 0x805EEF58 | `s_initialLead` | `lbl_805EEF58` | g | `src/Game/Monster.cpp` |
| 0x805EEF5C | `s_leadStep` | `lbl_805EEF5C` | g | `src/Game/Monster.cpp` |
| 0x805EEF60 | `s_motionSpeed` | `lbl_805EEF60` | g | `src/Game/Monster.cpp` |
| 0x805EEFEC | `s_modelSet__15ThreatObjHolder` | `lbl_805EEFEC__15ThreatObjHolder` | g | `src/Game/ThreatObjHolder.cpp` |
| 0x805EF054 | `s_unused` | `lbl_805EF054` | f | `src/Game/EggBalloon.cpp` |
| 0x805EF064 | `s_controller` | `lbl_805EF064` | f | `src/Game/EggBalloon.cpp` |
| 0x805EF094 | `s_soundSpeed` | `lbl_805EF094` | g | `src/Game/FootingMovable.cpp` |
| 0x805EF0BC | `s_halfTurn` | `lbl_805EF0BC` | f | `src/Game/StretchGrass.cpp` |
| 0x805EF0C0 | `s_holder` | `lbl_805EF0C0` | f | `src/Game/StretchGrass.cpp` |
| 0x805EF14C | `s_yellow` | `lbl_805EF14C` | f | `src/Game/ElecSearchLight.cpp` |
| 0x805EF150 | `s_white` | `lbl_805EF150` | f | `src/Game/ElecSearchLight.cpp` |
| 0x805EF1E0 | `s_random__13GadgetCrash3D` | `lbl_805EF1E0__13GadgetCrash3D` | g | `src/Game/GadgetCrash3D.cpp` |
| 0x805EF1E4 | `s_lifeBase__13GadgetCrash3D` | `lbl_805EF1E4__13GadgetCrash3D` | g | `src/Game/GadgetCrash3D.cpp` |
| 0x805EF1E8 | `s_blinkTime__13GadgetCrash3D` | `lbl_805EF1E8__13GadgetCrash3D` | g | `src/Game/GadgetCrash3D.cpp` |
| 0x805EF1EC | `s_lifeRandom__13GadgetCrash3D` | `lbl_805EF1EC__13GadgetCrash3D` | g | `src/Game/GadgetCrash3D.cpp` |
| 0x805EF1F0 | `s_object0__13GadgetCrash3D` | `lbl_805EF1F0__13GadgetCrash3D` | g | `src/Game/GadgetCrash3D.cpp` |
| 0x805EF1F4 | `s_object1__13GadgetCrash3D` | `lbl_805EF1F4__13GadgetCrash3D` | g | `src/Game/GadgetCrash3D.cpp` |
| 0x805EF1FC | `s_debrisParams__13GadgetCrash3D` | `lbl_805EF1FC__13GadgetCrash3D` | g | `src/Game/GadgetCrash3D.cpp` |
| 0x805EF200 | `s_foundAtomic__13GadgetCrash3D` | `lbl_805EF200__13GadgetCrash3D` | g | `src/Game/GadgetCrash3D.cpp` |
| 0x805EF210 | `s_sharedFlags` | `lbl_805EF210` | g | `src/Game/GadgetModelInfo.cpp` |
| 0x805EF238 | `s_rangeMargin__12GadgetPickup` | `lbl_805EF238__12GadgetPickup` | g | `src/Game/GadgetPickup.cpp` |
| 0x805EF310 | `s_flag` | `lbl_805EF310` | g | `src/Game/StageManager.cpp` |
| 0x805EF318 | `s_archive` | `lbl_805EF318` | g | `src/Game/StageManager.cpp` |
| 0x805EF31C | `s_pathData` | `lbl_805EF31C` | g | `src/Game/StageManager.cpp` |
| 0x805EF324 | `s_path` | `lbl_805EF324` | f | `src/Game/StageManager.cpp` |
| 0x805EF328 | `s_flagObject` | `lbl_805EF328` | g | `src/Game/StageManager.cpp` |
| 0x805EF32C | `s_messageDeleter` | `lbl_805EF32C` | g | `src/Game/StageManager.cpp` |
| 0x805EF32D | `s_vibrationInitialized` | `lbl_805EF32D` | g | `src/Game/StageManager.cpp` |
| 0x805EF330 | `s_fogDeleter` | `lbl_805EF330` | g | `src/Game/StageManager.cpp` |
| 0x805EF331 | `s_objectInitialized` | `lbl_805EF331` | g | `src/Game/StageManager.cpp` |
| 0x805EF654 | `s_generators` | `lbl_805EF654` | g | `src/Game/BkLarva.cpp` |
| 0x805EF658 | `s_lastFrame` | `lbl_805EF658` | g | `src/Game/BkLarva.cpp` |
| 0x805EF6C8 | `s_hintDistanceSq` | `lbl_805EF6C8` | g | `src/Game/GunSoldier.cpp` |
| 0x805EF708 | `s_angle240` | `lbl_805EF708` | g | `src/Game/EnemyCharInfo.cpp` |
| 0x805EF70C | `s_angle120` | `lbl_805EF70C` | g | `src/Game/EnemyCharInfo.cpp` |
| 0x805EF77C | `s_height` | `lbl_805EF77C` | f | `src/Game/VehicleWalker.cpp` |
| 0x805EF780 | `s_attackRadius` | `lbl_805EF780` | f | `src/Game/VehicleWalker.cpp` |
| 0x805EF7A4 | `s_hoverHeight` | `lbl_805EF7A4` | g | `src/Game/VehicleAirSaucer.cpp` |
| 0x805EF7A8 | `s_height` | `lbl_805EF7A8` | f | `src/Game/VehicleAirSaucer.cpp` |
| 0x805EF7AC | `s_pathRange` | `lbl_805EF7AC` | g | `src/Game/VehicleAirSaucer.cpp` |
| 0x805EF860 | `s_skin` | `lbl_805EF860` | f | `src/Game/TVehicleCarMove.cpp` |
| 0x805EF868 | `s_skin` | `lbl_805EF868` | f | `src/Game/VehicleSweep.cpp` |
| 0x805EF87C | `s_height` | `lbl_805EF87C` | f | `src/Game/CameraModeFixLook2.cpp` |
| 0x805EF880 | `s_unused` | `lbl_805EF880` | f | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF884 | `s_lookHeight` | `lbl_805EF884` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF888 | `s_lowDistance` | `lbl_805EF888` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF890 | `s_height` | `lbl_805EF890` | f | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF898 | `s_maxOffset` | `lbl_805EF898` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8A0 | `s_offsetSpeed` | `lbl_805EF8A0` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8A8 | `s_offsetMinSpeed` | `lbl_805EF8A8` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8AC | `s_offsetMaxSpeed` | `lbl_805EF8AC` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8B0 | `s_minDistance` | `lbl_805EF8B0` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8B4 | `s_maxDistance` | `lbl_805EF8B4` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8B8 | `s_stickMinDistance` | `lbl_805EF8B8` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8BC | `s_stickMaxDistance` | `lbl_805EF8BC` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8C0 | `s_stickMaxHeight` | `lbl_805EF8C0` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8C4 | `s_maxHeight` | `lbl_805EF8C4` | f | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8C8 | `s_runMinSpeed` | `lbl_805EF8C8` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8CC | `s_runMaxSpeed` | `lbl_805EF8CC` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8D0 | `s_runDistanceSpeed` | `lbl_805EF8D0` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8D4 | `s_runHeightSpeed` | `lbl_805EF8D4` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8D8 | `s_stickDistanceSpeed` | `lbl_805EF8D8` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8DC | `s_stickHeightSpeed` | `lbl_805EF8DC` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8E0 | `s_stickHeightSpeed2` | `lbl_805EF8E0` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8E4 | `s_stillSpeed` | `lbl_805EF8E4` | g | `src/Game/CameraModeGeneral.cpp` |
| 0x805EF8F8 | `s_lookAhead` | `lbl_805EF8F8` | g | `src/Game/CameraModeLookFront.cpp` |
| 0x805EF8FC | `s_eyeDistance` | `lbl_805EF8FC` | g | `src/Game/CameraModeLookFront.cpp` |
| 0x805EF900 | `s_eyeHeight` | `lbl_805EF900` | g | `src/Game/CameraModeLookFront.cpp` |
| 0x805EF904 | `s_minSpeed` | `lbl_805EF904` | g | `src/Game/CameraModeLookFront.cpp` |
| 0x805EF92C | `s_fadeFar` | `lbl_805EF92C` | g | `src/Game/StageCameraPostProcess.cpp` |
| 0x805EF930 | `s_fadeNear` | `lbl_805EF930` | g | `src/Game/StageCameraPostProcess.cpp` |
| 0x805EF958 | `s_stageId` | `lbl_805EF958` | g | `src/Game/ActStageController.cpp` |
| 0x805EF95C | `s_playing` | `lbl_805EF95C` | g | `src/Game/ActStageController.cpp` |
| 0x805EF978 | `s_crossFade` | `lbl_805EF978` | g | `src/Game/TObjBGM.cpp` |
| 0x805EFA08 | `s_object801E68A4` | `lbl_805EFA08` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA09 | `s_stageTitleInitialized` | `lbl_805EFA09` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA0A | `s_lightColliStateInitialized` | `lbl_805EFA0A` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA0B | `s_object801E64A8Initialized` | `lbl_805EFA0B` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA0C | `s_elecPanelTablesInitialized` | `lbl_805EFA0C` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA0D | `s_resetInitialized` | `lbl_805EFA0D` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA10 | `s_reset` | `lbl_805EFA10` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA11 | `s_object801E606CInitialized` | `lbl_805EFA11` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA12 | `s_buildDateInitialized` | `lbl_805EFA12` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA13 | `s_csdCacheInitialized` | `lbl_805EFA13` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA14 | `s_phaseManagerInitialized` | `lbl_805EFA14` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA15 | `s_manager801E5D48Initialized` | `lbl_805EFA15` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA16 | `s_holderInitialized` | `lbl_805EFA16` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA18 | `s_holder` | `lbl_805EFA18` | f | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA1C | `s_bgmPlayerInitialized` | `lbl_805EFA1C` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA20 | `s_bgmPlayer` | `lbl_805EFA20` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA24 | `s_object801E5C8C` | `lbl_805EFA24` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA2C | `s_object801E5C34Initialized` | `lbl_805EFA2C` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA2D | `s_pairInitialized` | `lbl_805EFA2D` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA30 | `s_pair` | `lbl_805EFA30` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA38 | `s_cardCtrlHolderInitialized` | `lbl_805EFA38` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA3C | `s_cardCtrlHolder` | `lbl_805EFA3C` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA44 | `s_object801E5C8CInstance` | `lbl_805EFA44` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA48 | `s_bgmPlayerInstance` | `lbl_805EFA48` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA4C | `s_holderInstance` | `lbl_805EFA4C` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA50 | `s_manager801E5D48Instance` | `lbl_805EFA50` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA54 | `s_phaseManagerInstance` | `lbl_805EFA54` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA58 | `s_csdCacheInstance` | `lbl_805EFA58` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFA5C | `s_elecPanelTablesInstance` | `lbl_805EFA5C` | g | `src/Game/UnkSystemManager_801E2128.cpp` |
| 0x805EFC18 | `s_noEvent` | `lbl_805EFC18` | g | `src/Game/EventAction.cpp` |
| 0x805EFC2C | `s_file` | `lbl_805EFC2C` | f | `src/Game/ScoreData.cpp` |
| 0x805EFC30 | `s_table` | `lbl_805EFC30` | f | `src/Game/ScoreData.cpp` |
| 0x805EFC34 | `s_rows` | `lbl_805EFC34` | g | `src/Game/ScoreData.cpp` |
| 0x805EFC38 | `s_searchRange` | `lbl_805EFC38` | g | `src/Game/PlayerTargetBase.cpp` |
| 0x805EFC3C | `s_maxTurn` | `lbl_805EFC3C` | g | `src/Game/PlayerTargetBase.cpp` |
| 0x805EFC78 | `s_gravity` | `lbl_805EFC78` | f | `src/Game/ThrowBomb.cpp` |
| 0x805EFCB4 | `s_bombDeleter` | `lbl_805EFCB4` | g | `src/Game/ThrowBomb.cpp` |
| 0x805EFCB8 | `s_vacuumDeleter` | `lbl_805EFCB8` | g | `src/Game/ThrowBomb.cpp` |
| 0x805EFCD0 | `s_value274` | `lbl_805EFCD0` | f | `src/Game/NpcKnuckles.cpp` |
| 0x805EFCD8 | `s_value274` | `lbl_805EFCD8` | f | `src/Game/NpcSonic.cpp` |
| 0x805EFCE0 | `s_value274` | `lbl_805EFCE0` | f | `src/Game/NpcEggMonitor.cpp` |
| 0x805EFCF0 | `s_value274` | `lbl_805EFCF0` | f | `src/Game/NpcDoomsEye.cpp` |
| 0x805EFCF8 | `s_value274` | `lbl_805EFCF8` | f | `src/Game/NpcMaria.cpp` |
| 0x805EFD28 | `s_value274` | `lbl_805EFD28` | f | `src/Game/NpcBee.cpp` |
| 0x805EFDDC | `s_targetHeight` | `lbl_805EFDDC` | f | `src/Game/DefenseSystem.cpp` |
| 0x805EFDE0 | `s_soundHeight` | `lbl_805EFDE0` | f | `src/Game/DefenseSystem.cpp` |
| 0x805EFDE4 | `s_soundRange` | `lbl_805EFDE4` | f | `src/Game/DefenseSystem.cpp` |
| 0x805EFE1C | `s_closedWidth` | `lbl_805EFE1C` | g | `src/Game/CloseWall.cpp` |
| 0x805EFE34 | `s_sunkDepth` | `lbl_805EFE34` | g | `src/Game/DefenseWall.cpp` |
| 0x805EFE54 | `s_soundHeight` | `lbl_805EFE54` | f | `src/Game/MagmaGuard.cpp` |
| 0x805EFE68 | `s_depth` | `lbl_805EFE68` | g | `src/Game/PopFooting.cpp` |
| 0x805EFE74 | `s_defaultLength` | `lbl_805EFE74` | g | `src/Game/SecurityLaser.cpp` |
| 0x805EFE78 | `s_beamTrim` | `lbl_805EFE78` | g | `src/Game/SecurityLaser.cpp` |
| 0x805EFE7C | `s_unused` | `lbl_805EFE7C` | f | `src/Game/SecurityLaser.cpp` |
| 0x805EFE94 | `s_soundHeight` | `lbl_805EFE94` | f | `src/Game/SuperComputer.cpp` |
| 0x805EFE98 | `s_targetHeight` | `lbl_805EFE98` | f | `src/Game/SuperComputer.cpp` |
| 0x805EFEB8 | `s_darkColor` | `lbl_805EFEB8` | g | `src/Game/MissionClearCollision.cpp` |
| 0x805EFEBC | `s_normalColor` | `lbl_805EFEBC` | g | `src/Game/MissionClearCollision.cpp` |
| 0x805EFEC0 | `s_heroColor` | `lbl_805EFEC0` | g | `src/Game/MissionClearCollision.cpp` |
| 0x805EFEC4 | `s_soundHeight` | `lbl_805EFEC4` | f | `src/Game/MissionClearCollision.cpp` |
| 0x805EFED4 | `s_soundHeight` | `lbl_805EFED4` | f | `src/Game/GiantLantern.cpp` |
| 0x805EFED8 | `s_soundRange` | `lbl_805EFED8` | f | `src/Game/GiantLantern.cpp` |
| 0x805EFEEC | `s_weaponPull` | `lbl_805EFEEC` | g | `src/Game/VacuumObject.cpp` |
| 0x805EFEF0 | `s_ownerPull` | `lbl_805EFEF0` | g | `src/Game/VacuumObject.cpp` |
| 0x805EFF10 | `s_releaseSpeed` | `lbl_805EFF10` | g | `src/Game/WeaponVacuumBase.cpp` |
| 0x805EFF2C | `s_homingRange` | `lbl_805EFF2C` | g | `src/Game/PlayerShadowWeaponGun.cpp` |
| 0x805EFF4C | `s_attackRadius` | `lbl_805EFF4C` | f | `src/Game/WeaponTorch.cpp` |
| 0x805EFF88 | `s_white` | `lbl_805EFF88` | f | `src/Game/ElecAccessPanel.cpp` |
| 0x805EFFB0 | `s_scale` | `lbl_805EFFB0` | f | `src/Game/VacuumContainer.cpp` |
| 0x805EFFB4 | `s_tilt` | `lbl_805EFFB4` | g | `src/Game/VacuumContainer.cpp` |
| 0x805EFFC4 | `s_targetRange` | `lbl_805EFFC4` | g | `src/Game/EscapePlane.cpp` |
| 0x805EFFC8 | `s_soundHeight` | `lbl_805EFFC8` | f | `src/Game/EscapePlane.cpp` |
| 0x805EFFD8 | `s_controller` | `lbl_805EFFD8` | f | `src/Game/EscapePlane.cpp` |
| 0x805EFFF4 | `s_colors` | `lbl_805EFFF4` | f | `src/Game/RailSwitch.cpp` |
| 0x805F0028 | `s_registryBusy` | `lbl_805F0028` | g | `src/Game/StageEventList.cpp` |
| 0x805F0050 | `s_turnLimit__21EscapePlaneController` | `lbl_805F0050__21EscapePlaneController` | g | `src/Game/EscapePlaneController.cpp` |
| 0x805F0118 | `s_riseSpeed` | `lbl_805F0118` | g | `src/Game/BackDrop.cpp` |
| 0x805F011C | `s_riseLimit` | `lbl_805F011C` | g | `src/Game/BackDrop.cpp` |
| 0x805F012C | `s_modelLength` | `lbl_805F012C` | f | `src/Game/ArkLaser.cpp` |
| 0x805F0130 | `s_beamRadius` | `lbl_805F0130` | f | `src/Game/ArkLaser.cpp` |
| 0x805F0134 | `s_pushSpeed` | `lbl_805F0134` | g | `src/Game/ArkLaser.cpp` |
| 0x805F0150 | `s_screenSize0` | `lbl_805F0150` | g | `src/Game/CameraScreenSet.cpp` |
| 0x805F0158 | `s_viewWindow` | `lbl_805F0158` | g | `src/Game/CameraScreenSet.cpp` |
| 0x805F0168 | `s_screenSize2` | `lbl_805F0168` | f | `src/Game/CameraScreenSet.cpp` |
| 0x805F0180 | `s_screenSize` | `lbl_805F0180` | f | `src/Game/ScreenViewport.cpp` |
| 0x805F0188 | `s_screenSize2` | `lbl_805F0188` | f | `src/Game/ScreenViewport.cpp` |
| 0x805F0190 | `s_aspect` | `lbl_805F0190` | g | `src/Game/ScreenViewport.cpp` |
| 0x805F01C0 | `s_trailColor` | `lbl_805F01C0` | g | `src/Game/WeaponSpecialKatana.cpp` |
| 0x805F01C8 | `s_markColor` | `lbl_805F01C8` | f | `src/Game/WeaponSpecialSatelliteLaser.cpp` |
| 0x805F0218 | `s_gravity` | `lbl_805F0218` | f | `src/Game/ThrowContainer.cpp` |
| 0x805F022C | `s_unused` | `lbl_805F022C` | f | `src/Game/ThrowObject.cpp` |
| 0x805F032C | `s_probeLength__9Parachute` | `lbl_805F032C__9Parachute` | g | `src/Game/Parachute.cpp` |
| 0x805F0348 | `s_value274` | `lbl_805F0348` | f | `src/Game/BossSonic.cpp` |
| 0x805F0388 | `s_bannerTexture` | `lbl_805F0388` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x805F038C | `s_cardActive` | `lbl_805F038C` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x805F0390 | `s_saveData` | `lbl_805F0390` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x805F0398 | `s_beltColor` | `lbl_805F0398` | g | `src/Game/EggShadowAndroid.cpp` |
| 0x805F0484 | `s_rollRange` | `lbl_805F0484` | g | `src/Game/BkChaos.cpp` |
| 0x805F05B8 | `s_width` | `lbl_805F05B8` | f | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805F05BC | `s_darkLine` | `lbl_805F05BC` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805F05C0 | `s_darkSphere` | `lbl_805F05C0` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805F05C4 | `s_normalLine` | `lbl_805F05C4` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805F05C8 | `s_normalSphere` | `lbl_805F05C8` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805F05CC | `s_heroLine` | `lbl_805F05CC` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805F05D0 | `s_heroSphere` | `lbl_805F05D0` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805F05D4 | `s_bossLine` | `lbl_805F05D4` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805F05D8 | `s_bossSphere` | `lbl_805F05D8` | g | `src/Game/DebugMissionClearCollision.cpp` |
| 0x805F05F0 | `s_markColor` | `lbl_805F05F0` | f | `src/Game/WeaponAirBolt.cpp` |
| 0x805F069C | `s_height` | `lbl_805F069C` | f | `src/Game/DiablonPartsBody.cpp` |
| 0x805F0708 | `s_cardUsable__22UnkMemoryCard_802E472C` | `lbl_805F0708__22UnkMemoryCard_802E472C` | g | `include/Game/SaveCycle.h`, `src/Game/SaveCycle.cpp` |
| 0x805F0760 | `s_height` | `lbl_805F0760` | f | `src/Game/DiablonPartsBarrier.cpp` |
| 0x805F077C | `s_pullRange__Q26Player8Behavior` | `lbl_805F077C__Q26Player8Behavior` | g | `src/Game/PlayerBehaviorSuper.cpp` |
| 0x805F07D0 | `s_file` | `lbl_805F07D0` | f | `src/Game/HintController.cpp` |
| 0x805F07D4 | `s_reader` | `lbl_805F07D4` | g | `src/Game/HintController.cpp` |
| 0x805F07D8 | `s_script` | `lbl_805F07D8` | g | `src/Game/HintController.cpp` |
| 0x805F07EC | `s_soundHeight` | `lbl_805F07EC` | f | `src/Game/CityBombBig.cpp` |
| 0x805F07F0 | `s_soundRange` | `lbl_805F07F0` | f | `src/Game/CityBombBig.cpp` |
| 0x805F0814 | `s_vacuumLength` | `lbl_805F0814` | g | `src/Game/CityBombSmall.cpp` |
| 0x805F0818 | `s_soundHeight` | `lbl_805F0818` | f | `src/Game/CityBombSmall.cpp` |
| 0x805F081C | `s_soundRange` | `lbl_805F081C` | f | `src/Game/CityBombSmall.cpp` |
| 0x805F0884 | `s_soundHeight` | `lbl_805F0884` | f | `src/Game/SecretDisk.cpp` |
| 0x805F08CC | `s_unused` | `lbl_805F08CC` | f | `src/Game/BAGunShip.cpp` |
| 0x805F090C | `s_targetHeight` | `lbl_805F090C` | f | `src/Game/BASwitch.cpp` |
| 0x805F0910 | `s_soundHeight` | `lbl_805F0910` | f | `src/Game/BASwitch.cpp` |
| 0x805F0930 | `s_defaultDistance` | `lbl_805F0930` | g | `src/Game/BDHologram.cpp` |
| 0x805F093C | `s_targetRadius` | `lbl_805F093C` | f | `src/Game/SuctionPillar.cpp` |
| 0x805F0940 | `s_maxHeight` | `lbl_805F0940` | f | `src/Game/SuctionPillar.cpp` |
| 0x805F0950 | `s_flag_805F0950` | `lbl_805F0950` | g | `src/Game/SystemSettings.cpp` |
| 0x805F097C | `s_effectRadius__11EggLastMech` | `lbl_805F097C__11EggLastMech` | g | `src/Game/EggLastMechAIState.cpp` |
| 0x805F0A14 | `s_awayRange__11EggLastMech` | `lbl_805F0A14__11EggLastMech` | g | `src/Game/EggLastMechCamera.cpp` |
| 0x805F0A84 | `s_soundHeight` | `lbl_805F0A84` | f | `src/Game/Researcher.cpp` |
| 0x805F0A88 | `s_soundRange` | `lbl_805F0A88` | f | `src/Game/Researcher.cpp` |
| 0x805F0ADC | `s_modelLength` | `lbl_805F0ADC` | f | `src/Game/DiablonPartsBeam.cpp` |
| 0x805F0AE0 | `s_maxLength` | `lbl_805F0AE0` | g | `src/Game/DiablonPartsBeam.cpp` |
| 0x805F0AFC | `s_modelRadius` | `lbl_805F0AFC` | g | `src/Game/DiablonPartsBomb.cpp` |
| 0x805F0B00 | `s_startRadius` | `lbl_805F0B00` | g | `src/Game/DiablonPartsBomb.cpp` |
| 0x805F0B14 | `s_unused` | `lbl_805F0B14` | f | `src/Game/BKTank.cpp` |
| 0x805F0B24 | `s_controller` | `lbl_805F0B24` | f | `src/Game/BKTank.cpp` |
| 0x805F0B59 | `s_fadeLocked` | `lbl_805F0B59` | g | `src/Game/PjsEventActionFade.cpp` |
| 0x805F0C04 | `s_swingSpeed` | `lbl_805F0C04` | g | `src/Game/EggLastMechSlotSwitch.cpp` |
| 0x805F0C39 | `s_enabled` | `lbl_805F0C39` | g | `src/Game/SavePointSelect.cpp` |
| 0x805F0C50 | `s_progressive` | `lbl_805F0C50` | g | `src/Game/ProgressiveModeCheck.cpp` |
| 0x805F0C58 | `s_skin` | `lbl_805F0C58` | f | `src/Game/VehicleColliMove.cpp` |
| 0x805F0C68 | `s_border` | `lbl_805F0C68` | g | `src/Game/EggLastMechArea.cpp` |
| 0x805F0CD4 | `s_near` | `lbl_805F0CD4` | g | `src/Game/VehicleArrow.cpp` |
| 0x805F0CD8 | `s_far` | `lbl_805F0CD8` | g | `src/Game/VehicleArrow.cpp` |
| 0x805F0CDC | `s_scale` | `lbl_805F0CDC` | f | `src/Game/VehicleArrow.cpp` |
| 0x805F0D30 | `s_gravity` | `lbl_805F0D30` | f | `src/Game/ThrowVacuumBomb.cpp` |
| 0x805F0D38 | `s_scale` | `lbl_805F0D38` | f | `src/Game/VacuumBomb.cpp` |
| 0x805F0D68 | `s_restartDistance` | `lbl_805F0D68` | g | `src/Game/GroundEffectTracker.cpp` |
| 0x805F0D6C | `s_restartAngle` | `lbl_805F0D6C` | g | `src/Game/GroundEffectTracker.cpp` |
| 0x805F0D74 | `s_txd` | `lbl_805F0D74` | g | `src/Game/ItemIconManagerTask.cpp` |
| 0x805F0D90 | `s_turnRate` | `lbl_805F0D90` | f | `src/Game/VehicleGun.cpp` |
| 0x805F0DA8 | `s_mouseInitialized` | `lbl_805F0DA8` | g | `src/Game/GamePeripheralTask.cpp` |
| 0x805F0DC0 | `s_fullDistance` | `lbl_805F0DC0` | g | `src/Game/VibrationManagerUnit.cpp` |
| 0x805F0DC4 | `s_noDistance` | `lbl_805F0DC4` | g | `src/Game/VibrationManagerUnit.cpp` |
| 0x805F0E38 | `s_pad` | `lbl_805F0E38` | g | `src/Game/PadButtons.cpp` |
| 0x805F0E3C | `s_buttons` | `lbl_805F0E3C` | g | `src/Game/PadButtons.cpp` |
| 0x805F0E44 | `s_task__24@unnamed@EffectKage_cpp@` | `lbl_805F0E44__24@unnamed@EffectKage_cpp@` | g | `src/Game/EffectKage.cpp` |
| 0x805F18F4 | `kSegmentBackX` | `lbl_805F18F4` | g | `src/Game/UnkPathManager_8001B494.cpp` |
| 0x805F18F8 | `kSegmentBackY` | `lbl_805F18F8` | g | `src/Game/UnkPathManager_8001B494.cpp` |
| 0x805F18FC | `kSegmentBackZ` | `lbl_805F18FC` | g | `src/Game/UnkPathManager_8001B494.cpp` |
| 0x805F19C8 | `kRotatedX` | `lbl_805F19C8` | g | `src/Game/RangeBase.cpp` |
| 0x805F19C9 | `kRotatedY` | `lbl_805F19C9` | g | `src/Game/RangeBase.cpp` |
| 0x805F19CA | `kRotatedZ` | `lbl_805F19CA` | g | `src/Game/RangeBase.cpp` |
| 0x805F1C70 | `s_foreground` | `lbl_805F1C70` | g | `src/Game/DebugListener.cpp` |
| 0x805F1C74 | `s_background` | `lbl_805F1C74` | g | `src/Game/DebugListener.cpp` |
| 0x805F1CA0 | `s_wideScale` | `lbl_805F1CA0` | g | `src/Game/TMessageDisp.cpp` |
| 0x805F1CA8 | `s_scale` | `lbl_805F1CA8` | f | `src/Game/TMessageDisp.cpp` |
| 0x805F1E40 | `s_sounds` | `lbl_805F1E40` | f | `src/Game/WeaponAntiAircraftRifle.cpp` |
| 0x805F1E48 | `s_itemSounds` | `lbl_805F1E48` | f | `src/Game/WeaponAntiAircraftRifle.cpp` |
| 0x805F1E60 | `s_itemSounds` | `lbl_805F1E60` | f | `src/Game/WeaponAntiTankMissile.cpp` |
| 0x805F1E78 | `s_sounds` | `lbl_805F1E78` | f | `src/Game/WeaponAutoRifle.cpp` |
| 0x805F1E80 | `s_itemSounds` | `lbl_805F1E80` | f | `src/Game/WeaponAutoRifle.cpp` |
| 0x805F1EB0 | `s_sounds` | `lbl_805F1EB0` | f | `src/Game/WeaponBazooka.cpp` |
| 0x805F1EB8 | `s_itemSounds` | `lbl_805F1EB8` | f | `src/Game/WeaponBazooka.cpp` |
| 0x805F1EC8 | `s_sounds` | `lbl_805F1EC8` | f | `src/Game/WeaponBigBarrel.cpp` |
| 0x805F1ED0 | `s_itemSounds` | `lbl_805F1ED0` | f | `src/Game/WeaponBigBarrel.cpp` |
| 0x805F1EE0 | `s_sounds` | `lbl_805F1EE0` | f | `src/Game/WeaponBlackBarrel.cpp` |
| 0x805F1EE8 | `s_itemSounds` | `lbl_805F1EE8` | f | `src/Game/WeaponBlackBarrel.cpp` |
| 0x805F1EF8 | `s_sounds` | `lbl_805F1EF8` | f | `src/Game/WeaponBlackSword.cpp` |
| 0x805F1F00 | `s_itemSounds` | `lbl_805F1F00` | f | `src/Game/WeaponBlackSword.cpp` |
| 0x805F1F70 | `s_sounds` | `lbl_805F1F70` | f | `src/Game/WeaponFlashShot.cpp` |
| 0x805F1F74 | `s_itemSounds` | `lbl_805F1F74` | f | `src/Game/WeaponFlashShot.cpp` |
| 0x805F1F90 | `s_sounds` | `lbl_805F1F90` | f | `src/Game/WeaponGrenade.cpp` |
| 0x805F1F94 | `s_itemSounds` | `lbl_805F1F94` | f | `src/Game/WeaponGrenade.cpp` |
| 0x805F1FB0 | `s_sounds` | `lbl_805F1FB0` | f | `src/Game/WeaponHandGun.cpp` |
| 0x805F1FB8 | `s_itemSounds` | `lbl_805F1FB8` | f | `src/Game/WeaponHandGun.cpp` |
| 0x805F1FE0 | `s_sounds` | `lbl_805F1FE0` | f | `src/Game/WeaponLightShot.cpp` |
| 0x805F1FE4 | `s_itemSounds` | `lbl_805F1FE4` | f | `src/Game/WeaponLightShot.cpp` |
| 0x805F2058 | `s_sounds` | `lbl_805F2058` | f | `src/Game/WeaponRingShot.cpp` |
| 0x805F205C | `s_itemSounds` | `lbl_805F205C` | f | `src/Game/WeaponRingShot.cpp` |
| 0x805F2070 | `s_itemSounds4` | `lbl_805F2070` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x805F2078 | `s_itemSounds8` | `lbl_805F2078` | g | `src/Game/WeaponRocketLauncher.cpp` |
| 0x805F2088 | `s_soundsSurvivalKnife` | `lbl_805F2088` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2090 | `s_itemSoundsSurvivalKnife` | `lbl_805F2090` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2098 | `s_soundsEggSpear` | `lbl_805F2098` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20A0 | `s_itemSoundsEggSpear` | `lbl_805F20A0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20A8 | `s_soundsStick0100` | `lbl_805F20A8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20B0 | `s_itemSoundsStick0100` | `lbl_805F20B0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20B8 | `s_soundsStick0200` | `lbl_805F20B8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20C0 | `s_itemSoundsStick0200` | `lbl_805F20C0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20C8 | `s_soundsStick0201` | `lbl_805F20C8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20D0 | `s_itemSoundsStick0201` | `lbl_805F20D0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20D8 | `s_soundsStick0202` | `lbl_805F20D8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20E0 | `s_itemSoundsStick0202` | `lbl_805F20E0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20E8 | `s_soundsStick0301` | `lbl_805F20E8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20F0 | `s_itemSoundsStick0301` | `lbl_805F20F0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F20F8 | `s_soundsStick0302` | `lbl_805F20F8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2100 | `s_itemSoundsStick0302` | `lbl_805F2100` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2108 | `s_soundsStick0400` | `lbl_805F2108` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2110 | `s_itemSoundsStick0400` | `lbl_805F2110` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2118 | `s_soundsStick0401` | `lbl_805F2118` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2120 | `s_itemSoundsStick0401` | `lbl_805F2120` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2128 | `s_soundsStick0402` | `lbl_805F2128` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2130 | `s_itemSoundsStick0402` | `lbl_805F2130` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2138 | `s_soundsStick0403` | `lbl_805F2138` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2140 | `s_itemSoundsStick0403` | `lbl_805F2140` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2148 | `s_soundsStick0404` | `lbl_805F2148` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2150 | `s_itemSoundsStick0404` | `lbl_805F2150` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2158 | `s_soundsStick0501` | `lbl_805F2158` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2160 | `s_itemSoundsStick0501` | `lbl_805F2160` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2168 | `s_soundsStick0502` | `lbl_805F2168` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2170 | `s_itemSoundsStick0502` | `lbl_805F2170` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2178 | `s_soundsStick0503` | `lbl_805F2178` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2180 | `s_itemSoundsStick0503` | `lbl_805F2180` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2188 | `s_soundsStick0504` | `lbl_805F2188` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2190 | `s_itemSoundsStick0504` | `lbl_805F2190` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2198 | `s_soundsStick0600` | `lbl_805F2198` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21A0 | `s_itemSoundsStick0600` | `lbl_805F21A0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21A8 | `s_soundsStick0601` | `lbl_805F21A8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21B0 | `s_itemSoundsStick0601` | `lbl_805F21B0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21B8 | `s_soundsStick0602` | `lbl_805F21B8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21C0 | `s_itemSoundsStick0602` | `lbl_805F21C0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21C8 | `s_soundsStick0603` | `lbl_805F21C8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21D0 | `s_itemSoundsStick0603` | `lbl_805F21D0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21D8 | `s_soundsStick0604` | `lbl_805F21D8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21E0 | `s_itemSoundsStick0604` | `lbl_805F21E0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21E8 | `s_soundsStick0700` | `lbl_805F21E8` | g | `src/Game/WeaponStick.cpp` |
| 0x805F21F0 | `s_itemSoundsStick0700` | `lbl_805F21F0` | g | `src/Game/WeaponStick.cpp` |
| 0x805F2230 | `s_sounds` | `lbl_805F2230` | f | `src/Game/WeaponSubMachineGun.cpp` |
| 0x805F2238 | `s_itemSounds` | `lbl_805F2238` | f | `src/Game/WeaponSubMachineGun.cpp` |
| 0x805F2250 | `s_sounds` | `lbl_805F2250` | f | `src/Game/WeaponTankCannon.cpp` |
| 0x805F2254 | `s_itemSounds` | `lbl_805F2254` | f | `src/Game/WeaponTankCannon.cpp` |
| 0x805F2278 | `s_sounds` | `lbl_805F2278` | f | `src/Game/WeaponVulcan.cpp` |
| 0x805F2280 | `s_itemSounds` | `lbl_805F2280` | f | `src/Game/WeaponVulcan.cpp` |
| 0x805F2A08 | `kNotWater` | `lbl_805F2A08` | g | `src/Game/PlayerCharaColliImpl.cpp` |
| 0x805F2A0C | `kWater` | `lbl_805F2A0C` | g | `src/Game/PlayerCharaColliImpl.cpp` |
| 0x805F2CB0 | `s_idleMotions__Q26Player6Shadow` | `lbl_805F2CB0__Q26Player6Shadow` | g | `src/Game/PlayerShadowMotion.cpp` |
| 0x805F2FBC | `s_reachedColor` | `lbl_805F2FBC` | g | `src/Game/folderStoryRoute.cpp` |
| 0x805F2FC0 | `s_unreachedColor` | `lbl_805F2FC0` | g | `src/Game/folderStoryRoute.cpp` |
| 0x805F2FC8 | `s_unplayedColor` | `lbl_805F2FC8` | g | `src/Game/folderStoryRoute.cpp` |
| 0x805F30D8 | `s_setMagic` | `lbl_805F30D8` | g | `src/Game/SetManagerTask.cpp` |
| 0x805F30F8 | `s_health` | `lbl_805F30F8` | g | `src/Game/FleetHolder.cpp` |
| 0x805F31F8 | `s_thunderSounds` | `lbl_805F31F8` | g | `src/Game/RainEffect.cpp` |
| 0x805F4160 | `s_chirps` | `lbl_805F4160` | g | `src/Game/ChaoHolder.cpp` |
| 0x805F4498 | `kHorrorModelCount` | `lbl_805F4498` | g | `src/Game/ThreatObjHolder.cpp` |
| 0x805F449C | `kCircusModelCount` | `lbl_805F449C` | g | `src/Game/ThreatObjHolder.cpp` |
| 0x805F4798 | `s_vineStand` | `lbl_805F4798` | g | `src/Game/Vine.cpp` |
| 0x805F47A0 | `s_vineAttack` | `lbl_805F47A0` | g | `src/Game/Vine.cpp` |
| 0x805F47A8 | `s_vineHit` | `lbl_805F47A8` | g | `src/Game/Vine.cpp` |
| 0x805F47B0 | `s_vineDie` | `lbl_805F47B0` | g | `src/Game/Vine.cpp` |
| 0x805F47B8 | `s_vineRevive` | `lbl_805F47B8` | g | `src/Game/Vine.cpp` |
| 0x805F47C0 | `s_vineTable` | `lbl_805F47C0` | g | `src/Game/Vine.cpp` |
| 0x805F47C8 | `s_seedDrop` | `lbl_805F47C8` | g | `src/Game/Vine.cpp` |
| 0x805F47D0 | `s_seedRevive` | `lbl_805F47D0` | g | `src/Game/Vine.cpp` |
| 0x805F47D8 | `s_seedTable` | `lbl_805F47D8` | g | `src/Game/Vine.cpp` |
| 0x805F4B38 | `s_categoryName` | `lbl_805F4B38` | g | `src/Game/GadgetParticle.cpp` |
| 0x805F4B3C | `s_effectIdName` | `lbl_805F4B3C` | g | `src/Game/GadgetParticle.cpp` |
| 0x805F4B40 | `s_flagsName` | `lbl_805F4B40` | g | `src/Game/GadgetParticle.cpp` |
| 0x805F4B44 | `s_attrIdName` | `lbl_805F4B44` | g | `src/Game/GadgetParticle.cpp` |
| 0x805F4B70 | `s_labelFormat` | `lbl_805F4B70` | g | `src/Game/GadgetSwitch.cpp` |
| 0x805F4B78 | `s_objParm` | `lbl_805F4B78` | g | `src/Game/GadgetSwitch.cpp` |
| 0x805F4B7C | `s_worldParm` | `lbl_805F4B7C` | g | `src/Game/GadgetSwitch.cpp` |
| 0x805F4C28 | `s_asobiTag` | `lbl_805F4C28` | g | `src/Game/PjsEventActionScene.cpp` |
| 0x805F4C30 | `s_txdExtension` | `lbl_805F4C30` | g | `src/Game/PjsEventActionScene.cpp` |
| 0x805F4C38 | `s_adbExtension` | `lbl_805F4C38` | g | `src/Game/PjsEventActionScene.cpp` |
| 0x805F5800 | `s_defaultSteps` | `lbl_805F5800` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x805F5808 | `s_defaultSequences` | `lbl_805F5808` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x805F5810 | `s_defaultSequenceTable` | `lbl_805F5810` | g | `src/Game/EnemyParamCommon.cpp` |
| 0x805F5920 | `s_sounds` | `lbl_805F5920` | f | `src/Game/VehicleAirSaucer.cpp` |
| 0x805F5928 | `kMaxPushRatio` | `lbl_805F5928` | g | `src/Game/VehicleAirSaucer.cpp` |
| 0x805F5940 | `kMaxDamage` | `lbl_805F5940` | g | `src/Game/VehicleAirSaucer.cpp` |
| 0x805F5990 | `kMaxDrift` | `lbl_805F5990` | g | `src/Game/VehicleAirSaucer.cpp` |
| 0x805F5E08 | `kChannelStarted` | `lbl_805F5E08` | g | `src/Game/AudioChannel.cpp` |
| 0x805F6498 | `g_discFileCount` | `lbl_805F6498` | g | `src/Game/DiscFileList.cpp`, `src/Game/GameSystem.cpp` |
| 0x805F64A0 | `s_sounds` | `lbl_805F64A0` | f | `src/Game/WeaponEggBazooka.cpp` |
| 0x805F64A8 | `s_itemSounds` | `lbl_805F64A8` | f | `src/Game/WeaponEggBazooka.cpp` |
| 0x805F64C0 | `s_sounds` | `lbl_805F64C0` | f | `src/Game/WeaponEggGun.cpp` |
| 0x805F64C8 | `s_itemSounds` | `lbl_805F64C8` | f | `src/Game/WeaponEggGun.cpp` |
| 0x805F6E68 | `s_sounds` | `lbl_805F6E68` | f | `src/Game/WeaponReflector.cpp` |
| 0x805F6E6C | `s_itemSounds` | `lbl_805F6E6C` | f | `src/Game/WeaponReflector.cpp` |
| 0x805F6E80 | `s_sounds` | `lbl_805F6E80` | f | `src/Game/WeaponSplitter.cpp` |
| 0x805F6E84 | `s_itemSounds` | `lbl_805F6E84` | f | `src/Game/WeaponSplitter.cpp` |
| 0x805F6E98 | `s_sounds` | `lbl_805F6E98` | f | `src/Game/WeaponVacuumPod.cpp` |
| 0x805F6E9C | `s_itemSounds` | `lbl_805F6E9C` | f | `src/Game/WeaponVacuumPod.cpp` |
| 0x805F7368 | `s_sounds` | `lbl_805F7368` | f | `src/Game/WeaponTorch.cpp` |
| 0x805F7558 | `kMaxLaunchers__8HeavyDog` | `lbl_805F7558__8HeavyDog` | g | `src/Game/HeavyDogCtrlUnit.cpp` |
| 0x805F77F8 | `s_pair00` | `lbl_805F77F8` | g | `src/Game/StageEventList.cpp` |
| 0x805F7800 | `s_pair01` | `lbl_805F7800` | g | `src/Game/StageEventList.cpp` |
| 0x805F7808 | `s_pair02` | `lbl_805F7808` | g | `src/Game/StageEventList.cpp` |
| 0x805F7810 | `s_pair03` | `lbl_805F7810` | g | `src/Game/StageEventList.cpp` |
| 0x805F7818 | `s_pair04` | `lbl_805F7818` | g | `src/Game/StageEventList.cpp` |
| 0x805F7820 | `s_pair05` | `lbl_805F7820` | g | `src/Game/StageEventList.cpp` |
| 0x805F7828 | `s_pair06` | `lbl_805F7828` | g | `src/Game/StageEventList.cpp` |
| 0x805F7830 | `s_pair07` | `lbl_805F7830` | g | `src/Game/StageEventList.cpp` |
| 0x805F7838 | `s_pair08` | `lbl_805F7838` | g | `src/Game/StageEventList.cpp` |
| 0x805F7840 | `s_pair09` | `lbl_805F7840` | g | `src/Game/StageEventList.cpp` |
| 0x805F7848 | `s_pair10` | `lbl_805F7848` | g | `src/Game/StageEventList.cpp` |
| 0x805F7850 | `s_pair11` | `lbl_805F7850` | g | `src/Game/StageEventList.cpp` |
| 0x805F7858 | `s_pair12` | `lbl_805F7858` | g | `src/Game/StageEventList.cpp` |
| 0x805F7860 | `s_pair13` | `lbl_805F7860` | g | `src/Game/StageEventList.cpp` |
| 0x805F7868 | `s_pair14` | `lbl_805F7868` | g | `src/Game/StageEventList.cpp` |
| 0x805F7870 | `s_pair15` | `lbl_805F7870` | g | `src/Game/StageEventList.cpp` |
| 0x805F7878 | `s_pair16` | `lbl_805F7878` | g | `src/Game/StageEventList.cpp` |
| 0x805F7880 | `s_pair17` | `lbl_805F7880` | g | `src/Game/StageEventList.cpp` |
| 0x805F7888 | `s_pair18` | `lbl_805F7888` | g | `src/Game/StageEventList.cpp` |
| 0x805F7890 | `s_pair19` | `lbl_805F7890` | g | `src/Game/StageEventList.cpp` |
| 0x805F7898 | `s_pair20` | `lbl_805F7898` | g | `src/Game/StageEventList.cpp` |
| 0x805F78A0 | `s_pair21` | `lbl_805F78A0` | g | `src/Game/StageEventList.cpp` |
| 0x805F78A8 | `s_pair22` | `lbl_805F78A8` | g | `src/Game/StageEventList.cpp` |
| 0x805F78B0 | `s_pair23` | `lbl_805F78B0` | g | `src/Game/StageEventList.cpp` |
| 0x805F78B8 | `s_pair24` | `lbl_805F78B8` | g | `src/Game/StageEventList.cpp` |
| 0x805F78C0 | `s_pair25` | `lbl_805F78C0` | g | `src/Game/StageEventList.cpp` |
| 0x805F78C8 | `s_pair26` | `lbl_805F78C8` | g | `src/Game/StageEventList.cpp` |
| 0x805F78D0 | `s_pair27` | `lbl_805F78D0` | g | `src/Game/StageEventList.cpp` |
| 0x805F78D8 | `s_pair28` | `lbl_805F78D8` | g | `src/Game/StageEventList.cpp` |
| 0x805F78E0 | `s_pair29` | `lbl_805F78E0` | g | `src/Game/StageEventList.cpp` |
| 0x805F78E8 | `s_pair30` | `lbl_805F78E8` | g | `src/Game/StageEventList.cpp` |
| 0x805F78F0 | `s_pair31` | `lbl_805F78F0` | g | `src/Game/StageEventList.cpp` |
| 0x805F78F8 | `s_pair32` | `lbl_805F78F8` | g | `src/Game/StageEventList.cpp` |
| 0x805F7900 | `s_pair33` | `lbl_805F7900` | g | `src/Game/StageEventList.cpp` |
| 0x805F7908 | `s_pair34` | `lbl_805F7908` | g | `src/Game/StageEventList.cpp` |
| 0x805F7910 | `s_pair35` | `lbl_805F7910` | g | `src/Game/StageEventList.cpp` |
| 0x805F7918 | `s_pair36` | `lbl_805F7918` | g | `src/Game/StageEventList.cpp` |
| 0x805F7920 | `s_pair37` | `lbl_805F7920` | g | `src/Game/StageEventList.cpp` |
| 0x805F7928 | `s_pair38` | `lbl_805F7928` | g | `src/Game/StageEventList.cpp` |
| 0x805F7930 | `s_pair39` | `lbl_805F7930` | g | `src/Game/StageEventList.cpp` |
| 0x805F7938 | `s_pair40` | `lbl_805F7938` | g | `src/Game/StageEventList.cpp` |
| 0x805F7940 | `s_pair41` | `lbl_805F7940` | g | `src/Game/StageEventList.cpp` |
| 0x805F7948 | `s_pair42` | `lbl_805F7948` | g | `src/Game/StageEventList.cpp` |
| 0x805F7950 | `s_pair43` | `lbl_805F7950` | g | `src/Game/StageEventList.cpp` |
| 0x805F7958 | `s_pair44` | `lbl_805F7958` | g | `src/Game/StageEventList.cpp` |
| 0x805F7960 | `s_pair45` | `lbl_805F7960` | g | `src/Game/StageEventList.cpp` |
| 0x805F7968 | `s_pair46` | `lbl_805F7968` | g | `src/Game/StageEventList.cpp` |
| 0x805F7970 | `s_pair47` | `lbl_805F7970` | g | `src/Game/StageEventList.cpp` |
| 0x805F7978 | `s_pair48` | `lbl_805F7978` | g | `src/Game/StageEventList.cpp` |
| 0x805F7980 | `s_pair49` | `lbl_805F7980` | g | `src/Game/StageEventList.cpp` |
| 0x805F7988 | `s_pair50` | `lbl_805F7988` | g | `src/Game/StageEventList.cpp` |
| 0x805F7990 | `s_pair51` | `lbl_805F7990` | g | `src/Game/StageEventList.cpp` |
| 0x805F7998 | `s_pair52` | `lbl_805F7998` | g | `src/Game/StageEventList.cpp` |
| 0x805F79A0 | `s_pair53` | `lbl_805F79A0` | g | `src/Game/StageEventList.cpp` |
| 0x805F79A8 | `s_pair54` | `lbl_805F79A8` | g | `src/Game/StageEventList.cpp` |
| 0x805F79B0 | `s_pair55` | `lbl_805F79B0` | g | `src/Game/StageEventList.cpp` |
| 0x805F79B8 | `s_pair56` | `lbl_805F79B8` | g | `src/Game/StageEventList.cpp` |
| 0x805F79C0 | `s_pair57` | `lbl_805F79C0` | g | `src/Game/StageEventList.cpp` |
| 0x805F79C8 | `s_pair58` | `lbl_805F79C8` | g | `src/Game/StageEventList.cpp` |
| 0x805F79D0 | `s_pair59` | `lbl_805F79D0` | g | `src/Game/StageEventList.cpp` |
| 0x805F79D8 | `s_pair60` | `lbl_805F79D8` | g | `src/Game/StageEventList.cpp` |
| 0x805F79E0 | `s_pair61` | `lbl_805F79E0` | g | `src/Game/StageEventList.cpp` |
| 0x805F79E8 | `s_pair62` | `lbl_805F79E8` | g | `src/Game/StageEventList.cpp` |
| 0x805F79F0 | `s_pair63` | `lbl_805F79F0` | g | `src/Game/StageEventList.cpp` |
| 0x805F79F8 | `s_pair64` | `lbl_805F79F8` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A00 | `s_pair65` | `lbl_805F7A00` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A08 | `s_pair66` | `lbl_805F7A08` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A10 | `s_pair67` | `lbl_805F7A10` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A18 | `s_pair68` | `lbl_805F7A18` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A20 | `s_pair69` | `lbl_805F7A20` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A28 | `s_pair70` | `lbl_805F7A28` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A30 | `s_pair71` | `lbl_805F7A30` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A38 | `s_pair72` | `lbl_805F7A38` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A40 | `s_pair73` | `lbl_805F7A40` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A48 | `s_pair74` | `lbl_805F7A48` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A50 | `s_pair75` | `lbl_805F7A50` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A58 | `s_pair76` | `lbl_805F7A58` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A60 | `s_pair77` | `lbl_805F7A60` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A68 | `s_pair78` | `lbl_805F7A68` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A70 | `s_pair79` | `lbl_805F7A70` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A78 | `s_pair80` | `lbl_805F7A78` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A80 | `s_pair81` | `lbl_805F7A80` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A88 | `s_pair82` | `lbl_805F7A88` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A90 | `s_pair83` | `lbl_805F7A90` | g | `src/Game/StageEventList.cpp` |
| 0x805F7A98 | `s_pair84` | `lbl_805F7A98` | g | `src/Game/StageEventList.cpp` |
| 0x805F7AA0 | `s_pair85` | `lbl_805F7AA0` | g | `src/Game/StageEventList.cpp` |
| 0x805F7EA8 | `s_layout0` | `lbl_805F7EA8` | g | `src/Game/ScreenViewport.cpp` |
| 0x805F7EB0 | `s_layout1` | `lbl_805F7EB0` | g | `src/Game/ScreenViewport.cpp` |
| 0x805F7EB8 | `s_layout2` | `lbl_805F7EB8` | g | `src/Game/ScreenViewport.cpp` |
| 0x805F7F20 | `s_wormItemSounds` | `lbl_805F7F20` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x805F7F28 | `s_wideItemSounds` | `lbl_805F7F28` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x805F7F30 | `s_bigItemSounds` | `lbl_805F7F30` | g | `src/Game/WeaponWormShooter.cpp` |
| 0x805F7F48 | `s_sounds` | `lbl_805F7F48` | f | `src/Game/WeaponSpecialHealCannon.cpp` |
| 0x805F7F4C | `s_itemSounds` | `lbl_805F7F4C` | f | `src/Game/WeaponSpecialHealCannon.cpp` |
| 0x805F7F60 | `s_sounds` | `lbl_805F7F60` | f | `src/Game/WeaponSpecialKatana.cpp` |
| 0x805F7F68 | `s_itemSounds` | `lbl_805F7F68` | f | `src/Game/WeaponSpecialKatana.cpp` |
| 0x805F7F88 | `s_sounds` | `lbl_805F7F88` | f | `src/Game/WeaponSpecialOmochaoGun.cpp` |
| 0x805F7F8C | `s_itemSounds` | `lbl_805F7F8C` | f | `src/Game/WeaponSpecialOmochaoGun.cpp` |
| 0x805F7FA0 | `s_sounds` | `lbl_805F7FA0` | f | `src/Game/WeaponSpecialSatelliteLaser.cpp` |
| 0x805F7FA8 | `s_itemSounds` | `lbl_805F7FA8` | f | `src/Game/WeaponSpecialSatelliteLaser.cpp` |
| 0x805F7FB8 | `s_sounds` | `lbl_805F7FB8` | f | `src/Game/WeaponSpecialShadowRifle.cpp` |
| 0x805F7FBC | `s_itemSounds` | `lbl_805F7FBC` | f | `src/Game/WeaponSpecialShadowRifle.cpp` |
| 0x805F7FD0 | `s_sounds` | `lbl_805F7FD0` | f | `src/Game/WeaponSpecialVacuumEgg.cpp` |
| 0x805F7FD8 | `s_itemSounds` | `lbl_805F7FD8` | f | `src/Game/WeaponSpecialVacuumEgg.cpp` |
| 0x805F81E8 | `kAlterEgoCount__13BlackDoomData` | `lbl_805F81E8__13BlackDoomData` | g | `src/Game/BlackDoom.cpp`, `src/Game/BlackDoomCtrlUnitAlterEgo.cpp` |
| 0x805F8420 | `s_rollSounds` | `lbl_805F8420` | g | `src/Game/EggPierrot.cpp` |
| 0x805F842C | `s_voices` | `lbl_805F842C` | g | `src/Game/EggPierrot.cpp` |
| 0x805F85D8 | `s_makerCode` | `lbl_805F85D8` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x805F85DC | `s_gameCodeJapan` | `lbl_805F85DC` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x805F85E0 | `s_gameCodeAmerica` | `lbl_805F85E0` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x805F85E4 | `s_gameCodeEurope` | `lbl_805F85E4` | g | `src/Game/MemoryCardCtrl.cpp` |
| 0x805F89C8 | `s_voiceValues` | `lbl_805F89C8` | g | `src/Game/AdvOption.cpp` |
| 0x805F89D0 | `s_vibrationValues` | `lbl_805F89D0` | g | `src/Game/AdvOption.cpp` |
| 0x805F89D8 | `s_loadValues` | `lbl_805F89D8` | g | `src/Game/AdvOption.cpp` |
| 0x805F8F30 | `s_shoulderMotions__Q34Boss7Diablon5Parts` | `lbl_805F8F30__Q34Boss7Diablon5Parts` | g | `src/Game/DiablonPartsShoulder.cpp` |
| 0x805F8F60 | `kMaxCharge` | `lbl_805F8F60` | f | `src/Game/Diablon.cpp` |
| 0x805F8F90 | `s_vectorTable` | `lbl_805F8F90` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8F98 | `s_amyTable` | `lbl_805F8F98` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FA0 | `s_beeTable` | `lbl_805F8FA0` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FA8 | `s_doomsEyeTable` | `lbl_805F8FA8` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FB0 | `s_eggMonitorTable` | `lbl_805F8FB0` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FB8 | `s_espioTable` | `lbl_805F8FB8` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FC0 | `s_knucklesTable` | `lbl_805F8FC0` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FC8 | `s_mariaTable` | `lbl_805F8FC8` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FD0 | `s_omegaTable` | `lbl_805F8FD0` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FD8 | `s_rougeTable` | `lbl_805F8FD8` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FE0 | `s_sonicTable` | `lbl_805F8FE0` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FE8 | `s_tailsTable` | `lbl_805F8FE8` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F8FF0 | `s_shadowTable` | `lbl_805F8FF0` | g | `src/Game/PlayerShadowSound.cpp` |
| 0x805F93B4 | `kMaxCharge` | `lbl_805F93B4` | f | `src/Game/WeaponChaosSpear.cpp` |
| 0x805F93C0 | `s_sounds` | `lbl_805F93C0` | f | `src/Game/WeaponDarkHammer.cpp` |
| 0x805F93C8 | `s_itemSounds` | `lbl_805F93C8` | f | `src/Game/WeaponDarkHammer.cpp` |
| 0x805F93E0 | `s_sounds` | `lbl_805F93E0` | f | `src/Game/WeaponHeavyShot.cpp` |
| 0x805F93E4 | `s_itemSounds` | `lbl_805F93E4` | f | `src/Game/WeaponHeavyShot.cpp` |
| 0x805F9558 | `s_ids5a` | `lbl_805F9558` | g | `src/Game/EnemyHint.cpp` |
| 0x805F9560 | `s_ids5b` | `lbl_805F9560` | g | `src/Game/EnemyHint.cpp` |
| 0x805F9568 | `s_ids7a` | `lbl_805F9568` | g | `src/Game/EnemyHint.cpp` |
| 0x805F9570 | `s_ids7b` | `lbl_805F9570` | g | `src/Game/EnemyHint.cpp` |
| 0x805F9578 | `s_ids8a` | `lbl_805F9578` | g | `src/Game/EnemyHint.cpp` |
| 0x805F9580 | `s_ids8b` | `lbl_805F9580` | g | `src/Game/EnemyHint.cpp` |
| 0x805F9588 | `s_ids12a` | `lbl_805F9588` | g | `src/Game/EnemyHint.cpp` |
| 0x805F9590 | `s_ids12b` | `lbl_805F9590` | g | `src/Game/EnemyHint.cpp` |
| 0x805F9598 | `s_ids13a` | `lbl_805F9598` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95A0 | `s_ids13b` | `lbl_805F95A0` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95A8 | `s_ids16a` | `lbl_805F95A8` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95B0 | `s_ids16b` | `lbl_805F95B0` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95B8 | `s_ids18a` | `lbl_805F95B8` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95C0 | `s_ids18b` | `lbl_805F95C0` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95C8 | `s_ids21a` | `lbl_805F95C8` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95D0 | `s_ids21b` | `lbl_805F95D0` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95D8 | `s_ids22a` | `lbl_805F95D8` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95E0 | `s_ids22b` | `lbl_805F95E0` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95E8 | `s_ids4` | `lbl_805F95E8` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95EC | `s_ids3` | `lbl_805F95EC` | g | `src/Game/EnemyHint.cpp` |
| 0x805F95F0 | `s_ids2` | `lbl_805F95F0` | g | `src/Game/EnemyHint.cpp` |
| 0x805F99B8 | `s_lineMasks__11EggLastMech` | `lbl_805F99B8__11EggLastMech` | g | `src/Game/EggLastMechSlot.cpp` |
| 0x805F9A10 | `s_localCruiseAccel` | `lbl_805F9A10` | g | `src/Game/GunLift.cpp` |
| 0x805F9A14 | `s_localCruiseSpeed` | `lbl_805F9A14` | g | `src/Game/GunLift.cpp` |
| 0x805F9A18 | `s_localAccel` | `lbl_805F9A18` | g | `src/Game/GunLift.cpp` |
| 0x805F9A1C | `s_localMaxSpeed` | `lbl_805F9A1C` | g | `src/Game/GunLift.cpp` |
| 0x805F9A20 | `s_expressCruiseAccel` | `lbl_805F9A20` | g | `src/Game/GunLift.cpp` |
| 0x805F9A24 | `s_expressCruiseSpeed` | `lbl_805F9A24` | g | `src/Game/GunLift.cpp` |
| 0x805F9A28 | `s_expressAccel` | `lbl_805F9A28` | g | `src/Game/GunLift.cpp` |
| 0x805F9A2C | `s_expressMaxSpeed` | `lbl_805F9A2C` | g | `src/Game/GunLift.cpp` |
| 0x805F9E50 | `s_movieDirectory` | `lbl_805F9E50` | g | `src/Game/StageSequenceMovieTest.cpp` |
| 0x805F9E54 | `s_movieExtension` | `lbl_805F9E54` | g | `src/Game/StageSequenceMovieTest.cpp` |
| 0x805F9E5C | `s_statusFormat` | `lbl_805F9E5C` | g | `src/Game/StageSequenceMovieTest.cpp` |
| 0x805FA218 | `s_white` | `lbl_805FA218` | f | `src/Game/AdvStaffRollFont.cpp` |
| 0x805FA290 | `s_white` | `lbl_805FA290` | f | `src/Game/AdvStaffRollText.cpp` |
| 0x805FA294 | `s_yellow` | `lbl_805FA294` | f | `src/Game/AdvStaffRollText.cpp` |
| 0x805FA2A0 | `s_movieFile` | `lbl_805FA2A0` | g | `src/Game/AdvLogo.cpp` |
| 0x805FA370 | `kPadCount__9Vibration` | `lbl_805FA370__9Vibration` | g | `include/Game/VibrationManagerUnit.h`, `src/Game/VibrationManagerTask.cpp`, `src/Game/VibrationRequest.cpp` |

### Deferred (need a ruling or a per-class edit)

These invented names cannot go back to one placeholder by a whole-word rename, so the script leaves them.
Each row is one identifier; the placeholder is per address (`fn_<address>` / `lbl_<address>`).

| Reason | Symbols |
|---|---:|
| one name for several symbols (virtual overrides, overloads, same name in several classes or units) | 6337 |
| vf_0x.. slot name shared by every override of that slot | 557 |
| identifier also used in library code | 460 |
| identifier is also a class/namespace name in symbols.txt | 272 |
| identifier also names an inline function with local statics | 145 |
| file-static name also appears in headers | 5 |
| several symbols of this name in one unit | 3 |
| plain lower-case word used in 2 files | 1 |

| Identifier | Symbols | Addresses (placeholder = fn_/lbl_ + address) | Reason | Files |
|---|---:|---|---|---|
| `Tick` | 604 | 800122A0, 80036B0C, 8003AAC0, 80043824, 80043ED0, 80044D54 +598 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AdvBase.h`, `include/Game/AdvStaffRoll.h`, `include/Game/BKTankController.h` +401 more |
| `Update` | 280 | 80008E2C, 800095B4, 800099B8, 80027AB4, 80027DC4, 800282AC +274 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectArranger.h`, `include/Effect/System/EffectElement.h`, `include/Effect/System/EffectGlobalParam.h` +282 more |
| `s_taskName` | 272 | 805E34E8, 805E3718, 805E3748, 805E3810, 805E3858, 805E385C +266 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BKTankController.h`, `include/Game/BkLarva.h`, `include/Game/BkSoldier.h` +272 more |
| `Instantiate` | 247 | 8005C1B0, 8005C6A4, 8005CAC4, 8005D21C, 8005D4A4, 8005D71C +241 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkLarva.h`, `include/Game/BkSoldier.h`, `include/Game/BkWingLarge.h` +254 more |
| `_1` | 235 | 805EE218, 805EE240, 805EE250, 805EE268, 805EE290, 805EE2C0 +229 | identifier also used in library code: include/boost/bind/placeholders.hpp | `include/boost/bind/placeholders.hpp`, `src/Game/ArkCannon.cpp`, `src/Game/ArkLaser.cpp` +234 more |
| `ReloadPlacement` | 166 | 800CBCAC, 800D2574, 800D4320, 800D4F8C, 800D5C18, 800D7CBC +160 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkLarva.h`, `include/Game/CommandCollision.h`, `include/Game/ElecPanel.h` +166 more |
| `Behave` | 160 | 800CBD2C, 800D2600, 800D43A4, 800D4FE4, 800D5CC0, 800D7D98 +154 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkLarva.h`, `include/Game/CommandCollision.h`, `include/Game/ElecPanel.h` +163 more |
| `Enter` | 142 | 80076938, 8007A9BC, 8007B304, 8007C334, 8007CD40, 8007D500 +136 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggLastMech.h`, `include/Game/EnemyAI.h`, `include/Game/EnemyAIState.h` +68 more |
| `Create` | 123 | 80008D4C, 800092D4, 80009894, 80047848, 8004913C, 800593E8 +117 | identifier also names an inline function with local statics (Create__Q39Sonicteam6System45CreateStatic<Q36Effe | `include/Game/BkWingLarge.h`, `include/Game/CameraModeFixEye.h`, `include/Game/CameraModeFixEye2.h` +157 more |
| `Exit` | 101 | 8017DBCC, 8017DEB8, 8017E230, 8017EEA0, 8017EFBC, 8017F1DC +95 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggLastMech.h`, `include/Game/EnemyAI.h`, `include/Game/EnemyAIState.h` +23 more |
| `RebuildTransform` | 91 | 800D224C, 800D3A44, 800D4D58, 800DC9D0, 800DD9C4, 800DFC64 +85 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ElecPanel.h`, `include/Game/ElecSecurityCode.h`, `src/Game/ArkLaser.cpp` +90 more |
| `Draw` | 87 | 800273E4, 80061FAC, 800B86E4, 800B9B2C, 800BBF9C, 800BCFA4 +81 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectArranger.h`, `include/Effect/System/EffectElement.h`, `include/Effect/System/EffectGlobalParam.h` +91 more |
| `OnAttack` | 85 | 800785F8, 80085344, 80095C24, 800CCB48, 800CE5E4, 800CF83C +79 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggLastMechSlotSwitch.h`, `include/Game/ElecPanel.h`, `include/Game/ElecSecurityCode.h` +79 more |
| `SetOwner` | 85 | 800C14A4, 8017EC44, 8017ECFC, 8017ED6C, 80180724, 80180794 +79 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EnemyAI.h`, `include/Game/EnemyAIState.h`, `include/Game/EnemyFlyer.h` +24 more |
| `ReadPlacement` | 79 | 800CBC38, 800CCE5C, 800D22B8, 800D3B2C, 800DCA50, 800DDAAC +73 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkLarva.h`, `include/Game/CommandCollision.h`, `include/Game/ElecPanel.h` +79 more |
| `OnCommand` | 71 | 80072080, 800AF53C, 800E6AF0, 800E9D74, 800EBD54, 800EEAF8 +65 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BKTankController.h`, `include/Game/BirdBase.h`, `include/Game/BkLarva.h` +75 more |
| `Load` | 66 | 800149F4, 8006B090, 8006C150, 80070C88, 800711D4, 800B0420 +60 | identifier is also a class/namespace name in symbols.txt | `include/Game/AirBoltModel.h`, `include/Game/AirWingModel.h`, `include/Game/CharacterFiles.h` +103 more |
| `Release` | 66 | 800149D4, 8003AB08, 80042B10, 80045D0C, 80056004, 800685F4 +60 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AdvCsdEffect.h`, `include/Game/BirdBase.h`, `include/Game/CharacterFiles.h` +86 more |
| `LoadFromOwner` | 62 | 800D4F00, 800D5B30, 800D7C48, 800D9108, 800E477C, 800E5BB8 +56 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Balloon.cpp`, `src/Game/BalloonGenerator.cpp`, `src/Game/BlockChange.cpp` +61 more |
| `OnHit` | 60 | 800536D8, 800545C8, 80055D8C, 80056F98, 8005946C, 800784A4 +54 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `include/Game/BkLarva.h`, `include/Game/BlackBullCtrlUnits.h` +56 more |
| `vf_0x0C` | 58 | 8005BBEC, 8006D20C, 8006D8C4, 8006F8DC, 80076AC8, 800798E8 +52 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BossSonicTarget.h`, `include/Game/CharInfo.h`, `include/Game/CsdRCPtr.h` +94 more |
| `s_name` | 55 | 804EE598, 804EE838, 804EE9A8, 804FA158, 80505A40, 805E4020 +49 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BossSonic.cpp`, `src/Game/BossSonicControlAI.cpp`, `src/Game/BossSonicControlRestart.cpp` +52 more |
| `Reject` | 54 | 80072EE4, 80073050, 80073320, 80099658, 80099898, 80099A50 +48 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharCommand.h`, `include/Game/GadgetCharCommands.h`, `include/Game/Npc.h` +17 more |
| `Reset` | 51 | 80028C9C, 800296FC, 8002DFB0, 80030E04, 80034C18, 8003D9B0 +45 | identifier also used in library code: src/dolphin/os/OSReset.c | `include/Game/BkLarva.h`, `include/Game/BkWingLarge.h`, `include/Game/BkWingSmall.h` +143 more |
| `vf_0x18` | 50 | 80008D48, 8006D14C, 80072420, 800735D0, 80076660, 80076CFC +44 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CameraModeGeneral.h`, `include/Game/CameraModeUser.h`, `include/Game/CharInfo.h` +78 more |
| `vf_0x14` | 47 | 80008DA4, 8000932C, 800098E4, 8006CA78, 8006D204, 8006D50C +41 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CameraModeFixEye.h`, `include/Game/CameraModeFixEye2.h`, `include/Game/CameraModeFixLook.h` +89 more |
| `OnColliDetect` | 46 | 800CF85C, 800D2210, 800DFBAC, 800E6E7C, 800F22BC, 800F3508 +40 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CommandCollision.h`, `include/Game/ElecPanel.h`, `src/Game/BAGunShip.cpp` +45 more |
| `Show` | 46 | 8005CF64, 8005DD34, 80063FFC, 800674C4, 8006C354, 80070C64 +40 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectElement.h`, `include/Game/EnemyHint.h`, `include/Game/Mission.h` +75 more |
| `Leave` | 45 | 80076740, 8007A958, 8007AF58, 8007BF78, 8007CCDC, 8007D454 +39 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/LightColliState.h`, `include/Game/PlayerBehavior.h`, `include/Game/PlayerControl.h` +48 more |
| `Set` | 45 | 80028B0C, 80039D0C, 8003DD94, 8003EDA0, 8003F4BC, 8003F6F8 +39 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BKTankController.h`, `include/Game/BitTable.h`, `include/Game/BossDesireManager.h` +163 more |
| `vf_0x10` | 43 | 8006CB7C, 8006D208, 8006D8C0, 8006F8D8, 80072E68, 8009A224 +37 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharCommand.h`, `include/Game/CsdRCPtr.h`, `include/Game/Enemy.h` +102 more |
| `Hide` | 41 | 8005CF38, 8005DCE4, 8006407C, 80067474, 8006C2E8, 80070C40 +35 | identifier is also a class/namespace name in symbols.txt | `include/Effect/System/EffectElement.h`, `include/Game/NpcHand.h`, `include/Game/NpcMotion.h` +63 more |
| `Init` | 41 | 800946BC, 800B73E0, 800EDB38, 800EFEF4, 800F8278, 800FB2FC +35 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossCtrlUnit.h`, `include/Game/BossDesireManager.h`, `include/Game/BossRootTask.h` +65 more |
| `vf_0x20` | 37 | 8000ABA4, 80037418, 8005CEF8, 8006C098, 800735E0, 80076314 +31 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BkWingLarge.h`, `include/Game/CameraAdjust.h`, `include/Game/CharInfo.h` +54 more |
| `GetName` | 36 | 80072ED8, 80073048, 80073318, 8009CCE4, 8015D708, 8017EDDC +30 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharCommand.h`, `include/Game/EnemyAIState.h`, `include/Game/GadgetCommand.h` +9 more |
| `Initialize` | 36 | 80028878, 80059438, 8005C26C, 8005CA04, 8005CB80, 8005D2B0 +30 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectSystem.h`, `include/Game/CsdLib.h`, `include/Game/CsdScene.h` +49 more |
| `s_effects` | 36 | 804ACA34, 804ACB00, 804ACC04, 804ACCD0, 804ACDC8, 804ACF28 +30 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggLastMechEffects.cpp`, `src/Game/EnergyCore.cpp`, `src/Game/GroundEffectTracker.cpp` +33 more |
| `Start` | 34 | 80045868, 80077F64, 800A3AA4, 800A6D4C, 800E63E8, 8010B348 +28 | identifier is also a class/namespace name in symbols.txt | `include/Game/CameraAdjust.h`, `include/Game/Diablon.h`, `include/Game/EggLastMech.h` +53 more |
| `Finalize` | 33 | 80028834, 80052BAC, 80056E94, 80059434, 8005C234, 8005C9CC +27 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectSystem.h`, `include/Game/GameSystem.h`, `include/Game/StageSequence.h` +39 more |
| `vf_0x30` | 32 | 800146C8, 8002D844, 80030394, 80034584, 80035A3C, 80035E0C +26 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/FlyingObject.h`, `include/Game/IAudio.h`, `include/Game/Mission.h` +55 more |
| `Clear` | 31 | 80039CD8, 8005A790, 80060840, 80070E58, 80078678, 80078C2C +25 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AttackIgnoreList.h`, `include/Game/BKTankController.h`, `include/Game/BitTable.h` +139 more |
| `SetTransform` | 30 | 8005C588, 8005C920, 8005CDD8, 8005CFF0, 8005DDD0, 8005E130 +24 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponBase.h`, `include/Game/WeaponCannonBase.h`, `include/Game/WeaponVacuumBase.h` +32 more |
| `Begin` | 27 | 801C9CF0, 801E8878, 801FCB4C, 802050A0, 802D4CC0, 802D579C +21 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossDesire.h`, `include/Game/BossSonic.h`, `include/Game/CsdLib.h` +36 more |
| `HitCharacter` | 27 | 800D3488, 800F3070, 800F48A8, 800F5FAC, 800FFB70, 80100CBC +21 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Cage.cpp`, `src/Game/CaptureCage.cpp`, `src/Game/Catapult.cpp` +24 more |
| `s_fileName` | 27 | 805E5470, 805E56C8, 805E5B40, 805E6000, 805E613C, 805E61B0 +21 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BAGunShip.cpp`, `src/Game/BAMine.cpp`, `src/Game/BAShield.cpp` +24 more |
| `CreateItem` | 25 | 8005C170, 8005C664, 8005CA84, 8005D1DC, 8005D464, 8005D6DC +19 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponAntiAircraftRifle.cpp`, `src/Game/WeaponAntiTankMissile.cpp`, `src/Game/WeaponAutoRifle.cpp` +22 more |
| `Fire` | 25 | 8005C478, 8005CD18, 8005E7C4, 8005EE6C, 8005F69C, 800649A8 +19 | identifier is also a class/namespace name in symbols.txt | `include/Game/BulletChaosSpear.h`, `include/Game/EggLastMech.h`, `include/Game/EggMecaCtrlUnit.h` +35 more |
| `Move` | 25 | 80056048, 80059F5C, 8006E654, 8007B9AC, 8007D164, 8008156C +19 | identifier is also a class/namespace name in symbols.txt | `include/Effect/System/EffectParticle.h`, `include/Effect/System/EffectRay.h`, `include/Game/BkLarva.h` +31 more |
| `vf_0x38` | 25 | 8002CE84, 8002F94C, 80033C90, 80035654, 80035E1C, 80037358 +19 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColli.h`, `include/Game/FlyingObject.h`, `include/Game/IAudio.h` +50 more |
| `UpdateMatrix` | 24 | 800CCCF8, 800CF874, 800D6324, 800D8F90, 800DB218, 8010C594 +18 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PathObject.h`, `src/Game/BKTank.cpp`, `src/Game/BKTankController.cpp` +23 more |
| `s_instance` | 24 | 805EE020, 805EE120, 805EE1FC, 805EE210, 805EE2E8, 805EE2FC +18 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BulletManager.h`, `include/Game/FogTable.h`, `include/Game/NowLoading.h` +30 more |
| `OnAttackEnd` | 23 | 80053270, 800544F8, 80055D00, 80056F10, 8005943C, 80125F18 +17 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `include/Game/EggLastMech.h`, `include/Game/ElecSecurityCode.h` +23 more |
| `s_motions` | 23 | 804AD874, 804AE794, 804AEA2C, 804B38A4, 804CC7D0, 804CD594 +17 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AirBoltModel.cpp`, `src/Game/AirWingModel.cpp`, `src/Game/BkLarva.cpp` +20 more |
| `End` | 22 | 80054D44, 800A519C, 800C4650, 801792D8, 80179CB4, 8017AF84 +16 | identifier is also a class/namespace name in symbols.txt | `include/Game/AttackIgnoreList.h`, `include/Game/CsdLib.h`, `include/Game/CsdPlatformRW.h` +42 more |
| `vf_0x28` | 22 | 8005CEB0, 800735F0, 80076D1C, 80078B4C, 800AAD3C, 800AB7BC +16 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BossSonicTarget.h`, `include/Game/CharInfo.h`, `include/Game/CharaColli.h` +45 more |
| `OnDamage` | 21 | 8023357C, 80240A68, 802422EC, 80242440, 8024279C, 8024C0A8 +15 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BlackBullCtrlUnits.h`, `include/Game/BlackDoomCtrlUnit.h`, `include/Game/BossCtrlUnit.h` +18 more |
| `OnSwitch` | 21 | 80008DA8, 80009330, 8000996C, 800A6DD4, 801C0B3C, 801C0CF8 +15 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossCtrlUnit.h`, `include/Game/CameraModeFixEye.h`, `include/Game/CameraModeFixEye2.h` +34 more |
| `Run` | 21 | 80043D34, 80045658, 8006C8F0, 800831D8, 800B4804, 80177D88 +15 | identifier also used in library code: src/dolphin/os/OSExec.c | `include/Game/NowLoading.h`, `include/Game/StageManager.h`, `include/Game/Thread.h` +23 more |
| `Setup` | 21 | 8004F22C, 800EA4CC, 800EC498, 801A7D90, 801AEF50, 801B25CC +15 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Diablon.h`, `include/Game/TVehicleBase.h`, `src/Game/AdvBattleMode.cpp` +20 more |
| `vf_0x24` | 21 | 80028F5C, 8005CED4, 8006C0A0, 800735E8, 80076D14, 80078B44 +15 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharInfo.h`, `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h` +44 more |
| `vf_0x34` | 21 | 80014640, 8002D71C, 8002FABC, 80034514, 800359EC, 80035E14 +15 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +44 more |
| `OnMotion` | 20 | 8007ACA8, 8007BA24, 800816F0, 80084108, 8008BEE4, 8008CCF4 +14 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BlackBullCtrlUnits.h`, `include/Game/BossCtrlUnit.h`, `include/Game/DevilDoomCtrlUnit.h` +17 more |
| `s_range` | 20 | 805EE21C, 805EE460, 805EFCE4, 805EFD00, 805EFD08, 805EFD10 +14 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BossSonic.cpp`, `src/Game/BulletCannon.cpp`, `src/Game/BulletChaosSpear.cpp` +18 more |
| `LoadFiles` | 19 | 80013C30, 8006A298, 80171378, 8017BA5C, 8018C79C, 8018FCBC +13 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkSoldier.h`, `include/Game/BkWingLarge.h`, `include/Game/BkWingSmall.h` +27 more |
| `StopEffect` | 19 | 80052E00, 80055C18, 80057078, 80059D3C, 8007D080, 80080628 +13 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWorm.h`, `src/Game/BkWorm.cpp`, `src/Game/BkWormAI.cpp` +18 more |
| `UpdateModel` | 19 | 800E9A44, 800EBB60, 80114B40, 80115E9C, 80117930, 8011F4CC +13 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TVehicleCarMove.h`, `src/Game/Coaster.cpp`, `src/Game/Cream.cpp` +17 more |
| `UpdatePosition` | 19 | 800D63C4, 800DB2B8, 801064C4, 8010A05C, 8011C044, 80124834 +13 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggMecaCtrlUnit.h`, `src/Game/BAGunShip.cpp`, `src/Game/BAMine.cpp` +17 more |
| `end` | 19 | 8001C6C8, 80058DB4, 800C1A64, 800C1DFC, 8015250C, 80152554 +13 | identifier also used in library code: include/CRI/c3.h, src/CRI/adx_encd.c, src/CRI/adx_fs.c | `include/CRI/c3.h`, `include/Game/CharaColliGeneral.h`, `include/Game/CsdScene.h` +218 more |
| `PlayFireEffect` | 18 | 8005C2B8, 8005C72C, 8005CBCC, 8005E6A4, 8005ED14, 8005F57C +12 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EmbeddedWeapon.cpp`, `src/Game/WeaponAntiAircraftRifle.cpp`, `src/Game/WeaponAntiTankMissile.cpp` +14 more |
| `Unload` | 18 | 800139C0, 80069EC8, 800B0358, 800B442C, 800B5DA4, 8017409C +12 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharacterFiles.h`, `include/Game/ResourceOneFile.h`, `include/Game/ResourceOneFileReq.h` +24 more |
| `s_params` | 18 | 804AC3F0, 804B0558, 8051D880, 8051DA28, 8052012C, 8053BAF0 +12 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdbManager.cpp`, `src/Game/BlackBull0210.cpp`, `src/Game/BlackBull0412.cpp` +15 more |
| `vf_0x1C` | 18 | 800375AC, 8005CF14, 8006C094, 800735D8, 80076D04, 80078B34 +12 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharInfo.h`, `include/Game/CharaColli.h`, `include/Game/CsdRCPtr.h` +37 more |
| `vf_0x2C` | 18 | 8005C0DC, 8005C65C, 8005D1D4, 8005D45C, 80064B3C, 80068EC8 +12 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharInfo.h`, `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h` +30 more |
| `Add` | 17 | 8004D52C, 80058B80, 80058FB8, 8006FAC0, 800DDB8C, 8013CCDC +11 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BulletManager.h`, `include/Game/CsdProject.h`, `include/Game/TrigerCounter.h` +26 more |
| `FireAt` | 17 | 8005C33C, 8005CC94, 8005E740, 8005EDE8, 8005F618, 80064924 +11 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponBase.h`, `src/Game/EmbeddedWeapon.cpp`, `src/Game/PlayerShadowWeaponGun.cpp` +16 more |
| `SetState` | 17 | 80064178, 800E0C3C, 8014353C, 801440FC, 8020EF88, 80222798 +11 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdModelBase.h`, `src/Game/AdvBattleMode.cpp`, `src/Game/AdvOption.cpp` +19 more |
| `begin` | 17 | 8001C774, 80058E60, 800C1B10, 800C1EEC, 8015262C, 80152668 +11 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/list, src/PowerP | `include/Game/CharaColliGeneral.h`, `include/Game/CsdScene.h`, `include/Game/ElecSecurityCode.h` +79 more |
| `vfDisp_0x10` | 17 | 8017CAD0, 8017CC7C, 8018DA50, 801900B0, 801918C4, 80192BAC +11 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +30 more |
| `Break` | 16 | 800D6234, 800D9E8C, 800DA900, 800DC490, 800E43A4, 800F13D0 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ElecSecurityCode.h`, `src/Game/BAGunShip.cpp`, `src/Game/BKTank.cpp` +13 more |
| `Execute` | 16 | 8017458C, 802043AC, 80204794, 80204950, 80204B20, 8020523C +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/StageAction.h`, `src/Game/ContinueAction.cpp`, `src/Game/DeadAction.cpp` +14 more |
| `GetId` | 16 | 80310034, 8031263C, 80312644, 8031264C, 80312654, 8031265C +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Diablon.h`, `include/Game/EggLastMech.h`, `include/Game/Mission.h` +5 more |
| `OnUpdate` | 16 | 800A6DB4, 800D802C, 800D8248, 800D9540, 8016AA98, 8016ECF8 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossCtrlUnit.h`, `include/Game/CsdScene.h`, `include/Game/EggLastMech.h` +18 more |
| `SetPlacement` | 16 | 800E9A24, 800EBAF4, 800EDB34, 800EEEDC, 801083B4, 8010C628 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `include/Game/BirdModelBase.h`, `include/Game/GadgetPickup.h` +21 more |
| `Skip` | 16 | 802CE0F4, 802CF918, 802CFA90, 802CFFFC, 802D0478, 802D0668 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/StageSequence.h`, `src/Game/StageSequenceBase.cpp`, `src/Game/StageSequenceManager.cpp` +8 more |
| `StartEffect` | 16 | 80052F54, 80055C98, 800570F8, 80059DB8, 8007D0FC, 800806D0 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWorm.h`, `include/Game/VacuumObject.h`, `src/Game/BkWorm.cpp` +19 more |
| `Stop` | 16 | 80077BC8, 8013A298, 80166EE8, 801D4110, 801D7128, 80208D84 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectElement.h`, `include/Game/BirdModelBase.h`, `include/Game/EggLastMech.h` +76 more |
| `vfPara_0x48` | 16 | 8017C86C, 8017E14C, 80183F5C, 8018D8B4, 80190278, 801916F4 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +36 more |
| `vfPara_0x5C` | 16 | 8017C760, 8018D7B8, 8018F9DC, 801901E4, 80191684, 80192B60 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +29 more |
| `vfSet_0x1C` | 16 | 8017C5F0, 8018E5B0, 80190364, 801917B4, 80191E1C, 80193FC4 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +28 more |
| `vfSet_0x20` | 16 | 8017D40C, 8018E264, 80190314, 80191764, 80191DD8, 80193F74 +10 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +28 more |
| `DropFiles` | 15 | 8017BA34, 8018C774, 8018FC94, 801912E4, 80191D50, 80193A78 +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkSoldier.h`, `include/Game/BkWingLarge.h`, `include/Game/BkWingSmall.h` +20 more |
| `Exec` | 15 | 8042222C, 804222A8, 80422B18, 80422B74, 80422CF4, 80422D78 +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectCommandExec.h`, `src/Game/EffectArranger.cpp`, `src/Game/EffectCommandExec.cpp` +5 more |
| `Get` | 15 | 80028AE8, 80039CA0, 80045C7C, 80045CCC, 80054DA0, 800A82C8 +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AttackIgnoreList.h`, `include/Game/BitTable.h`, `include/Game/BossSonic.h` +69 more |
| `GetModeId` | 15 | 80008D40, 800092CC, 80009610, 801C0AE0, 801C0C9C, 801C0FE0 +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraModeFixEye.h`, `include/Game/CameraModeFixEye2.h`, `include/Game/CameraModeFixLook.h` +27 more |
| `GetType` | 15 | 800898C8, 8016AA9C, 8016AF38, 8016ECF0, 801CF750, 801CFB28 +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraAdjust.h`, `include/Game/CharaColli.h`, `include/Game/CsdLib.h` +23 more |
| `vfAI_0x3C` | 15 | 8017E7A4, 801803BC, 80181430, 8018221C, 801834D8, 80184560 +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +27 more |
| `vfDisp_0x44` | 15 | 8017C934, 8018D8E0, 80190280, 801916FC, 8019283C, 8019577C +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +27 more |
| `vfPara_0x4C` | 15 | 8017C824, 8017EE98, 8018D848, 8018F9BC, 8019024C, 801916C8 +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +38 more |
| `vfPara_0x54` | 15 | 8017C7F0, 8018019C, 8018D80C, 8018F9CC, 801901F4, 80191694 +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +30 more |
| `vfPara_0x58` | 15 | 8017C79C, 8017FA78, 8018D7CC, 8018F9D4, 801901EC, 8019168C +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +33 more |
| `vfSet_0x2C` | 15 | 8017D788, 8017D790, 8018F9F4, 80191028, 80191C00, 8019330C +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkNinja.cpp`, `src/Game/BkSoldier.cpp` +5 more |
| `vfStat_0x38` | 15 | 8017C210, 8018E0C4, 8018F8C4, 80192FC8, 801938F8, 80193EF0 +9 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +27 more |
| `StartMotion` | 14 | 8006C894, 800B3D40, 80160C90, 801ECFC8, 801FDA20, 8020DA1C +8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp`, `src/Game/NpcAmyMotion.cpp` +12 more |
| `s_nodes` | 14 | 804AE9F4, 804B37FC, 804D2A04, 804EC100, 804EE074, 804EEC9C +8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonPartsBody.cpp`, `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp` +11 more |
| `vfDisp_0x64` | 14 | 8017D2E4, 8018E008, 801903F4, 801919C0, 80192E5C, 80194528 +8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +27 more |
| `vfPara_0x50` | 14 | 8017C81C, 8018D840, 8018F9C4, 80190220, 8019169C, 80193E44 +8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkGiant.h`, `include/Game/BkNinja.h`, `include/Game/BkSoldier.h` +25 more |
| `vfPara_0x60` | 14 | 8017C71C, 80180C58, 8018D7A4, 8018F9E4, 801901CC, 8019167C +8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkGiant.h`, `include/Game/BkNinja.h`, `include/Game/BkSoldier.h` +26 more |
| `vfStat_0xB8` | 14 | 8017D4CC, 8018E640, 801904A4, 80191A58, 80193030, 801946C4 +8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +28 more |
| `WaitForPlayer` | 13 | 8006C7B8, 800B3CA4, 801ECEEC, 801FD944, 8020D940, 80212024 +7 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcDoomsEyeMotion.cpp` +10 more |
| `vfDisp_0x08` | 13 | 8017CCE8, 8018DCF0, 80194494, 80195A80, 80197BB0, 8019B3A0 +7 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +24 more |
| `vfStat_0x70` | 13 | 8017BDB4, 8018D468, 8018F920, 80192F14, 801946DC, 8019734C +7 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +22 more |
| `s_cached` | 12 | 805EE090, 805EE09C, 805EE14C, 805EE154, 805EE19C, 805EEB94 +6 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PooledList.h`, `include/Game/TrigerCounter.h`, `include/Game/UnkHandleTable.h` +11 more |
| `s_steps` | 12 | 8051FAD4, 8053DD3C, 805427F4, 8054431C, 805448C4, 80544AE4 +6 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcDoomsEyeMotion.cpp` +9 more |
| `vfDisp_0x40` | 12 | 8017C8CC, 8018D9B8, 80195894, 80197940, 8019B408, 801A0AB0 +6 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +21 more |
| `vfStat_0xA0` | 12 | 8017D108, 8018CFEC, 8018F944, 80192DB8, 801945D0, 80195CF4 +6 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkGiant.h`, `include/Game/BkNinja.h`, `include/Game/BkSoldier.h` +20 more |
| `vf_0x3C` | 12 | 8002B830, 8002F89C, 80032CB8, 800355FC, 80035E24, 8005C0D4 +6 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/FlyingObject.h`, `include/Game/IAudio.h`, `include/Game/RangeBase.h` +27 more |
| `Call` | 11 | 80017954, 8004E3C4, 80094C94, 80098F8C, 800AA344, 800B2784 +5 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossCtrlUnit.h`, `include/Game/PathData.h`, `include/Game/PlayerMotionEvent.h` +14 more |
| `HasEnded` | 11 | 800E4008, 801320CC, 80138BDC, 8013D944, 80146A84, 8015A898 +5 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggLastMech.h`, `include/Game/Gadget.h`, `include/Game/MotionSequenceModule.h` +17 more |
| `PushCommand` | 11 | 800799D0, 800AB3CC, 800AB58C, 8015D0E0, 8019FF24, 801B6B2C +5 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossRootTask.h`, `include/Game/CharInfo.h`, `include/Game/Diablon.h` +111 more |
| `SelectRunMotion` | 11 | 8006C658, 800B38C8, 8020D7E0, 80211EF4, 80213328, 80214688 +5 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcEspioMotion.cpp` +8 more |
| `SetupModel` | 11 | 800F6BE0, 800F9CC8, 800FD010, 8012CE24, 80147EC8, 801ACB94 +5 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ArkCannon.cpp`, `src/Game/BombServer.cpp`, `src/Game/BombingWall.cpp` +8 more |
| `UpdateEffect` | 11 | 80052BC4, 80055B88, 80056FE8, 80059C80, 80104210, 80110AAC +5 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletChaosSpear.cpp`, `src/Game/BulletGun.cpp` +8 more |
| `s_runMotions` | 11 | 804AEB80, 804B3C60, 804EE1C4, 804EEDD8, 804EF154, 804EF464 +5 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcEspioMotion.cpp` +8 more |
| `vfAI_0x38` | 11 | 8017E91C, 80183530, 801859FC, 80186498, 80188218, 8019D4D8 +5 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +20 more |
| `vfPara_0x6C` | 11 | 80193EA4, 80195760, 80197838, 8019B4E8, 801A6270, 8028749C +5 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +19 more |
| `vf_0x48` | 11 | 8002DA18, 800308A8, 800346A0, 8003498C, 80035B7C, 80035DF8 +5 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/IAudio.h`, `include/Game/Player.h`, `include/Game/RangeBase.h` +25 more |
| `Apply` | 10 | 801120DC, 801FBF00, 80272BFC, 802916CC, 802B81CC, 802D3ADC +4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossCtrlUnit.h`, `include/Game/BossSonic.h`, `include/Game/CameraScreen.h` +13 more |
| `CopyFrom` | 10 | 80040088, 80364678, 803674B8, 803675B4, 803676E8, 80367A9C +4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `include/Game/CsdScene.h`, `src/Game/GiHPGaugeEnemy.cpp` +3 more |
| `Finish` | 10 | 800A5C74, 80177E04, 801C4150, 80209D0C, 8027E0D8, 8029B5B4 +4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EffBelt.h`, `include/Game/StageManager.h`, `src/Game/AdvFolder.cpp` +9 more |
| `GetRotation` | 10 | 80029378, 8002DC88, 80030ADC, 80034AD4, 80035D84, 8017C684 +4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `include/Game/Enemy.h`, `include/Game/RangeBase.h` +43 more |
| `GetSize` | 10 | 800145A4, 8001461C, 8002B394, 8002F404, 80032688, 800352D8 +4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectPool.h`, `include/Game/RangeBase.h`, `include/Game/RangeBox.h` +22 more |
| `IsSet` | 10 | 80017988, 80060544, 800785C4, 80094D14, 8009904C, 800AA370 +4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PathData.h`, `include/Game/PlayerMotionEvent.h`, `include/Game/WeaponBullet.h` +11 more |
| `OnHitEnd` | 10 | 800D6170, 800DA6B4, 8022C4F0, 8023E084, 8026DBB4, 8028C00C +4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EnemyAttack.h`, `src/Game/ArkLaser.cpp`, `src/Game/BKTank.cpp` +8 more |
| `Remove` | 10 | 8004D3FC, 80058B5C, 80058F70, 800DD8A8, 80179CE0, 8020BF9C +4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectManager.h`, `include/Game/BulletManager.h`, `include/Game/PlayerBarrier.h` +16 more |
| `WaitForLanding` | 10 | 8006C3C0, 800B2A84, 8020D650, 80211D64, 80213198, 802144F8 +4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcEspioMotion.cpp`, `src/Game/NpcKnucklesMotion.cpp` +7 more |
| `s_radius` | 10 | 805EE298, 805EF8E8, 805EF908, 805EFC74, 805F0220, 805F0288 +4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Balloon.cpp`, `src/Game/BulletRing.cpp`, `src/Game/CameraModeGeneral.cpp` +8 more |
| `s_runSteps` | 10 | 8051FAF8, 80544340, 805448E8, 80544B08, 80544D28, 80544F48 +4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcEspioMotion.cpp` +7 more |
| `vf_0x40` | 10 | 8005C0D8, 800735F8, 80077180, 80190F8C, 801AEA6C, 801B1EB4 +4 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BirdBase.h`, `include/Game/FlyingObject.h`, `include/Game/IAudio.h` +17 more |
| `Attach` | 9 | 800ACF34, 800B0DE4, 801B4620, 8028C010, 80328344, 8034F948 +3 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `include/Game/CsdRCPtr.h`, `include/Game/PjsEventActionScene.h` +10 more |
| `FinishWithPlayer` | 9 | 8006C49C, 8020D72C, 80211E40, 80213274, 802145D4, 80215938 +3 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcEspioMotion.cpp`, `src/Game/NpcKnucklesMotion.cpp` +6 more |
| `GetSeat` | 9 | 8007E28C, 800E99C0, 800EBA90, 801AF1E0, 801B2EE0, 801B657C +3 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TVehicleBase.h`, `include/Game/TVehicleCar.h`, `src/Game/BkNinja.cpp` +12 more |
| `IsDone` | 9 | 800EF008, 800F7800, 800FA884, 800FDB18, 801084A8, 8013D37C +3 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/GadgetPickup.h`, `include/Game/StageAction.h`, `src/Game/Bomb.cpp` +11 more |
| `OnGetOff` | 9 | 800E908C, 800EB188, 801ADEA8, 801B1464, 801B6254, 801B91F0 +3 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `include/Game/TVehicleBase.h`, `include/Game/TVehicleCar.h` +12 more |
| `OnGetOn` | 9 | 800E941C, 800EB504, 801AE200, 801B14A0, 801B62C4, 801B922C +3 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `include/Game/TVehicleBase.h`, `include/Game/TVehicleCar.h` +10 more |
| `SetMatrix` | 9 | 8002B608, 8002F664, 8003291C, 800354A0, 80035DEC, 80064410 +3 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectElement.h`, `include/Game/RangeBase.h`, `include/Game/RangeBox.h` +27 more |
| `UpdateCollider` | 9 | 800545CC, 800594B8, 800D4E84, 8013A3C0, 801DD38C, 80269064 +3 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannonBomb.cpp`, `src/Game/BulletRing.cpp`, `src/Game/CityGadget.cpp` +6 more |
| `push_back` | 9 | 8001D800, 80058FE0, 800C37FC, 8015711C, 801EFDF4, 801FAD90 +3 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/iterator, src/Po | `include/Game/CharaColliGeneral.h`, `include/Game/CsdProject.h`, `include/Game/ElecSecurityCode.h` +67 more |
| `s_finishSteps` | 9 | 8051FB40, 80544364, 8054490C, 80544B2C, 80544D4C, 80544F6C +3 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcEspioMotion.cpp`, `src/Game/NpcKnucklesMotion.cpp` +6 more |
| `s_hands` | 9 | 804AE9E4, 804EEC7C, 804EEFBC, 804EF64C, 804EF9AC, 804F001C +3 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp`, `src/Game/NpcEspioMotion.cpp` +6 more |
| `s_landSteps` | 9 | 8051FB64, 80544388, 80544930, 80544B50, 80544D70, 80544F90 +3 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcEspioMotion.cpp`, `src/Game/NpcKnucklesMotion.cpp` +6 more |
| `vfAI_0x44` | 9 | 80180384, 801813C8, 801821E4, 80184528, 80186318, 80187EFC +3 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkWingLarge.h`, `include/Game/BkWingSmall.h` +17 more |
| `vfAI_0x48` | 9 | 8017E520, 801856B8, 80186234, 8019D1C8, 8028E960, 8028F9CC +3 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkNinja.h` +16 more |
| `GetCautionState` | 8 | 8017F0AC, 80180D7C, 80181A08, 801842D0, 8018699C, 8019A4D8 +2 | identifier also names an inline function with local statics (GetCautionState__11EnemyBaseAIFv, GetCautionState | `include/Game/EnemyAI.h`, `include/Game/EnemyWalkerAI.h`, `src/Game/BkChaosAI.cpp` +8 more |
| `GetPosition` | 8 | 8017C690, 801C7D3C, 801E2C4C, 801E73EC, 8020C18C, 80238880 +2 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `include/Game/Enemy.h`, `include/Game/LineTarget.h` +62 more |
| `OnLoaded` | 8 | 8016A108, 80171B54, 80173FA8, 8020312C, 80203A5C, 80341CD4 +2 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AdvStaffRoll.h`, `include/Game/FogTable.h`, `include/Game/PjsEventActionScene.h` +8 more |
| `SetOffset` | 8 | 80029530, 8002DDAC, 80030C00, 80034B38, 80035DDC, 80037360 +2 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AdvStaffRoll.h`, `include/Game/CameraModeFixLookChar.h`, `include/Game/CharaColli.h` +23 more |
| `SetScale` | 8 | 8002B40C, 8002F428, 800326AC, 80035314, 80035DE4, 800C13EC +2 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +25 more |
| `SetupAttack` | 8 | 800549DC, 8005985C, 800EA1D8, 800EC1A4, 80125A30, 801DD710 +2 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannonBomb.cpp`, `src/Game/BulletLaser.cpp`, `src/Game/BulletRing.cpp` +5 more |
| `Shoot` | 8 | 8014591C, 8014F8B4, 80192608, 802216A8, 802254A8, 80225994 +2 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWorm.h`, `src/Game/BAGunShip.cpp`, `src/Game/BkWorm.cpp` +6 more |
| `destroy` | 8 | 80119798, 801198B4, 801198BC, 801199D8, 80152F0C, 80153028 +2 | identifier also used in library code: include/CRI/c4.h, include/CRI/c6.h, include/CRI/c8.h | `include/CRI/c4.h`, `include/CRI/c6.h`, `include/CRI/c8.h` +29 more |
| `size_ref` | 8 | 801530B8, 80153474, 801A2F64, 801A3118, 801A33F0, 801A35A8 +2 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map, src/PowerPC | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h`, `src/Game/ElecBar.cpp` +4 more |
| `vf_0x238` | 8 | 8017C5CC, 801815A8, 80181F30, 80183ACC, 80184620, 8018D6E4 +2 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BkSoldier.h`, `include/Game/BkWingLarge.h`, `include/Game/BkWingSmall.h` +17 more |
| `vf_0x23C` | 8 | 8017C5A8, 8018141C, 80183AC4, 8018D694, 80191278, 80193A0C +2 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BkSoldier.h`, `include/Game/BkWingLarge.h`, `include/Game/BkWingSmall.h` +18 more |
| `vf_0x4C` | 8 | 8002D978, 80030808, 80034600, 80035A8C, 80035E00, 80073604 +2 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/IAudio.h`, `include/Game/Player.h`, `include/Game/RangeBase.h` +20 more |
| `vf_0x50` | 8 | 80079770, 800E8880, 800EA93C, 801AC8E4, 801B624C, 801F1F60 +2 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/IAudio.h`, `include/Game/Player.h`, `include/Game/TVehicleBase.h` +14 more |
| `vf_0x54` | 8 | 800C145C, 800C3504, 800E8888, 800EA944, 801B6244, 801F1FF4 +2 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BirdBase.h`, `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h` +15 more |
| `CreateMode` | 7 | 802337A4, 80243E88, 8024F448, 80251820, 80283AB0, 802A7D68 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BlackBull0210CtrlUnit.h`, `include/Game/BlackBull0412CtrlUnit.h`, `include/Game/BlackDoomCtrlUnit.h` +12 more |
| `Fall` | 7 | 80091640, 800B3538, 800D8B78, 801A7A5C, 80292B54, 8029C648 +1 | identifier is also a class/namespace name in symbols.txt | `include/Game/EggShadowAndroid.h`, `src/Game/DevilDoomCtrlUnitPsychoObject.cpp`, `src/Game/EggShadowAndroid.cpp` +7 more |
| `GetMotion` | 7 | 80014718, 80014790, 8006ADA8, 8006AE20, 802CDE74, 802DA7F4 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Diablon.h`, `include/Game/EggLastMech.h`, `include/Game/Resource.h` +11 more |
| `HasFunction` | 7 | 80060564, 80094D34, 8009906C, 800AA390, 800B27D0, 80220F84 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerMotionEvent.h`, `include/Game/WeaponBullet.h`, `src/Game/PlayerCharaColliMove.cpp` +3 more |
| `IsEnabled` | 7 | 80231CE8, 8026B7E4, 8026D608, 802813F0, 80291514, 802A5AC0 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BlackBull0210CtrlUnit.h`, `include/Game/BlackBull0412CtrlUnit.h`, `include/Game/BlackDoomCtrlUnit.h` +17 more |
| `LoadPlacement` | 7 | 80228184, 80228B34, 8022A100, 8022B040, 8022BDCC, 8022CBC8 +1 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CloseWall.cpp`, `src/Game/DefenseWall.cpp`, `src/Game/GrindGadget.cpp` +4 more |
| `OnEnd` | 7 | 801B5034, 80233578, 802A137C, 802A2110, 802A35D8, 8036FA18 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossCtrlUnit.h`, `include/Game/CsdScene.h`, `include/Game/EggMecaCtrlUnit.h` +7 more |
| `OnSetGrabPosition` | 7 | 800EEAB0, 800F7248, 800FA330, 800FD644, 801080B0, 8020B3C4 +1 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Bomb.cpp`, `src/Game/ContainerHard.cpp`, `src/Game/ContainerNormal.cpp` +4 more |
| `ParseCommands` | 7 | 80421834, 80426700, 80427970, 804281D4, 804293B4, 80429B48 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectArranger.h`, `include/Effect/System/EffectObject.h`, `include/Effect/System/EffectParticle.h` +7 more |
| `Poll` | 7 | 8004AE38, 8004B378, 8004B794, 8004BBAC, 8004BFC8, 8004C3E0 +1 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/MemoryCardCtrl.cpp`, `src/Game/TOneFileAsync.cpp` |
| `Push` | 7 | 801AF7B8, 801C6A98, 802CA9F8, 802DE7A4, 802DF1FC, 80354750 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `include/Game/FlashbackQueue.h`, `include/Game/PooledList.h` +10 more |
| `Render` | 7 | 801D01B4, 802E1CCC, 802E2080, 802E2300, 802E2590, 802E2838 +1 | identifier is also a class/namespace name in symbols.txt | `include/Game/CameraRender.h`, `include/Game/CsdScene.h`, `include/Game/DebugDisp.h` +52 more |
| `Save` | 7 | 8016B170, 802BD7DC, 802C4198, 802C8034, 802EBDF0, 802ED468 +1 | identifier is also a class/namespace name in symbols.txt | `include/Game/Mission.h`, `include/Game/MissionManager.h`, `include/Game/MissionMessage.h` +14 more |
| `SetSize` | 7 | 8002B2FC, 8002F3D0, 80032654, 8003528C, 80035DE8, 800374D0 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/RangeBase.h`, `include/Game/RangeBox.h` +49 more |
| `Spawn` | 7 | 800EDA3C, 801070CC, 801072C4, 8013AF30, 8013EDCC, 8021DDB8 +1 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BalloonGenerator.cpp`, `src/Game/Bomb.cpp`, `src/Game/BombServer.cpp` +5 more |
| `UpdateFlight` | 7 | 800EE814, 800F6F60, 800FA048, 800FD35C, 80107F10, 80278380 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp`, `src/Game/Bomb.cpp` +5 more |
| `s_sceneNames` | 7 | 804FE67C, 804FEB5C, 804FFB48, 80510E44, 805EDA6C, 805F8B18 +1 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvCsdEffect.cpp`, `src/Game/AdvLogo.cpp`, `src/Game/AdvOption.cpp` +4 more |
| `vfAI_0x58` | 7 | 801812CC, 80183474, 80183F64, 801861D4, 80188134, 8019CCB4 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkWingLarge.h`, `include/Game/BkWorm.h` +11 more |
| `vfDisp_0x50` | 7 | 801812C8, 8018D414, 80190070, 80191884, 801A056C, 802889E0 +1 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkGiant.h`, `include/Game/BkNinja.h`, `include/Game/BkSoldier.h` +13 more |
| `vf_0x5C` | 7 | 800C089C, 800C33FC, 801AC910, 801AF644, 801B6234, 801B8784 +1 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +12 more |
| `vf_0x60` | 7 | 80035E08, 800C11B8, 800C2E04, 801ADEA0, 801B622C, 801F20F0 +1 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BirdBase.h`, `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h` +14 more |
| `vf_0x7C` | 7 | 800C13A0, 800C31AC, 800C39EC, 801ADD10, 801B1364, 801B6208 +1 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BirdBase.h`, `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h` +16 more |
| `AddTo` | 6 | 800B01C0, 800B0A1C, 800B0E74, 800B5C0C, 800B6040, 800B62F8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerShadowMotionEye.h`, `src/Game/PlayerShadowMotion.cpp`, `src/Game/PlayerShadowMotionEye.cpp` +1 more |
| `Assign` | 6 | 8003CC48, 8003DFE8, 8003E548, 80041610, 80042A90, 802902A4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraTargetInfo.h`, `include/Game/CsdProject.h`, `include/Game/CsdRCPtr.h` +7 more |
| `CreateModel` | 6 | 801AFF80, 801B2D7C, 801B90C0, 802CC734, 8032CFFC, 8032D3D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TVehicleCar.h`, `src/Game/NpcBeeFeather.cpp`, `src/Game/NpcTailsTail.cpp` +4 more |
| `Find` | 6 | 800ACADC, 8016C3D8, 801720D8, 801726A0, 801B467C, 802E0980 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/MissionManager.h`, `include/Game/PjsEventActionScene.h`, `src/Game/MissionTable.cpp` +7 more |
| `Free` | 6 | 800287CC, 8003CB64, 80050E64, 8005A6CC, 801C282C, 8040AD68 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectElement.h`, `include/Effect/System/EffectPool.h`, `include/Effect/System/EffectSystem.h` +15 more |
| `GetAttackState` | 6 | 8018022C, 80180F1C, 801820B8, 801829B0, 80184468, 80187E50 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BkSoldierAI.cpp`, `src/Game/BkWingLargeAI.cpp`, `src/Game/BkWingSmallAI.cpp` +3 more |
| `GetMatrix` | 6 | 8002A674, 800314FC, 80031EE4, 80238000, 8031EA84, 8035F81C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdLib.h`, `include/Game/RangeBox.h`, `include/Game/RangeCapsule.h` +12 more |
| `GetTarget` | 6 | 800B67DC, 8016ACF0, 8016B238, 80206B2C, 802EB648, 80319918 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/CountMission.cpp` +9 more |
| `LetGo` | 6 | 8020BEF4, 80225FC8, 80239A34, 80277648, 802F7494, 8031387C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdRCPtr.h`, `include/Game/WeaponVacuumBase.h`, `src/Game/Coaster.cpp` +9 more |
| `LoadFile` | 6 | 801D875C, 8035F3DC, 80361854, 803618A4, 80361998, 803619C8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdFileSystem.h`, `include/Game/CsdProject.h`, `include/Game/SoundManager.h` +6 more |
| `OnAction` | 6 | 802D5F20, 802D7224, 802D7C28, 8031D544, 8031E600, 803225FC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Diablon.h`, `src/Game/DiablonPartsBase.cpp`, `src/Game/DiablonPartsBeam.cpp` +4 more |
| `OnAttackHit` | 6 | 80125F1C, 801BB554, 802CAB54, 802FBA28, 8031C83C, 8031DB90 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `include/Game/EggLastMech.h`, `src/Game/BirdBase.cpp` +5 more |
| `OnAttacked` | 6 | 8018A41C, 801A93B0, 801B4F04, 8028AF14, 802B1320, 802FB8DC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkLarva.h`, `include/Game/EggLastMech.h`, `include/Game/Enemy.h` +6 more |
| `OnHitTarget` | 6 | 80053010, 80055DD8, 80057164, 80059E10, 80220B0C, 802F1ED8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletChaosSpear.cpp`, `src/Game/BulletGun.cpp` +3 more |
| `OnLanded` | 6 | 800D7F88, 800D8008, 800D8124, 800D9544, 800D9548, 800DA818 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `OnRead` | 6 | 8004B104, 8004B650, 8004BA68, 8004BE84, 8004C29C, 8004C68C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/TOneFileAsync.cpp` |
| `OnReset` | 6 | 800D823C, 800D9104, 8016AAA4, 8016AF48, 802C8CD8, 802EB6B4 | identifier also used in library code: src/dolphin/card/CARDBios.c, src/dolphin/os/OSAlarm.c, src/dolphin/os/OS | `include/Game/Mission.h`, `include/Game/TimerMission.h`, `src/Game/CountMission.cpp` +7 more |
| `PlaySound` | 6 | 8012564C, 8014348C, 80144104, 802DBA38, 802FB618, 80305CE4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggLastMech.h`, `include/Game/PlayerSoundBase.h`, `src/Game/AdvBattleMode.cpp` +13 more |
| `Reload` | 6 | 800CCEB4, 800CEC68, 800D64BC, 800DB4AC, 800E1050, 802DD3F8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CityLaser.cpp`, `src/Game/ElecFootingRotate.cpp`, `src/Game/FleetHolder.cpp` +2 more |
| `SetCharInfo` | 6 | 800C0834, 800C1684, 800C18DC, 800C384C, 802DBFC8, 803333A4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +47 more |
| `SetParam` | 6 | 8042D9A0, 8042D9CC, 80430444, 804304B0, 80431F6C, 80431FA0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/EffectGlareRW3.cpp`, `src/Game/EffectLensFlareRW3.cpp` +2 more |
| `SetRotation` | 6 | 800C086C, 800C1688, 800C1914, 800C3850, 8020C530, 8033460C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +25 more |
| `SetupCollision` | 6 | 800D880C, 80102BE4, 8011D104, 80207CC4, 8033C804, 8033D0E8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Fan.cpp`, `src/Game/PoleHolder.cpp`, `src/Game/SetCollision.cpp` +3 more |
| `SwingHeld` | 6 | 8005DC50, 800673E0, 8006796C, 8023ECA0, 80275FDC, 802F1454 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponStickBase.h`, `src/Game/EnemyWeapon.cpp`, `src/Game/PlayerShadowWeaponStick.cpp` +6 more |
| `SwingReleased` | 6 | 8005DC08, 80067398, 80067948, 8023EC58, 80275F94, 802F140C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponStickBase.h`, `src/Game/EnemyWeapon.cpp`, `src/Game/PlayerShadowWeaponStick.cpp` +6 more |
| `Teardown` | 6 | 802D3774, 802D51CC, 802E6254, 802E685C, 802E6E64, 8031B9B0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonBehaviorBeam.cpp`, `src/Game/DiablonBehaviorBomb.cpp`, `src/Game/DiablonBehaviorEvent.cpp` +3 more |
| `UpdateCarried` | 6 | 800EEA30, 800F71C8, 800FA2B0, 800FD5C4, 80108050, 802785E8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Bomb.cpp`, `src/Game/ContainerHard.cpp`, `src/Game/ContainerNormal.cpp` +3 more |
| `UpdateMotion` | 6 | 8014EEE8, 801BC484, 80221E84, 8022C840, 80267278, 802BF6E4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BlackDoomCtrlUnit.h`, `src/Game/BlackDoomCtrlUnitAlterEgo.cpp`, `src/Game/ElecRollHexa.cpp` +4 more |
| `remove` | 6 | 80058F98, 801EF920, 802B1E78, 80365458, 803655D0, 803659AC | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/list, src/dolphi | `include/Game/CsdScene.h`, `include/Game/LightColliState.h`, `src/Game/BkChaos.cpp` +7 more |
| `s_black` | 6 | 805EF148, 805EFF84, 805F1B58, 805F68F0, 805FA1E8, 805FA448 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvStaffRoll.cpp`, `src/Game/DeadAction.cpp`, `src/Game/ElecAccessPanel.cpp` +4 more |
| `s_speed` | 6 | 805EE220, 805EE254, 805EE26C, 805EE294, 805EFE6C, 805F07BC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletChaosSpear.cpp`, `src/Game/BulletGun.cpp` +3 more |
| `vfDisp_0x4C` | 6 | 801834D4, 80192A88, 801958FC, 801A05EC, 80288A20, 802AFE18 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkGiant.h`, `include/Game/BkWorm.h` +12 more |
| `vfPara_0x64` | 6 | 8017C714, 8018D79C, 8018F9EC, 8019766C, 8019B4D8, 80288C38 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkGiant.h`, `include/Game/BkSoldier.h`, `include/Game/EggPawn.h` +8 more |
| `vfPara_0x68` | 6 | 8018FBD8, 8019B4E0, 801A6290, 80287ECC, 8029CB44, 802AD708 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/BkWingLarge.h`, `include/Game/EggShadowAndroid.h` +8 more |
| `vf_0x244` | 6 | 8017C494, 80183AD4, 80190178, 80191678, 80193ED8, 80195DDC | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BkWingLarge.h`, `include/Game/BkWingSmall.h`, `include/Game/EggPawn.h` +13 more |
| `vf_0x248` | 6 | 8017C48C, 80183A58, 80190124, 80191674, 80193EC0, 80195468 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BkWingLarge.h`, `include/Game/BkWingSmall.h`, `include/Game/EggPawn.h` +12 more |
| `vf_0x64` | 6 | 800C1044, 800C2B18, 801ADE7C, 801B6224, 801F20A4, 802CB59C | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/BirdBase.h`, `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h` +12 more |
| `vf_0x68` | 6 | 800C0ECC, 800C2818, 801ADE3C, 801B1440, 801B6220, 801F20A0 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `AcceptHit` | 5 | 80099088, 801BA4F4, 801C0570, 8027DCC8, 80334314 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerCharaColliImpl.cpp`, `src/Game/TVehicleCarMove.cpp`, `src/Game/ThrowObject.cpp` +2 more |
| `Aim` | 5 | 800E8D84, 800EAE80, 80226E30, 802A30B4, 8031D1CC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggMecaCtrlUnit.h`, `src/Game/ArkCannon.cpp`, `src/Game/DiablonPartsBeam.cpp` +3 more |
| `Allocate` | 5 | 800287FC, 80042418, 80363FE8, 8040AE60, 8040AF58 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectElement.h`, `include/Effect/System/EffectPool.h`, `include/Effect/System/EffectSystem.h` +13 more |
| `ChangeState` | 5 | 801C9EA4, 8020F024, 8026DCE0, 802FCFE4, 802FD008 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggLastMech.h`, `include/Game/EnemyAI.h`, `src/Game/ArkLaser.cpp` +17 more |
| `Check` | 5 | 801697CC, 8016991C, 801C88A8, 802AA140, 802AA344 | identifier is also a class/namespace name in symbols.txt | `include/Game/GadgetCollision.h`, `include/Game/SaveCycle.h`, `include/Game/SetCameraData.h` +13 more |
| `CreateAttack` | 5 | 801AFB50, 801B5688, 802CAD60, 802D67F0, 8031CCA8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp`, `src/Game/DiablonPartsBeam.cpp` +5 more |
| `CreateItem01` | 5 | 802758E8, 80275C20, 80276318, 80276A60, 802772A8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponSpecialHealCannon.cpp`, `src/Game/WeaponSpecialKatana.cpp`, `src/Game/WeaponSpecialOmochaoGun.cpp` +2 more |
| `CreateItem02` | 5 | 8027584C, 80275B2C, 80276284, 8027698C, 80277204 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponSpecialHealCannon.cpp`, `src/Game/WeaponSpecialKatana.cpp`, `src/Game/WeaponSpecialOmochaoGun.cpp` +2 more |
| `DrawRange` | 5 | 800D833C, 800DC40C, 800DD77C, 800E0A84, 801FA124 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CityLaser.cpp`, `src/Game/ElecCristalWallSwitch.cpp`, `src/Game/PoleHolder.cpp` +2 more |
| `FindTarget` | 5 | 80089A4C, 8014F648, 80239604, 8027CBC4, 8034069C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponVacuumBase.h`, `src/Game/PlayerBarrierMagnetEffect.cpp`, `src/Game/PlayerBehaviorLightDash.cpp` +5 more |
| `Follow` | 5 | 80062490, 8008E16C, 8016F7D0, 801C3F44, 8031A89C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PjsEventActionScene.h`, `src/Game/BossCameraLamborghini.cpp`, `src/Game/CameraModeGeneral.cpp` +4 more |
| `GetBaseRotation` | 5 | 80029520, 8002DD9C, 80030BF0, 80034B24, 80035DCC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeBase.h`, `include/Game/RangeBox.h`, `include/Game/RangeCapsule.h` +9 more |
| `GetExtent` | 5 | 800294F0, 8002DD6C, 80030BC0, 80034AF4, 80035DA4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeBase.h`, `include/Game/RangeBox.h`, `include/Game/RangeCapsule.h` +12 more |
| `GetFrame` | 5 | 8004F0A4, 800AC854, 801B44D8, 8022FCE8, 802C8FC4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdModelBase.h`, `src/Game/BirdBase.cpp`, `src/Game/BirdModelBase.cpp` +7 more |
| `GetParam` | 5 | 80369010, 8036AC18, 8042D974, 804303D8, 80431F38 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/EffectGlareRW3.cpp`, `src/Game/EffectLensFlareRW3.cpp` +3 more |
| `GetRotationOrder` | 5 | 80028C94, 80029528, 8002DDA4, 80030BF8, 80193714 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeBase.h`, `include/Game/RangeBox.h`, `include/Game/RangeCapsule.h` +6 more |
| `Head` | 5 | 80054DC0, 800C46D4, 8017935C, 80179FB0, 8017B008 | identifier is also a class/namespace name in symbols.txt | `include/Game/AttackIgnoreList.h`, `include/Game/PooledList.h`, `src/Game/BlackBullCtrlUnit.cpp` +13 more |
| `Instantiate01` | 5 | 80275928, 80275C60, 80276358, 80276AA0, 802772F8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponSpecialHealCannon.cpp`, `src/Game/WeaponSpecialKatana.cpp`, `src/Game/WeaponSpecialOmochaoGun.cpp` +2 more |
| `Instantiate02` | 5 | 8027588C, 80275B6C, 802762C4, 802769CC, 80277254 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponSpecialHealCannon.cpp`, `src/Game/WeaponSpecialKatana.cpp`, `src/Game/WeaponSpecialOmochaoGun.cpp` +2 more |
| `IsLoading` | 5 | 8003A4C0, 8016FEC4, 80171DDC, 80172400, 80172C30 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PjsEventActionScene.h`, `include/Game/TBlockManage.h`, `src/Game/PjsEventActionScene.cpp` +5 more |
| `NewNode` | 5 | 800535A4, 800C4CBC, 801798AC, 8017A268, 8017B384 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AttackIgnoreList.h`, `include/Game/PooledList.h`, `src/Game/CharaColliManager.cpp` |
| `Next` | 5 | 8025F8C4, 80274A68, 802BE0CC, 802C7A84, 80322210 | identifier also names an inline function with local statics (Next__Q38SonicUSA6System6RandomFv) | `src/Game/AdvSelectMode.cpp`, `src/Game/AdvTitle.cpp`, `src/Game/BKTankController.cpp` +4 more |
| `OnAttribute` | 5 | 8023F21C, 8024A590, 8027F8EC, 802A5A20, 80306958 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BlackBullCtrlUnits.h`, `include/Game/BlackDoomCtrlUnit.h`, `include/Game/BossCtrlUnit.h` +9 more |
| `OnCameraUpdate` | 5 | 800E8960, 800EAA1C, 80131848, 80268924, 803161DC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Coaster.cpp`, `src/Game/GunLift.cpp`, `src/Game/VehicleBatteryArmy.cpp` +2 more |
| `OnTouch` | 5 | 80123380, 8025E514, 80273628, 803000E4, 803210B8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BAMine.cpp`, `src/Game/BKTankColi.cpp`, `src/Game/EggBalloonColi.cpp` +2 more |
| `Open` | 5 | 8003AC4C, 800BA1A8, 802C36E4, 802C7A0C, 802D8810 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TBlockManage.h`, `include/Game/TGiPause.h`, `src/Game/AdvBattleMode.cpp` +5 more |
| `Propagate` | 5 | 80053748, 800561E4, 80220B94, 802F1F48, 803347B4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletChaosSpear.cpp`, `src/Game/BulletGun.cpp` +2 more |
| `Register` | 5 | 80045D84, 80165A08, 8016C508, 801E02BC, 80359530 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/MissionManager.h`, `include/Game/Thread.h`, `include/Game/TrigerCounter.h` +8 more |
| `ReleaseCollider` | 5 | 8005465C, 80198F24, 801B6E14, 801DD3FC, 802E8A64 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/FlyingObject.h`, `src/Game/AttackObject.cpp`, `src/Game/BulletCannonBomb.cpp` +3 more |
| `Restore` | 5 | 8016B110, 801CC2FC, 802EBCF0, 802ED3A8, 802EF0EC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `include/Game/MissionManager.h`, `include/Game/MissionMessage.h` +10 more |
| `SetBaseRotation` | 5 | 8002961C, 8002DEB4, 80030D08, 80034C14, 80035DE0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeBase.h`, `include/Game/RangeBox.h`, `include/Game/RangeCapsule.h` +8 more |
| `SetColor` | 5 | 800477E0, 80060124, 80106350, 801A3F90, 80342D7C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AdvStaffRoll.h`, `include/Game/CsdScene.h`, `src/Game/AdvStaffRollFont.cpp` +10 more |
| `SetParams` | 5 | 8035EB70, 80436AFC, 80436C48, 80438684, 804386B0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EffectFogRW3.cpp`, `src/Game/EffectShimmerRW3.cpp`, `src/Game/csdLoader.cpp` |
| `Sweep` | 5 | 8006834C, 801B9CA8, 8026F204, 8027DAD0, 80333B1C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/SweepMove.cpp`, `src/Game/TVehicleCarMove.cpp`, `src/Game/ThrowObject.cpp` +2 more |
| `Turn` | 5 | 8007A5B8, 801ACC84, 801B073C, 801C5330, 802BF7E8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BlackDoomCtrlUnit.h`, `src/Game/BlackDoomCtrlUnitAlterEgo.cpp`, `src/Game/CameraModeLookFront.cpp` +3 more |
| `UpdateAttack` | 5 | 8006E984, 80145FB0, 8014F47C, 8023E894, 8031C880 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonPartsBeam.cpp`, `src/Game/EggBalloon.cpp`, `src/Game/NpcControlSonicType.cpp` +2 more |
| `UpdateBlade` | 5 | 8005D984, 800672DC, 8023EB74, 80275D94, 802F1350 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponBlackSword.cpp`, `src/Game/WeaponDarkHammer.cpp`, `src/Game/WeaponSpecialKatana.cpp` +2 more |
| `UpdateBounds` | 5 | 8002B5A0, 8002F5A8, 8003282C, 80035464, 80035DF4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeBase.h`, `include/Game/RangeBox.h`, `include/Game/RangeCapsule.h` +9 more |
| `UpdateTarget` | 5 | 801261FC, 8014BF30, 80207930, 8031D394, 8033A5D4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossSonic.h`, `src/Game/BossSonicControlAI.cpp`, `src/Game/BossSonicWork.cpp` +4 more |
| `max_size` | 5 | 80153448, 801A33C4, 801A357C, 801A54B8, 801FBD74 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map, src/PowerPC | `include/Game/PtrVector.h`, `include/Game/UnkHintManager.h`, `include/Game/UnkSingletons.h` +11 more |
| `vfStat_0x10` | 5 | 8018F8B4, 80197F38, 801A86A8, 8028A288, 802B0510 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/EggPierrot.h`, `include/Game/Enemy.h` +7 more |
| `vf_0x6C` | 5 | 800C0D20, 800C246C, 801ADDFC, 801B141C, 801B621C | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +8 more |
| `vf_0x74` | 5 | 800C091C, 800C1B4C, 801ADD98, 801B13C0, 801B6210 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +8 more |
| `vf_0x88` | 5 | 800C08B4, 800C168C, 800C1938, 800C3984, 800C3CB4 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColliBaseCharInfo.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +6 more |
| `AddClumps` | 4 | 80070CD0, 800713D8, 8034F704, 8034F9F0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/NpcHand.h`, `include/Game/PlayerShadowMotionSub.h`, `src/Game/NpcAmyMotion.cpp` +10 more |
| `AddRequest` | 4 | 801C948C, 801CB804, 802701A4, 8034AAA4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraManagerUnit.h`, `include/Game/StageCameraManager.h`, `src/Game/CameraManagerUnit.cpp` +3 more |
| `Advance` | 4 | 80076390, 8007D1DC, 800AC8D4, 80202ADC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorDarkSpin.cpp`, `src/Game/PlayerBehaviorElectricCircuit.cpp`, `src/Game/PlayerPath.cpp` +1 more |
| `BreakModel` | 4 | 800F7174, 800FA25C, 800FD570, 80278594 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ContainerHard.cpp`, `src/Game/ContainerNormal.cpp`, `src/Game/ContainerSecret.cpp` +1 more |
| `Count` | 4 | 8004B114, 800601CC, 80060818, 802D2384 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EffLocusMultiVtx.cpp`, `src/Game/StageSequencePlayStory.cpp`, `src/Game/TOneFileAsync.cpp` +1 more |
| `CreateCollider` | 4 | 801B6E54, 8020A1C4, 8023E450, 802E8D78 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonPartsBarrier.cpp`, `src/Game/TVehicleBase.cpp`, `src/Game/ThrowBomb.cpp` +1 more |
| `CreateElement` | 4 | 80027770, 801D0AFC, 80425858, 80432704 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectManager.h`, `include/Game/EffectManagerPJS.h`, `src/Game/EffectManager.cpp` +3 more |
| `Damage` | 4 | 800CCA64, 801AD7DC, 801AFA1C, 802CAC14 | identifier is also a class/namespace name in symbols.txt | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp`, `src/Game/FleetHolder.cpp` +3 more |
| `FadeOut` | 4 | 801D7088, 8027ED60, 8028C100, 8028DBE4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggPierrot.cpp`, `src/Game/PlayerShadowElectric.cpp`, `src/Game/PlayerShadowSuper.cpp` +2 more |
| `FindFrame` | 4 | 80157A6C, 8016F67C, 801F6240, 801F7778 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PjsEventActionScene.h`, `src/Game/ElecCoreProgram.cpp`, `src/Game/ElecFireWall.cpp` +5 more |
| `GetData` | 4 | 800148E0, 80014980, 8006AF68, 8006AFEC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ElecPanel.h`, `include/Game/Resource.h`, `include/Game/ResourceOneFile.h` +10 more |
| `GetGoHomeState` | 4 | 8017F520, 80186E50, 8019BC58, 8028FD94 | identifier also names an inline function with local statics (GetGoHomeState__11EnemyBaseAIFv) | `include/Game/EnemyAI.h`, `src/Game/BkGiantAI.cpp`, `src/Game/BkNinjaAI.cpp` +6 more |
| `GetHierarchy` | 4 | 800147C4, 8001483C, 8006AE50, 8006AEC8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Resource.h`, `include/Game/ResourceOneFile.h`, `include/Game/ResourceOneFileReq.h` +4 more |
| `GetMode` | 4 | 801C8DC4, 801C98B8, 801CA8B0, 801CA8D0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraManagerUnit.h`, `include/Game/ExternalCameraRequest.h`, `include/Game/StageCameraManager.h` +3 more |
| `GetSubject` | 4 | 8036442C, 803655C8, 803655F0, 8036A208 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp`, `src/Game/csdmScene.cpp` |
| `HasTarget` | 4 | 800179A8, 800785E4, 800B6888, 80206BA0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PathData.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerAttack.cpp` +3 more |
| `IsWithinReach` | 4 | 80157C78, 801588A4, 801F69E4, 80264084 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ElecSecurityCode.h`, `src/Game/ElecBlock.cpp`, `src/Game/ElecBomb.cpp` +2 more |
| `Land` | 4 | 8007C9F4, 800A2FC8, 800B34E0, 80344980 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/GroundEffectTracker.cpp`, `src/Game/PlayerBehaviorDamage.cpp`, `src/Game/PlayerEffect.cpp` +1 more |
| `Launch` | 4 | 800DE460, 80127420, 804255F4, 80425630 | identifier is also a class/namespace name in symbols.txt | `include/Effect/System/EffectManager.h`, `src/Game/BlackBull0210ModeCtrlUnit.cpp`, `src/Game/BlackBull0412ModeCtrlUnit.cpp` +18 more |
| `LoadProject` | 4 | 802BD0B4, 802C3EBC, 802C4628, 8035F694 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `src/Game/AdvBattleMode.cpp`, `src/Game/AdvSelectMode.cpp` +3 more |
| `Notify` | 4 | 80043D88, 800456C4, 80365478, 8036AAC8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/TBGRead.cpp`, `src/Game/TExpandBG.cpp` +2 more |
| `OnCollision` | 4 | 80084E5C, 800880F8, 80091528, 80092500 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorHomingAttack.cpp`, `src/Game/PlayerBehaviorJumpDash.cpp`, `src/Game/PlayerBehaviorWallHang.cpp` +1 more |
| `OnModelUpdate` | 4 | 8018F630, 801963D0, 8028821C, 802ADAF0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/BkSoldier.h`, `include/Game/GunBigfoot.h` +5 more |
| `OnPlaced` | 4 | 800D7FAC, 800D80C8, 800D8240, 800D927C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `OnRestore` | 4 | 8016AAF0, 8016AF44, 802C8D04, 802EB6E8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `include/Game/TimerMission.h`, `src/Game/CountMission.cpp` +3 more |
| `OnSave` | 4 | 8016AB34, 8016AF40, 802C8D30, 802EB71C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `include/Game/TimerMission.h`, `src/Game/CountMission.cpp` +3 more |
| `PlayMotion` | 4 | 8013430C, 801435BC, 801440CC, 802DA880 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Diablon.h`, `src/Game/Cream.cpp`, `src/Game/DiablonPartsBody.cpp` +3 more |
| `Pop` | 4 | 8013CD94, 8013CFB4, 803546D4, 8036022C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/FlashbackQueue.h`, `src/Game/BalloonGenerator.cpp`, `src/Game/FlashbackAction.cpp` +3 more |
| `ReleaseModel` | 4 | 800F68B4, 800F99A4, 800FCCEC, 80147BA4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ContainerHard.cpp`, `src/Game/ContainerNormal.cpp`, `src/Game/ContainerWeapon.cpp` +1 more |
| `Search` | 4 | 80060510, 800ABECC, 800B6A50, 801540F0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecSearchLight.cpp`, `src/Game/PlayerPath.cpp`, `src/Game/PlayerShadowTarget.cpp` +1 more |
| `SetCount` | 4 | 8016AB90, 8016B220, 802EB5E8, 802ED4E0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `src/Game/CountMessage.cpp`, `src/Game/CountMission.cpp` +4 more |
| `SetFade` | 4 | 80063F94, 801A3EAC, 8022FB20, 80347770 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EnemyModel.cpp`, `src/Game/UnkMotion_8022F058.cpp`, `src/Game/VehicleGun.cpp` +2 more |
| `SetTarget` | 4 | 80061054, 80095FE4, 8016AB78, 8016B21C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `include/Game/WeaponLockonTarget.h`, `src/Game/ArkCannon.cpp` +10 more |
| `SpawnDebris` | 4 | 800E8B98, 800EAC3C, 80153BE8, 8032ADE8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecSearchLight.cpp`, `src/Game/GunBuilding.cpp`, `src/Game/VehicleBatteryArmy.cpp` +1 more |
| `TurnOff` | 4 | 800378E8, 80096570, 800C32B0, 80319964 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/CharaColliGeneral.h`, `include/Game/GadgetCharCollision.h` +41 more |
| `TurnOn` | 4 | 800378FC, 800965A4, 800C334C, 803199D0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/CharaColliGeneral.h`, `include/Game/GadgetCharCollision.h` +35 more |
| `TurnToward` | 4 | 80057894, 801B29C4, 80242F0C, 8030B2F8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BlackBullCtrlUnit.cpp`, `src/Game/BulletHoming.cpp`, `src/Game/DevilDoomCtrlUnit.cpp` +1 more |
| `UpdateEye` | 4 | 801CF7A0, 801CFB80, 801CFD24, 80358C54 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraAdjust.h`, `include/Game/PJSCameraAdjust.h`, `src/Game/AdjustCosRot.cpp` +4 more |
| `UpdateLine` | 4 | 8002F5BC, 8003286C, 8008A838, 800F4CE4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeCapsule.h`, `include/Game/RangeCylinder.h`, `src/Game/CatchStick.cpp` +3 more |
| `UpdateState` | 4 | 8006EE70, 80123184, 8020EEC0, 802C9440 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BirdModelBase.cpp`, `src/Game/NpcControlSonicType.cpp`, `src/Game/Switch.cpp` +1 more |
| `UpdateVisibility` | 4 | 800A530C, 800B4754, 801FD4AC, 8027E59C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/NpcMotion.h`, `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp` +14 more |
| `allocate` | 4 | 801533F0, 801A336C, 801A3524, 801A5460 | identifier also used in library code: include/boost/function/function_base.hpp, include/boost/function/functio | `include/Game/PtrVector.h`, `include/Game/UnkHintManager.h`, `include/Game/UnkSingletons.h` +12 more |
| `begin_node` | 4 | 801526A0, 801A2F5C, 801A3110, 801A4AE8 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map, src/PowerPC | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h`, `src/Game/ElecBar.cpp` +4 more |
| `clear` | 4 | 80153030, 801A2ED4, 801A3088, 801FAC24 | identifier also used in library code: include/boost/function/function_template.hpp, include/dolphin/gx.h, src/ | `include/Game/CharCommandUnit.h`, `include/Game/CsdScene.h`, `include/Game/LightColliState.h` +79 more |
| `comp` | 4 | 801531D0, 801A2CD4, 801A2E0C, 801A4F58 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/algorithm, src/P | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h`, `src/Game/ElecBar.cpp` +6 more |
| `construct` | 4 | 801533DC, 801A3350, 801A3508, 801A53F0 | identifier also used in library code: include/boost/function/function_base.hpp, include/boost/function/functio | `include/Game/CsdProject.h`, `include/Game/UnkHintManager.h`, `include/Game/UnkSingletons.h` +12 more |
| `deallocate` | 4 | 80119888, 801199AC, 80152FFC, 801A5184 | identifier also used in library code: include/boost/function/function_base.hpp, src/PowerPC_EABI_Support/MSL/M | `include/Game/PtrVector.h`, `include/Game/UnkHintManager.h`, `include/Game/UnkSingletons.h` +13 more |
| `find` | 4 | 801A22D0, 801A2E14, 801A477C, 801A4F60 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/algorithm, src/P | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h`, `src/Game/CameraFactory.cpp` +24 more |
| `header` | 4 | 80119318, 801193F8, 80152588, 801A4808 | identifier also used in library code: src/CRI/sfxcnv.c, src/CRI/sud.c, src/PowerPC_EABI_Support/MSL/MSL_C++/MS | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h`, `include/Game/rw/r4.h` +48 more |
| `insert_node` | 4 | 801532C8, 801A323C, 801A33F4, 801A52D8 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map, src/PowerPC | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h`, `src/Game/ElecBar.cpp` +4 more |
| `root` | 4 | 801192F8, 801193D8, 80152C24, 801A4CBC | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map, src/PowerPC | `include/Game/CsdProject.h`, `include/Game/DebugDispShape.h`, `include/Game/Gadget.h` +80 more |
| `s_behaviors` | 4 | 804FA558, 804FA888, 80521CC8, 80558CA8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonExecuter.cpp`, `src/Game/FlyTypeBehaviorFactory.cpp`, `src/Game/PlayerShadowBehavior.cpp` +1 more |
| `s_maxSpeed` | 4 | 805EE358, 805EE3A4, 805EE3C0, 805F0778 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorChaosControl.cpp`, `src/Game/PlayerBehaviorDarkSpin.cpp`, `src/Game/PlayerBehaviorElectricCircuit.cpp` +1 more |
| `s_projectName` | 4 | 804FF618, 805EBF28, 805EBF80, 805EBFF8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvBattleMode.cpp`, `src/Game/AdvSelectMode.cpp`, `src/Game/AdvTitle.cpp` +1 more |
| `s_resource` | 4 | 805EE674, 805EF840, 805F0BEC, 805F0CE0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/VehicleCarResource.h`, `src/Game/EggLastMechSlotDisp2D.cpp`, `src/Game/GiHPGaugeEnemy.cpp` +2 more |
| `s_turnSpeed` | 4 | 805EF144, 805EFC40, 805F0330, 805F05DC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DebugMissionClearCollision.cpp`, `src/Game/ElecSearchLight.cpp`, `src/Game/Parachute.cpp` +1 more |
| `s_zero` | 4 | 804CE3E8, 805E3EE4, 805E6808, 805ED7E0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcControlSonicType.cpp`, `src/Game/PlayerBarrierMagnetEffect.cpp`, `src/Game/SaveRecord.cpp` +1 more |
| `size` | 4 | 80153450, 801A33CC, 801A3584, 801A54C0 | identifier also used in library code: include/CRI/c2.h, include/CRI/c3.h, include/CRI/c7.h | `include/CRI/c2.h`, `include/CRI/c3.h`, `include/CRI/c7.h` +390 more |
| `vfAI_0x28` | 4 | 801815BC, 8019DC9C, 8029F080, 802B3C6C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/BkWingLarge.h`, `include/Game/EggShadowAndroid.h` +2 more |
| `vfMove_0x0C` | 4 | 8018CE50, 8019B43C, 801A5778, 802AC464 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/BkSoldier.h`, `include/Game/Enemy.h` +5 more |
| `vfStat_0x54` | 4 | 8017B748, 8018F8E8, 80287F3C, 802AD740 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/Enemy.h`, `include/Game/GunBigfoot.h` +7 more |
| `vfStat_0x68` | 4 | 8017B770, 8018F910, 80287F04, 802AD6D0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/Enemy.h`, `include/Game/GunBigfoot.h` +6 more |
| `vfStat_0xC8` | 4 | 80194E3C, 801A84AC, 80286F2C, 80288530 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkGiant.h`, `include/Game/Enemy.h`, `include/Game/GunBigfoot.h` +5 more |
| `vf_0x58` | 4 | 800E8890, 800EA94C, 801B623C, 801F1E9C | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/IAudio.h`, `include/Game/TVehicleBase.h`, `src/Game/AudioGCN.cpp` +5 more |
| `Abort` | 3 | 801D302C, 8020D0D4, 802CE158 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/GameSystem.h`, `include/Game/StageSequence.h`, `src/Game/Advertise.cpp` +2 more |
| `Acquire` | 3 | 8027AA20, 8027AD2C, 802E48A8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharacterFiles.h`, `include/Game/SaveCycle.h`, `src/Game/CharacterFiles.cpp` +1 more |
| `AddCount` | 3 | 8016AC28, 8016B224, 802EB608 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `src/Game/BASwitch.cpp`, `src/Game/BKTankController.cpp` +20 more |
| `Approach` | 3 | 800DEA98, 802A0828, 80338818 | identifier is also a class/namespace name in symbols.txt | `include/Game/EggMecaCtrlUnit.h`, `src/Game/BossSonicDesireMove.cpp`, `src/Game/EggMecaCtrlUnit.cpp` +2 more |
| `Ask` | 3 | 8035A384, 8035ADB8, 8035B978 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/SaveCycleCheck.cpp`, `src/Game/SaveCycleLoad.cpp`, `src/Game/SaveCycleSave.cpp` |
| `CallIfSet` | 3 | 8015C004, 801633A0, 802600AC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CommandCollision.h`, `include/Game/GadgetCharCollision.h`, `include/Game/GadgetModelInfo.h` +3 more |
| `Cancel` | 3 | 800601F0, 8033DCBC, 8033E328 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerBarrier.h`, `src/Game/PlayerBarrier.cpp`, `src/Game/PlayerEffect.cpp` +1 more |
| `ChangeModel` | 3 | 80105390, 80143488, 8014400C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Door.cpp`, `src/Game/Fruit.cpp` |
| `ChangeStage` | 3 | 8014656C, 802553E8, 8031EE20 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BKTank.cpp`, `src/Game/EggBalloon.cpp`, `src/Game/EscapePlane.cpp` |
| `CheckHit` | 3 | 80113AE8, 8020BA54, 8027D844 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/RegularRing.cpp`, `src/Game/ThrowBomb.cpp`, `src/Game/ThrowObject.cpp` |
| `Close` | 3 | 802BBBB8, 802D870C, 8032DCEC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvStoryLibrary.cpp`, `src/Game/DiablonPartsShoulder.cpp`, `src/Game/EggLastMechSlotDisp2D.cpp` |
| `Create0` | 3 | 80052B64, 80055B2C, 80056E4C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `Create1` | 3 | 80052B1C, 80055AD0, 80056E04 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `Create2` | 3 | 80052AD4, 80055A74, 80056DBC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `Create3` | 3 | 80052A8C, 80055A18, 80056D6C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `Create5` | 3 | 800529FC, 800559BC, 80056CCC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `Create7` | 3 | 800529B4, 80055904, 80056C2C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `Create8` | 3 | 8005296C, 800558A8, 80056BDC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `CreateCollision` | 3 | 801C8470, 801EECE0, 80229C00 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/SetCameraData.h`, `src/Game/DefenseWall.cpp`, `src/Game/LightColli.cpp` +2 more |
| `CreateShield` | 3 | 8017D22C, 8018DF90, 801972D4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkSoldier.h`, `include/Game/EggPawn.h`, `include/Game/GunSoldier.h` +3 more |
| `DebugDraw` | 3 | 80028CA0, 8023169C, 802C846C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeBase.h`, `src/Game/CharaColliBody.cpp`, `src/Game/CharaColliGeneral.cpp` +3 more |
| `DestroyParts` | 3 | 80063A40, 801B8BB4, 8022F4A4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TVehicleCar.h`, `src/Game/TVehicleCar.cpp`, `src/Game/UnkMotion_8022F058.cpp` +1 more |
| `DrawDebugShape` | 3 | 801F7F9C, 80258910, 8033BC78 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DarkSpinEntrance.cpp`, `src/Game/ElecCircuitColli.cpp`, `src/Game/ElecCircuitEntrance.cpp` |
| `Explode` | 3 | 800CE6BC, 80209D28, 8031DF3C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CityLaser.cpp`, `src/Game/DiablonPartsBomb.cpp`, `src/Game/FleetHolder.cpp` +1 more |
| `GetAppearHomeState` | 3 | 80180534, 80187D40, 802AEAE8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BkNinjaAI.cpp`, `src/Game/BkSoldierAI.cpp`, `src/Game/GunSoldierAI.cpp` |
| `GetCharInfo` | 3 | 80145508, 80254F20, 8031E9F0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PathObject.h`, `src/Game/BKTank.cpp`, `src/Game/BKTankController.cpp` +4 more |
| `GetChaseTargetState` | 3 | 8017FCE8, 80187108, 8028E528 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BkGiantAI.cpp`, `src/Game/BkSoldierAI.cpp`, `src/Game/GunSoldierAI.cpp` |
| `GetCount` | 3 | 8016ACF8, 8016B240, 802EB668 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `src/Game/CountMission.cpp`, `src/Game/Mission.cpp` +4 more |
| `GetDirection` | 3 | 800DB85C, 800DB87C, 800DB89C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `GetFlags` | 3 | 801C8CC4, 802380B8, 8028A380 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/VacuumObject.h`, `src/Game/EggPierrot.cpp`, `src/Game/EnemyVacuumObject.cpp` +6 more |
| `GetGunAttackState` | 3 | 80185714, 8028E9BC, 802AECC4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BkGiantAI.cpp`, `src/Game/BkNinjaAI.cpp`, `src/Game/GunBigfootAI.cpp` |
| `GetIndex` | 3 | 80014870, 80045D7C, 8006AEF8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Resource.h`, `include/Game/ResourceOneFile.h`, `include/Game/ResourceOneFileReq.h` +4 more |
| `GetInstance` | 3 | 80049108, 801B8828, 802B61F4 | identifier also names an inline function with local statics (GetInstance__25UnkDisplayHolder_80353AB0Fv) | `include/Game/VehicleCarResource.h`, `src/Game/AdvFolder.cpp`, `src/Game/AdvSelectMode.cpp` +4 more |
| `GetNode` | 3 | 801BA6D4, 8035BCD0, 80366468 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `include/Game/CsdScene.h`, `src/Game/TVehicleCarMove.cpp` +3 more |
| `GetNodeId` | 3 | 800DB848, 800DB868, 800DB888 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `GetNodeMatrix` | 3 | 800B0084, 802DA7B8, 802DB3FC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Diablon.h`, `src/Game/DiablonPartsBody.cpp`, `src/Game/DiablonPartsModelBase.cpp` +3 more |
| `GetParams` | 3 | 8012E700, 80436A28, 80438658 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ChaoHolder.cpp`, `src/Game/EffectFogRW3.cpp`, `src/Game/EffectShimmerRW3.cpp` +2 more |
| `GetPattern` | 3 | 8034DAF0, 80365BC4, 80369308 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `include/Game/VibrationPattern.h`, `src/Game/VibrationPattern.cpp` +4 more |
| `GetPlayer` | 3 | 8009CC30, 801C94D4, 802FB1B8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharCommand.h`, `include/Game/EggLastMech.h`, `include/Game/StageCameraManager.h` +7 more |
| `GetScene` | 3 | 8003CBEC, 8035BFEC, 8036C0C4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `include/Game/CsdSceneCtrl.h`, `src/Game/AdvOption.cpp` +11 more |
| `GetSpeed` | 3 | 8019166C, 8028B260, 80424D18 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectElement.h`, `include/Game/BkWingSmall.h`, `src/Game/BkWingSmall.cpp` +4 more |
| `GetState` | 3 | 800149CC, 8006B068, 80333094 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `include/Game/Resource.h`, `include/Game/ResourceOneFile.h` +9 more |
| `GetSubTarget` | 3 | 8016ACE8, 8016B230, 802EB628 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `src/Game/CountMission.cpp`, `src/Game/Mission.cpp` +1 more |
| `GetTargetPosition` | 3 | 800B6804, 800B7240, 80206B4C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerShadowMotion.cpp`, `src/Game/PlayerShadowTarget.cpp` +2 more |
| `GetWaitState` | 3 | 8019D178, 8028FC88, 802B32D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EnemyAI.h`, `src/Game/BkChaosAI.cpp`, `src/Game/BkGiantAI.cpp` +5 more |
| `GetWeapon` | 3 | 800813B8, 8023804C, 8023B1F0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `include/Game/VacuumObject.h` +5 more |
| `HitSphere` | 3 | 8002A704, 8003496C, 800351F8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeBox.h`, `src/Game/RangeBox.cpp`, `src/Game/RangePlane.cpp` +1 more |
| `Hold` | 3 | 8006098C, 80068638, 8007F11C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorEdgeHang.cpp`, `src/Game/WeaponLockonBase.cpp`, `src/Game/WeaponStickBase.cpp` |
| `InitScenes` | 3 | 800BA734, 800BBA1C, 800BC4D0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TGiPause.h`, `src/Game/folderPause.cpp`, `src/Game/folderStoryRoute.cpp` +1 more |
| `IsFacing` | 3 | 801E9014, 802A9A80, 80338DF8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BossSonicDesireMove.cpp`, `src/Game/EggMecaModeCtrlUnit.cpp`, `src/Game/TargetManageTask.cpp` |
| `IsFinished` | 3 | 801D3084, 8020D0E0, 802CE1C0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/GameSystem.h`, `include/Game/StageSequence.h`, `src/Game/Advertise.cpp` +4 more |
| `IsLoaded` | 3 | 8027AAA4, 802D92E0, 803052B4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharacterFiles.h`, `include/Game/EffectPJSLauncher.h`, `src/Game/CharacterFiles.cpp` +6 more |
| `IsOnGround` | 3 | 8017CC40, 801B9B18, 80333518 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggPawn.cpp`, `src/Game/TVehicleCarMove.cpp`, `src/Game/VehicleAirSaucer.cpp` +2 more |
| `IsOutOfRange` | 3 | 8010C684, 8011F604, 801B5EE4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/SetItem.cpp`, `src/Game/SetWeapon.cpp`, `src/Game/TVehicleBase.cpp` |
| `IsTargetInRange` | 3 | 802E7588, 802E7B58, 802E8600 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonDesireBeam.cpp`, `src/Game/DiablonDesireBomb.cpp`, `src/Game/DiablonDesireWipe.cpp` |
| `LetOff` | 3 | 800E8CF8, 800EAD78, 80316FAC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/GunLift.cpp`, `src/Game/VehicleBatteryArmy.cpp`, `src/Game/VehicleBatteryBlackKiller.cpp` |
| `LoadClump` | 3 | 8010C318, 80170730, 802DB2FC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PjsEventActionScene.h`, `src/Game/DiablonPartsModelBase.cpp`, `src/Game/SetItem.cpp` +3 more |
| `LoadMotion` | 3 | 800B44B4, 80170540, 801B90FC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PjsEventActionScene.h`, `include/Game/TVehicleCar.h`, `src/Game/EnemyRender.cpp` +5 more |
| `LoadParams` | 3 | 80131FF4, 80138B70, 8013F03C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Coaster.cpp`, `src/Game/Monster.cpp`, `src/Game/ThreatObjHolder.cpp` |
| `Max` | 3 | 80088094, 80140260, 801E4104 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EnemyMoveCommon.cpp`, `src/Game/PlayerBehaviorJump.cpp`, `src/Game/TPauseManager.cpp` +1 more |
| `Min` | 3 | 80181F18, 801E411C, 802F2D7C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BkWingSmallAI.cpp`, `src/Game/NpcHint.cpp`, `src/Game/TPauseManager.cpp` |
| `OnColliMove` | 3 | 8007F228, 801AD8F4, 801B0CD4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorEdgeHang.cpp`, `src/Game/VehicleAirSaucer.cpp`, `src/Game/VehicleWalker.cpp` |
| `OnColliRelease` | 3 | 801F7D80, 8026482C, 8033BAD4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecCircuitColli.cpp`, `src/Game/ElecCircuitEntrance.cpp`, `src/Game/ElecCoreWall.cpp` |
| `OnMessage` | 3 | 80145BB8, 80147908, 8031EE1C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PathObject.h`, `src/Game/BKTank.cpp`, `src/Game/EggBalloon.cpp` +1 more |
| `OnRangeEnd` | 3 | 8027B65C, 8027CD7C, 8033EEF4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ThrowObject.h`, `src/Game/ThrowContainer.cpp`, `src/Game/ThrowObject.cpp` +1 more |
| `OnSwitchIn` | 3 | 801B31C4, 801B7948, 8031A36C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TVehicleCamera.h`, `src/Game/BossCameraLamborghini.cpp`, `src/Game/TVehicleCamera.cpp` +1 more |
| `OnSwitchOut` | 3 | 801B31C0, 801B7944, 8031A368 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TVehicleCamera.h`, `src/Game/BossCameraLamborghini.cpp`, `src/Game/TVehicleCamera.cpp` +1 more |
| `Place` | 3 | 800BF5F0, 8018B3F0, 8033B0A4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkLarva.h`, `src/Game/BkLarva.cpp`, `src/Game/DevilDoomCtrlUnitBit.cpp` +2 more |
| `Play` | 3 | 8003DA58, 800A5048, 801D71EC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdSceneCtrl.h`, `src/Game/AdvLogo.cpp`, `src/Game/AdvOption.cpp` +11 more |
| `PlayVoice` | 3 | 802DB878, 80305C50, 8034888C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerSoundBase.h`, `include/Game/StageAction.h`, `src/Game/PjsEventActionManager.cpp` +7 more |
| `PushBack` | 3 | 80179800, 8017B2D8, 802A451C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PooledList.h`, `src/Game/BossCallbackContainer.cpp`, `src/Game/BossCharaColli.cpp` +4 more |
| `PushFront` | 3 | 80053340, 800C4BE4, 802E0A54 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AttackIgnoreList.h`, `src/Game/CharaColliManager.cpp`, `src/Game/DebugDisp.cpp` |
| `Raise` | 3 | 80009930, 80009A14, 803015F4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraModeUser.h`, `src/Game/BAShield.cpp`, `src/Game/BkNinja.cpp` +1 more |
| `Read` | 3 | 80358938, 8040DF10, 8040E04C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/SonicteamPeripheral.h`, `src/Game/ManagerImpGc.cpp`, `src/Game/SonicteamPad2KeyboardImplementor.cpp` +4 more |
| `Refresh` | 3 | 802BCD00, 8034F728, 8036A20C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `include/Game/PlayerShadowMotionSub.h`, `src/Game/AdvTitle.cpp` +4 more |
| `ReleaseVehicle` | 3 | 8011E17C, 8018D2D0, 802AC828 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/BkSoldier.h`, `src/Game/BkNinja.cpp` +2 more |
| `RemoveRequest` | 3 | 801C93B4, 801CB580, 8026FEC8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraManagerUnit.h`, `include/Game/StageCameraManager.h`, `src/Game/CameraManagerUnit.cpp` +2 more |
| `Request` | 3 | 80069AA0, 801CF558, 8033A8DC | identifier is also a class/namespace name in symbols.txt | `include/Game/BossSonic.h`, `include/Game/ResourceOneFileReq.h`, `include/Game/StageCameraManager.h` +13 more |
| `ResetFade` | 3 | 80063A18, 8027EDD8, 802B4E84 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/GiMissionTarget.cpp`, `src/Game/PlayerShadowSuper.cpp`, `src/Game/WeaponModel.cpp` |
| `Restart` | 3 | 800642B4, 8006D2B0, 800ACA50 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcControlRestartFollow.cpp`, `src/Game/PlayerPath.cpp`, `src/Game/WeaponModel.cpp` |
| `Retire` | 3 | 8011BFB8, 80166D90, 802FDF8C | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectElement.h`, `include/Game/GadgetParticle.h`, `src/Game/ArkLaser.cpp` +45 more |
| `SelectPath` | 3 | 8025FD2C, 80274BF0, 803223B4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BKTankController.cpp`, `src/Game/EggBalloonController.cpp`, `src/Game/EscapePlaneController.cpp` |
| `SetAlpha` | 3 | 801A3FB0, 8020BF94, 8035F148 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ThrowBomb.h`, `src/Game/BlackDoomCtrlUnit.cpp`, `src/Game/BlackDoomCtrlUnitAlterEgo.cpp` +7 more |
| `SetCallback` | 3 | 800786A8, 800949E4, 80335264 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColliMove.h`, `src/Game/MotionPlayWork.cpp`, `src/Game/PlayerAttack.cpp` +4 more |
| `SetFontList` | 3 | 80364538, 8036A8E0, 8036C46C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp` +2 more |
| `SetLook` | 3 | 802469C0, 80247B68, 80302068 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BASwitch.cpp`, `src/Game/GravityChangeSwitch.cpp`, `src/Game/GravityChangeZone.cpp` |
| `SetPose` | 3 | 80070CAC, 80071324, 800B0148 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/NpcHand.h`, `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp` +9 more |
| `StartCamera` | 3 | 801FC614, 80268CE0, 802D41A0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonBehaviorEvent.cpp`, `src/Game/PlayerBehaviorFirstMeet.cpp`, `src/Game/WatchCamera.cpp` |
| `StartCharge` | 3 | 8031C7C8, 8031E588, 80325ABC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DevilDoomCtrlUnitBit.cpp`, `src/Game/DiablonPartsBeam.cpp`, `src/Game/DiablonPartsBomb.cpp` |
| `StartVacuum` | 3 | 80226088, 80239CEC, 80277890 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponVacuumBase.h`, `src/Game/EnemyWeapon.cpp`, `src/Game/PlayerShadowWeaponVacuum.cpp` +3 more |
| `Steer` | 3 | 8005751C, 80084EB0, 801F32B4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletHoming.cpp`, `src/Game/NpcControlFlyType.cpp`, `src/Game/PlayerBehaviorHomingAttack.cpp` |
| `StopEffects` | 3 | 8020E3EC, 802A3210, 802D6F6C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggMecaCtrlUnit.h`, `src/Game/DiablonPartsBody.cpp`, `src/Game/EggMecaCtrlUnit.cpp` +1 more |
| `StopVacuum` | 3 | 80226040, 80239CAC, 80277854 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponVacuumBase.h`, `src/Game/EnemyWeapon.cpp`, `src/Game/PlayerShadowWeaponVacuum.cpp` +3 more |
| `UpdateColor` | 3 | 80124620, 80159350, 8020C59C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/SpringPanel.cpp`, `src/Game/TargetSwitch.cpp`, `src/Game/ThrowBomb.cpp` |
| `UpdateFrame` | 3 | 8015DC68, 8015E734, 802DAF04 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonPartsModelBase.cpp`, `src/Game/GadgetCrash3D.cpp` |
| `UpdateIdle` | 3 | 8006E6B0, 8014F56C, 801F4C68 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecCoreProgram.cpp`, `src/Game/NpcControlSonicType.cpp`, `src/Game/Vine.cpp` |
| `UpdateNodes` | 3 | 80063628, 8022F0B8, 802DADE8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonPartsModelBase.cpp`, `src/Game/UnkMotion_8022F058.cpp`, `src/Game/WeaponModel.cpp` |
| `UpdatePositions` | 3 | 80236970, 802847CC, 80284BE4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BlackDoomModeCtrlUnit.cpp`, `src/Game/GiantLantern.cpp` |
| `UpdateSpeed` | 3 | 8008121C, 8028B0C8, 802EB060 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggPierrot.cpp`, `src/Game/PlayerBehaviorGrind.cpp`, `src/Game/PlayerBehaviorSuper.cpp` |
| `UpdateTargets` | 3 | 8006F494, 80112A70, 80227148 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ArkCannon.cpp`, `src/Game/NpcControlSonicType.cpp`, `src/Game/RegularRing.cpp` |
| `UpdateTransform` | 3 | 80101468, 8023AA28, 80425C34 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectElement.h`, `include/Game/PlayerShadowWeapon.h`, `src/Game/EffectArranger.cpp` +8 more |
| `Virtual14` | 3 | 80045F9C, 8040AE0C, 8040D1E8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/IHeap.h`, `src/Game/DebugListener.cpp`, `src/Game/DefaultDebugListener.cpp` +3 more |
| `WaitCycle` | 3 | 8035A320, 8035AD44, 8035B914 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/SaveCycleCheck.cpp`, `src/Game/SaveCycleLoad.cpp`, `src/Game/SaveCycleSave.cpp` |
| `empty` | 3 | 8000995C, 80009A40, 801FABD4 | identifier also used in library code: include/boost/function/function_base.hpp, include/boost/function/functio | `include/Game/BossCtrlUnit.h`, `include/Game/CameraManagerUnit.h`, `include/Game/CameraModeUser.h` +47 more |
| `find_or_insert` | 3 | 801A2BA4, 801A2CDC, 801A4DF8 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map, src/PowerPC | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h`, `src/Game/EnemyMotion.cpp` +2 more |
| `front` | 3 | 80058F28, 802B0B50, 802E1760 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/list | `src/Game/ArkCannon.cpp`, `src/Game/BkChaos.cpp`, `src/Game/BossSonicControlAI.cpp` +26 more |
| `node_allocator` | 3 | 801198AC, 801199D0, 801A51A8 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/list, src/PowerP | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeDestroy.h`, `include/Game/UnkTreeMap.h` +8 more |
| `s_count` | 3 | 805EE138, 805F0B50, 805F0C3C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BkLarva.cpp`, `src/Game/ClumpFrameEffects.cpp`, `src/Game/SavePointSelect.cpp` +1 more |
| `s_current` | 3 | 80585980, 805EC174, 805EF979 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/StageSequenceManager.cpp`, `src/Game/TObjBGM.cpp`, `src/Game/csdMatrix.cpp` |
| `s_direction` | 3 | 8057D87C, 8057D888, 8057D894 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `s_distance` | 3 | 805EF878, 805EF88C, 805F0978 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CameraModeFixLook2.cpp`, `src/Game/CameraModeGeneral.cpp`, `src/Game/EggLastMechAIState.cpp` |
| `s_frames` | 3 | 804CD558, 804EE238, 80500318 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AirBoltModel.cpp`, `src/Game/AirWingModel.cpp`, `src/Game/WalkerModel.cpp` |
| `s_lowHeight` | 3 | 805EE4A0, 805EE4B0, 805EF894 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CameraModeGeneral.cpp`, `src/Game/PlayerBehaviorSliding.cpp`, `src/Game/PlayerBehaviorSpinDash.cpp` |
| `s_numberColors` | 3 | 804EC1E0, 804EC7E0, 804ECD88 | file-static name also appears in headers: include/Game/TGi.h | `include/Game/TGi.h`, `src/Game/TGiCommandWindow.cpp`, `src/Game/TGiRingChallenge.cpp` +1 more |
| `s_offset` | 3 | 80584098, 80584EE8, 805EE3D0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggLastMechCamera.cpp`, `src/Game/EscapePlaneController.cpp`, `src/Game/PlayerBehaviorEdgeHang.cpp` |
| `s_reach` | 3 | 805EE3D4, 805EE3F4, 805EE560 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorEdgeHang.cpp`, `src/Game/PlayerBehaviorGrind.cpp`, `src/Game/PlayerControlUserInput.cpp` |
| `s_size` | 3 | 805840A8, 805EE1B4, 805F05B4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CommandCollision.cpp`, `src/Game/DebugMissionClearCollision.cpp`, `src/Game/UnkGlobals_8004DEDC.cpp` |
| `s_textPos` | 3 | 805EC6D0, 805EC6D8, 805F9168 | several symbols of this name in one unit | `src/Game/SaveCycleMessage.cpp` |
| `value_allocator` | 3 | 801198B8, 801199DC, 801A51B4 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/list, src/PowerP | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeDestroy.h`, `include/Game/UnkTreeMap.h` +6 more |
| `vfAI_0x2C` | 3 | 8019E798, 8028EB30, 8028FE40 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkGiant.h`, `include/Game/EggPierrot.h`, `include/Game/EnemyAI.h` +3 more |
| `vfDisp_0x0C` | 3 | 8019B3A4, 801A0FB4, 8028A1C0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggPierrot.h`, `include/Game/Enemy.h`, `src/Game/Enemy.cpp` +2 more |
| `vfDisp_0x14` | 3 | 8017B5A8, 8019B3AC, 802ACF5C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/Enemy.h`, `src/Game/BkNinja.cpp` +4 more |
| `vfDisp_0x48` | 3 | 80191844, 8019B414, 801A07A8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWingSmall.h`, `include/Game/Enemy.h`, `src/Game/BkWingSmall.cpp` +2 more |
| `vfDisp_0x54` | 3 | 80191CF0, 8019B418, 801A04D4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWorm.h`, `include/Game/Enemy.h`, `src/Game/BkWorm.cpp` +3 more |
| `vfMove_0x10` | 3 | 8017B578, 80187CBC, 80192218 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWorm.h`, `include/Game/Enemy.h`, `src/Game/BkWorm.cpp` +3 more |
| `vfMove_0x20` | 3 | 8017B570, 8018FBD0, 8019B450 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/EnemyFlyer.h`, `src/Game/Enemy.cpp` +3 more |
| `vfPara_0x20` | 3 | 8017C698, 80181F04, 801A6364 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggPawn.h`, `include/Game/Enemy.h`, `src/Game/BkWingSmallAI.cpp` +7 more |
| `vfStat_0x08` | 3 | 8018F8AC, 80197F7C, 801A9138 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/GunSoldier.h`, `src/Game/BkWingLarge.cpp` +4 more |
| `vfStat_0x0C` | 3 | 8018F8B0, 80197D1C, 801A8CE8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/GunSoldier.h`, `src/Game/BkWingLarge.cpp` +4 more |
| `vfStat_0x1C` | 3 | 8018F8C0, 801A833C, 8029D128 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggShadowAndroid.h`, `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp` +4 more |
| `vfStat_0x3C` | 3 | 8017B718, 8017C3C0, 8028A984 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWorm.h`, `include/Game/EggPierrot.h`, `include/Game/Enemy.h` +14 more |
| `vfStat_0x98` | 3 | 8018F93C, 801A85B4, 802AFAD0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkChaos.h`, `include/Game/Enemy.h`, `src/Game/BkChaos.cpp` +2 more |
| `vfStat_0xA4` | 3 | 8018F948, 80197D78, 801A84D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/GunSoldier.h`, `src/Game/EnemyStatusCommon.cpp` +1 more |
| `vfStat_0xC0` | 3 | 8018CFAC, 801A84D4, 802AC5A8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/BkSoldier.h`, `include/Game/Enemy.h` +3 more |
| `vf_0x240` | 3 | 8017C584, 80183EB4, 80195470 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/EggPawn.h`, `include/Game/EnemyFlyer.h`, `include/Game/EnemyWalker.h` +5 more |
| `vf_0x44` | 3 | 800735FC, 8007707C, 801F2298 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/IAudio.h`, `include/Game/Player.h`, `src/Game/AudioGCN.cpp` +7 more |
| `vf_0x70` | 3 | 801ADDD8, 801B13F8, 801B6214 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/TVehicleBase.h`, `src/Game/BkNinja.cpp`, `src/Game/TVehicleBase.cpp` +2 more |
| `vf_0x78` | 3 | 801ADD58, 801B1388, 801B620C | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/TVehicleBase.h`, `src/Game/BkNinja.cpp`, `src/Game/TVehicleBase.cpp` +2 more |
| `vf_0x84` | 3 | 800C08B8, 800C193C, 800C3854 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +5 more |
| `Accelerate` | 2 | 801ACE34, 801B0B64 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/VehicleAirSaucer.cpp`, `src/Game/VehicleWalker.cpp` |
| `Activate` | 2 | 8012FED4, 80248A48 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Target.h`, `src/Game/BkChaos.cpp`, `src/Game/BkLarva.cpp` +6 more |
| `AddAtomic` | 2 | 8004FAA4, 80167944 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/GadgetParticle.h`, `src/Game/AdbManager.cpp`, `src/Game/GadgetParticle.cpp` |
| `AddBroken` | 2 | 800D56AC, 800D95EC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp`, `src/Game/RollCircle.cpp` |
| `AddCollider` | 2 | 80161CDC, 80162084 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp` |
| `AddMode` | 2 | 8000B904, 802704F4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraManagerUnit.h`, `src/Game/CameraFactory.cpp`, `src/Game/CameraManagerUnit.cpp` +1 more |
| `AddToWorld` | 2 | 800A481C, 8027E358 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerEffect.cpp`, `src/Game/PlayerShadowSuper.cpp`, `src/Game/UnkRenderer_800289B0.cpp` |
| `AdvanceSpin` | 2 | 8021AEC0, 80221E10 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecSmallCube.cpp`, `src/Game/ScatteringWeapon.cpp` |
| `AimHit` | 2 | 8005E014, 80350110 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponCannonBase.h`, `src/Game/EmbeddedWeapon.cpp`, `src/Game/PlayerShadowWeaponCannon.cpp` +1 more |
| `Alloc` | 2 | 8003DF84, 8010B278 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdLib.h`, `include/Game/CsdRCPtr.h`, `include/Game/TGi.h` +12 more |
| `Appear` | 2 | 802AC368, 80325BA0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `src/Game/BkNinja.cpp`, `src/Game/BkNinjaAI.cpp` +1 more |
| `ApplyRotation` | 2 | 80254688, 8033F3E4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/VacuumBomb.cpp`, `src/Game/VacuumContainer.cpp` |
| `ApplySettings` | 2 | 80359BC8, 8035A5CC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/SaveCycleCheck.cpp`, `src/Game/SaveCycleLoad.cpp` |
| `BeginFrame` | 2 | 80060578, 801BB3A8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiscErrorHandler.cpp`, `src/Game/TVehicleCarMove.cpp`, `src/Game/WeaponLockonBase.cpp` |
| `BindNodes` | 2 | 800B4328, 801FD348 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/NpcMotion.h`, `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp` +11 more |
| `Build` | 2 | 8029BE98, 80353FC8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/MemoryCardCtrl.cpp`, `src/Game/StageSequencePlayFlashback.cpp` |
| `CalcMatrix` | 2 | 80237F10, 8026ECC4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/VacuumObject.h`, `src/Game/ArkLaser.cpp`, `src/Game/EnemyVacuumObject.cpp` +4 more |
| `CanStand` | 2 | 8008D888, 8008EC04 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorSliding.cpp`, `src/Game/PlayerBehaviorSpinDash.cpp` |
| `Capture` | 2 | 80153F9C, 8042D7E8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EffectScreenBlurRW3.cpp`, `src/Game/ElecSearchLight.cpp` |
| `Catch` | 2 | 800DF2C0, 800DF4E8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Tornado.h`, `src/Game/Tornado.cpp`, `src/Game/TornadoCollision.cpp` |
| `ChangeHeight` | 2 | 8008D8C4, 8008EC40 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorSliding.cpp`, `src/Game/PlayerBehaviorSpinDash.cpp` |
| `ChangePhase` | 2 | 802B6470, 802E3ED4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/AdvPhaseManager.h`, `include/Game/SaveCycle.h`, `src/Game/AdvPhaseManager.cpp` +1 more |
| `CheckContacts` | 2 | 80112AF4, 802C977C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp`, `src/Game/RegularRing.cpp` |
| `CheckWall` | 2 | 8007F058, 80091598 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorEdgeHang.cpp`, `src/Game/PlayerBehaviorWallHang.cpp` |
| `ChooseBranch` | 2 | 800AC47C, 800AC4F4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerPath.cpp` |
| `Clamp` | 2 | 8002B2BC, 801E40D0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeBox.h`, `src/Game/RangeBox.cpp`, `src/Game/TPauseManager.cpp` |
| `ClearCallback` | 2 | 80078654, 801B50E8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerAttack.cpp`, `src/Game/VehicleAttack.cpp` |
| `ClearContact` | 2 | 80094104, 80334DDC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColliMove.h`, `src/Game/PlayerBase.cpp`, `src/Game/PlayerCharaColliMove.cpp` +2 more |
| `ComputeAxes` | 2 | 80254724, 8033F474 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/VacuumBomb.cpp`, `src/Game/VacuumContainer.cpp` |
| `Contains` | 2 | 80095EC4, 801A68C0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaosAI.cpp`, `src/Game/BkGiant.cpp` +31 more |
| `Create10` | 2 | 800557F0, 80056B3C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `Create4` | 2 | 80052A44, 80056D1C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletHoming.cpp` |
| `Create6` | 2 | 80055960, 80056C7C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `Create9` | 2 | 8005584C, 80056B8C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletGun.cpp`, `src/Game/BulletHoming.cpp` |
| `CreateBodyCollider` | 2 | 801ADB50, 801B115C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/VehicleAirSaucer.cpp`, `src/Game/VehicleWalker.cpp` |
| `CreateColliders` | 2 | 801BAA4C, 802D6DC8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonPartsBody.cpp`, `src/Game/TVehicleCarMove.cpp` |
| `CreateNodes` | 2 | 800636AC, 8022F154 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/UnkMotion_8022F058.cpp`, `src/Game/WeaponModel.cpp` |
| `CreateObjs` | 2 | 800D5750, 802DCAF0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecFootingRotate.cpp`, `src/Game/RollCircle.cpp` |
| `CreatePart` | 2 | 801B8F04, 801FD030 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/NpcMotion.h`, `include/Game/TVehicleCar.h`, `src/Game/NpcAmyMotion.cpp` +13 more |
| `CreateScene` | 2 | 80172F9C, 8036BCAC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `include/Game/PjsEventAction.h`, `src/Game/PjsEventActionManager.cpp` +1 more |
| `CreateWeapon` | 2 | 80221520, 802CC400 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/VehicleAirBolt.cpp`, `src/Game/WeaponLaserRifle.cpp` |
| `Deallocate` | 2 | 800423F4, 80364024 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdLib.h`, `include/Game/CsdRCPtr.h`, `src/Game/TCsdSystem.cpp` +2 more |
| `Disappear` | 2 | 802AC2F8, 80325864 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `src/Game/BkNinja.cpp`, `src/Game/BkNinjaAI.cpp` +1 more |
| `DrawLayer` | 2 | 80047194, 8035EA74 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/LandManager.cpp`, `src/Game/csdLoader.cpp` |
| `DrawLines` | 2 | 80202BA0, 80340D10 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvSynopsis.cpp`, `src/Game/ResultTask.cpp` |
| `EndEvent` | 2 | 802D466C, 803120EC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonBehaviorEvent.cpp`, `src/Game/EggLastMechAIState.cpp` |
| `EnterState` | 2 | 800D231C, 800D3E74 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PowerDeviceCage.cpp`, `src/Game/PowerDeviceNaked.cpp` |
| `Erase` | 2 | 800C4A24, 80179CBC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PooledList.h`, `src/Game/BossAfterCtrl.cpp`, `src/Game/BossCtrl.cpp` +1 more |
| `EraseNode` | 2 | 800C4A48, 80158554 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ElecSecurityCode.h`, `src/Game/CharaColliManager.cpp`, `src/Game/DebugDisp.cpp` +1 more |
| `FadeIn` | 2 | 800624F4, 8028C284 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggPierrot.cpp`, `src/Game/WeaponLockonMark.cpp` |
| `FindFrames` | 2 | 801463D8, 80255310 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggBalloon.cpp`, `src/Game/EscapePlane.cpp` |
| `FindGround` | 2 | 8015F358, 8031D0D8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ContainerBreak.cpp`, `src/Game/DiablonPartsBeam.cpp`, `src/Game/GadgetCrash3D.cpp` |
| `FindPath` | 2 | 801B03A8, 803166EC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/GunLift.cpp`, `src/Game/VehicleAirSaucer.cpp` |
| `FindScene` | 2 | 8035BD9C, 8036CCEC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `src/Game/csdAccess.cpp`, `src/Game/csdmProject.cpp` |
| `FireMissile` | 2 | 802875D8, 8029CC48 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggShadowAndroid.h`, `include/Game/GunBigfoot.h`, `src/Game/EggShadowAndroid.cpp` +1 more |
| `Flush` | 2 | 80028754, 8040E048 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectSystem.h`, `include/Game/SonicteamPeripheral.h`, `src/Game/EffectSystemUSA.cpp` +1 more |
| `Fly` | 2 | 8020B868, 802EB0C4 | identifier is also a class/namespace name in symbols.txt | `src/Game/PlayerBehaviorFly.cpp`, `src/Game/PlayerBehaviorSuper.cpp`, `src/Game/ThrowBomb.cpp` |
| `FollowGround` | 2 | 80094FA8, 80335634 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerCharaColliMove.cpp`, `src/Game/VehicleCharaColliMove.cpp` |
| `Generate` | 2 | 804272E8, 80428DFC | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectParticle.h`, `include/Effect/System/EffectRay.h`, `src/Game/EffectParticle.cpp` +1 more |
| `GetActionTime` | 2 | 8017D798, 80196650 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggPawn.h`, `src/Game/EggPawn.cpp`, `src/Game/GunRobot.cpp` |
| `GetActionType` | 2 | 8017D7C0, 80196678 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggPawn.h`, `src/Game/EggPawn.cpp`, `src/Game/GunRobot.cpp` |
| `GetAlpha` | 2 | 801A79F0, 8020BF8C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ThrowBomb.h`, `src/Game/EggPierrot.cpp`, `src/Game/EnemyShield.cpp` +1 more |
| `GetAppearType` | 2 | 8017C8C4, 801954DC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggPawn.h`, `include/Game/GunRobot.h`, `src/Game/EggPawn.cpp` +3 more |
| `GetAttributes` | 2 | 800C0808, 800C1F6C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `GetBody` | 2 | 80095F78, 801B92D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TVehicleCarMove.h`, `src/Game/PlayerCharaColliImpl.cpp`, `src/Game/TVehicleCar.cpp` +1 more |
| `GetColor` | 2 | 80369460, 8036ACF0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| `GetContact` | 2 | 800940F8, 80334DD0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColliMove.h`, `src/Game/PlayerBase.cpp`, `src/Game/PlayerCharaColliMove.cpp` +2 more |
| `GetCornerColor` | 2 | 803691B4, 8036AC84 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| `GetCurrentRequest` | 2 | 801CCC34, 80270950 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraManagerUnit.h`, `src/Game/CameraManagerUnit.cpp`, `src/Game/StageCameraPostProcess.cpp` |
| `GetDashAttackState` | 2 | 8017E6F8, 8028FAF8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggPawnAI.cpp`, `src/Game/EggPierrotAI.cpp` |
| `GetDirectory` | 2 | 80361738, 80361798 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdFileSystem.h`, `include/Game/CsdProject.h`, `src/Game/csdFileSystem.cpp` +2 more |
| `GetEyeRate` | 2 | 8000ADC8, 80358C18 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CameraAdjust.h`, `include/Game/PJSCameraAdjust.h`, `src/Game/AdjustCosRot.cpp` +1 more |
| `GetHalfHeight` | 2 | 8002F2C0, 80032914 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeCapsule.h`, `include/Game/RangeCylinder.h`, `src/Game/RangeCapsule.cpp` +1 more |
| `GetHandle` | 2 | 80039ED4, 8027AB1C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharacterFiles.h`, `include/Game/HandleUser.h`, `src/Game/CharacterFiles.cpp` +9 more |
| `GetHide` | 2 | 80369690, 8036AD9C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/csdmMotionPattern.cpp`, `src/Game/csdmNode.cpp` |
| `GetImpl` | 2 | 800631A4, 803477CC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/VehicleGun.cpp`, `src/Game/WeaponModel.cpp` |
| `GetMotionTime` | 2 | 8022FCA4, 802C8F98 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdModelBase.h`, `src/Game/BirdBase.cpp`, `src/Game/BirdModelBase.cpp` +1 more |
| `GetMoveSpeedRatio` | 2 | 8017D7E8, 801966A0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggPawn.h`, `src/Game/EggPawn.cpp`, `src/Game/GunRobot.cpp` |
| `GetMuzzle` | 2 | 80225FA0, 80277620 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponVacuumBase.h`, `src/Game/VacuumObject.cpp`, `src/Game/WeaponSpecialVacuumEgg.cpp` +1 more |
| `GetNearAttackState` | 2 | 8017FF68, 80187300 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BkSoldierAI.cpp`, `src/Game/GunSoldierAI.cpp` |
| `GetOff` | 2 | 8007DDA4, 801BA5A8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorDriveVehicle.cpp`, `src/Game/TVehicleCarMove.cpp` |
| `GetOffVehicle` | 2 | 8018D178, 802AC6D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/BkSoldier.h`, `src/Game/BkNinja.cpp` +1 more |
| `GetOwner` | 2 | 8023851C, 803674F8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/VacuumObject.cpp`, `src/Game/csdmProject.cpp` +2 more |
| `GetPart` | 2 | 80172D90, 801A366C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PjsEventActionScene.h`, `src/Game/EnemyModel.cpp`, `src/Game/UnkEventCharaList_80172D4C.cpp` |
| `GetPartMatrix` | 2 | 8019448C, 801A0C58 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaos.cpp`, `src/Game/BkGiant.cpp` +9 more |
| `GetRange` | 2 | 802F1C08, 8040ECA8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BulletChaosSpear.h`, `include/Game/Enemy.h`, `include/Game/EnemyAI.h` +3 more |
| `GetResult` | 2 | 8029BC10, 802E4774 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/SaveCycle.h`, `src/Game/EggLastMechSlot.cpp`, `src/Game/MemoryCardCtrl.cpp` +4 more |
| `GetShapeCount` | 2 | 800C07C8, 800C18BC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +3 more |
| `GetTimeLimit` | 2 | 8016B228, 802C8AF4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `include/Game/TimerMission.h`, `src/Game/Mission.cpp` +1 more |
| `GetVelocity` | 2 | 800940D0, 80334DA8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColliMove.h`, `src/Game/PlayerBase.cpp`, `src/Game/PlayerCharaColliMove.cpp` +2 more |
| `GetWarpAngle` | 2 | 802AD7B4, 802AD7D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `src/Game/BkNinja.cpp`, `src/Game/BkNinjaAI.cpp` |
| `GetWarpPosition` | 2 | 802AD810, 802AD840 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `src/Game/BkNinja.cpp`, `src/Game/BkNinjaAI.cpp` |
| `GetWeaponAttackState` | 2 | 8017E5A0, 8018626C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggPawnAI.cpp`, `src/Game/GunRobotAI.cpp` |
| `GetWeaponType` | 2 | 8017C8BC, 8023B1B4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkGiant.h`, `include/Game/EggPawn.h`, `include/Game/Enemy.h` +17 more |
| `GiveItem` | 2 | 800E8438, 8010DE60 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Balloon.cpp`, `src/Game/SetItem.cpp` |
| `GiveWeapon` | 2 | 800ADDD8, 8023B214 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerShadowWeapon.h`, `include/Game/PlayerWeaponBase.h`, `src/Game/PlayerShadow.cpp` +2 more |
| `Hang` | 2 | 8007F52C, 80131760 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Coaster.cpp`, `src/Game/PlayerBehaviorEdgeHang.cpp` |
| `HasRequest` | 2 | 80270920, 8033A8CC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossSonic.h`, `include/Game/CameraManagerUnit.h`, `src/Game/BossSonicControlAI.cpp` +2 more |
| `HitSide` | 2 | 8002FF34, 80033960 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/RangeCapsule.h`, `include/Game/RangeCylinder.h`, `src/Game/RangeCapsule.cpp` +1 more |
| `HitTest` | 2 | 80052614, 80055504 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletGun.cpp` |
| `Hover` | 2 | 801B0910, 80263578 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/FootingBreak.cpp`, `src/Game/VehicleAirSaucer.cpp` |
| `Idle` | 2 | 800B2C70, 801B0014 | identifier is also a class/namespace name in symbols.txt | `src/Game/DebugListener.cpp`, `src/Game/DiablonBehaviorIdle.cpp`, `src/Game/EggLastMechAIState.cpp` +3 more |
| `Initialize0` | 2 | 80052BC0, 80056EE8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletHoming.cpp` |
| `Initialize1` | 2 | 80052BBC, 80056EC0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletHoming.cpp` |
| `Initialize2` | 2 | 80052BB8, 80056E98 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/BulletHoming.cpp` |
| `Initialize4` | 2 | 80052BB0, 80064E2C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletCannon.cpp`, `src/Game/WeaponRocketLauncher.cpp` |
| `Integrate` | 2 | 801587A8, 801F68E8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecBlock.cpp`, `src/Game/ElecFireWall.cpp` |
| `IsBlocking` | 2 | 8006DC80, 80156BA8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecSecurityCode.cpp`, `src/Game/NpcControlRestartFollow.cpp` |
| `IsBroken` | 2 | 800D56D8, 800D9618 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp`, `src/Game/RollCircle.cpp` |
| `IsCharacterInRange` | 2 | 800DC884, 801F9FF8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecCristalWallSwitch.cpp`, `src/Game/StoneStatue.cpp` |
| `IsEmpty` | 2 | 80330FC0, 803358C0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BossCtrlUnit.h`, `include/Game/SavePointSelect.h`, `src/Game/BossCallbackContainer.cpp` +1 more |
| `IsEnemyInRange` | 2 | 800CCBBC, 80227080 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ArkCannon.cpp`, `src/Game/FleetHolder.cpp` |
| `IsFacingTarget` | 2 | 802E76A8, 8031C30C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonDesireBeam.cpp`, `src/Game/DiablonDesireMove.cpp` |
| `IsGround` | 2 | 800F8FAC, 8011EB7C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ContainerBehavior.cpp`, `src/Game/SetWeapon.cpp` |
| `IsInside` | 2 | 8003A550, 80102408 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TBlockManage.h`, `src/Game/Fan.cpp`, `src/Game/TBlockManage.cpp` |
| `IsMotionEnd` | 2 | 801435A8, 801440A0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Door.cpp` |
| `IsPlayerAway` | 2 | 80148248, 80312888 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggLastMech.h`, `src/Game/EggLastMechCamera.cpp`, `src/Game/Elevator.cpp` |
| `IsRequested` | 2 | 8003AA30, 801CA8A0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/StageCameraManager.h`, `include/Game/TBlockManage.h`, `src/Game/StageCameraHandle.cpp` +2 more |
| `IsTimed` | 2 | 8016AA90, 802C8AFC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Mission.h`, `include/Game/TimerMission.h`, `src/Game/CountMission.cpp` +1 more |
| `IsValid` | 2 | 80238600, 803333E8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecPanel.cpp`, `src/Game/PlayerCharaColliMove.cpp`, `src/Game/PlayerControlUserInput.cpp` +6 more |
| `IsWeaponHidden` | 2 | 80073A20, 8007721C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Npc.h`, `include/Game/Player.h`, `src/Game/EffBelt.cpp` +27 more |
| `Issue` | 2 | 801389D0, 80139F98 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/MonsterCharInfo.h`, `src/Game/Monster.cpp`, `src/Game/MonsterControl.cpp` |
| `LineTest` | 2 | 800582AC, 801B995C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletHoming.cpp`, `src/Game/TVehicleCarMove.cpp` |
| `LoadModel` | 2 | 802568B0, 802CDF28 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BaseDoor.cpp`, `src/Game/DebugDisp.cpp`, `src/Game/EnemyRender.cpp` +1 more |
| `LoadModels` | 2 | 802E0F60, 80302410 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BASwitch.cpp`, `src/Game/DebugDisp.cpp` |
| `LoadParts` | 2 | 80063AE8, 8022F54C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/UnkMotion_8022F058.cpp`, `src/Game/WeaponModel.cpp` |
| `LoadWhenReady` | 2 | 800B4B44, 801FD3F0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/NpcMotion.h`, `src/Game/NpcAmyMotion.cpp`, `src/Game/NpcBeeMotion.cpp` +12 more |
| `MakeSearch` | 2 | 800ABDF8, 800ABEA4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerPath.cpp` |
| `Off` | 2 | 8033DCE0, 8033E370 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerBarrier.h`, `src/Game/PlayerBarrier.cpp`, `src/Game/PlayerEffect.cpp` |
| `OnFall` | 2 | 800D8238, 800D8D0C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `OnFallStart` | 2 | 800D8D10, 800DA874 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `OnIK` | 2 | 800B42A8, 8023A000 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowMotion.cpp`, `src/Game/PlayerShadowWeapon.cpp` |
| `OnReload` | 2 | 800D8244, 800D9278 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `OnRollEnd` | 2 | 800D81FC, 800DA7B4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `OnStart` | 2 | 8036F97C, 8036FAB8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/csdmScene.cpp`, `src/Game/csdmSceneObserver.cpp` +1 more |
| `OnTexturesLoaded` | 2 | 80171580, 80350898 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp`, `src/Game/Result2PAction.cpp` |
| `PlayFireSound` | 2 | 8027530C, 802763F8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponSpecialOmochaoGun.cpp`, `src/Game/WeaponWormShooter.cpp` |
| `PlayMotions` | 2 | 802DA838, 802DB03C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Diablon.h`, `src/Game/DiablonPartsBody.cpp`, `src/Game/DiablonPartsModelBase.cpp` |
| `PlayStaffroll` | 2 | 802D10C4, 803549B4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/StageSequencePlayHard.cpp`, `src/Game/StageSequencePlayStory.cpp` |
| `PlayStage` | 2 | 802D1B08, 80354BCC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/StageSequencePlayHard.cpp`, `src/Game/StageSequencePlayStory.cpp` |
| `Process` | 2 | 801C6D1C, 801C70D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PJSCameraMode.h`, `src/Game/CameraModeFixLook.cpp`, `src/Game/CameraModeFixLook2.cpp` +3 more |
| `Rebuild` | 2 | 8036872C, 804367E0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/EffectShimmerRW3.cpp`, `src/Game/csdmMotionPalette.cpp` +1 more |
| `ReleaseContent` | 2 | 800F6F2C, 800FA014 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ContainerHard.cpp`, `src/Game/ContainerNormal.cpp` |
| `ReleaseExternalMode` | 2 | 801C9304, 801CAF2C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/StageCameraManager.h`, `src/Game/StageCameraList.cpp`, `src/Game/StageCameraManager.cpp` |
| `ReleasePath` | 2 | 80082D4C, 80177494 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/StageManager.h`, `src/Game/PlayerBehaviorGround.cpp`, `src/Game/StageManager.cpp` |
| `ReloadTime` | 2 | 8005E07C, 803501CC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/WeaponCannonBase.h`, `src/Game/EmbeddedWeapon.cpp`, `src/Game/EnemyWeapon.cpp` +2 more |
| `RemoveBroken` | 2 | 800D55E8, 800D8DAC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp`, `src/Game/RollCircle.cpp` |
| `RemoveFromWorld` | 2 | 800A47D0, 801635D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/GadgetModelInfo.h`, `src/Game/GadgetModelInfo.cpp`, `src/Game/PlayerEffect.cpp` +2 more |
| `RemoveSubject` | 2 | 8036542C, 8036B9FC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/csdmNode.cpp`, `src/Game/csdmScene.cpp` |
| `ResizeToScale` | 2 | 80158984, 801F6AC4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecBlock.cpp`, `src/Game/ElecFireWall.cpp` |
| `SearchNode` | 2 | 8035BBA0, 8035BD78 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `src/Game/csdAccess.cpp`, `src/Game/csdmProject.cpp` |
| `SearchScene` | 2 | 8035C108, 8035C260 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdProject.h`, `src/Game/csdAccess.cpp`, `src/Game/csdmProject.cpp` |
| `SetAttributes` | 2 | 800C0890, 800C3444 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +13 more |
| `SetBlend` | 2 | 8035F164, 803632E4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdLib.h`, `include/Game/CsdPlatformRW.h`, `src/Game/PlayerMotion.cpp` +2 more |
| `SetCollider` | 2 | 801B5858, 801B6F0C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/TVehicleBase.cpp`, `src/Game/VehicleAttack.cpp` |
| `SetContact` | 2 | 8009414C, 80334E24 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColliMove.h`, `src/Game/PlayerBase.cpp`, `src/Game/PlayerCharaColliMove.cpp` +2 more |
| `SetDebugColor` | 2 | 800C0A20, 800C1CB8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +4 more |
| `SetDirectory` | 2 | 80361768, 803617DC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdFileSystem.h`, `include/Game/CsdProject.h`, `src/Game/csdFileSystem.cpp` +2 more |
| `SetEffect` | 2 | 80267DBC, 8027CD80 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ThrowObject.h`, `src/Game/EnemyVacuumBullet.cpp`, `src/Game/ThrowContainer.cpp` +3 more |
| `SetExternalMode` | 2 | 801C934C, 801CAFA0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/StageCameraManager.h`, `src/Game/StageCameraList.cpp`, `src/Game/StageCameraManager.cpp` |
| `SetFilter` | 2 | 8035F180, 803636C8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdLib.h`, `include/Game/CsdTexListRW.h`, `src/Game/csdLoader.cpp` +1 more |
| `SetIKCallback` | 2 | 8006C09C, 800B4CDC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerWeaponBase.h`, `src/Game/NpcSonicMotion.cpp`, `src/Game/PlayerShadowMotion.cpp` +1 more |
| `SetKey` | 2 | 80297E18, 8040E330 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/MemoryCardCrypt.h`, `src/Game/MemoryCardCrypt.cpp`, `src/Game/MemoryCardCtrl.cpp` +1 more |
| `SetLayout` | 2 | 80271D84, 80361C30 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/ScreenHolder.h`, `src/Game/CameraScreenSet.cpp`, `src/Game/RenderStatic.cpp` +1 more |
| `SetMotionNode` | 2 | 802DA85C, 802DB204 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Diablon.h`, `src/Game/DiablonPartsBody.cpp`, `src/Game/DiablonPartsModelBase.cpp` |
| `SetNode` | 2 | 80077B90, 8034F250 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/VehicleEffect.h`, `src/Game/PlayerAttack.cpp`, `src/Game/VehicleAirBolt.cpp` +4 more |
| `SetPath` | 2 | 80082D9C, 800ACFF8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorGround.cpp`, `src/Game/PlayerPath.cpp` |
| `SetPattern` | 2 | 8035CDCC, 80365F84 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/csdLoader.cpp`, `src/Game/csdmMotionPattern.cpp` +1 more |
| `SetPlayer` | 2 | 8016DE3C, 8034C7BC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/MissionManager.h`, `include/Game/VibrationManagerUnit.h`, `src/Game/Mission.cpp` +6 more |
| `SetSlot` | 2 | 800B019C, 800B08D4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerShadowMotion.cpp`, `src/Game/PlayerShadowMotionHand.cpp` |
| `SetTexture` | 2 | 8035F1C8, 803637CC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdLib.h`, `include/Game/CsdTexListRW.h`, `src/Game/csdLoader.cpp` +1 more |
| `SetTime` | 2 | 800B00F0, 80171DB8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PjsEventActionScene.h`, `src/Game/PjsEventActionScene.cpp`, `src/Game/PlayerShadowMotion.cpp` +2 more |
| `SetVisible` | 2 | 80172064, 8017262C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PjsEventActionScene.h`, `src/Game/GiHPGaugeEnemy.cpp`, `src/Game/GiMissionTarget.cpp` +3 more |
| `SetWeapon` | 2 | 800605A4, 8023A5A8 | identifier is also a class/namespace name in symbols.txt | `include/Game/PlayerShadowWeapon.h`, `src/Game/PlayerShadowWeapon.cpp`, `src/Game/SetWeapon.cpp` +2 more |
| `SetWeaponPose` | 2 | 8006C090, 800B5008 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerWeaponBase.h`, `src/Game/NpcSonicMotion.cpp`, `src/Game/PlayerShadowMotion.cpp` +1 more |
| `SetWrap` | 2 | 8035F19C, 80363724 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdLib.h`, `include/Game/CsdTexListRW.h`, `src/Game/csdLoader.cpp` +1 more |
| `SetupNodes` | 2 | 802BB5EC, 802DAC70 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvStoryLibrary.cpp`, `src/Game/DiablonPartsModelBase.cpp` |
| `SetupPart` | 2 | 80063828, 8022F2DC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/UnkMotion_8022F058.cpp`, `src/Game/WeaponModel.cpp` |
| `SetupTarget` | 2 | 80109ECC, 802077A0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/HintRing.cpp`, `src/Game/SetHintCollision.cpp` |
| `Shatter` | 2 | 8021ADC0, 80267164 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecRollHexa.cpp`, `src/Game/ElecSmallCube.cpp` |
| `ShowBroken` | 2 | 800E40C8, 8014042C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BreakWall.cpp`, `src/Game/BreakableOrnament.cpp` |
| `ShowHint` | 2 | 80173C70, 802F2D34 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcHint.cpp`, `src/Game/PjsEventActionManager.cpp` |
| `ShowParts` | 2 | 80154DA0, 80248AE0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecAccessPanel.cpp`, `src/Game/ElecSearchLight.cpp` |
| `ShowRandomHint` | 2 | 802F299C, 802F2A9C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcHint.cpp`, `src/Game/PlayerExecuter.cpp` |
| `Slide` | 2 | 80082FF4, 8026F0BC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorGround.cpp`, `src/Game/SweepMove.cpp` |
| `Spin` | 2 | 802305C0, 802313C4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecKyuu.cpp`, `src/Game/ElecWakka.cpp` |
| `Spring` | 2 | 802A08A0, 802A1288 | identifier is also a class/namespace name in symbols.txt | `include/Game/EggMecaCtrlUnit.h`, `src/Game/EggMecaCtrlUnit.cpp`, `src/Game/Spring.cpp` |
| `StartEffects` | 2 | 8020E488, 802D7010 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonPartsBody.cpp`, `src/Game/WalkerModel.cpp` |
| `StartEvent` | 2 | 802D4768, 80312174 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonBehaviorEvent.cpp`, `src/Game/EggLastMechAIState.cpp` |
| `StartFlame` | 2 | 8023DE98, 8023EA80 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponTorch.cpp` |
| `StartMatch` | 2 | 802C0F0C, 802D0174 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvBattleMode.cpp`, `src/Game/StageSequencePlay2PThree.cpp` |
| `StartStage` | 2 | 802C4334, 802D1BA0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvSelectMode.cpp`, `src/Game/StageSequencePlayStory.cpp` |
| `StartStory` | 2 | 802BBCB8, 803416C4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvStoryLibrary.cpp`, `src/Game/AdvSynopsis.cpp` |
| `StateDestroyed` | 2 | 800E8A78, 800EAB28 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/VehicleBatteryArmy.cpp`, `src/Game/VehicleBatteryBlackKiller.cpp` |
| `StateRun` | 2 | 800E8AF4, 800EABA4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/VehicleBatteryArmy.cpp`, `src/Game/VehicleBatteryBlackKiller.cpp` |
| `StopFlame` | 2 | 8023DDF8, 8023E9E0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponTorch.cpp` |
| `StopVoice` | 2 | 802DB8B4, 80305CA8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerSoundBase.h`, `src/Game/AudioManagerTask.cpp`, `src/Game/PlayerBehaviorChaosBlast.cpp` +22 more |
| `Swing` | 2 | 80149E08, 80358F40 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdjustCosRot.cpp`, `src/Game/FootingMovable.cpp` |
| `TestHit` | 2 | 8011A04C, 80357CC4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggLastMechFeverRing.cpp`, `src/Game/ScatteringRing.cpp` |
| `ToAimSpace` | 2 | 800B66E8, 80206ADC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/PlayerWeaponBase.h`, `src/Game/BossSonicTarget.cpp`, `src/Game/PlayerNpcTarget.cpp` +4 more |
| `Track` | 2 | 80153A94, 801C51D4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CameraModeLookFront.cpp`, `src/Game/ElecSearchLight.cpp` |
| `TurnToPlayer` | 2 | 8006C550, 800B33D8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcSonicMotion.cpp`, `src/Game/PlayerShadowMotion.cpp` |
| `TypeId` | 2 | 8011FCD0, 8023B548 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CharCommand.h`, `include/Game/WeaponBase.h`, `include/Game/WeaponItem.h` +90 more |
| `UnkHintSwap` | 2 | 801FBAF4, 801FBB6C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/UnkHintManager.h` |
| `UpdateAim` | 2 | 801462F8, 80268414 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggBalloon.cpp`, `src/Game/WatchCamera.cpp` |
| `UpdateAttachments` | 2 | 800D9F4C, 800DA9C8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PoleHolder.cpp` |
| `UpdateBeam` | 2 | 8022C574, 802A2438 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EggMecaCtrlUnit.h`, `src/Game/EggMecaCtrlUnit.cpp`, `src/Game/SecurityLaser.cpp` |
| `UpdateCollision` | 2 | 802C8158, 8033C6E8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/ElecCircuitExit.cpp`, `src/Game/SetSeLoop.cpp` |
| `UpdateDestination` | 2 | 8006EEF0, 80338B04 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BossSonicDesireMove.cpp`, `src/Game/NpcControlSonicType.cpp` |
| `UpdateFlame` | 2 | 8023DF10, 8023EAF8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponTorch.cpp` |
| `UpdateLanding` | 2 | 802C9230, 802CB190 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp`, `src/Game/BirdModelBase.cpp` |
| `UpdateLines` | 2 | 800BB3B4, 80340DA4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TGiPause.h`, `src/Game/AdvSynopsis.cpp`, `src/Game/folderStoryRoute.cpp` |
| `UpdateLook` | 2 | 80246A7C, 80247BFC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/GravityChangeSwitch.cpp`, `src/Game/GravityChangeZone.cpp` |
| `UpdateModels` | 2 | 800A53D0, 8027E70C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerEffect.cpp`, `src/Game/PlayerShadowSuper.cpp` |
| `UpdateNext` | 2 | 802ECF8C, 802EEC4C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/TimerMessage.h`, `src/Game/CountMessage.cpp`, `src/Game/TimerMessage.cpp` |
| `UpdatePoint` | 2 | 80120434, 80159238 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Spring.cpp`, `src/Game/SpringPanel.cpp` |
| `UpdateRide` | 2 | 8007E51C, 8020EA14 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorDriveVehicle.cpp`, `src/Game/WalkerModel.cpp` |
| `UpdateRotation` | 2 | 8027D928, 802C98F4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BirdBase.h`, `src/Game/BirdBase.cpp`, `src/Game/ThrowObject.cpp` |
| `UpdateScale` | 2 | 8012AF2C, 80277578 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/WeaponSpecialVacuumEgg.cpp`, `src/Game/Weight.cpp` |
| `UpdateSound` | 2 | 80149CBC, 801BDA84 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/FootingMovable.cpp`, `src/Game/TVehicleCarMove.cpp` |
| `WaitLoad` | 2 | 80177FC8, 802EB39C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/StageManager.h`, `src/Game/PlayerBehaviorSuper.cpp`, `src/Game/StageManager.cpp` |
| `WaitMessage` | 2 | 8035A2D0, 8035ACEC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/SaveCycleCheck.cpp`, `src/Game/SaveCycleLoad.cpp` |
| `WaitSave` | 2 | 802D104C, 80354930 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/StageSequencePlayHard.cpp`, `src/Game/StageSequencePlayStory.cpp` |
| `Walk` | 2 | 8006E4B8, 800B36F8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcControlSonicType.cpp`, `src/Game/PlayerShadowMotion.cpp` |
| `erase` | 2 | 80158250, 801FB708 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/list, src/PowerP | `include/Game/ElecSecurityCode.h`, `include/Game/PathData.h`, `include/Game/PtrVector.h` +43 more |
| `kTransparentAttribute` | 2 | 805F45AC, 805F46DC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Door.cpp`, `src/Game/FootingMovable.cpp` |
| `ms_instance` | 2 | 805EDF80, 805EE10C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CameraModeMtnViewer.cpp`, `src/Game/DebugListener.cpp`, `src/Game/DefaultDebugListener.cpp` +1 more |
| `s_color` | 2 | 805EBED0, 805EFAAC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvStoryLibrary.cpp`, `src/Game/LightColli.cpp`, `src/Game/ThrowBomb.cpp` |
| `s_cursor` | 2 | 80584538, 80584560 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvSelectMode.cpp`, `src/Game/AdvTitle.cpp`, `src/Game/ManagerImpGc.cpp` +1 more |
| `s_debrisFile` | 2 | 805E5E38, 805EA6B0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CandleStick.cpp`, `src/Game/FootingBreak.cpp` |
| `s_debrisFileName` | 2 | 805E5474, 805ECCBC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BAGunShip.cpp`, `src/Game/CaptureCage.cpp` |
| `s_deleteTag` | 2 | 80585A28, 80585B48 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/CsdScene.h`, `src/Game/csdTexListRW.cpp`, `src/Game/csdmScene.cpp` |
| `s_events` | 2 | 8050BEB0, 805584D4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonBehaviorEvent.cpp`, `src/Game/EggLastMechAIState.cpp` |
| `s_fastSpeed` | 2 | 805EE278, 805EE414 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BulletHoming.cpp`, `src/Game/PlayerBehaviorGround.cpp` |
| `s_flags` | 2 | 805EE6CC, 805EF960 | file-static name also appears in headers: include/Game/Enemy.h | `include/Game/Enemy.h`, `src/Game/ActStageController.cpp`, `src/Game/SetAdapterState.cpp` |
| `s_frameColor` | 2 | 805EBED4, 805EC6F4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvStoryLibrary.cpp`, `src/Game/SaveCycleMessage.cpp` |
| `s_heightStep` | 2 | 805EE4A4, 805EE4B4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/PlayerBehaviorSliding.cpp`, `src/Game/PlayerBehaviorSpinDash.cpp` |
| `s_ids` | 2 | 805003A4, 805F5A18 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AirBoltModel.cpp`, `src/Game/AirWingModel.cpp` |
| `s_keys` | 2 | 80557AA4, 8057FB80 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvSelectMode.cpp`, `src/Game/SecretKey.cpp` |
| `s_layout` | 2 | 80573340, 805859A8 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/TMessageDisp.cpp`, `src/Game/csdScreen.cpp` |
| `s_minScale` | 2 | 805EE38C, 805EE89C | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/Balloon.cpp`, `src/Game/PlayerBehaviorChaosBlast.cpp` |
| `s_motionSets` | 2 | 804CD5D0, 80500390 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AirBoltModel.cpp`, `src/Game/AirWingModel.cpp` |
| `s_motionTable` | 2 | 804CD5E4, 805003C0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AirBoltModel.cpp`, `src/Game/AirWingModel.cpp` |
| `s_one` | 2 | 805E3EE0, 805EC8EC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcControlSonicType.cpp`, `src/Game/PlayerBehaviorSuper.cpp` |
| `s_param` | 2 | 8053B5E8, 80557F58 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/VehicleAirBolt.cpp`, `src/Game/VehicleAirWing.cpp` |
| `s_parent` | 2 | 8058597C, 805EE0AC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/TMovieManager.cpp`, `src/Game/csdMatrix.cpp` |
| `s_parts` | 2 | 804EC0EC, 80511C20 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/NpcEggMonitorMotion.cpp`, `src/Game/PlayerShadowMotionSub.cpp` |
| `s_paths` | 2 | 8054CFA0, 8055C870 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/BKTankController.cpp`, `src/Game/EggBalloonController.cpp` |
| `s_screen` | 2 | 8056EE5C, 805859C4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/CameraManager.cpp`, `src/Game/GameSystem.cpp`, `src/Game/csdScreen.cpp` |
| `s_sides` | 2 | 804B52E4, 80558B28 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/DiablonPartsChargeMeter.cpp`, `src/Game/TGiHissatu.cpp` |
| `s_stageEffects` | 2 | 8055EF40, 805EF240 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/GadgetStageData.cpp`, `src/Game/GroundEffectTracker.cpp` |
| `s_storyColor` | 2 | 805EBFFC, 805F2FC4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/AdvSelectMode.cpp`, `src/Game/folderStoryRoute.cpp` |
| `s_turn` | 2 | 805F004C, 805F01AC | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/EggBalloonController.cpp`, `src/Game/EscapePlaneController.cpp` |
| `swap` | 2 | 801FBB8C, 801FBBAC | identifier also used in library code: include/boost/function/function_base.hpp, include/boost/function/functio | `include/Game/AttackIgnoreList.h`, `include/Game/MissionManager.h`, `include/Game/PlayerMotionEvent.h` +92 more |
| `vf18` | 2 | 80028BA4, 80437C14 | shared name (virtual overrides / overloads / same name in several classes) | `include/Effect/System/EffectManager.h`, `include/Game/ResourceOneFile.h`, `src/Game/DarkSpinEntrance.cpp` +4 more |
| `vfAI_0x50` | 2 | 8019CF6C, 8028E8FC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkGiant.h`, `include/Game/EnemyAI.h`, `src/Game/BkGiantAI.cpp` +1 more |
| `vfAI_0x60` | 2 | 80187F34, 8019CB4C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/EnemyAI.h`, `include/Game/GunSoldier.h`, `src/Game/EnemyBaseAI.cpp` +1 more |
| `vfCtrl_0x08` | 2 | 8019B420, 8019EB08 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/EnemyAI.h`, `src/Game/Enemy.cpp` +2 more |
| `vfCtrl_0x0C` | 2 | 8019B424, 8019E710 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/EnemyAI.h`, `src/Game/Enemy.cpp` +1 more |
| `vfCtrl_0x10` | 2 | 8017C3C8, 8019DBC0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/EnemyAI.h`, `src/Game/BkChaos.cpp` +28 more |
| `vfCtrl_0x14` | 2 | 8019B428, 8019DAF0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/EnemyAI.h`, `src/Game/Enemy.cpp` +1 more |
| `vfCtrl_0x18` | 2 | 8019B430, 8019DA0C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/EnemyAI.h`, `src/Game/Enemy.cpp` +2 more |
| `vfCtrl_0x1C` | 2 | 80196628, 8019D660 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/EnemyAI.h`, `src/Game/BkChaosAI.cpp` +7 more |
| `vfCtrl_0x20` | 2 | 8017B50C, 8017C680 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `include/Game/EnemyAI.h`, `src/Game/BkChaos.cpp` +13 more |
| `vfDisp_0x18` | 2 | 8019B3B4, 801A0C8C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyDispCommon.cpp` +2 more |
| `vfDisp_0x1C` | 2 | 8017CC74, 801A0CB0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaos.cpp`, `src/Game/BkGiant.cpp` +9 more |
| `vfDisp_0x20` | 2 | 8017B5B0, 80181038 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLargeAI.cpp`, `src/Game/EggPawn.cpp` +3 more |
| `vfDisp_0x28` | 2 | 8019B3BC, 801A0BBC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyDispCommon.cpp` +2 more |
| `vfDisp_0x2C` | 2 | 8019B3DC, 801A0B48 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyDispCommon.cpp` +2 more |
| `vfDisp_0x30` | 2 | 80188E0C, 801A0BB4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyBaseAI.cpp` +3 more |
| `vfDisp_0x34` | 2 | 8019B3FC, 801A0BAC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyDispCommon.cpp` +1 more |
| `vfDisp_0x38` | 2 | 8019B404, 801A1BF4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaos.cpp`, `src/Game/BkGiant.cpp` +15 more |
| `vfDisp_0x3C` | 2 | 8017F234, 801A0AFC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkGiantAI.cpp`, `src/Game/BkNinjaAI.cpp` +8 more |
| `vfDisp_0x58` | 2 | 8017B614, 8019B41C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp`, `src/Game/Enemy.cpp` +1 more |
| `vfDisp_0x5C` | 2 | 80191CF4, 801A128C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWorm.h`, `include/Game/Enemy.h`, `src/Game/BkWorm.cpp` +1 more |
| `vfMove_0x08` | 2 | 8019B438, 801A5CBC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyMoveCommon.cpp` +1 more |
| `vfMove_0x14` | 2 | 8017B580, 8019B440 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp`, `src/Game/Enemy.cpp` +1 more |
| `vfMove_0x18` | 2 | 8019588C, 801A5760 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggShadowAndroidAI.cpp`, `src/Game/EnemyMoveCommon.cpp` +2 more |
| `vfMove_0x1C` | 2 | 8019B448, 801A5734 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyMoveCommon.cpp` |
| `vfMove_0x28` | 2 | 8017B588, 8019B458 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp`, `src/Game/EggShadowAndroidAI.cpp` +2 more |
| `vfMove_0x2C` | 2 | 8017B590, 8017CAC0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp` |
| `vfMove_0x30` | 2 | 8017B598, 8017CAC8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp`, `src/Game/EnemyDispCommon.cpp` |
| `vfMove_0x34` | 2 | 8019B460, 801A560C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyMoveCommon.cpp` +1 more |
| `vfPara_0x08` | 2 | 8019B464, 801A64E4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyDispCommon.cpp` +2 more |
| `vfPara_0x0C` | 2 | 8019B46C, 801A64AC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` |
| `vfPara_0x10` | 2 | 8019B474, 801A6470 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` |
| `vfPara_0x14` | 2 | 8019B47C, 801A6434 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` |
| `vfPara_0x18` | 2 | 8019B484, 801A63F0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` |
| `vfPara_0x1C` | 2 | 8019B48C, 801A6384 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyDispCommon.cpp` +3 more |
| `vfPara_0x24` | 2 | 8019B494, 801A6340 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` |
| `vfPara_0x28` | 2 | 8019B49C, 801A631C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` |
| `vfPara_0x2C` | 2 | 8019B4A4, 801A62F8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` |
| `vfPara_0x30` | 2 | 8019B4AC, 801A62D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` |
| `vfPara_0x34` | 2 | 8019AD04, 801A62B4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyBaseAI.cpp` +1 more |
| `vfPara_0x38` | 2 | 8019B4B4, 801A63C4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` +1 more |
| `vfPara_0x3C` | 2 | 80192B58, 801A63A4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkGiant.cpp`, `src/Game/BkNinja.cpp` +6 more |
| `vfPara_0x40` | 2 | 8017B8E4, 8019B4BC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaos.cpp`, `src/Game/BkGiant.cpp` +13 more |
| `vfPara_0x44` | 2 | 8017B8EC, 8019B4C0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp`, `src/Game/Enemy.cpp` +1 more |
| `vfPara_0x70` | 2 | 8019B4F0, 801A6250 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyMoveCommon.cpp` +1 more |
| `vfPara_0x74` | 2 | 8019B4F8, 801A6230 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyParamCommon.cpp` +1 more |
| `vfSet_0x08` | 2 | 8017B538, 8018EBA0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkNinja.cpp`, `src/Game/BkSoldier.cpp` +2 more |
| `vfSet_0x0C` | 2 | 8017B540, 8019B350 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp`, `src/Game/Enemy.cpp` +1 more |
| `vfSet_0x10` | 2 | 8017B548, 80180BE4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaosAI.cpp`, `src/Game/BkWingLargeAI.cpp` +7 more |
| `vfSet_0x14` | 2 | 8019B358, 801A6E84 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/EnemyBaseAI.cpp` +2 more |
| `vfSet_0x18` | 2 | 80187CB8, 801A6E44 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EnemyBaseAI.cpp`, `src/Game/GunSoldierAI.cpp` +1 more |
| `vfSet_0x24` | 2 | 8019B364, 801A6EC4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/Enemy.cpp`, `src/Game/TEnemySetTask.cpp` |
| `vfSet_0x28` | 2 | 8017B554, 8019B368 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp`, `src/Game/Enemy.cpp` +1 more |
| `vfStat_0x14` | 2 | 8018F8B8, 801A8440 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EnemyStatusCommon.cpp` +2 more |
| `vfStat_0x18` | 2 | 8018F8BC, 801A83D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EnemyStatusCommon.cpp` +2 more |
| `vfStat_0x20` | 2 | 8017B61C, 8017DE34 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaosAI.cpp`, `src/Game/BkGiantAI.cpp` +19 more |
| `vfStat_0x24` | 2 | 8017B6F8, 801811BC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkNinja.cpp`, `src/Game/BkWingLarge.cpp` +11 more |
| `vfStat_0x28` | 2 | 8017B708, 8017FA70 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkGiantAI.cpp`, `src/Game/BkNinjaAI.cpp` +9 more |
| `vfStat_0x2C` | 2 | 8017B700, 8017DE3C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaosAI.cpp`, `src/Game/BkGiantAI.cpp` +18 more |
| `vfStat_0x30` | 2 | 8017B710, 8017C3C4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaos.cpp`, `src/Game/BkGiant.cpp` +13 more |
| `vfStat_0x34` | 2 | 8017B720, 801801A4 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkSoldierAI.cpp`, `src/Game/BkWingLarge.cpp` +5 more |
| `vfStat_0x40` | 2 | 8017B728, 8018F8C8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkNinja.cpp`, `src/Game/BkWingLarge.cpp` +6 more |
| `vfStat_0x44` | 2 | 8018F8D0, 801A8494 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EggPierrot.cpp` +2 more |
| `vfStat_0x48` | 2 | 8017B730, 8018F8D8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EggPawn.cpp` +2 more |
| `vfStat_0x4C` | 2 | 8017B738, 80187810 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkGiant.cpp`, `src/Game/BkNinja.cpp` +10 more |
| `vfStat_0x50` | 2 | 8017B740, 8018F8E0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EggPawn.cpp` +3 more |
| `vfStat_0x58` | 2 | 8017B750, 8018F8F0 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWingLarge.h`, `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp` +7 more |
| `vfStat_0x5C` | 2 | 8017B758, 8018F8F8 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EggPawn.cpp` +2 more |
| `vfStat_0x60` | 2 | 8017B760, 8018F900 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkGiant.cpp`, `src/Game/BkNinja.cpp` +8 more |
| `vfStat_0x64` | 2 | 8017B768, 8018F908 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EggPawn.cpp` +2 more |
| `vfStat_0x6C` | 2 | 8017B778, 8018F918 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/BkWingSmall.cpp` +4 more |
| `vfStat_0x74` | 2 | 8017B780, 8017C758 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkGiant.cpp`, `src/Game/BkNinja.cpp` +9 more |
| `vfStat_0x78` | 2 | 8018F924, 801A8388 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EnemyStatusCommon.cpp` +1 more |
| `vfStat_0x7C` | 2 | 8017B7D8, 80182840 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWorm.h`, `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp` +6 more |
| `vfStat_0x80` | 2 | 8017B788, 8018795C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/BkWingSmall.cpp` +6 more |
| `vfStat_0x84` | 2 | 8017B790, 8018F92C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EggPawn.cpp` +2 more |
| `vfStat_0x88` | 2 | 8017B7B4, 8018F930 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EggPawn.cpp` +1 more |
| `vfStat_0x8C` | 2 | 8017B7FC, 8018F934 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkNinja.cpp`, `src/Game/BkWingLarge.cpp` +2 more |
| `vfStat_0x90` | 2 | 8018283C, 801A7F64 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWorm.h`, `include/Game/Enemy.h`, `src/Game/BkNinja.cpp` +4 more |
| `vfStat_0x94` | 2 | 8018F938, 801A8608 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp`, `src/Game/EnemyBaseAI.cpp` +1 more |
| `vfStat_0x9C` | 2 | 8018F940, 801A8504 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EnemyBaseAI.cpp` |
| `vfStat_0xA8` | 2 | 8017B83C, 801875B8 | identifier also names an inline function with local statics (vfStat_0xA8__13EnemyStatFuncFv) | `include/Game/Enemy.h`, `src/Game/BkGiant.cpp`, `src/Game/BkGiantAI.cpp` +6 more |
| `vfStat_0xAC` | 2 | 8017B844, 8018F94C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/BkChaos.cpp`, `src/Game/EggPawn.cpp` +1 more |
| `vfStat_0xB0` | 2 | 8017B84C, 8018F954 | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp`, `src/Game/EnemyDispCommon.cpp` |
| `vfStat_0xB4` | 2 | 8017B854, 8018F95C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/Enemy.h`, `src/Game/EggPawn.cpp`, `src/Game/EnemyBaseAI.cpp` |
| `vfStat_0xC4` | 2 | 8017B8CC, 801904AC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkWingLarge.h`, `include/Game/Enemy.h`, `src/Game/BkWingLarge.cpp` +2 more |
| `vfStat_0xCC` | 2 | 8017B8D4, 802ACBBC | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/BkNinja.h`, `include/Game/Enemy.h`, `src/Game/BkNinja.cpp` +2 more |
| `vf_0x24C` | 2 | 8017C3D4, 801953B0 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/EggPawn.h`, `include/Game/EnemyWalker.h`, `include/Game/GunRobot.h` +3 more |
| `vf_0x250` | 2 | 8017C3CC, 801953A8 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/EggPawn.h`, `include/Game/EnemyWalker.h`, `include/Game/GunRobot.h` +5 more |
| `vf_0x254` | 2 | 8017C70C, 80195684 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/EggPawn.h`, `include/Game/EnemyWalker.h`, `include/Game/GunRobot.h` +3 more |
| `vf_0x80` | 2 | 800C0A50, 800C2158 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColli.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +4 more |
| `vf_0x8C` | 2 | 800C132C, 800C30F0 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColliBaseCharInfo.h`, `include/Game/CharaColliBody.h`, `include/Game/CharaColliGeneral.h` +4 more |
| `Advertise` | 1 | 802BDE40 | identifier is also a class/namespace name in symbols.txt | `src/Game/AdvTitle.cpp`, `src/Game/Advertise.cpp`, `src/Game/UnkSystemManager_801E2128.cpp` |
| `EndNode` | 1 | 800C1E80 | identifier is also a class/namespace name in symbols.txt | `include/Game/CharaColliGeneral.h`, `include/Game/UnkSingletons.h` |
| `FindEntry` | 1 | 8035C0AC | identifier also used in library code: src/RenderWare/RwPluginStream.c | `include/Game/CsdScene.h`, `src/Game/SonicteamMotionRegistry.cpp`, `src/Game/csdAccess.cpp` +2 more |
| `GetMoveOnPathState` | 1 | 801822B0 | identifier also names an inline function with local statics (GetMoveOnPathState__13FlyerCommonAIFv) | `include/Game/EnemyFlyer.h`, `src/Game/BkWingLargeAI.cpp`, `src/Game/BkWingSmallAI.cpp` +1 more |
| `Instance` | 1 | 80129504 | identifier is also a class/namespace name in symbols.txt | `src/Game/GameSystem.cpp`, `src/Game/Npc.cpp`, `src/Game/NpcControlRestartFollow.cpp` +6 more |
| `RemoveHead` | 1 | 8035BF0C | identifier also used in library code: src/dolphin/os/OSThread.c | `src/Game/csdAccess.cpp`, `src/dolphin/os/OSThread.c` |
| `Stick` | 1 | 801C3994 | identifier is also a class/namespace name in symbols.txt | `src/Game/CameraModeGeneral.cpp`, `src/Game/Stick.cpp`, `src/Game/WeaponStick.cpp` |
| `Test` | 1 | 802D58FC | identifier is also a class/namespace name in symbols.txt | `include/Game/BKTankController.h`, `include/Game/BossSonic.h`, `include/Game/CommandCollision.h` +133 more |
| `Throw` | 1 | 8020BFBC | identifier is also a class/namespace name in symbols.txt | `include/Game/ThrowBomb.h`, `src/Game/EggPierrot.cpp`, `src/Game/HeavyDog0510CtrlUnit.cpp` +2 more |
| `capacity` | 1 | 801FBD4C | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/vector, src/Rend | `include/Game/AttackIgnoreList.h`, `include/Game/PooledList.h`, `include/Game/PtrVector.h` +12 more |
| `fabsf` | 1 | 8000A9A0 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Include/cmath | `src/Game/CameraModeGeneral.cpp`, `src/Game/CameraState.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Include/cmath` |
| `first` | 1 | 801FBDA4 | identifier also used in library code: include/CRI/c5.h, include/TRK_MINNOW_DOLPHIN/msghndlr.h, include/TRK_MIN | `include/CRI/c5.h`, `include/Game/PtrVector.h`, `include/Game/UnkHintManager.h` +91 more |
| `insert` | 1 | 80152768 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/iterator, src/Po | `include/Game/PathData.h`, `include/Game/PtrVector.h`, `src/Game/CameraFactory.cpp` +26 more |
| `insert_unique` | 1 | 801530BC | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map, src/PowerPC | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map_impl` +2 more |
| `modff` | 1 | 8035C630 | plain lower-case word used in 2 files (likely locals/fields too) | `src/Game/SonicUSAAngle.cpp`, `src/Game/csdLoader.cpp` |
| `node_alloc` | 1 | 80153020 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/list, src/PowerP | `src/Game/ElecBar.cpp`, `src/Game/PathData.cpp`, `src/Game/UnkPathManager_8001B494.cpp` +5 more |
| `push_front` | 1 | 802E0A34 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/iterator, src/Po | `src/Game/DebugDisp.cpp`, `src/Game/StageCameraManager.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/iterator` +1 more |
| `reserve` | 1 | 801FBDA8 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/vector | `include/Game/PtrVector.h`, `include/Game/UnkHintManager.h`, `src/Game/AdbManager.cpp` +33 more |
| `s_defaults` | 1 | 805858B4 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/SetManagerTask.cpp`, `src/Game/csdAccess.cpp` |
| `s_fileSystem` | 1 | 805859A0 | shared name (virtual overrides / overloads / same name in several classes) | `src/Game/TMovieManager.cpp`, `src/Game/csdFileSystem.cpp`, `src/Game/csdRW.cpp` |
| `s_result` | 1 | 805F070C | shared name (virtual overrides / overloads / same name in several classes) | `include/Game/SaveCycle.h`, `src/Game/SaveCycle.cpp`, `src/Game/VehicleCarResource.cpp` |
| `second` | 1 | 801FBD70 | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/list, src/PowerP | `include/Game/CsdProject.h`, `include/Game/PtrVector.h`, `include/Game/UnkHintManager.h` +46 more |
| `value_alloc` | 1 | 8015302C | identifier also used in library code: src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map, src/PowerPC | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map_impl` +2 more |
| `vf_0x29C` | 1 | 80197228 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/GunSoldier.h`, `src/Game/GunSoldier.cpp` |
| `vf_0x2A0` | 1 | 801971FC | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/GunSoldier.h`, `src/Game/GunSoldier.cpp` |
| `vf_0x90` | 1 | 800C3A18 | vf_0x.. slot name shared by every override of that slot (non-standard placeholder; needs a ruling on virtual-s | `include/Game/CharaColliGeneral.h`, `src/Game/CharaColliGeneralBone.cpp` |

## Invented type names

Class names in symbols.txt that no RTTI string (and no library header) names, with the number of symbols
whose mangled name contains them. Most are non-polymorphic types (no vtable, so no RTTI exists to name
them) and some are project vocabulary the briefs use (`Vec3f`, `Mtx34f`, `Vector3`, `PooledList`).
Under the ruling they would become `Unk<Kind>_<address>` with `tools/rename_class.py`; the plan does not
touch them (no single address names a type, and the owner should choose the address and kind).

| Type | Symbols | First address | Declared in |
|---|---:|---|---|
| `Vec3f` | 423 | 0x8000A9E8 | `include/Effect/System/EffectCommandExec.h`, `include/Effect/System/EffectElement.h` +102 more |
| `Weapon::ShotInfo` | 70 | 0x80051D10 | `include/Game/BulletChaosSpear.h`, `include/Game/WeaponBase.h` +1 more |
| `Mtx34f` | 63 | 0x8002B608 | `include/Effect/System/EffectCommandExec.h`, `include/Effect/System/EffectElement.h` +41 more |
| `Chao::CSD::LessName` | 61 | 0x8003F0A8 | `include/Game/CsdProject.h` |
| `MemoryCard` | 52 | 0x8029A228 | `include/Game/MemoryCardCtrl.h` |
| `UnkTree` | 52 | 0x8011928C | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeDestroy.h` +1 more |
| `Mission::MissionInfo` | 48 | 0x8016C2AC | `include/Game/MissionManager.h` |
| `Chao::CSD::SCastIndex` | 47 | 0x803647A0 | `include/Game/CsdScene.h` |
| `TPjsSceneTour::Motion` | 44 | 0x8003D3A8 | `include/Game/CsdSceneCtrl.h` |
| `UnkDeltaMorphClump` | 43 | 0x801DE058 | `src/Game/DeltaMorphAnimManagerTask.cpp` |
| `UnkUVAnimClump` | 43 | 0x801EB5CC | `src/Game/TextureUVAnimManagerTask.cpp` |
| `GadgetParticle::ParticleEntry` | 42 | 0x80166C14 | `include/Game/GadgetParticle.h` |
| `ResourceRequest` | 42 | 0x80069B24 | `include/Game/ResourceOneFileReq.h` |
| `Chao::CSD::SCast` | 41 | 0x8035CDCC | `include/Game/CsdLib.h`, `include/Game/CsdScene.h` |
| `GadgetModelPart` | 41 | 0x8015FB10 | `include/Game/GadgetModelInfo.h` |
| `@unnamed@EffectKage_cpp@::KageMatrix` | 40 | 0x80356830 | `src/Game/EffectKage.cpp` |
| `GadgetModelCollider` | 40 | 0x8015FB84 | `include/Game/GadgetModelInfo.h` |
| `GadgetModelMotion` | 40 | 0x8015FFCC | `include/Game/GadgetModelInfo.h` |
| `Vector3` | 36 | 0x80008E1C | `include/Game/Vector3.h` |
| `Chao::CSD::CMotionPattern` | 33 | 0x80365A40 | `include/Game/CsdScene.h` |
| `Chao::CSD::CProject` | 32 | 0x8003E808 | `include/Game/CsdProject.h`, `include/Game/CsdScene.h` +6 more |
| `Chao::CSD::RCDeleteTag` | 29 | 0x8003F4BC | `include/Game/CsdProject.h`, `include/Game/CsdRCPtr.h` +2 more |
| `Chao::CSD::SSceneInfo` | 28 | 0x8035CDCC | `include/Game/CsdLib.h`, `include/Game/CsdProject.h` +1 more |
| `AdvReal::StoryLibrary::Impl` | 27 | 0x802B9FE0 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Chao::CSD::CSceneFunctor` | 26 | 0x80365110 | `include/Game/CsdScene.h` |
| `Chao::CSD::CSceneObserver` | 25 | 0x80365018 | `include/Game/CsdScene.h` |
| `Player::Effect::Impl` | 25 | 0x800A28E4 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Chao::CSD::SCastInfo` | 24 | 0x8035CDCC | `include/Game/CsdLib.h`, `include/Game/CsdScene.h` |
| `PooledList` | 23 | 0x801792D8 | `include/Game/BossCtrlUnit.h`, `include/Game/PooledList.h` |
| `AdvReal::SelectMode::Screen` | 22 | 0x802C426C | `src/Game/AdvBattleMode.cpp`, `src/Game/AdvSelectMode.cpp` +1 more |
| `AdvReal::Title::Screen` | 22 | 0x802BCBC4 | `src/Game/AdvBattleMode.cpp`, `src/Game/AdvSelectMode.cpp` +1 more |
| `Chao::CSD::CNodeFunctor` | 20 | 0x8036AA48 | `include/Game/CsdScene.h` |
| `PooledListNode` | 20 | 0x8004E8D4 | `include/Game/PooledList.h` |
| `UnkMotion_8022F058::Impl` | 20 | 0x8022EFE8 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Chao::CSD::SReorder` | 19 | 0x8003E874 | `include/Game/CsdProject.h` |
| `SetCameraData` | 19 | 0x801C7D58 | `include/Game/SetCameraData.h` |
| `Vec2f` | 19 | 0x8000A9E8 | `include/Effect/System/EffectCommandExec.h`, `include/Effect/System/EffectShimmer.h` +9 more |
| `AdvReal::Option::Impl` | 18 | 0x802B7E68 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `RpAtomic` | 18 | 0x8004FAA4 | `include/Game/EffectRW3.h`, `include/Game/GadgetParticle.h` +3 more |
| `UnkHintListBase` | 18 | 0x8010B200 | `include/Game/UnkHintManager.h` |
| `__tree` | 18 | 0x80152554 | `src/Game/ElecBar.cpp`, `src/Game/ResourceManagerTask.cpp` +5 more |
| `AdvReal::BattleMode::Screen` | 17 | 0x802C0E44 | `src/Game/AdvBattleMode.cpp`, `src/Game/AdvSelectMode.cpp` +1 more |
| `SetCameraArea` | 17 | 0x801C88A8 | `include/Game/SetCameraData.h` |
| `Chao::CSD::CPtrList::iterator` | 16 | 0x8036550C | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `StageSequence::PlayStory::phaseImpl` | 16 | 0x802D0EA8 | `include/Game/StageSequence.h` |
| `Chao::CSD::CNodeObserver` | 15 | 0x803655F0 | `include/Game/CsdScene.h` |
| `Chao::CSD::CPtrList` | 15 | 0x80365094 | `include/Game/CsdScene.h` |
| `Player::BarrierImpl` | 15 | 0x8033DDC0 | `include/Game/PlayerBarrier.h` |
| `Player::Shadow::Super::Impl` | 15 | 0x8027E260 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `UnkTree::ValueAllocator` | 15 | 0x801198B4 | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h` |
| `Chao::CSD::SRenderState` | 14 | 0x8035EB70 | `include/Game/CsdProject.h` |
| `Player::Shadow::MotionHandImpl` | 14 | 0x800B007C | `src/Game/PlayerShadowMotion.cpp`, `src/Game/PlayerShadowMotionHand.cpp` |
| `Vehicle::BirdBase::BirdModelBase::Impl` | 14 | 0x802C8F90 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `AdvReal::Synopsis::Impl` | 13 | 0x80340C08 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Chao::CSD::CPlatformRW` | 13 | 0x80362DB0 | `include/Game/CsdPlatformRW.h` |
| `Player::Controller::Impl` | 13 | 0x8009EB78 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Chao::CSD::CSubject` | 12 | 0x803652BC | `include/Game/CsdScene.h` |
| `Chao::CSD::SMatrix` | 12 | 0x8035F84C | `include/Game/CsdLib.h` |
| `Mission::MissionManager` | 12 | 0x8016D89C | `include/Game/MissionManager.h` |
| `Mission::MissionState` | 12 | 0x802EBE68 | `include/Game/Mission.h` |
| `Player::Shadow::PlayerTarget::Impl` | 12 | 0x800B6974 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Chao::CSD::SSceneState` | 11 | 0x8035E15C | `include/Game/CsdLib.h`, `include/Game/CsdScene.h` |
| `Instance` | 11 | 0x805EE020 | `src/Game/GameSystem.cpp`, `src/Game/Npc.cpp` +7 more |
| `Player::Shadow::MotionEyeImpl` | 11 | 0x800B5BBC | `include/Game/PlayerShadowMotionEye.h` |
| `UnkModel_801A3E9C::Part` | 11 | 0x801A3C18 | `src/Game/EnemyModel.cpp`, `src/Game/UnkMotion_8022F058.cpp` +1 more |
| `Vibration::ManagerUnitImpl` | 11 | 0x8034C85C | `include/Game/VibrationManagerUnit.h` |
| `Weapon::Bullet::HitResult` | 11 | 0x80051B58 | `include/Game/WeaponBullet.h`, `include/Game/WeaponCannonBase.h` |
| `AdvReal::StaffRoll::Context` | 10 | 0x80342E00 | `include/Game/AdvStaffRoll.h` |
| `Chao::CSD::CFontList` | 10 | 0x80364538 | `include/Game/CsdProject.h`, `include/Game/CsdScene.h` |
| `Chao::CSD::RCPtr::RCObject::CFunctorBase` | 10 | 0x80364BE4 | `include/Game/CsdRCPtr.h` |
| `CharacterFileManager` | 10 | 0x8027A9A8 | `include/Game/CharacterFiles.h` |
| `MemoryCardFile` | 10 | 0x8029B93C | `include/Game/MemoryCardCtrl.h` |
| `SonicteamUSA::System::CharaColli::ColliShapeList` | 10 | 0x800C1A64 | `include/Game/CharaColliGeneral.h` |
| `VacuumObject::Impl` | 10 | 0x80238240 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `AdvReal::StaffRoll::Font` | 9 | 0x803424B0 | `include/Game/AdvStaffRoll.h` |
| `Chao::CSD::CFileSystem` | 9 | 0x80361798 | `include/Game/CsdFileSystem.h` |
| `Chao::CSD::CTexListRW` | 9 | 0x80363370 | `include/Game/CsdTexListRW.h`, `include/Game/CsdTexListRW2.h` |
| `Chao::CSD::CValue` | 9 | 0x8035C414 | `include/Game/CsdLib.h`, `include/Game/CsdScene.h` |
| `Chao::CSD::SMotion` | 9 | 0x8035E15C | `include/Game/CsdLib.h`, `include/Game/CsdScene.h` |
| `DebugDispList` | 9 | 0x802E0A34 | `src/Game/DebugDisp.cpp` |
| `Player::Shadow::Electric::Impl` | 9 | 0x8028D968 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `PooledList::iterator` | 9 | 0x801792E0 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `SaveCycle::Check::Impl` | 9 | 0x80359A3C | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `SaveCycle::Load::Impl` | 9 | 0x8035A440 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `StageSequence::PlayHard::phaseImpl` | 9 | 0x80354838 | `include/Game/StageSequence.h` |
| `Test::EffBelt::Impl` | 9 | 0x802DDCC0 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `UnkTree::Compare` | 9 | 0x801A2C94 | `include/Game/UnkSingletons.h` |
| `UnkTree::NodeAllocator` | 9 | 0x80119888 | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h` |
| `AdvReal::Logo::Impl` | 8 | 0x80343EC4 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `AdvReal::StaffRoll::Movie` | 8 | 0x80342E90 | `include/Game/AdvStaffRoll.h` |
| `Boss::Diablon::Executer::Impl` | 8 | 0x802D9ED0 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Chao::CSD::RCFreeTag` | 8 | 0x80369BB0 | `include/Game/CsdRCPtr.h` |
| `Chao::CSD::SFontList` | 8 | 0x80364620 | `include/Game/CsdProject.h`, `include/Game/CsdScene.h` |
| `Chao::CSD::SUserData` | 8 | 0x80364A04 | `include/Game/CsdScene.h` |
| `CollisionEffectImpl` | 8 | 0x80344598 | `include/Game/CollisionEffect.h` |
| `ElecSecurityCodeList::iterator` | 8 | 0x801581A4 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `ItemIcon::Manager` | 8 | 0x80344C8C | `include/Game/SetGenerator.h`, `include/Game/StageSequence.h` |
| `Player::Shadow::MotionSubImpl` | 8 | 0x8034F6D8 | `include/Game/PlayerShadowMotionSub.h` |
| `SaveCycle::Save::Impl` | 8 | 0x8035AE88 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `SetCameraDataManager` | 8 | 0x801C7E8C | `include/Game/SetCameraData.h`, `include/Game/StageCameraList.h` |
| `TOneFileAsyncManagerT` | 8 | 0x8004B114 | `src/Game/TOneFileAsync.cpp` |
| `Vehicle::BirdBase::UnkBirdPathImpl` | 8 | 0x801B43E0 | `include/Game/BirdBase.h` |
| `Weapon::Bullet::BulletManager::Impl` | 8 | 0x80058BF0 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Weapon::Bullet::HitCallback` | 8 | 0x80051DBC | `include/Game/WeaponBase.h`, `include/Game/WeaponBullet.h` |
| `__set::iterator` | 8 | 0x801524F4 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `BirdMotionTable` | 7 | 0x8022F058 | `include/Game/BirdModelBase.h`, `include/Game/UnkMotion_8022F058.h` |
| `BkChaos::ChibiList` | 7 | 0x802AF998 | `include/Game/BkChaos.h` |
| `Chao::CSD::CTexListRW2` | 7 | 0x80363E1C | `include/Game/CsdTexListRW2.h` |
| `Chao::CSD::RCFreeFunc` | 7 | 0x80368950 | `include/Game/CsdRCPtr.h` |
| `Chao::CSD::SLayerInfo` | 7 | 0x8035DE60 | `include/Game/CsdLib.h` |
| `ElecSecurityCodeList` | 7 | 0x8015711C | `include/Game/ElecSecurityCode.h` |
| `FogTable` | 7 | 0x8016A108 | `include/Game/FogTable.h` |
| `StageSequence::Play2PThree::phaseImpl` | 7 | 0x802D00AC | `include/Game/StageSequence.h` |
| `StageSequence::PlayFlashback::phaseImpl` | 7 | 0x80353F00 | `include/Game/StageSequence.h` |
| `Test::EffLocusMultiVtx::Impl` | 7 | 0x802DEA08 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Vehicle::TVehicleCarMove::Wheel` | 7 | 0x801B9B18 | `src/Game/TVehicleCarMove.cpp` |
| `Weapon::Bullet::BulletList` | 7 | 0x80058DB4 | `src/Game/BulletManagerTask.cpp` |
| `AdvReal::Option::OptionData` | 6 | 0x802B8F14 | `src/Game/AdvOption.cpp` |
| `AdvReal::StaffRoll::Text` | 6 | 0x80343908 | `include/Game/AdvStaffRoll.h` |
| `BkChaos::ChibiList::iterator` | 6 | 0x802AF980 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `Boss::Desire::DesireManager` | 6 | 0x803370C8 | `include/Game/BossDesireManager.h`, `include/Game/BossSonic.h` |
| `Boss::Diablon::Controller::Impl` | 6 | 0x802D5A50 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `CardMd5` | 6 | 0x80297FF4 | `include/Game/MemoryCardCrypt.h` |
| `Chao::CSD::CMotionPalette` | 6 | 0x8036706C | `include/Game/CsdScene.h` |
| `Chao::CSD::CObserver` | 6 | 0x80365054 | `include/Game/CsdScene.h` |
| `Chao::CSD::CPlatform` | 6 | 0x80361E80 | `include/Game/CsdLib.h`, `include/Game/CsdPlatformRW.h` |
| `Chao::CSD::CProject::iterator` | 6 | 0x8036C2D0 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `Chao::CSD::CScenePlayMode` | 6 | 0x80364F68 | `include/Game/CsdScene.h` |
| `Chao::CSD::SLayer` | 6 | 0x8035DE60 | `include/Game/CsdLib.h` |
| `CharacterFile` | 6 | 0x8027ACEC | `include/Game/CharacterFiles.h` |
| `DebugDispList::iterator` | 6 | 0x802E1258 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `GadgetPickup::PickupFlags` | 6 | 0x800EF008 | `include/Game/GadgetPickup.h` |
| `Mission::MissionTable` | 6 | 0x8016B384 | `include/Game/MissionManager.h` |
| `Player::Npc::BossSonicTarget::Impl` | 6 | 0x80295900 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Player::Npc::NpcTarget::Impl` | 6 | 0x80206FEC | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Player::Shadow::MotionHandImpl::Hand` | 6 | 0x800B0C00 | `src/Game/PlayerShadowMotionHand.cpp` |
| `PooledListPool` | 6 | 0x8004E870 | `include/Game/PooledList.h` |
| `RegularRing::RingElement` | 6 | 0x801120DC | `src/Game/RegularRing.cpp` |
| `RwFrame` | 6 | 0x8015D9BC | `include/Game/BlackDoomCtrlUnit.h`, `include/Game/DebugDispShape.h` +14 more |
| `SonicteamUSA::System::CharaColli::ColliShapeList::const_iterator` | 6 | 0x800C1DE4 | `include/Game/CharaColliGeneral.h` |
| `SonicteamUSA::System::CharaColli::ColliShapeList::iterator` | 6 | 0x800C1A4C | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `StageSequence::Play2POnce::phaseImpl` | 6 | 0x802CF9C8 | `include/Game/StageSequence.h` |
| `StageSequence::PlayEvent::phaseImpl` | 6 | 0x802D0718 | `include/Game/StageSequence.h` |
| `StageSequence::PlayOnce::phaseImpl` | 6 | 0x802D0AF4 | `include/Game/StageSequence.h` |
| `Test::LocusHistory` | 6 | 0x802DEECC | `src/Game/EffLocusMultiVtx.cpp` |
| `UnkHintCapPair` | 6 | 0x801FB264 | `include/Game/UnkHintManager.h` |
| `UnkHintList` | 6 | 0x80109E2C | `include/Game/UnkHintManager.h` |
| `UnkLightColliList_801E6500::iterator` | 6 | 0x801EDBE0 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `UnkPtrListOf_8001C6B0::const_iterator` | 6 | 0x8001C6B0 | `include/Game/CharaColliGeneral.h` |
| `UnkTreeNode` | 6 | 0x80119798 | `include/Game/UnkSingletons.h` |
| `Vehicle::EffectImpl` | 6 | 0x8034F320 | `include/Game/VehicleEffect.h` |
| `AdvReal::MemoryCheck::Checker` | 5 | 0x80305DB8 | `src/Game/AdvMemoryCheck.cpp` |
| `AdvReal::Movie::Player` | 5 | 0x802D33D4 | `include/Game/BossSonic.h`, `include/Game/BossSonicTarget.h` +23 more |
| `AttackObjectParam` | 5 | 0x80190D0C | `include/Game/BkWingLarge.h`, `include/Game/FlyingObject.h` |
| `BKTankController::TankPath` | 5 | 0x80322114 | `include/Game/BKTankController.h` |
| `Boss::Diablon::Parts::ModelDesc` | 5 | 0x802DAB6C | `include/Game/Diablon.h` |
| `Boss::Diablon::Parts::UnkModel_802DB4D0::Node` | 5 | 0x802DAC60 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +6 more |
| `BossCharaColli::Impl` | 5 | 0x80178E90 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `BossCtrl::Impl` | 5 | 0x80179ACC | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `BossTarget::Impl` | 5 | 0x8017ACF4 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `Chao::CSD::CFileSystemRW` | 5 | 0x80362BD4 | `include/Game/CsdFileSystem.h` |
| `Chao::CSD::CMemoryAllocRW` | 5 | 0x80363EE0 | `src/Game/csdRW.cpp` |
| `Chao::CSD::CStack` | 5 | 0x8035F84C | `src/Game/csdMatrix.cpp` |
| `Chao::CSD::SKey` | 5 | 0x8035C7D4 | `include/Game/CsdLib.h` |
| `Chao::CSD::SSceneNode` | 5 | 0x8035BA84 | `include/Game/CsdProject.h` |
| `EggBalloonController::BalloonPath` | 5 | 0x802749E8 | `include/Game/EggBalloonController.h` |
| `EscapePlaneController::PlanePath` | 5 | 0x8025F838 | `src/Game/EscapePlaneController.cpp` |
| `FogRequest` | 5 | 0x8016A108 | `include/Game/AdvStaffRoll.h`, `include/Game/FogTable.h` |
| `GadgetUtility::Watcher::Impl` | 5 | 0x80169860 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `NowLoadingScreen` | 5 | 0x801E26C8 | `include/Game/NowLoading.h` |
| `PickupCharInfo::GrabCallback` | 5 | 0x800F03D4 | `include/Game/PickupCharInfo.h` |
| `Player::CharaColliMove::Impl` | 5 | 0x80094AA8 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `SavePointSelect::SelectHandler` | 5 | 0x8011806C | `include/Game/SavePointSelect.h` |
| `SetGenerator::ManagerImpl` | 5 | 0x8027C61C | `src/Game/SetGenerator.cpp` |
| `ShootingGame::Balloon::Param` | 5 | 0x8013B270 | `include/Game/EggPawn.h` |
| `StageMovieScript` | 5 | 0x802D2DDC | `include/Game/StageSequence.h` |
| `UnkEnemyMotionCallback` | 5 | 0x801A4A48 | `src/Game/EnemyMotion.cpp`, `src/Game/EnemyRender.cpp` |
| `UnkMotion_8022F058::Impl::Node` | 5 | 0x8022F144 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +6 more |
| `UnkMotion_8022F058::Impl::Part` | 5 | 0x8022F2DC | `src/Game/EnemyModel.cpp`, `src/Game/UnkMotion_8022F058.cpp` +1 more |
| `Vehicle::CharaColliMove::Impl` | 5 | 0x80335328 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `WarpHole::WarpTable` | 5 | 0x801294D0 | `src/Game/WarpHole.cpp` |
| `Weapon::Bullet::BulletList::iterator` | 5 | 0x80058D9C | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `Weapon::Bullet::BulletManager` | 5 | 0x80058B5C | `include/Game/BulletManager.h` |
| `Weapon::UnkWeaponModelImpl_8006465C::Node` | 5 | 0x8006369C | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +6 more |
| `Weapon::UnkWeaponModelImpl_8006465C::Part` | 5 | 0x80063828 | `src/Game/EnemyModel.cpp`, `src/Game/UnkMotion_8022F058.cpp` +1 more |
| `__set` | 5 | 0x8015250C | `src/Game/ElecBar.cpp` |
| `__tree_value_allocator` | 5 | 0x80153028 | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map` |
| `AdvReal::BattleMode::Cursor` | 4 | 0x802C1024 | `src/Game/AdvBattleMode.cpp`, `src/Game/AdvSelectMode.cpp` +1 more |
| `Boss::Desire::DesireManager::Impl` | 4 | 0x803374A0 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `BossAfterCtrl::Impl` | 4 | 0x801F1C3C | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `BossMotion::Impl` | 4 | 0x8017A3E4 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `BossRender::Impl` | 4 | 0x8017A7B4 | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `CardDes` | 4 | 0x80297AB0 | `include/Game/MemoryCardCrypt.h` |
| `Chao::CSD::CMotion` | 4 | 0x8036716C | `include/Game/CsdScene.h` |
| `Chao::CSD::CPlatformRWGC` | 4 | 0x80363B80 | `src/Game/csdRW.cpp` |
| `Chao::CSD::CRasterArray` | 4 | 0x80363A60 | `include/Game/CsdTexListRW.h` |
| `Chao::CSD::CSceneFactory` | 4 | 0x8036BCAC | `include/Game/CsdProject.h` |
| `Chao::CSD::SProjectRoot` | 4 | 0x8035F694 | `include/Game/CsdProject.h` |
| `CharacterFileTable` | 4 | 0x8027AB54 | `include/Game/CharacterFiles.h` |
| `EnemyAttack::Desc` | 4 | 0x802B01B0 | `include/Game/EnemyAttack.h` |
| `EnemyHint` | 4 | 0x802FA9C0 | `include/Game/EnemyHint.h`, `include/Game/GunSoldier.h` |
| `Quatf` | 4 | 0x801B1DD4 | `include/Game/Player.h`, `include/Game/Quaternion.h` |
| `RwTexture` | 4 | 0x802E06A8 | `include/Game/AdvStaffRoll.h`, `include/Game/CsdRW.h` +7 more |
| `SaveCycle::CheckModule::Impl` | 4 | 0x8035966C | `include/Game/BirdModelBase.h`, `include/Game/BossDesireManager.h` +12 more |
| `SetCameraShape` | 4 | 0x801C7D3C | `include/Game/SetCameraData.h` |
| `Sonicteam::System::Peripheral::Pad2Keyboard::Key` | 4 | 0x8040E310 | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h` |
| `StageActionManager` | 4 | 0x800744DC | `include/Game/StageAction.h` |
| `TGameDefaultParamHandler` | 4 | 0x801E0168 | `src/Game/TGameDefaultParam.cpp` |
| `Test::BeltRing` | 4 | 0x802DE76C | `src/Game/EffBelt.cpp` |
| `ThrowContext` | 4 | 0x803A150C | `src/Runtime.PPCEABI.H/Gecko_ExceptionPPC.cp` |
| `UnkColliList_800C7768::iterator` | 4 | 0x800C4658 | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `Vibration::Pattern` | 4 | 0x8034A6E4 | `include/Game/VibrationPattern.h`, `include/Game/VibrationRequest.h` |
| `Vine::FireBallParam` | 4 | 0x8014E3E8 | `src/Game/Vine.cpp` |
| `__tree_iterator` | 4 | 0x80152548 | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map` +1 more |
| `__tree_node` | 4 | 0x80152F0C | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map` +1 more |
| `AdvReal::SelectMode::Cursor` | 3 | 0x802C7FC0 | `src/Game/AdvBattleMode.cpp`, `src/Game/AdvSelectMode.cpp` +1 more |
| `AdvReal::Title::Cursor` | 3 | 0x802BD7DC | `src/Game/AdvBattleMode.cpp`, `src/Game/AdvSelectMode.cpp` +1 more |
| `Catapult::CatapultHitContext` | 3 | 0x80142438 | `src/Game/Catapult.cpp` |
| `Chao::CSD::CPtrListPosition` | 3 | 0x80365560 | `include/Game/CsdScene.h` |
| `Chao::CSD::SNameIndex2` | 3 | 0x80366468 | `include/Game/CsdScene.h` |
| `EggLastMechFeverRing::RingParams` | 3 | 0x80357B10 | `src/Game/EggLastMechFeverRing.cpp`, `src/Game/RegularRing.cpp` |
| `EggPawnParam` | 3 | 0x8017D798 | `include/Game/EggPawn.h` |
| `GunRobotParam` | 3 | 0x80196650 | `include/Game/GunRobot.h` |
| `MWExceptionInfo` | 3 | 0x803A1DB8 | `src/Runtime.PPCEABI.H/Gecko_ExceptionPPC.cp` |
| `Player::Npc::BossSonic::BossSonicMode` | 3 | 0x8033A8B8 | `include/Game/BossSonic.h` |
| `Player::Shadow::MotionEyeBlink` | 3 | 0x800B62F8 | `src/Game/PlayerShadowMotionEye.cpp` |
| `RpMaterial` | 3 | 0x8004FC34 | `include/Game/rw/r3.h`, `include/Game/rw/r4.h` +1 more |
| `ScatteringRing::ScatterParams` | 3 | 0x8011A9D8 | `src/Game/ScatteringRing.cpp` |
| `ScreenRect` | 3 | 0x80045EFC | `include/Game/ScreenRect.h` |
| `ScreenViewport` | 3 | 0x80273298 | `src/Game/ScreenViewport.cpp` |
| `SweepVector` | 3 | 0x8026EF38 | `src/Game/SweepMove.cpp` |
| `Test::BeltPoint` | 3 | 0x802DE894 | `src/Game/EffBelt.cpp` |
| `UnkHintCapStorage` | 3 | 0x801FB294 | `include/Game/UnkHintManager.h` |
| `UnkPathObjectMessage` | 3 | 0x80145BB8 | `include/Game/PathObject.h` |
| `UnkTree::BeginPair` | 3 | 0x801A2FD8 | `include/Game/UnkSingletons.h` |
| `UnkTree::EndNode` | 3 | 0x801A3044 | `include/Game/CharaColliGeneral.h`, `include/Game/UnkSingletons.h` |
| `UnkTree::HeaderPair` | 3 | 0x801A3014 | `include/Game/UnkSingletons.h` |
| `UnkTree::SizeBase` | 3 | 0x801A3080 | `include/Game/UnkSingletons.h` |
| `UnkTree::SizePair` | 3 | 0x801A3050 | `include/Game/UnkSingletons.h` |
| `UnkTreeNodeBase` | 3 | 0x801A323C | `include/Game/UnkSingletons.h`, `include/Game/UnkTreeMap.h` |
| `Vehicle::TVehicleCarMove::State` | 3 | 0x801B9B18 | `include/Game/FogTable.h`, `include/Game/TVehicleCamera.h` |
| `__tree_node_allocator` | 3 | 0x80152FFC | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map` +1 more |
| `@unnamed@PlayerEffect_cpp@::RangeEntry` | 2 | 0x800A3DEC | `src/Game/PlayerEffect.cpp` |
| `Cage::CageHitContext` | 2 | 0x800F23B8 | `src/Game/Cage.cpp` |
| `CaptureCage::CaptureCageHitContext` | 2 | 0x800F3690 | `src/Game/CaptureCage.cpp` |
| `CatchStickHitContext` | 2 | 0x800F4C4C | `src/Game/CatchStick.cpp` |
| `Chao::CSD::RwTexture` | 2 | 0x80363B54 | `include/Game/AdvStaffRoll.h`, `include/Game/CsdRW.h` +7 more |
| `Chao::CSD::SCastMotion` | 2 | 0x8035DAA8 | `include/Game/CsdLib.h` |
| `CircusBall::CircusBallHitContext` | 2 | 0x8012F804 | `src/Game/CircusBall.cpp` |
| `CollisionResultList` | 2 | 0x8026EF38 | `src/Game/CameraModeGeneral.cpp`, `src/Game/CharaColliBase.cpp` +16 more |
| `DashPanel::DashPanelHitContext` | 2 | 0x800FF168 | `src/Game/DashPanel.cpp` |
| `DashRing::DashRingHitContext` | 2 | 0x801002D0 | `src/Game/DashRing.cpp` |
| `ElecBarHitContext` | 2 | 0x80150B4C | `src/Game/ElecBar.cpp` |
| `ElecCircuitColliHitContext` | 2 | 0x8033BBB4 | `src/Game/ElecCircuitColli.cpp` |
| `ElecCircuitEntranceHitContext` | 2 | 0x801F7ECC | `src/Game/ElecCircuitEntrance.cpp` |
| `ElecSearchLightHitContext` | 2 | 0x80154450 | `src/Game/ElecSearchLight.cpp` |
| `EnemyMotionTable` | 2 | 0x801A7D90 | `include/Game/EnemyRender.h` |
| `EnemyTargetEntry` | 2 | 0x80319B8C | `src/Game/EnemyStatusCommon.cpp`, `src/Game/EnemyTarget.cpp` |
| `EnergyCore::EnergyCoreHitContext` | 2 | 0x801017BC | `src/Game/EnergyCore.cpp` |
| `Fan::FanHitContext` | 2 | 0x80103228 | `src/Game/Fan.cpp` |
| `FireRing::FireRingHitContext` | 2 | 0x801353F8 | `src/Game/FireRing.cpp` |
| `FlyingObjectMotion` | 2 | 0x80190D0C | `include/Game/BkWingLarge.h`, `include/Game/FlyingObject.h` |
| `GadgetParticle::ParticleEntryList` | 2 | 0x801677BC | `include/Game/GadgetParticle.h` |
| `Gong::GongHitContext` | 2 | 0x80137504 | `src/Game/Gong.cpp` |
| `GunBeetleGun` | 2 | 0x80194A08 | `include/Game/GunBeetle.h` |
| `HealingUnit::HealData` | 2 | 0x80107590 | `src/Game/HealingUnit.cpp` |
| `JumpBoard::JumpBoardHitContext` | 2 | 0x8010E64C | `src/Game/JumpBoard.cpp` |
| `LongSpring::LongSpringHitContext` | 2 | 0x8010F664 | `src/Game/LongSpring.cpp` |
| `Mission::MessageInfo` | 2 | 0x802ED8F0 | `include/Game/MissionMessage.h`, `include/Game/TimerMessage.h` |
| `Player::Control::CommandPair` | 2 | 0x8009FA8C | `src/Game/PlayerControlUserInput.cpp` |
| `PoisonGas::PoisonGasHitContext` | 2 | 0x80110A28 | `src/Game/PoisonGas.cpp` |
| `RegularRing::RingParams` | 2 | 0x80112CBC | `src/Game/EggLastMechFeverRing.cpp`, `src/Game/RegularRing.cpp` |
| `Result2PRequest` | 2 | 0x80350870 | `src/Game/Result2PAction.cpp` |
| `Rocket::RiderSearch` | 2 | 0x80115BDC | `src/Game/Rocket.cpp` |
| `RwIm3DVertex` | 2 | 0x802DF368 | `include/Game/rw/r4.h`, `include/Game/rw/r5.h` |
| `RwMatrix` | 2 | 0x8016F73C | `include/Game/DebugDispShape.h`, `include/Game/EffectRW3.h` +8 more |
| `SavePoint::SaveSearch` | 2 | 0x801178A8 | `src/Game/SavePoint.cpp` |
| `ScreenPoint` | 2 | 0x80045EFC | `include/Game/ScreenRect.h` |
| `SetManager` | 2 | 0x800CAF90 | `src/Game/SetManagerTask.cpp` |
| `Sonicteam::System::Peripheral::PadState` | 2 | 0x80358938 | `include/Game/SonicteamPeripheral.h` |
| `Spring::SpringHitContext` | 2 | 0x80120390 | `src/Game/Spring.cpp` |
| `SpringPanelHitContext` | 2 | 0x801591AC | `src/Game/SpringPanel.cpp` |
| `StretchGrass::StretchGrassHitContext` | 2 | 0x8014C4BC | `src/Game/StretchGrass.cpp` |
| `SweepFilter` | 2 | 0x8027DC44 | `src/Game/ThrowObject.cpp` |
| `TGameDefaultParam::Option` | 2 | 0x801E0588 | `src/Game/AdvOption.cpp`, `src/Game/AdvPhaseManager.cpp` +1 more |
| `TGiHissatu::Side` | 2 | 0x800BDC04 | `src/Game/TGiHissatu.cpp` |
| `TaskTime` | 2 | 0x8004EE64 | `include/Game/Task.h` |
| `UnkAttackIgnoreList_80053340::iterator` | 2 | 0x80054D4C | `include/Game/AttackIgnoreList.h`, `include/Game/CharaColliGeneral.h` +10 more |
| `UnkFrameEffectEntry` | 2 | 0x80328570 | `src/Game/ClumpFrameEffects.cpp` |
| `UnkMotion_8022F058::Impl::Motion` | 2 | 0x8022F420 | `include/Game/CsdSceneCtrl.h` |
| `UnkRotation` | 2 | 0x801910D4 | `include/Game/FlyingObject.h` |
| `UnkSoundBankEntry` | 2 | 0x801D5678 | `include/Game/SoundManager.h` |
| `UpDownReel::UpDownReelHitContext` | 2 | 0x80127EDC | `src/Game/UpDownReel.cpp` |
| `Vehicle::TVehicleCarMove::Boost` | 2 | 0x801BAFB8 | `include/boost/function/detail/function_iterate.hpp`, `include/boost/function/detail/maybe_include.hpp` +1 more |
| `Vehicle::TVehicleCarMove::Model` | 2 | 0x801BAF44 | `src/Game/TVehicleCarMove.cpp`, `src/Game/WeaponItem.cpp` |
| `Vehicle::WalkerModel` | 2 | 0x8020E2E0 | `include/Game/WalkerModel.h` |
| `WarpHole::WarpSearch` | 2 | 0x80129FCC | `src/Game/WarpHole.cpp` |
| `Weapon::UnkWeaponModelImpl_8006465C::Motion` | 2 | 0x80063994 | `include/Game/CsdSceneCtrl.h` |
| `WeaponSpecial` | 2 | 0x80275AC4 | `include/Game/WeaponSpecial.h` |
| `WeaponSpecialHealCannon` | 2 | 0x80275984 | `include/Game/WeaponSpecial.h` |
| `WeaponSpecialKatana` | 2 | 0x80275D14 | `include/Game/WeaponSpecial.h` |
| `WeaponSpecialOmochaoGun` | 2 | 0x802763AC | `include/Game/WeaponSpecial.h` |
| `WeaponSpecialShadowRifle` | 2 | 0x80276EBC | `include/Game/WeaponSpecial.h` |
| `WeaponSpecialVacuumEgg` | 2 | 0x8027734C | `include/Game/WeaponSpecial.h` |
| `Weight::WeightHitContext` | 2 | 0x8012AE88 | `src/Game/Weight.cpp` |
| `folderTargetWindow::Panel` | 2 | 0x800BC694 | `include/Game/TGiPause.h` |
| `ActionIterator` | 1 | 0x803A250C | `src/Runtime.PPCEABI.H/Gecko_ExceptionPPC.cp` |
| `AdvReal::StaffRoll::Line` | 1 | 0x80342B94 | `include/Game/AdvStaffRoll.h`, `include/Game/GadgetCharCommands.h` +5 more |
| `BASwitch::SwitchState` | 1 | 0x80301F10 | `src/Game/BASwitch.cpp` |
| `Balloon::BalloonHitContext` | 1 | 0x800E67B0 | `src/Game/Balloon.cpp` |
| `BirdMotionSet` | 1 | 0x8022F2DC | `include/Game/UnkMotion_8022F058.h` |
| `BkLarvaParams` | 1 | 0x8018A3D4 | `include/Game/BkLarva.h` |
| `BkSoldierParam` | 1 | 0x8018ECC8 | `include/Game/BkSoldier.h` |
| `BkWingLargeParam` | 1 | 0x80190770 | `include/Game/BkWingLarge.h` |
| `BkWingSmallParam` | 1 | 0x80191BD0 | `include/Game/BkWingSmall.h` |
| `BlackBull0412Settings` | 1 | 0x80243BC4 | `include/Game/BlackBullCtrlUnit.h` |
| `BlackDoomAttack` | 1 | 0x802838A0 | `include/Game/BlackDoomCtrlUnit.h` |
| `BlackDoomData` | 1 | 0x805F81E8 | `src/Game/BlackDoom.cpp`, `src/Game/BlackDoomCtrlUnitAlterEgo.cpp` |
| `Boss::Diablon::DiablonParams` | 1 | 0x802D9B18 | `include/Game/Diablon.h` |
| `Boss::Diablon::Parts::ColliderInfo` | 1 | 0x802D67F0 | `src/Game/DiablonPartsBody.cpp` |
| `CarVector` | 1 | 0x801BBFB0 | `src/Game/TVehicleCarMove.cpp` |
| `Chao::CSD::RwTexDictionary` | 1 | 0x80363AB4 | `include/Game/AdvStaffRoll.h`, `include/Game/CsdPlatformRW.h` +5 more |
| `Chao::CSD::SLayerMotion` | 1 | 0x8035DE60 | `include/Game/CsdLib.h` |
| `Chao::CSD::SNameIndex` | 1 | 0x8035BA28 | `include/Game/CsdLib.h`, `include/Game/CsdProject.h` |
| `Chao::CSD::SNameTable2Owner` | 1 | 0x8035C0AC | `include/Game/CsdScene.h` |
| `Chao::CSD::SProjectNode` | 1 | 0x8035F778 | `src/Game/csdLoader.cpp` |
| `Chao::CSD::SScene2` | 1 | 0x8035E104 | `include/Game/CsdScene.h` |
| `Chao::CSD::STrack` | 1 | 0x8035CAE0 | `include/Game/CsdLib.h` |
| `Chao::CSD::SVec2` | 1 | 0x8035E9B4 | `include/Game/CsdLib.h`, `include/Game/CsdScene.h` |
| `ChaoMotion` | 1 | 0x8012E0AC | `src/Game/ChaoHolder.cpp` |
| `ContainerBehaviorMotion` | 1 | 0x800F9570 | `include/Game/ContainerBehavior.h` |
| `CsdOneShotRequest` | 1 | 0x80352E9C | `src/Game/CsdOneShot.cpp` |
| `DevilDoomSettings` | 1 | 0x8030C86C | `include/Game/DevilDoomCtrlUnit.h` |
| `EggLastMech::EggLastMechAI` | 1 | 0x802FD008 | `include/Game/EggLastMech.h` |
| `EggMecaSettings` | 1 | 0x802E9FF0 | `include/Game/EggMecaCtrlUnit.h` |
| `EnemyAttack::Desc::Shape` | 1 | 0x802B0200 | `include/Game/EnemyAttack.h` |
| `EnemyMotionEntry` | 1 | 0x80195CE8 | `include/Game/EnemyRender.h` |
| `FlyerParam` | 1 | 0x801907A8 | `include/Game/BkWingLarge.h`, `include/Game/BkWingSmall.h` +2 more |
| `GadgetUtility::Watcher::Impl::Slot` | 1 | 0x80169AD8 | `src/Game/GadgetUtility.cpp` |
| `GunBeetleParam` | 1 | 0x801949C0 | `include/Game/GunBeetle.h` |
| `HandPlacement` | 1 | 0x8007EFC0 | `src/Game/PlayerBehaviorDriveVehicle.cpp` |
| `HeavyDog` | 1 | 0x805F7558 | `src/Game/HeavyDogCtrlUnit.cpp` |
| `Matrix34` | 1 | 0x801A4EE8 | `include/Game/Enemy.h` |
| `MeteorsParams` | 1 | 0x8021FD54 | `include/Game/Meteors.h` |
| `MotionTable` | 1 | 0x80195CE8 | `src/Game/BkChaos.cpp`, `src/Game/BkGiant.cpp` +14 more |
| `PsychoObjectNode` | 1 | 0x80323BDC | `src/Game/DevilDoomCtrlUnitPsychoObject.cpp` |
| `ResourceOneFileEntry` | 1 | 0x80014550 | `include/Game/ResourceOneFile.h` |
| `ResourceOneFileReqEntry` | 1 | 0x8006B184 | `include/Game/ResourceOneFileReq.h` |
| `ResultRequest` | 1 | 0x8020312C | `src/Game/ResultTask.cpp` |
| `RwIm2DVertex` | 1 | 0x800623B0 | `include/Game/AdvStaffRoll.h`, `include/Game/CsdPlatformRW.h` +2 more |
| `RwRGBA` | 1 | 0x80342D7C | `include/Game/AdvStaffRoll.h`, `include/Game/CsdRW.h` +8 more |
| `RwRGBAReal` | 1 | 0x800477E0 | `include/Game/UnkRenderer_800289B0.h`, `include/Game/rw/r3.h` +4 more |
| `RwRaster` | 1 | 0x802BE804 | `include/Game/AdvStaffRoll.h`, `include/Game/CameraScreen.h` +13 more |
| `RwRaster_8042E208` | 1 | 0x8042F29C | `src/Game/EffectGlareRW3.cpp` |
| `RwTexDictionary_80430DE8` | 1 | 0x80431D18 | `src/Game/EffectLensFlareRW3.cpp` |
| `SavePoint::SavePointFlags` | 1 | 0x801194BC | `src/Game/SavePoint.cpp` |
| `SavePointSelect::SavePointSelectImpl::Entry` | 1 | 0x803327AC | `src/Game/ContainerBreak.cpp`, `src/Game/GadgetCrash3D.cpp` +1 more |
| `ScreenSize` | 1 | 0x80045F84 | `include/Game/ScreenRect.h` |
| `SetCameraDataFile` | 1 | 0x801C7FA0 | `include/Game/SetCameraData.h` |
| `SetCameraFlags` | 1 | 0x801C7E80 | `include/Game/SetCameraData.h` |
| `SetItem::ItemBoxHitContext` | 1 | 0x8010B648 | `src/Game/SetItem.cpp` |
| `SetItem::ItemBoxState` | 1 | 0x8010DE30 | `src/Game/SetItem.cpp` |
| `ShootingGame::BalloonEntry` | 1 | 0x8013D86C | `include/Game/ShootingGameTable.h` |
| `ShootingGame::BalloonTable` | 1 | 0x8013D818 | `include/Game/ShootingGameTable.h` |
| `SoldierCommonBase::Point` | 1 | 0x8018EE4C | `include/Game/Enemy.h` |
| `SoldierParam` | 1 | 0x8018ED00 | `include/Game/BkSoldier.h`, `include/Game/GunSoldier.h` +1 more |
| `Sonicteam::Gindows::Utility::VariableEditor::VariableBasic` | 1 | 0x8053BEA4 | `include/Game/GindowsVariableEditor.h` |
| `Sonicteam::System::Peripheral::KeyboardState` | 1 | 0x8040E04C | `include/Game/SonicteamPeripheral.h` |
| `Sonicteam::System::Peripheral::MouseState` | 1 | 0x8040DF10 | `include/Game/SonicteamPeripheral.h` |
| `Sonicteam::System::Peripheral::StickRange` | 1 | 0x80358908 | `include/Game/SonicteamPeripheral.h` |
| `SonicteamUSA::System::PathPoints` | 1 | 0x8001995C | `include/Game/PathData.h` |
| `StretchGrass::StretchGrassState` | 1 | 0x8014D2EC | `src/Game/StretchGrass.cpp` |
| `TGameDefaultParam::Stage` | 1 | 0x801E1A24 | `src/Game/TGameDefaultParam.cpp` |
| `TGameDefaultParam::Start` | 1 | 0x801E1A68 | `include/Game/CameraAdjust.h`, `include/Game/Diablon.h` +10 more |
| `TGiCommandState` | 1 | 0x801FE09C | `src/Game/TGiCommandWindow.cpp` |
| `TGiPauseProjects` | 1 | 0x800B979C | `include/Game/TGiPause.h` |
| `UnkCharaSlots_800AADA4Fields` | 1 | 0x80095EC4 | `src/Game/PlayerCharaColliImpl.cpp` |
| `UnkCheckpoint` | 1 | 0x80178DE4 | `src/Game/PlayRecord.cpp`, `src/Game/SaveRecord.cpp` |
| `UnkCheckpoints` | 1 | 0x80178D9C | `src/Game/PlayRecord.cpp`, `src/Game/SaveRecord.cpp` |
| `UnkColliHit` | 1 | 0x8001FBD8 | `src/Game/UnkCollisionQuery_80020D40.cpp` |
| `UnkDevilDoomPart` | 1 | 0x8030C820 | `include/Game/DevilDoomCtrlUnit.h` |
| `UnkDevilDoomPartElement` | 1 | 0x8030C868 | `include/Game/DevilDoomCtrlUnit.h` |
| `UnkEnemyAreaBounds` | 1 | 0x8018A3CC | `include/Game/Enemy.h` |
| `UnkEnemyAreaShape` | 1 | 0x8018A3D0 | `include/Game/Enemy.h` |
| `UnkGunAim` | 1 | 0x80348180 | `src/Game/VehicleGun.cpp` |
| `UnkGunBarrel` | 1 | 0x80348184 | `src/Game/VehicleGun.cpp` |
| `UnkGunSlide` | 1 | 0x80348188 | `src/Game/VehicleGun.cpp` |
| `UnkHintListMid` | 1 | 0x801FB1F4 | `include/Game/UnkHintManager.h` |
| `UnkLarvaContact` | 1 | 0x8018AB60 | `src/Game/BkLarva.cpp` |
| `UnkSoundBankGroup` | 1 | 0x801D88D4 | `include/Game/SoundManager.h` |
| `UnkSwitch` | 1 | 0x80169310 | `src/Game/GadgetSwitch.cpp` |
| `Vehicle::BirdBase::BirdParam` | 1 | 0x802CC0E8 | `include/Game/BirdBase.h` |
| `Vehicle::TVehicleCamera::State` | 1 | 0x801B85BC | `include/Game/FogTable.h`, `include/Game/TVehicleCamera.h` |
| `Vehicle::TVehicleCarMove::Body` | 1 | 0x801BF6F4 | `include/Game/TVehicleCarMove.h` |
| `Vehicle::TVehicleCarMove::Drive` | 1 | 0x801BF708 | `src/Game/TVehicleCarMove.cpp` |
| `Vehicle::TVehicleCarMove::Target` | 1 | 0x801BF6F0 | `include/Game/BkLarva.h`, `include/Game/BlackDoomCtrlUnit.h` +20 more |
| `__partial_array_destructor` | 1 | 0x803A05AC | `src/Runtime.PPCEABI.H/NMWException.cp` |
| `__tree_begin_pair` | 1 | 0x80153248 | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map` +1 more |
| `__tree_end_node` | 1 | 0x80153284 | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map` +1 more |
| `__tree_end_pair` | 1 | 0x80153254 | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map` +1 more |
| `__tree_node_base` | 1 | 0x801532C8 | `src/Game/CameraFactory.cpp`, `src/Game/ElecBar.cpp` +5 more |
| `__tree_size_base` | 1 | 0x801532C0 | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map` |
| `__tree_size_pair` | 1 | 0x80153290 | `src/Game/ElecBar.cpp`, `src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include/map` |
| `std::__tree_end_node_DeltaMorph` | 1 | 0x801DEA00 | `src/Game/DeltaMorphAnimManagerTask.cpp` |
| `std::__tree_end_node_MissionTable` | 1 | 0x8016D660 | `src/Game/MissionTable.cpp` |
| `std::__tree_end_node_ResourceManager` | 1 | 0x800132AC | `src/Game/ResourceManagerTask.cpp` |
| `std::__tree_end_node_StoryCheck` | 1 | 0x801AC688 | `src/Game/SavedataAnalyzer.cpp`, `src/Game/folderStoryRoute.cpp` |
| `std::__tree_end_node_TextureUVAnim` | 1 | 0x801EBF80 | `src/Game/TextureUVAnimManagerTask.cpp` |
| `std::__tree_end_node_csdmNode` | 1 | 0x8036BC58 | `src/Game/csdmNode.cpp` |
| `std::__tree_end_node_csdmScene` | 1 | 0x803684CC | `src/Game/csdmScene.cpp` |

## How to apply on main

```sh
python tools/apply_names_plan.py --dry-run   # what it would do, and what it skips
python tools/apply_names_plan.py
ninja                                        # must end with build/GUPE8P/main.dol: OK
python tools/unitstatus.py -a                # compare with the output from before the run
```

Proof in worktree wt54/N1: before and after the run `ninja` ended with `main.dol: OK`, every unit's
report.json measures were identical and `tools/unitstatus.py -a` printed byte-identical output; a second
run renamed nothing. The script re-checks each entry against the current tree, so after other merges it
skips (and lists) an entry whose symbol was renamed meanwhile, whose identifier now names a second symbol
or an inline function with local statics, or appears in library code.

How this audit was built: dtk symbols.txt + splits.txt, the retail DOL's strings and RTTI records, a
CodeWarrior demangler for the class and member parts, and a whole-word identifier index of src/ and
include/. Evidence rules: a class counts as the game's when its qualified name (namespaces and enclosing
templates included) appears in an RTTI string; a member or plain name counts as a game string only when
a string spells `Class::member`, `name(`, `name:` or is the whole string of a compound identifier.
