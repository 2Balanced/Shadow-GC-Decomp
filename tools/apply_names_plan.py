#!/usr/bin/env python3
"""Apply the names plan of docs/names-audit.md (wave 54): invented names back to placeholders.

Usage: python tools/apply_names_plan.py [--dry-run] [--no-comments] [--version GUPE8P] [--root REPO]

CONTRIBUTING.md ('Names') allows only the game's own names. docs/names-audit.md classifies every
non-placeholder name in config/<VERSION>/symbols.txt; this script applies its rename plan:

1. Invented names (no RTTI, string or library evidence) that name exactly one symbol go back to the
   placeholder dtk would give that address: fn_<address> for code, lbl_<address> for data. In a
   mangled name only the leading member name changes (UpdateCrouch__Q36Player8Behavior8SpinDashFv
   becomes fn_8008F1AC__Q36Player8Behavior8SpinDashFv), as for the project's other
   fn_<address>__<signature> methods; local statics named after a renamed function follow it.
   - scope 'g': the identifier is renamed in every source and header under src/ and include/
     (not include/boost), by whole word, in code only (string and character literals, comments
     and #include lines are left alone), and in configure.py / config.yml symbol lists.
   - scope 'f': a file-scope static whose name other units' statics share is renamed in its own
     unit's source only.
   Where the removed name described the thing, a one-line comment '// <placeholder>: <words>'
   goes above its definition in the unit's source, so the meaning stays without the name.
2. RTTI corrections (see the audit's RTTI table): two __RTTI__ labels in Game/PjsEventActionScene
   that sit on each other's records, and the RenderWare texture dictionary that
   Game/EffectLensFlareRW3 calls RwTexDictionary_80430DE8 although RTTI names it RwTexDictionary.

It is idempotent and safe to run again after other agents' merges: an entry whose symbol already
carries the placeholder only renames leftover source uses of the old identifier; an entry is
skipped (and listed) when its symbol has been renamed to something else, when another symbol now
uses the same identifier, or when the identifier appears in library code (src/dolphin, src/CRI,
src/RenderWare, MSL, runtime, TRK, boost). Identifiers are matched by whole word only.
After running it: ninja must end with main.dol OK and no unit may change status
(python tools/unitstatus.py -a before and after).
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rename_class import rename_mangled  # noqa: E402

SRC_EXTS = {".c", ".cpp", ".cp", ".h", ".hpp", ".inc"}
LIB_DIRS = ("src/dolphin/", "src/RenderWare/", "src/PowerPC_EABI_Support/", "src/Runtime.PPCEABI.H/",
            "src/TRK_MINNOW_DOLPHIN/", "include/boost/", "include/dolphin/",
            "include/Runtime.PPCEABI.H/", "include/TRK_MINNOW_DOLPHIN/")
CRI_DIRS = ("src/CRI/", "include/CRI/")
LINE = re.compile(r"^(\S+)( = \S+:0x)([0-9A-Fa-f]+)(;.*)$")
TOKEN = re.compile(r'#[ \t]*include[^\n]*|//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"|'
                   r"'(?:\\.|[^'\\\n])*'|[A-Za-z_][A-Za-z0-9_]*", re.S)
IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")

# Symbol-label fixes proven by the records' RTTI strings: address -> correct name.
RTTI_LABELS = {0x805E6814: "__RTTI__4Task", 0x805E681C: "__RTTI__19TPjsEventActionData"}
# Class renames proven by RTTI: (old, new).
CLASS_RENAMES = [("RwTexDictionary_80430DE8", "RwTexDictionary")]

# The plan: address, invented identifier, placeholder, scope (g = project-wide, f:<file> = that
# unit only), library (game/cri), and the words of the removed name for the comment.
PLAN = """
8000AB90 DegToRad fn_8000AB90 g game deg to rad
8000ADC0 GetLookRate fn_8000ADC0 g game get look rate
8000B76C AddAdjust fn_8000B76C g game add adjust
8000D598 ResetShake fn_8000D598 g game reset shake
8000D728 MakeShake fn_8000D728 g game make shake
8000DA1C ModeState fn_8000DA1C g game mode state
8000DAB0 SetFov fn_8000DAB0 g game set fov
8000F7BC ViewWindow fn_8000F7BC g game view window
8000F808 ViewMatrix fn_8000F808 g game view matrix
80019684 UpdateDistances fn_80019684 g game update distances
80019AFC UpdateJoint fn_80019AFC g game update joint
80019E2C UpdateJoints fn_80019E2C g game update joints
8001A058 UpdateOffsets fn_8001A058 g game update offsets
8001A830 Join fn_8001A830 g game join
8001AE40 AddJoint fn_8001AE40 g game add joint
8001AF0C Connect fn_8001AF0C g game connect
80028730 GetCamera fn_80028730 g game get camera
80028774 Copy fn_80028774 g game copy
800287A0 Fill fn_800287A0 g game fill
80029178 UpdateRotationFlags fn_80029178 g game update rotation flags
80029700 GetCorner fn_80029700 g game get corner
8002988C GetHalfSize fn_8002988C g game get half size
800298BC GetEdge fn_800298BC g game get edge
8002A6FC GetRadius fn_8002A6FC g game get radius
8002B24C SetEdgeNormal fn_8002B24C g game set edge normal
8002B270 GetDistance fn_8002B270 g game get distance
8002B278 SetNormal fn_8002B278 g game set normal
8002B34C SetHalfSize fn_8002B34C g game set half size
8002CD30 FaceNormal fn_8002CD30 g game face normal
8002CFAC HitSegment fn_8002CFAC g game hit segment
8002DFB4 SweepCapsule fn_8002DFB4 g game sweep capsule
8002E4F4 TestCapsule fn_8002E4F4 g game test capsule
8002F97C HitEndSegment fn_8002F97C g game hit end segment
8003022C HitEndLine fn_8003022C g game hit end line
80031504 SinCos2 fn_80031504 g game sin cos 2
80031568 SinCos fn_80031568 g game sin cos
80032B54 HitCaps fn_80032B54 g game hit caps
80033258 HitBottom fn_80033258 g game hit bottom
800333D8 HitTop fn_800333D8 g game hit top
80033548 HitRim fn_80033548 g game hit rim
80033840 DistanceSq2D fn_80033840 g game distance sq 2 d
800342C4 HitLine fn_800342C4 g game hit line
800348D4 HitPlane fn_800348D4 g game hit plane
800348F4 HitCylinder fn_800348F4 g game hit cylinder
80034920 HitCapsule fn_80034920 g game hit capsule
8003494C HitBox fn_8003494C g game hit box
80034B30 SetRadius fn_80034B30 g game set radius
80034C1C SweepSphere fn_80034C1C g game sweep sphere
80035010 TestSphere fn_80035010 g game test sphere
800356A4 TestLine fn_800356A4 g game test line
80035840 TestSegment fn_80035840 g game test segment
80035E2C GetNormal fn_80035E2C g game get normal
80035F0C GetVertex fn_80035F0C g game get vertex
800367A8 UploadFrame fn_800367A8 g game upload frame
8003A6B4 UpdateLoads fn_8003A6B4 g game update loads
8003A8AC UpdateRequests fn_8003A8AC g game update requests
80042164 AllocDebug fn_80042164 g game alloc debug
80042190 FreeDebug fn_80042190 g game free debug
80043740 DestroyOne fn_80043740 g game destroy one
80045348 SetLoading fn_80045348 g game set loading
8004616C GetRenderLevel fn_8004616C g game get render level
80046380 OnTexDictLoaded fn_80046380 g game on tex dict loaded
800463F0 OnCollisionLoaded fn_800463F0 g game on collision loaded
80046410 OnLayerLoaded fn_80046410 g game on layer loaded
80046504 LoadLayers fn_80046504 g game load layers
80046CC4 CreateWorlds fn_80046CC4 g game create worlds
80047B34 CreateOfType fn_80047B34 g game create of type
8004E3F0 Empty fn_8004E3F0 g game empty
8004F1D0 FreeTextures fn_8004F1D0 g game free textures
8004F57C UnkStringConcat fn_8004F57C g game unk string concat
8004FC34 AddMaterial fn_8004FC34 g game add material
8005001C ResetTextureChangeTime fn_8005001C g game reset texture change time
80050C44 Realloc fn_80050C44 g game realloc
80050D7C Calloc fn_80050D7C g game calloc
80050DFC Malloc fn_80050DFC g game malloc
800517E0 DestroyTexDictionary fn_800517E0 g game destroy tex dictionary
800524C4 HitTest5 fn_800524C4 g game hit test 5
800524FC HitTest4 fn_800524FC g game hit test 4
80052534 HitTest3 fn_80052534 g game hit test 3
8005256C HitTest2 fn_8005256C g game hit test 2
800525A4 HitTest1 fn_800525A4 g game hit test 1
800525DC HitTest0 fn_800525DC g game hit test 0
80052BB4 Initialize3 fn_80052BB4 g game initialize 3
800538D4 InitialState fn_800538D4 g game initial state
800544A8 StartCannonBomb fn_800544A8 g game start cannon bomb
80055484 HitTest10 fn_80055484 g game hit test 10
800554C4 HitTest9 fn_800554C4 g game hit test 9
800556DC Create13 fn_800556DC g game create 13
80055738 Create12 fn_80055738 g game create 12
80055794 Create11 fn_80055794 g game create 11
800587C0 IsLineTarget fn_800587C0 g game is line target
80058E9C DeleteAll fn_80058E9C g game delete all
80058F24 SizeOf fn_80058F24 g game size of
800593D0 GetWorld fn_800593D0 g game get world
8005A91C AttackIgnorePool fn_8005A91C g game attack ignore pool
8005AEAC IsIgnoring fn_8005AEAC g game is ignoring
8005AFC0 AttackOf fn_8005AFC0 g game attack of
8005B5A0 LineFilter fn_8005B5A0 g game line filter
8005C0E4 FireEffect fn_8005C0E4 g game fire effect
8005FC64 SearchTarget fn_8005FC64 g game search target
80060148 SetLine fn_80060148 g game set line
80060788 UpdateMarks fn_80060788 g game update marks
80060880 DropLost fn_80060880 g game drop lost
80060934 Exclude fn_80060934 g game exclude
80060C30 At fn_80060C30 g game
80060F20 ReleaseMark fn_80060F20 g game release mark
80060FB4 ResetTarget fn_80060FB4 g game reset target
80061F0C TargetPosition fn_80061F0C g game target position
800623B0 MakeQuad fn_800623B0 g game make quad
800625AC NotifyReleased fn_800625AC g game notify released
8006269C NotifyLocked fn_8006269C g game notify locked
80063508 ScaleNode fn_80063508 g game scale node
80063DAC UpdateParts fn_80063DAC g game update parts
800640FC StopBlink fn_800640FC g game stop blink
8006414C NodeMatrix fn_8006414C g game node matrix
80064B44 CreateItem8 fn_80064B44 g game create item 8
80064B84 Instantiate8 fn_80064B84 g game instantiate 8
80064C0C Finalize8 fn_80064C0C g game finalize 8
80064C44 Initialize8 fn_80064C44 g game initialize 8
80064C9C FireEffect4 fn_80064C9C g game fire effect 4
80064D2C CreateItem4 fn_80064D2C g game create item 4
80064D6C Instantiate4 fn_80064D6C g game instantiate 4
80064DF4 Finalize4 fn_80064DF4 g game finalize 4
80064E84 PlayMuzzleFlash fn_80064E84 g game play muzzle flash
800651D8 CreateItemStick0700 fn_800651D8 g game create item stick 0700
8006521C InstantiateStick0700 fn_8006521C g game instantiate stick 0700
800652D0 FinalizeStick0700 fn_800652D0 g game finalize stick 0700
80065300 InitializeStick0700 fn_80065300 g game initialize stick 0700
80065344 CreateItemStick0604 fn_80065344 g game create item stick 0604
80065388 InstantiateStick0604 fn_80065388 g game instantiate stick 0604
8006543C FinalizeStick0604 fn_8006543C g game finalize stick 0604
8006546C InitializeStick0604 fn_8006546C g game initialize stick 0604
800654B0 CreateItemStick0603 fn_800654B0 g game create item stick 0603
800654F4 InstantiateStick0603 fn_800654F4 g game instantiate stick 0603
800655A8 FinalizeStick0603 fn_800655A8 g game finalize stick 0603
800655D8 InitializeStick0603 fn_800655D8 g game initialize stick 0603
80065628 CreateItemStick0602 fn_80065628 g game create item stick 0602
8006566C InstantiateStick0602 fn_8006566C g game instantiate stick 0602
80065720 FinalizeStick0602 fn_80065720 g game finalize stick 0602
80065750 InitializeStick0602 fn_80065750 g game initialize stick 0602
80065794 CreateItemStick0601 fn_80065794 g game create item stick 0601
800657D8 InstantiateStick0601 fn_800657D8 g game instantiate stick 0601
8006588C FinalizeStick0601 fn_8006588C g game finalize stick 0601
800658BC InitializeStick0601 fn_800658BC g game initialize stick 0601
80065900 CreateItemStick0600 fn_80065900 g game create item stick 0600
80065944 InstantiateStick0600 fn_80065944 g game instantiate stick 0600
800659F8 FinalizeStick0600 fn_800659F8 g game finalize stick 0600
80065A28 InitializeStick0600 fn_80065A28 g game initialize stick 0600
80065A6C CreateItemStick0504 fn_80065A6C g game create item stick 0504
80065AB0 InstantiateStick0504 fn_80065AB0 g game instantiate stick 0504
80065B64 FinalizeStick0504 fn_80065B64 g game finalize stick 0504
80065B94 InitializeStick0504 fn_80065B94 g game initialize stick 0504
80065BE4 CreateItemStick0503 fn_80065BE4 g game create item stick 0503
80065C28 InstantiateStick0503 fn_80065C28 g game instantiate stick 0503
80065CDC FinalizeStick0503 fn_80065CDC g game finalize stick 0503
80065D0C InitializeStick0503 fn_80065D0C g game initialize stick 0503
80065D5C CreateItemStick0502 fn_80065D5C g game create item stick 0502
80065DA0 InstantiateStick0502 fn_80065DA0 g game instantiate stick 0502
80065E54 FinalizeStick0502 fn_80065E54 g game finalize stick 0502
80065E84 InitializeStick0502 fn_80065E84 g game initialize stick 0502
80065EC8 CreateItemStick0501 fn_80065EC8 g game create item stick 0501
80065F0C InstantiateStick0501 fn_80065F0C g game instantiate stick 0501
80065FC0 FinalizeStick0501 fn_80065FC0 g game finalize stick 0501
80065FF0 InitializeStick0501 fn_80065FF0 g game initialize stick 0501
80066034 CreateItemStick0404 fn_80066034 g game create item stick 0404
80066078 InstantiateStick0404 fn_80066078 g game instantiate stick 0404
8006612C FinalizeStick0404 fn_8006612C g game finalize stick 0404
8006615C InitializeStick0404 fn_8006615C g game initialize stick 0404
800661AC CreateItemStick0403 fn_800661AC g game create item stick 0403
800661F0 InstantiateStick0403 fn_800661F0 g game instantiate stick 0403
800662A4 FinalizeStick0403 fn_800662A4 g game finalize stick 0403
800662D4 InitializeStick0403 fn_800662D4 g game initialize stick 0403
80066324 CreateItemStick0402 fn_80066324 g game create item stick 0402
80066368 InstantiateStick0402 fn_80066368 g game instantiate stick 0402
8006641C FinalizeStick0402 fn_8006641C g game finalize stick 0402
8006644C InitializeStick0402 fn_8006644C g game initialize stick 0402
80066490 CreateItemStick0401 fn_80066490 g game create item stick 0401
800664D4 InstantiateStick0401 fn_800664D4 g game instantiate stick 0401
80066588 FinalizeStick0401 fn_80066588 g game finalize stick 0401
800665B8 InitializeStick0401 fn_800665B8 g game initialize stick 0401
80066608 CreateItemStick0400 fn_80066608 g game create item stick 0400
8006664C InstantiateStick0400 fn_8006664C g game instantiate stick 0400
80066700 FinalizeStick0400 fn_80066700 g game finalize stick 0400
80066730 InitializeStick0400 fn_80066730 g game initialize stick 0400
80066774 CreateItemStick0302 fn_80066774 g game create item stick 0302
800667B8 InstantiateStick0302 fn_800667B8 g game instantiate stick 0302
8006686C FinalizeStick0302 fn_8006686C g game finalize stick 0302
8006689C InitializeStick0302 fn_8006689C g game initialize stick 0302
800668E0 CreateItemStick0301 fn_800668E0 g game create item stick 0301
80066924 InstantiateStick0301 fn_80066924 g game instantiate stick 0301
800669D8 FinalizeStick0301 fn_800669D8 g game finalize stick 0301
80066A08 InitializeStick0301 fn_80066A08 g game initialize stick 0301
80066A58 CreateItemStick0202 fn_80066A58 g game create item stick 0202
80066A9C InstantiateStick0202 fn_80066A9C g game instantiate stick 0202
80066B50 FinalizeStick0202 fn_80066B50 g game finalize stick 0202
80066B80 InitializeStick0202 fn_80066B80 g game initialize stick 0202
80066BC4 CreateItemStick0201 fn_80066BC4 g game create item stick 0201
80066C08 InstantiateStick0201 fn_80066C08 g game instantiate stick 0201
80066CBC FinalizeStick0201 fn_80066CBC g game finalize stick 0201
80066CEC InitializeStick0201 fn_80066CEC g game initialize stick 0201
80066D30 CreateItemStick0200 fn_80066D30 g game create item stick 0200
80066D74 InstantiateStick0200 fn_80066D74 g game instantiate stick 0200
80066E28 FinalizeStick0200 fn_80066E28 g game finalize stick 0200
80066E58 InitializeStick0200 fn_80066E58 g game initialize stick 0200
80066EA8 CreateItemStick0100 fn_80066EA8 g game create item stick 0100
80066EEC InstantiateStick0100 fn_80066EEC g game instantiate stick 0100
80066FA0 FinalizeStick0100 fn_80066FA0 g game finalize stick 0100
80066FD0 InitializeStick0100 fn_80066FD0 g game initialize stick 0100
80067014 CreateItemEggSpear fn_80067014 g game create item egg spear
80067054 InstantiateEggSpear fn_80067054 g game instantiate egg spear
80067104 FinalizeEggSpear fn_80067104 g game finalize egg spear
80067134 InitializeEggSpear fn_80067134 g game initialize egg spear
80067178 CreateItemSurvivalKnife fn_80067178 g game create item survival knife
800671B8 InstantiateSurvivalKnife fn_800671B8 g game instantiate survival knife
80067268 FinalizeSurvivalKnife fn_80067268 g game finalize survival knife
80067298 InitializeSurvivalKnife fn_80067298 g game initialize survival knife
80067B0C CountHit fn_80067B0C g game count hit
80067B7C PushTarget fn_80067B7C g game push target
80067C10 StopSwing fn_80067C10 g game stop swing
80067F38 StartSwing fn_80067F38 g game start swing
800685A0 SetBlade fn_800685A0 g game set blade
80069C7C RequestReferences fn_80069C7C g game request references
8006A114 LoadBinFiles fn_8006A114 g game load bin files
8006D360 GiveUp fn_8006D360 g game give up
8006D3B4 FindRestartPoint fn_8006D3B4 g game find restart point
8006DA60 GetFollowPoint fn_8006DA60 g game get follow point
8006DE7C FaceLeader fn_8006DE7C g game face leader
8006E014 FollowMove fn_8006E014 g game follow move
8006E61C WalkIfIdle fn_8006E61C g game walk if idle
8006E774 UpdateFollow fn_8006E774 g game update follow
8006F238 UpdateWatch fn_8006F238 g game update watch
8006F41C DecayTimers fn_8006F41C g game decay timers
8007435C CanFollow fn_8007435C g game can follow
80074C74 IsKept fn_80074C74 g game is kept
80076318 MoveAlong fn_80076318 g game move along
80077294 SetField298 fn_80077294 g game set field 298
80078740 StopIfActive fn_80078740 g game stop if active
8007876C SetKind fn_8007876C g game set kind
8007AF10 Pow fn_8007AF10 g game pow
8007DC60 UpdateGetOn fn_8007DC60 g game update get on
8007E124 GetOn fn_8007E124 g game get on
8007F318 ClimbUp fn_8007F318 g game climb up
80080784 UpdateEffectMatrix fn_80080784 g game update effect matrix
80081080 ChangeRail fn_80081080 g game change rail
800813D8 UpdateChange fn_800813D8 g game update change
80081788 FindRail fn_80081788 g game find rail
800829E8 TurnTowards fn_800829E8 g game turn towards
80082C48 ResetSpeed fn_80082C48 g game reset speed
80082CC8 SetSpeedRange fn_80082CC8 g game set speed range
80082DF0 ChooseMode fn_80082DF0 g game choose mode
80082F04 Skid fn_80082F04 g game skid
800852A8 TurnAngle fn_800852A8 g game turn angle
80087128 Curl fn_80087128 g game curl
8008769C CharaKind fn_8008769C g game chara kind
80087F84 FrameTime fn_80087F84 g game frame time
80089764 CheckPath fn_80089764 g game check path
80089884 IsType4Or5 fn_80089884 g game is type 4 or 5
8008A65C MoveToLine fn_8008A65C g game move to line
8008A75C HandOffset fn_8008A75C g game hand offset
8008ABC8 Classify fn_8008ABC8 g game classify
8008AC84 TurnBack fn_8008AC84 g game turn back
8008AD14 UpdateUpright fn_8008AD14 g game update upright
8008AF08 UpdateLevel fn_8008AF08 g game update level
8008DA10 UpdateStand fn_8008DA10 g game update stand
8008DA84 UpdateSlide fn_8008DA84 g game update slide
8008E2C8 HandsOffset fn_8008E2C8 g game hands offset
8008ED8C UpdateRoll fn_8008ED8C g game update roll
8008F044 UpdateCharge fn_8008F044 g game update charge
8008F1AC UpdateCrouch fn_8008F1AC g game update crouch
800903D8 SendCancel fn_800903D8 g game send cancel
800904FC SendUse fn_800904FC g game send use
800905D0 SendReady fn_800905D0 g game send ready
80091228 JumpDirection fn_80091228 g game jump direction
800913C8 TurnToWall fn_800913C8 g game turn to wall
800925FC HitsWall fn_800925FC g game hits wall
80092694 WallAhead fn_80092694 g game wall ahead
80095F54 GetAttack fn_80095F54 g game get attack
80095F9C GetNearest fn_80095F9C g game get nearest
80095FC0 ClearTarget fn_80095FC0 g game clear target
8009643C GetAttackMode fn_8009643C g game get attack mode
800964BC SetAttacking fn_800964BC g game set attacking
8009EDB0 CheckDead fn_8009EDB0 g game check dead
8009EED0 CheckDamage fn_8009EED0 g game check damage
8009EF64 UpdateTimers fn_8009EF64 g game update timers
8009F234 IsUsingWeapon fn_8009F234 g game is using weapon
8009F29C OnPath fn_8009F29C g game on path
8009F398 SwitchControl fn_8009F398 g game switch control
8009F574 SetFactory fn_8009F574 g game set factory
8009FA44 ClearHints fn_8009FA44 g game clear hints
8009FA8C ShowHints fn_8009FA8C g game show hints
8009FD64 CollectCommands fn_8009FD64 g game collect commands
800A13C4 GetMove fn_800A13C4 g game get move
800A14E4 CanLightDash fn_800A14E4 g game can light dash
800A1664 CanHomingAttack fn_800A1664 g game can homing attack
800A18B0 IsParallelMove fn_800A18B0 g game is parallel move
800A191C CheckIdle fn_800A191C g game check idle
800A2F48 StartRange fn_800A2F48 g game start range
800A2F74 LaunchGround fn_800A2F74 g game launch ground
800A30C8 EndSlow fn_800A30C8 g game end slow
800A30E0 StartSlow fn_800A30E0 g game start slow
800A3140 EndChaosBlur fn_800A3140 g game end chaos blur
800A332C StartChaosBlur fn_800A332C g game start chaos blur
800A33BC StartDarkAwake fn_800A33BC g game start dark awake
800A3448 StartHeroAwake fn_800A3448 g game start hero awake
800A34D4 SetGrindSparks fn_800A34D4 g game set grind sparks
800A3500 EndGrind fn_800A3500 g game end grind
800A352C StartGrind fn_800A352C g game start grind
800A3584 EndJet fn_800A3584 g game end jet
800A35A8 StartJet fn_800A35A8 g game start jet
800A361C EndVoiceJet fn_800A361C g game end voice jet
800A3640 StartVoiceJet fn_800A3640 g game start voice jet
800A36B4 EndBelt fn_800A36B4 g game end belt
800A3708 StartBelt fn_800A3708 g game start belt
800A3774 StartCameraDemo fn_800A3774 g game start camera demo
800A3F18 GetEffect fn_800A3F18 g game get effect
800A43C8 UpdateBlur fn_800A43C8 g game update blur
800A5148 SetSparks fn_800A5148 g game set sparks
800A5E78 SetWindow fn_800A5E78 g game set window
800A5E8C StartCut fn_800A5E8C g game start cut
800A5F4C StartBlend fn_800A5F4C g game start blend
800A65AC SetupMode fn_800A65AC g game setup mode
800A6DF4 UpdateView fn_800A6DF4 g game update view
800A82E8 Nothing fn_800A82E8 g game nothing
800A82EC Record fn_800A82EC g game record
800AB514 IsPlayerChara fn_800AB514 g game is player chara
800AC0D8 GetPointFlags fn_800AC0D8 g game get point flags
800AC148 SetBranchCallBack fn_800AC148 g game set branch call back
800AC3EC OnBranch fn_800AC3EC g game on branch
800AC724 SetFrame fn_800AC724 g game set frame
800AC980 Reattach fn_800AC980 g game reattach
800ACB2C FindNear fn_800ACB2C g game find near
800ACB90 FindJoint fn_800ACB90 g game find joint
800ACD18 IsJointPath fn_800ACD18 g game is joint path
800ACD2C IsSearchPath fn_800ACD2C g game is search path
800AF224 UpdateRingLoss fn_800AF224 g game update ring loss
800AF2BC UpdateGauge fn_800AF2BC g game update gauge
800AF3D0 UpdateRingEffects fn_800AF3D0 g game update ring effects
800AF480 UpdatePickup fn_800AF480 g game update pickup
800B0038 GetAnims fn_800B0038 g game get anims
800B05F4 UpdatePose fn_800B05F4 g game update pose
800B1648 Slot3HandCallback fn_800B1648 g game slot 3 hand callback
800B1680 Slot3ForearmCallback fn_800B1680 g game slot 3 forearm callback
800B16B8 Slot3ArmCallback fn_800B16B8 g game slot 3 arm callback
800B1728 Slot2HandCallback fn_800B1728 g game slot 2 hand callback
800B1760 Slot2ForearmCallback fn_800B1760 g game slot 2 forearm callback
800B1798 Slot2ArmCallback fn_800B1798 g game slot 2 arm callback
800B1808 HeadCallback fn_800B1808 g game head callback
800B1838 HoldCallback fn_800B1838 g game hold callback
800B1B1C AimCallback fn_800B1B1C g game aim callback
800B1D34 BlendRotation fn_800B1D34 g game blend rotation
800B1ED8 LeftArmCallback fn_800B1ED8 g game left arm callback
800B1EFC LeftForearmCallback fn_800B1EFC g game left forearm callback
800B1F20 LeftHandCallback fn_800B1F20 g game left hand callback
800B1F44 RightArmCallback fn_800B1F44 g game right arm callback
800B1F68 RightForearmCallback fn_800B1F68 g game right forearm callback
800B1F8C RightHandCallback fn_800B1F8C g game right hand callback
800B1FB0 ArmIK fn_800B1FB0 g game arm ik
800B21A8 ForearmIK fn_800B21A8 g game forearm ik
800B23B0 HandIK fn_800B23B0 g game hand ik
800B27E4 Step800B27E4 fn_800B27E4 g game step 800 b 27 e 4
800B2814 Step800B2814 fn_800B2814 g game step 800 b 2814
800B2844 Step800B2844 fn_800B2844 g game step 800 b 2844
800B2A18 Step800B2A18 fn_800B2A18 g game step 800 b 2 a 18
800B2B44 Step800B2B44 fn_800B2B44 g game step 800 b 2 b 44
800B2B48 Step800B2B48 fn_800B2B48 g game step 800 b 2 b 48
800B2C0C Step800B2C0C fn_800B2C0C g game step 800 b 2 c 0 c
800B2D38 Step800B2D38 fn_800B2D38 g game step 800 b 2 d 38
800B2E28 Step800B2E28 fn_800B2E28 g game step 800 b 2 e 28
800B2EA4 Step800B2EA4 fn_800B2EA4 g game step 800 b 2 ea 4
800B2F48 Step800B2F48 fn_800B2F48 g game step 800 b 2 f 48
800B30F8 Step800B30F8 fn_800B30F8 g game step 800 b 30 f 8
800B31E0 Step800B31E0 fn_800B31E0 g game step 800 b 31 e 0
800B32B4 Step800B32B4 fn_800B32B4 g game step 800 b 32 b 4
800B334C Step800B334C fn_800B334C g game step 800 b 334 c
800B3624 StartWalk fn_800B3624 g game start walk
800B3AAC Stand fn_800B3AAC g game stand
800B4088 InstallIK fn_800B4088 g game install ik
800B5B90 GetBlinkFrame fn_800B5B90 g game get blink frame
800B6FE0 TurnTo fn_800B6FE0 g game turn to
800B71B4 ToWorld fn_800B71B4 g game to world
800B7264 GetAimPosition fn_800B7264 g game get aim position
800B7288 LookAt fn_800B7288 g game look at
800B8740 LoadTextures fn_800B8740 g game load textures
800B8970 GetProjectPath fn_800B8970 g game get project path
800B9FAC UpdatePlayer fn_800B9FAC g game update player
800BA110 UpdateCursor fn_800BA110 g game update cursor
800BAC10 SetScene fn_800BAC10 g game set scene
800BAF94 UpdateIcons fn_800BAF94 g game update icons
800BB7A4 UpdateStages fn_800BB7A4 g game update stages
800BC004 SetNumberScale fn_800BC004 g game set number scale
800BC040 InitNumbers fn_800BC040 g game init numbers
800BC364 DrawCount fn_800BC364 g game draw count
800BF3A8 UpdateBars fn_800BF3A8 g game update bars
800C1E4C EndPosition fn_800C1E4C g game end position
800C1F30 BeginPosition fn_800C1F30 g game begin position
800C4B34 FreeNode fn_800C4B34 g game free node
800CBD58 CreateFleet fn_800CBD58 g game create fleet
800CC130 ShowDebug fn_800CC130 g game show debug
800CC260 RemoveCannon fn_800CC260 g game remove cannon
800CC330 AddDeadCannon fn_800CC330 g game add dead cannon
800CC39C IsCannonDead fn_800CC39C g game is cannon dead
800CC4C4 Wreck fn_800CC4C4 g game wreck
800CC814 Sink fn_800CC814 g game sink
800CE858 PlaceBarrel fn_800CE858 g game place barrel
800CE900 AimBarrel fn_800CE900 g game aim barrel
800CE9E8 FindBarrel fn_800CE9E8 g game find barrel
800CEA8C PlaceBase fn_800CEA8C g game place base
800CEB20 AimBase fn_800CEB20 g game aim base
800CEBE8 FindBase fn_800CEBE8 g game find base
800D2510 LeaveState fn_800D2510 g game leave state
800D3904 ShowDamage fn_800D3904 g game show damage
800D5A88 ResetState fn_800D5A88 g game reset state
800D762C CreatePole fn_800D762C g game create pole
800D8390 IsPlayerNear fn_800D8390 g game is player near
800D8D14 RemoveStone fn_800D8D14 g game remove stone
800D8E1C CreateStones fn_800D8E1C g game create stones
800D954C GetStone fn_800D954C g game get stone
800D9ACC CreateFallingStone fn_800D9ACC g game create falling stone
800DC690 TurnToCharacter fn_800DC690 g game turn to character
800DCCA4 IsSameAngle fn_800DCCA4 g game is same angle
800DE7B0 Rise fn_800DE7B0 g game rise
800DE914 Circle fn_800DE914 g game circle
800E05D8 CreateLaser fn_800E05D8 g game create laser
800E19F0 IsExpired fn_800E19F0 g game is expired
800E8CD4 GetSelf fn_800E8CD4 g game get self
800F2254 ScaleBoundingSpheres fn_800F2254 g game scale bounding spheres
800F2FD4 ScalePartBoundingSpheres fn_800F2FD4 g game scale part bounding spheres
800F3014 ScaleBoundingSphere fn_800F3014 g game scale bounding sphere
800F8D2C ProbeGround fn_800F8D2C g game probe ground
800F8E88 IsSpecialSurface fn_800F8E88 g game is special surface
801018C8 DrawCollision fn_801018C8 g game draw collision
801018EC SetType fn_801018EC g game set type
80102218 CreateStage fn_80102218 g game create stage
801025A4 UpdateFan fn_801025A4 g game update fan
80103C4C CatchCharacter fn_80103C4C g game catch character
80103D44 PushCharacter fn_80103D44 g game push character
80106F48 TouchCharacter fn_80106F48 g game touch character
8010735C StartTask fn_8010735C g game start task
80107EAC HealCharacter fn_80107EAC g game heal character
80109B80 GetCameraAngles fn_80109B80 g game get camera angles
80109D64 GetHintManager fn_80109D64 g game get hint manager
8010A458 GetUVAnimManager fn_8010A458 g game get uv anim manager
8010B27C Data fn_8010B27C g game data
8010B284 Capacity fn_8010B284 g game capacity
8010BBE8 PlaceBox fn_8010BBE8 g game place box
8010F708 UpdatePoints fn_8010F708 g game update points
801123D0 DisableTargets fn_801123D0 g game disable targets
8011245C EnableTargets fn_8011245C g game enable targets
80112A04 ResetColliders fn_80112A04 g game reset colliders
80112CBC LayoutRings fn_80112CBC g game layout rings
8011318C FreeRings fn_8011318C g game free rings
8011357C CreateRings fn_8011357C g game create rings
80116FEC FindRider fn_80116FEC g game find rider
80117494 CanSave fn_80117494 g game can save
80117614 OnCancel fn_80117614 g game on cancel
80117668 OnSelect fn_80117668 g game on select
80118F68 SaveGame fn_80118F68 g game save game
80119A8C PlaceCharacter fn_80119A8C g game place character
80119BDC SpawnCharacter fn_80119BDC g game spawn character
80119F50 GetGroundHeight fn_80119F50 g game get ground height
8011B754 RemoveLocks fn_8011B754 g game remove locks
8011CCA8 OnColliSwitchOff fn_8011CCA8 g game on colli switch off
8011CD04 OnColliGoal fn_8011CD04 g game on colli goal
8011CD60 OnColliSwitchOn fn_8011CD60 g game on colli switch on
8011CDBC OnColliNone fn_8011CDBC g game on colli none
8011E1A0 SpawnVehicle fn_8011E1A0 g game spawn vehicle
8011E23C CheckSwitch fn_8011E23C g game check switch
8011ECA8 PlaceArms fn_8011ECA8 g game place arms
8011F350 StartBlink fn_8011F350 g game start blink
80121B30 StartBreak fn_80121B30 g game start break
80121D50 SpawnBreakDebris fn_80121D50 g game spawn break debris
80123328 OnRelease fn_80123328 g game on release
80125524 CreateTank fn_80125524 g game create tank
801255B8 CreateTurnOver fn_801255B8 g game create turn over
80125728 ReleaseHandle fn_80125728 g game release handle
8012773C TurnAngleToward fn_8012773C g game turn angle toward
8012A9BC FindDestination fn_8012A9BC g game find destination
8012AD4C OnTriggerDetect fn_8012AD4C g game on trigger detect
8012ADA4 OnPressDetect fn_8012ADA4 g game on press detect
8012D064 GetCandleSwitchManager fn_8012D064 g game get candle switch manager
8012DACC CreateChao fn_8012DACC g game create chao
8012E670 ResetPosition fn_8012E670 g game reset position
80130B2C GetDeltaMorphAnimManager fn_80130B2C g game get delta morph anim manager
80131C6C InitPath fn_80131C6C g game init path
80135328 OnBackColliDetect fn_80135328 g game on back colli detect
8013547C OnFrontColliDetect fn_8013547C g game on front colli detect
801373F4 OnStrikerColliDetect fn_801373F4 g game on striker colli detect
801375AC OnGongColliDetect fn_801375AC g game on gong colli detect
801380C0 HitStriker fn_801380C0 g game hit striker
80138338 HitGong fn_80138338 g game hit gong
8013CDB0 Shuffle fn_8013CDB0 g game shuffle
8013D33C IsActionDone fn_8013D33C g game is action done
8013DA24 ResetModel fn_8013DA24 g game reset model
8013DD50 SetVariant fn_8013DD50 g game set variant
8013F54C IsPlayerInRange fn_8013F54C g game is player in range
80140300 Crack fn_80140300 g game crack
80141AD4 StartPartParticle fn_80141AD4 g game start part particle
8014458C IsCharacterIn fn_8014458C g game is character in
80145A94 DropBomb fn_80145A94 g game drop bomb
80145E84 FindCannons fn_80145E84 g game find cannons
80146080 AimCannons fn_80146080 g game aim cannons
8014788C FindPartFrame fn_8014788C g game find part frame
801498E0 StartParticle fn_801498E0 g game start particle
8014AA34 SetNormalSyncPosition fn_8014AA34 g game set normal sync position
8014AB28 UpdateNormalPause fn_8014AB28 g game update normal pause
8014ABBC StartNormalPause fn_8014ABBC g game start normal pause
8014AC0C UpdatePathSync fn_8014AC0C g game update path sync
8014ACF4 StartPathSync fn_8014ACF4 g game start path sync
8014ADC0 UpdateNormalSync fn_8014ADC0 g game update normal sync
8014AE10 StartNormalSync fn_8014AE10 g game start normal sync
8014AE68 UpdateOneWay fn_8014AE68 g game update one way
8014AF04 UpdateLoopPath fn_8014AF04 g game update loop path
8014AFA0 UpdatePath fn_8014AFA0 g game update path
8014B05C UpdateNormal fn_8014B05C g game update normal
8014B148 StartLoopPath fn_8014B148 g game start loop path
8014B21C StartPath fn_8014B21C g game start path
8014B328 StartNormal fn_8014B328 g game start normal
8014B3B8 UpdateWaitSwitch fn_8014B3B8 g game update wait switch
8014D7F8 SetMorphWeights fn_8014D7F8 g game set morph weights
8014E454 UpdateClump fn_8014E454 g game update clump
8014EE4C GetLoseRangeSq fn_8014EE4C g game get lose range sq
8014EE60 IsSequenceDone fn_8014EE60 g game is sequence done
8014EE84 PlaySequence fn_8014EE84 g game play sequence
8014EFFC InitMotion fn_8014EFFC g game init motion
8014F1B4 UpdateHit fn_8014F1B4 g game update hit
8014F234 UpdateRevive fn_8014F234 g game update revive
8014F2F0 UpdateDead fn_8014F2F0 g game update dead
8014F3E0 UpdateDie fn_8014F3E0 g game update die
8014F620 UpdateStart fn_8014F620 g game update start
80150E24 UpdatePlacement fn_80150E24 g game update placement
8015245C ClearBars fn_8015245C g game clear bars
801526AC CreateBars fn_801526AC g game create bars
801536F8 BuildCone fn_801536F8 g game build cone
80153CE8 UpdateSweep fn_80153CE8 g game update sweep
80153D68 GetLightAngles fn_80153D68 g game get light angles
80153E08 Pull fn_80153E08 g game pull
80154238 GetSegmentDistanceSq fn_80154238 g game get segment distance sq
80154A78 Revive fn_80154A78 g game revive
801564AC UpdateFrames fn_801564AC g game update frames
8015685C HomeSplit fn_8015685C g game home split
80156A10 Home fn_80156A10 g game home
8015BB28 IsAllIgnored fn_8015BB28 g game is all ignored
8015D9BC FindHierarchy fn_8015D9BC g game find hierarchy
8015E17C FindAtomic fn_8015E17C g game find atomic
8016248C ApplyMaterial fn_8016248C g game apply material
80162644 StopBlinking fn_80162644 g game stop blinking
80162AD0 LoadVariant fn_80162AD0 g game load variant
80163534 DetachParts fn_80163534 g game detach parts
80163660 AttachParts fn_80163660 g game attach parts
80163770 MoveToArea fn_80163770 g game move to area
80163830 MoveToWorld fn_80163830 g game move to world
80164014 StopAtomicMaterial fn_80164014 g game stop atomic material
80164064 DropAtomicMaterial fn_80164064 g game drop atomic material
801640A4 StartMaterialAnim fn_801640A4 g game start material anim
80164128 SetAtomicMaterial fn_80164128 g game set atomic material
80164168 SetAtomicLayer fn_80164168 g game set atomic layer
801641EC RenderAtomic fn_801641EC g game render atomic
801643B4 SetMaterialAlpha fn_801643B4 g game set material alpha
801643C8 SetMaterialColor fn_801643C8 g game set material color
80165944 IsRegistered fn_80165944 g game is registered
80165D4C ResetCounters fn_80165D4C g game reset counters
80165EFC Disable fn_80165EFC g game disable
80165F3C Enable fn_80165F3C g game enable
80168798 SetRange fn_80168798 g game set range
801687A4 IsPickupDone fn_801687A4 g game is pickup done
80168804 ResetPickup fn_80168804 g game reset pickup
8016939C FindWorldParm fn_8016939C g game find world parm
80169474 ApplyObjParm fn_80169474 g game apply obj parm
8016A200 MakeFileName fn_8016A200 g game make file name
8016A35C TurnFogOff fn_8016A35C g game turn fog off
8016A3A4 GetActiveAreas fn_8016A3A4 g game get active areas
8016AF4C OnFailed fn_8016AF4C g game on failed
8016B058 OnCleared fn_8016B058 g game on cleared
8016D9D8 CheckAllFailed fn_8016D9D8 g game check all failed
8016DDC4 IsFlagSet fn_8016DDC4 g game is flag set
8016DEF4 ResetAll fn_8016DEF4 g game reset all
8016DF7C RestoreAll fn_8016DF7C g game restore all
8016E070 MarkStartMission fn_8016E070 g game mark start mission
8016F6D8 SetAtomicAlpha fn_8016F6D8 g game set atomic alpha
8016F70C ResetAtomic fn_8016F70C g game reset atomic
8016F73C GetFollowMatrix fn_8016F73C g game get follow matrix
8016F9E0 SetLayer fn_8016F9E0 g game set layer
8017000C SetupUpdaters fn_8017000C g game setup updaters
8017014C SetupMotions fn_8017014C g game setup motions
80170298 OnBonesLoaded fn_80170298 g game on bones loaded
801703EC LoadBones fn_801703EC g game load bones
80170440 OnMotionLoaded fn_80170440 g game on motion loaded
801705EC OnMorphLoaded fn_801705EC g game on morph loaded
8017061C LoadMorph fn_8017061C g game load morph
8017066C OnClumpLoaded fn_8017066C g game on clump loaded
8017079C ReleaseParts fn_8017079C g game release parts
80170DF8 IsAdbFile fn_80170DF8 g game is adb file
80170E5C IsCenFile fn_80170E5C g game is cen file
80170EC4 IsSnnFile fn_80170EC4 g game is snn file
80170F2C IsSnbFile fn_80170F2C g game is snb file
80170F94 IsTxdFile fn_80170F94 g game is txd file
80170FF8 UpdateLoading fn_80170FF8 g game update loading
80171544 OnAdbLoaded fn_80171544 g game on adb loaded
801715C8 SortFiles fn_801715C8 g game sort files
801716E0 OnArchiveOpened fn_801716E0 g game on archive opened
801717BC StartLoad fn_801717BC g game start load
80171B38 GetEndTime fn_80171B38 g game get end time
80172868 GetCloneNumber fn_80172868 g game get clone number
80172930 LinkParts fn_80172930 g game link parts
80172E24 GetEventChara fn_80172E24 g game get event chara
80172EB8 IsEventChara fn_80172EB8 g game is event chara
80172F80 OtherIndex fn_80172F80 g game other index
801738C4 RequestSkip fn_801738C4 g game request skip
80173908 FindScenes fn_80173908 g game find scenes
80174234 IsShortEvent fn_80174234 g game is short event
80176FE8 WaitBlock fn_80176FE8 g game wait block
801773AC ReleaseBlocks fn_801773AC g game release blocks
801773E4 SetUpBlocks fn_801773E4 g game set up blocks
801774B4 LoadStageData fn_801774B4 g game load stage data
801775B0 OnStageDataLoaded fn_801775B0 g game on stage data loaded
8017777C OnPathLoaded fn_8017777C g game on path loaded
80177860 IsPathNodeHidden fn_80177860 g game is path node hidden
8017B5A0 vfMove_0x24 fn_8017B5A0 g game vf move 0x 24
8017C3B0 GetFrameTime fn_8017C3B0 g game get frame time
8017C8B4 HasShield fn_8017C8B4 g game has shield
8017CBAC PlayGroundEffect fn_8017CBAC g game play ground effect
8017D810 WalkerParamLabel fn_8017D810 g game walker param label
8017E64C GetTukiAttackState fn_8017E64C g game get tuki attack state
801802D8 GetAttackVacuumState fn_801802D8 g game get attack vacuum state
801811C4 SpawnAirWing fn_801811C4 g game spawn air wing
8018131C GetDeadToAirWingState fn_8018131C g game get dead to air wing state
80181640 GetResistVacuumState fn_80181640 g game get resist vacuum state
80181F28 GetDeltaTime fn_80181F28 g game get delta time
80182790 GetWaitAppearState fn_80182790 g game get wait appear state
80182A5C GetMoveState fn_80182A5C g game get move state
80182C14 GetAfterAttackState fn_80182C14 g game get after attack state
80182E9C GetWaitStandingState fn_80182E9C g game get wait standing state
8018318C GetAppearState fn_8018318C g game get appear state
801832F8 GetInterval fn_801832F8 g game get interval
80183300 GetMovePoint fn_80183300 g game get move point
80183A5C GetAttackTime fn_80183A5C g game get attack time
80183EAC GetHomeRotation fn_80183EAC g game get home rotation
80184C20 SetAimPoint fn_80184C20 g game set aim point
801857C0 GetHoverAttackState fn_801857C0 g game get hover attack state
80185950 GetWaitHoveringState fn_80185950 g game get wait hovering state
80185AD0 GetWaitActAttackState fn_80185AD0 g game get wait act attack state
80185B7C GetWaitCrouchingState fn_80185B7C g game get wait crouching state
80187C0C GetHinshiState fn_80187C0C g game get hinshi state
80187F80 GetThanksState fn_80187F80 g game get thanks state
8018816C GetToHinshiState fn_8018816C g game get to hinshi state
80188DF4 GetWaitTime fn_80188DF4 g game get wait time
80188E04 GetPointIndex fn_80188E04 g game get point index
801892E0 GetForward fn_801892E0 g game get forward
80189600 GetMinSpeed fn_80189600 g game get min speed
80189A4C SaveState fn_80189A4C g game save state
8018A92C Separate fn_8018A92C g game separate
8018B114 GetMaxSpeed fn_8018B114 g game get max speed
8018DF2C GetVehicle fn_8018DF2C g game get vehicle
8018F860 GetFrameTime2 fn_8018F860 g game get frame time 2
8018F870 MakeRotation fn_8018F870 g game make rotation
80192268 FireShots fn_80192268 g game fire shots
80192394 CreateLockons fn_80192394 g game create lockons
80193434 GetAttackEndPoint fn_80193434 g game get attack end point
80193460 MoveAlongPath fn_80193460 g game move along path
80193720 IsInAttackRange fn_80193720 g game is in attack range
80194484 GetFieldEC fn_80194484 g game get field ec
801966C8 GetWaitLabel fn_801966C8 g game get wait label
8019CC04 GetRecoverState fn_8019CC04 g game get recover state
8019CCB0 vfAI_0x5C fn_8019CCB0 g game vf ai 0x 5 c
8019CD64 GetDeadState fn_8019CD64 g game get dead state
8019CE10 vfAI_0x54 fn_8019CE10 g game vf ai 0x 54
8019CEC0 GetWaitFinishDamagedState fn_8019CEC0 g game get wait finish damaged state
8019D01C GetGuardState fn_8019D01C g game get guard state
8019D0C8 vfAI_0x4C fn_8019D0C8 g game vf ai 0x 4 c
8019D378 vfAI_0x40 fn_8019D378 g game vf ai 0x 40
8019D504 vfAI_0x34 fn_8019D504 g game vf ai 0x 34
8019D5B4 GetIdleState fn_8019D5B4 g game get idle state
8019E5B8 GetCaptureWaitState fn_8019E5B8 g game get capture wait state
8019E664 GetWarpWaitState fn_8019E664 g game get warp wait state
8019E794 vfAI_0x30 fn_8019E794 g game vf ai 0x 30
8019EA5C GetWaitFinishFallingState fn_8019EA5C g game get wait finish falling state
8019F228 GetNoneState fn_8019F228 g game get none state
8019FEF8 CallCommandCallback fn_8019FEF8 g game call command callback
801A4430 Rotation fn_801A4430 g game rotation
801A5758 IsTouching fn_801A5758 g game is touching
801A5CB4 GetPush fn_801A5CB4 g game get push
801A642C EnemyTypeOf fn_801A642C g game enemy type of
801A7C04 BreakOff fn_801A7C04 g game break off
801A7C4C Hit fn_801A7C4C g game hit
801A8258 vfStat_0xD0 fn_801A8258 g game vf stat 0x d 0
801AC918 CreateCannon fn_801AC918 g game create cannon
801AC9E4 CreateWalker fn_801AC9E4 g game create walker
801AD158 StateDrop fn_801AD158 g game state drop
801AD228 StateFlinch fn_801AD228 g game state flinch
801AD2AC StateLand fn_801AD2AC g game state land
801AD338 StateFall fn_801AD338 g game state fall
801AD3BC StateJump fn_801AD3BC g game state jump
801AD59C StateWalk fn_801AD59C g game state walk
801ADCA8 LoadClumps fn_801ADCA8 g game load clumps
801B006C UpdatePathSpeed fn_801B006C g game update path speed
801B0154 FollowPath fn_801B0154 g game follow path
801B04AC TiltToGround fn_801B04AC g game tilt to ground
801B05FC TiltToTarget fn_801B05FC g game tilt to target
801B4724 RotateFrame fn_801B4724 g game rotate frame
801B483C IsBirdPath fn_801B483C g game is bird path
801B50C4 ClearAttackedCallback fn_801B50C4 g game clear attacked callback
801B5108 SetAttackedCallback fn_801B5108 g game set attacked callback
801B545C ClearCallbacks fn_801B545C g game clear callbacks
801B5828 ResetCollider fn_801B5828 g game reset collider
801B641C SetClump fn_801B641C g game set clump
801B6504 SetField98Float fn_801B6504 g game set field 98 float
801B66EC GetShooter fn_801B66EC g game get shooter
801B67C4 GetRider fn_801B67C4 g game get rider
801B6CF0 ReleaseCollider2 fn_801B6CF0 g game release collider 2
801B6D30 CreateCollider2 fn_801B6D30 g game create collider 2
801B6F30 GetCollider fn_801B6F30 g game get collider
801B6F54 SetCollider2 fn_801B6F54 g game set collider 2
801B6F78 GetCollider2 fn_801B6F78 g game get collider 2
801B878C CreateCar fn_801B878C g game create car
801B8878 FinalizeBike fn_801B8878 g game finalize bike
801B889C FinalizeArmedCar fn_801B889C g game finalize armed car
801B88C0 FinalizeOpenCar fn_801B88C0 g game finalize open car
801B88E4 FinalizeNormalCar fn_801B88E4 g game finalize normal car
801B8A4C InitializeBike fn_801B8A4C g game initialize bike
801B8A78 InitializeArmedCar fn_801B8A78 g game initialize armed car
801B8AA4 InitializeOpenCar fn_801B8AA4 g game initialize open car
801B8AD0 InitializeNormalCar fn_801B8AD0 g game initialize normal car
801B8AFC DestroyRow fn_801B8AFC g game destroy row
801B8C68 CreateRow fn_801B8C68 g game create row
801B8CEC CreateRowPart fn_801B8CEC g game create row part
801B8E90 CreateParts fn_801B8E90 g game create parts
801B9078 DestroyModel fn_801B9078 g game destroy model
801B982C GetFiles fn_801B982C g game get files
801B9BAC SweepWheel fn_801B9BAC g game sweep wheel
801BA558 ToType fn_801BA558 g game to type
801BA618 SetLamp fn_801BA618 g game set lamp
801BA770 UpdateWheelOffsets fn_801BA770 g game update wheel offsets
801BA854 SetBodyCollider fn_801BA854 g game set body collider
801BB01C UpdateGround fn_801BB01C g game update ground
801BB3F0 UpdateStuck fn_801BB3F0 g game update stuck
801BB5F4 OnDamaged fn_801BB5F4 g game on damaged
801BB698 GetDamage fn_801BB698 g game get damage
801BB750 UpdateSpring fn_801BB750 g game update spring
801BBFB0 PushWheel fn_801BBFB0 g game push wheel
801BC0E0 MoveWheel fn_801BC0E0 g game move wheel
801BC224 UpdatePart fn_801BC224 g game update part
801BC284 CreateEffects fn_801BC284 g game create effects
801BC3F8 CheckFall fn_801BC3F8 g game check fall
801BCE58 GetSteerAngle fn_801BCE58 g game get steer angle
801BCEF4 TurnWheel fn_801BCEF4 g game turn wheel
801BD0C8 SlideWheel fn_801BD0C8 g game slide wheel
801BD2F4 GetForce fn_801BD2F4 g game get force
801BD55C UpdateBoost fn_801BD55C g game update boost
801BD800 ReadInput fn_801BD800 g game read input
801BE730 RotateY fn_801BE730 g game rotate y
801BE7B0 RotateX fn_801BE7B0 g game rotate x
801BE830 RotateZ fn_801BE830 g game rotate z
801BEE58 SetCamera fn_801BEE58 g game set camera
801BF4E8 ReleaseAttack fn_801BF4E8 g game release attack
801C21D8 Frame fn_801C21D8 g game frame
801C2510 ScreenOffset fn_801C2510 g game screen offset
801C2BE8 Measure fn_801C2BE8 g game measure
801C2C24 Recover fn_801C2C24 g game recover
801C2DC8 TurnSight fn_801C2DC8 g game turn sight
801C3314 TurnAround fn_801C3314 g game turn around
801C33CC TurnBehind fn_801C33CC g game turn behind
801C3534 MoveBehind fn_801C3534 g game move behind
801C36FC StickEye fn_801C36FC g game stick eye
801C3AFC FollowEye fn_801C3AFC g game follow eye
801C4070 SetUp fn_801C4070 g game set up
801C409C CheckUp fn_801C409C g game check up
801C40EC UpdateLookAt fn_801C40EC g game update look at
801C424C ReadStick fn_801C424C g game read stick
801C4304 ResetFree fn_801C4304 g game reset free
801C4758 IsOnScreen fn_801C4758 g game is on screen
801C47F4 StickRate fn_801C47F4 g game stick rate
801C48D8 PlaneNormal fn_801C48D8 g game plane normal
801C4928 LimitEye fn_801C4928 g game limit eye
801C49E8 MoveEye fn_801C49E8 g game move eye
801C4AA4 SplitOffsetAcross fn_801C4AA4 g game split offset across
801C4B18 SplitOffset fn_801C4B18 g game split offset
801C562C MoveFree fn_801C562C g game move free
801C593C MoveEdit fn_801C593C g game move edit
801C8D64 GetBlend fn_801C8D64 g game get blend
801C8D94 GetBlendKind fn_801C8D94 g game get blend kind
801C8E14 SetDefault fn_801C8E14 g game set default
801C8E9C ReleaseExternal fn_801C8E9C g game release external
801C8F54 ReleaseArea fn_801C8F54 g game release area
801C9018 SetExternal fn_801C9018 g game set external
801C9110 SetArea fn_801C9110 g game set area
801C98D8 ClearAreas fn_801C98D8 g game clear areas
801C9B00 SetupAreas fn_801C9B00 g game setup areas
801C9D14 GetNum fn_801C9D14 g game get num
801C9D38 FindOrderArea fn_801C9D38 g game find order area
801C9DF0 FindPriorityArea fn_801C9DF0 g game find priority area
801CA918 SelectArea fn_801CA918 g game select area
801CA9D8 UpdateHandleTime fn_801CA9D8 g game update handle time
801CABEC UpdateHandle fn_801CABEC g game update handle
801CB028 UpdateArea fn_801CB028 g game update area
801CB174 UpdateDefault fn_801CB174 g game update default
801CB330 UpdateExternal fn_801CB330 g game update external
801CB394 UpdateNone fn_801CB394 g game update none
801CB408 CheckInput fn_801CB408 g game check input
801CE644 GetStageCamera fn_801CE644 g game get stage camera
801CE838 DisableCameraUnit fn_801CE838 g game disable camera unit
801CF04C ResetStageCamera fn_801CF04C g game reset stage camera
801CFEEC StopTimer fn_801CFEEC g game stop timer
801CFFDC StartTimer fn_801CFFDC g game start timer
801D03FC CreateTarget fn_801D03FC g game create target
801D3174 GetCard fn_801D3174 g game get card
801D3CFC GetLoopSounds fn_801D3CFC g game get loop sounds
801D5288 ApplyFlags fn_801D5288 g game apply flags
801D5678 FindFreeChannel fn_801D5678 g game find free channel
801D5A64 FindChannel fn_801D5A64 g game find channel
801D5B74 AllocChannel fn_801D5B74 g game alloc channel
801D5ED0 UpdateChannels fn_801D5ED0 g game update channels
801D6644 LoadBanks fn_801D6644 g game load banks
801D6A4C DeleteLoop fn_801D6A4C g game delete loop
801D7194 SetName fn_801D7194 g game set name
801D8498 GetGroup fn_801D8498 g game get group
801D9F3C Send fn_801D9F3C g game send
801DA204 Dispatch fn_801DA204 g game dispatch
801DCAF4 IsFree fn_801DCAF4 g game is free
801DCC28 FindFree fn_801DCC28 g game find free
801DED34 OptArea fn_801DED34 g game opt area
801DEE34 OptRegion fn_801DEE34 g game opt region
801DEF34 OptMipmapK fn_801DEF34 g game opt mipmap k
801DEFC0 OptCheckSize fn_801DEFC0 g game opt check size
801DF030 OptMissionCountHard fn_801DF030 g game opt mission count hard
801DF058 OptMissionCountD fn_801DF058 g game opt mission count d
801DF080 OptMissionCountN fn_801DF080 g game opt mission count n
801DF0A8 OptMissionCountH fn_801DF0A8 g game opt mission count h
801DF0D0 SetMissionCount fn_801DF0D0 g game set mission count
801DF1E8 OptStart2P fn_801DF1E8 g game opt start 2 p
801DF2A4 OptGoalEventPosX fn_801DF2A4 g game opt goal event pos x
801DF360 OptGoalEventPosD fn_801DF360 g game opt goal event pos d
801DF388 OptGoalEventPosN fn_801DF388 g game opt goal event pos n
801DF3B0 OptGoalEventPosH fn_801DF3B0 g game opt goal event pos h
801DF3D8 SetGoalEventPos fn_801DF3D8 g game set goal event pos
801DF4A0 OptRankD fn_801DF4A0 g game opt rank d
801DF4C8 OptRankN fn_801DF4C8 g game opt rank n
801DF4F0 OptRankH fn_801DF4F0 g game opt rank h
801DF518 SetRank fn_801DF518 g game set rank
801DF5A8 OptSpeech fn_801DF5A8 g game opt speech
801DF6F8 OptLanguage fn_801DF6F8 g game opt language
801DF898 OptStartDemo fn_801DF898 g game opt start demo
801DF914 OptStartSpd fn_801DF914 g game opt start spd
801DF9DC OptLogReport fn_801DF9DC g game opt log report
801DF9E0 OptLogFile fn_801DF9E0 g game opt log file
801DFA44 OptHeapInfo fn_801DFA44 g game opt heap info
801DFAA8 OptPreDvdList fn_801DFAA8 g game opt pre dvd list
801DFB0C OptPlayer fn_801DFB0C g game opt player
801DFC28 OptDebugWho fn_801DFC28 g game opt debug who
801DFC2C OptRom fn_801DFC2C g game opt rom
801DFDEC GetInts fn_801DFDEC g game get ints
801DFE78 ParseInt fn_801DFE78 g game parse int
801DFFB4 ParseLine fn_801DFFB4 g game parse line
801E0168 CallHandler fn_801E0168 g game call handler
801E2C0C DeleteLineTarget fn_801E2C0C g game delete line target
801E4210 CallGrabCallback fn_801E4210 g game call grab callback
801E423C IsGrabCallbackEmpty fn_801E423C g game is grab callback empty
801E45A4 Split fn_801E45A4 g game split
801E7370 DeleteTarget fn_801E7370 g game delete target
801E7410 Position fn_801E7410 g game position
801E784C DrawTarget fn_801E784C g game draw target
801E8C74 IsOwnedBy fn_801E8C74 g game is owned by
801E8D5C IsTarget fn_801E8D5C g game is target
801E8DE0 IsOutsideCone fn_801E8DE0 g game is outside cone
801E8E94 IsNotOfKind fn_801E8E94 g game is not of kind
801E8F5C LacksFlags fn_801E8F5C g game lacks flags
801E8FBC HasFlags fn_801E8FBC g game has flags
801E9120 IsBeyond fn_801E9120 g game is beyond
801E9188 IsInactive fn_801E9188 g game is inactive
801E91D8 StoreDistance fn_801E91D8 g game store distance
801EB194 InitGameLayers fn_801EB194 g game init game layers
801EB22C InitSystemLayers fn_801EB22C g game init system layers
801ED890 GetLight fn_801ED890 g game get light
801EDA0C GetDefaultLight fn_801EDA0C g game get default light
801EDA60 SetDefaultLight fn_801EDA60 g game set default light
801F1E88 Shift fn_801F1E88 g game shift
801F34EC UpdateGoal fn_801F34EC g game update goal
801F4614 UpdateFrameScales fn_801F4614 g game update frame scales
801F493C UpdateRings fn_801F493C g game update rings
801F4E60 UpdateBreak fn_801F4E60 g game update break
801F6488 BKBatteryEffect fn_801F6488 g game bk battery effect
801F653C GunBatteryEffect fn_801F653C g game gun battery effect
801F6BDC UpdateFrameScale fn_801F6BDC g game update frame scale
801F8040 GetCirclePoint fn_801F8040 g game get circle point
801FB7E4 InsertN fn_801FB7E4 g game insert n
801FBB14 Swap fn_801FBB14 g game swap
801FCBC0 IsEventReady fn_801FCBC0 g game is event ready
801FCFD4 DestroyPart fn_801FCFD4 g game destroy part
801FD130 MoveByRoot fn_801FD130 g game move by root
801FD1C4 PlaceOnNpc fn_801FD1C4 g game place on npc
801FE09C UpdateWindow fn_801FE09C g game update window
801FE72C GetCarCommand fn_801FE72C g game get car command
801FE84C GetWeaponCommand fn_801FE84C g game get weapon command
801FECE8 InitProject fn_801FECE8 g game init project
8020114C UpdateTime fn_8020114C g game update time
802026EC ComputeTotal fn_802026EC g game compute total
802028D0 ShowRank fn_802028D0 g game show rank
80204D00 SaveResult fn_80204D00 g game save result
80206AD4 GetTurn fn_80206AD4 g game get turn
8020AAD0 CreatePickup fn_8020AAD0 g game create pickup
8020B37C TickTimer fn_8020B37C g game tick timer
8020BA20 GetGravity fn_8020BA20 g game get gravity
8020C0A0 StartHitTest fn_8020C0A0 g game start hit test
8020C11C RandomSpin fn_8020C11C g game random spin
8020CBFC HitFilter fn_8020CBFC g game hit filter
8020E6D0 UpdateLeave fn_8020E6D0 g game update leave
8020ED30 UpdateStop fn_8020ED30 g game update stop
8020EDDC UpdateWalk fn_8020EDDC g game update walk
8021BD74 Roll fn_8021BD74 g game roll
8021FE5C AcceptObstacle fn_8021FE5C g game accept obstacle
80220178 CreateLaser4 fn_80220178 g game create laser 4
802201BC CreateLaser3 fn_802201BC g game create laser 3
80220200 CreateLaser2 fn_80220200 g game create laser 2
80220244 CreateLaser1 fn_80220244 g game create laser 1
80220288 CreateLaser0 fn_80220288 g game create laser 0
80221C20 PushOutOfGround fn_80221C20 g game push out of ground
80221D94 DotProduct fn_80221D94 g game dot product
80221DB4 AcceptGround fn_80221DB4 g game accept ground
80221DD0 Drop fn_80221DD0 g game drop
80225E14 PlayReleaseEffect fn_80225E14 g game play release effect
8022BCB0 UpdateFooting fn_8022BCB0 g game update footing
8022C4F8 FindSound fn_8022C4F8 g game find sound
8022D864 IsNotSelf fn_8022D864 g game is not self
8022DB34 SetDamageStage fn_8022DB34 g game set damage stage
8022F7BC ProcessEvents fn_8022F7BC g game process events
8022F9CC UpdateRider fn_8022F9CC g game update rider
8023800C GetProgress fn_8023800C g game get progress
802380AC GetKind fn_802380AC g game get kind
80239C28 SetObject fn_80239C28 g game set object
80239E5C HasObject fn_80239E5C g game has object
8023A10C RemoveWeapon fn_8023A10C g game remove weapon
8023A248 SetWeaponType fn_8023A248 g game set weapon type
8023AAB4 HasAmmo fn_8023AAB4 g game has ammo
8023AB30 AddAmmo fn_8023AB30 g game add ammo
8023ABA0 SetAmmo fn_8023ABA0 g game set ammo
8023ABF0 GetAmmo fn_8023ABF0 g game get ammo
8023AC40 LowerArm fn_8023AC40 g game lower arm
8023ACA4 RaiseArm fn_8023ACA4 g game raise arm
8023AD08 ThrowWeapon fn_8023AD08 g game throw weapon
8023AEB4 IsFlag4 fn_8023AEB4 g game is flag 4
8023AEDC IsFiring fn_8023AEDC g game is firing
8023AF04 IsFlag2 fn_8023AF04 g game is flag 2
8023AF2C CanUse fn_8023AF2C g game can use
8023AF34 ShowWeapon fn_8023AF34 g game show weapon
8023AF6C HideWeapon fn_8023AF6C g game hide weapon
8023AFA4 DiscardWeapon fn_8023AFA4 g game discard weapon
8023AFF0 DropWeapon fn_8023AFF0 g game drop weapon
8023B054 EndUse fn_8023B054 g game end use
8023B098 BeginAltUse fn_8023B098 g game begin alt use
8023B0E8 BeginUse fn_8023B0E8 g game begin use
8023B138 GetWeaponValue fn_8023B138 g game get weapon value
8023B178 GetWeaponKind fn_8023B178 g game get weapon kind
8023B29C GiveWeaponType fn_8023B29C g game give weapon type
8023B734 CreateControlCannon fn_8023B734 g game create control cannon
8023B784 UpdateSight fn_8023B784 g game update sight
8023B998 CreateSight fn_8023B998 g game create sight
8023BEDC CreateControlGun fn_8023BEDC g game create control gun
8023BF2C OnHitHoming fn_8023BF2C g game on hit homing
8023C260 OnHitBounce fn_8023C260 g game on hit bounce
8023CDE8 SetHitCallback fn_8023CDE8 g game set hit callback
8023D150 CreateControlLockon fn_8023D150 g game create control lockon
8023D560 CreateControlStick fn_8023D560 g game create control stick
8023D7D0 CreateControlVacuum fn_8023D7D0 g game create control vacuum
8023E13C DropCollider fn_8023E13C g game drop collider
8024AE34 OnNozzle fn_8024AE34 g game on nozzle
8024AFD4 OnExhaust fn_8024AFD4 g game on exhaust
8024B128 OnEngine fn_8024B128 g game on engine
8024B33C OnBody fn_8024B33C g game on body
802552A4 ClearFrames fn_802552A4 g game clear frames
802567EC ReleaseModels fn_802567EC g game release models
802589F8 ApplyRadius fn_802589F8 g game apply radius
80259310 GetGravityAttitude fn_80259310 g game get gravity attitude
80259514 NextColor fn_80259514 g game next color
80259974 OnColliLeave fn_80259974 g game on colli leave
8025BAA8 SetChanged fn_8025BAA8 g game set changed
8025BB94 RemoveOwner fn_8025BB94 g game remove owner
8025BD5C RemovePanel fn_8025BD5C g game remove panel
8025BDE0 AddPanel fn_8025BDE0 g game add panel
80261DE8 OnFloatCommand fn_80261DE8 g game on float command
80261ED0 ChangeModels fn_80261ED0 g game change models
80262654 RebuildFloatTransform fn_80262654 g game rebuild float transform
80264DF8 SetMorphValues fn_80264DF8 g game set morph values
80266734 Blow fn_80266734 g game blow
80267ED8 SetSearching fn_80267ED8 g game set searching
80267F24 SetLocked fn_80267F24 g game set locked
802684D0 UpdateSearch fn_802684D0 g game update search
80268804 CanSeePlayer fn_80268804 g game can see player
80268998 StopCamera fn_80268998 g game stop camera
8026A388 IsSolid fn_8026A388 g game is solid
8026EF38 PushOut fn_8026EF38 g game push out
8026F878 DeleteRequest fn_8026F878 g game delete request
8026F8DC DeleteMode fn_8026F8DC g game delete mode
8027041C PruneModes fn_8027041C g game prune modes
802709D8 GetCurrentMode fn_802709D8 g game get current mode
8027195C PlaceCamera fn_8027195C g game place camera
80271A68 ReadCamera fn_80271A68 g game read camera
80271B58 SameWindow fn_80271B58 g game same window
80271BA8 PlaceCameraFor fn_80271BA8 g game place camera for
80271D28 SetViewport fn_80271D28 g game set viewport
80271D8C GetViewport fn_80271D8C g game get viewport
80271DB0 CreateScreens fn_80271DB0 g game create screens
80274E04 BigFireEffect fn_80274E04 g game big fire effect
80274E94 BigCreateItem fn_80274E94 g game big create item
80274ED4 BigInstantiate fn_80274ED4 g game big instantiate
80274F34 BigFinalize fn_80274F34 g game big finalize
80274F6C BigInitialize fn_80274F6C g game big initialize
80274FDC WideFireEffect fn_80274FDC g game wide fire effect
8027502C WideCreateItem fn_8027502C g game wide create item
8027506C WideInstantiate fn_8027506C g game wide instantiate
802750CC WideFinalize fn_802750CC g game wide finalize
80275104 WideInitialize fn_80275104 g game wide initialize
80275174 WormFireEffect fn_80275174 g game worm fire effect
802751C4 WormCreateItem fn_802751C4 g game worm create item
80275204 WormInstantiate fn_80275204 g game worm instantiate
80275264 WormFinalize fn_80275264 g game worm finalize
8027529C WormInitialize fn_8027529C g game worm initialize
80275E50 FireShot fn_80275E50 g game fire shot
80277FF4 Shortfall fn_80277FF4 g game shortfall
8027A5CC FinalizeDoomsEye fn_8027A5CC g game finalize dooms eye
8027A5F0 FinalizeEggman fn_8027A5F0 g game finalize eggman
8027A614 FinalizeCharmy fn_8027A614 g game finalize charmy
8027A638 FinalizeMaria fn_8027A638 g game finalize maria
8027A65C FinalizeEspio fn_8027A65C g game finalize espio
8027A680 FinalizeVector fn_8027A680 g game finalize vector
8027A6A4 FinalizeOmega fn_8027A6A4 g game finalize omega
8027A6C8 FinalizeRouge fn_8027A6C8 g game finalize rouge
8027A6EC FinalizeAmy fn_8027A6EC g game finalize amy
8027A710 FinalizeKnuckles fn_8027A710 g game finalize knuckles
8027A734 FinalizeTails fn_8027A734 g game finalize tails
8027A758 FinalizeSonic fn_8027A758 g game finalize sonic
8027A77C InitializeDoomsEye fn_8027A77C g game initialize dooms eye
8027A7A0 InitializeEggman fn_8027A7A0 g game initialize eggman
8027A7C4 InitializeCharmy fn_8027A7C4 g game initialize charmy
8027A7E8 InitializeMaria fn_8027A7E8 g game initialize maria
8027A80C InitializeEspio fn_8027A80C g game initialize espio
8027A830 InitializeVector fn_8027A830 g game initialize vector
8027A854 InitializeOmega fn_8027A854 g game initialize omega
8027A878 InitializeRouge fn_8027A878 g game initialize rouge
8027A89C InitializeAmy fn_8027A89C g game initialize amy
8027A8C0 InitializeKnuckles fn_8027A8C0 g game initialize knuckles
8027A8E4 InitializeTails fn_8027A8E4 g game initialize tails
8027A908 InitializeSonic fn_8027A908 g game initialize sonic
8027A92C ReleaseCharacter fn_8027A92C g game release character
8027A960 AcquireCharacter fn_8027A960 g game acquire character
8027A9A8 ReleaseAll fn_8027A9A8 g game release all
8027AE9C CreateLarge fn_8027AE9C g game create large
8027AEE0 CreateSmall fn_8027AEE0 g game create small
8027AF24 Strike fn_8027AF24 g game strike
8027CD50 GetThrower fn_8027CD50 g game get thrower
8027E3E0 RemoveAllFromWorld fn_8027E3E0 g game remove all from world
8027E4D8 GetClump fn_8027E4D8 g game get clump
8027E4E0 AddAllToWorld fn_8027E4E0 g game add all to world
8027EAA0 DestroyModels fn_8027EAA0 g game destroy models
8027EB78 CreateModels fn_8027EB78 g game create models
80280B68 UpdateMatrices fn_80280B68 g game update matrices
802875C8 ResetTube fn_802875C8 g game reset tube
802879A0 FireVulcan fn_802879A0 g game fire vulcan
802883DC GetAimPoint fn_802883DC g game get aim point
80289CA4 IsBallWeak fn_80289CA4 g game is ball weak
80289CD4 StartBakudan fn_80289CD4 g game start bakudan
80289D08 StopBakudan fn_80289D08 g game stop bakudan
8028B268 Burst fn_8028B268 g game burst
8028C42C RemoveAll fn_8028C42C g game remove all
8028E7A8 GetStickAttackState fn_8028E7A8 g game get stick attack state
8028EB84 GetRejectAttackState fn_8028EB84 g game get reject attack state
8028FA4C GetBakudanAttackState fn_8028FA4C g game get bakudan attack state
8028FBA4 GetOttotoState fn_8028FBA4 g game get ottoto state
802914B0 SetChara fn_802914B0 g game set chara
802937E4 IsLandable fn_802937E4 g game is landable
802949EC MoveToDestination fn_802949EC g game move to destination
80294AD8 TurnToTarget fn_80294AD8 g game turn to target
80294BF0 TickDesires fn_80294BF0 g game tick desires
80294C18 InitDesires fn_80294C18 g game init desires
80297798 PostManage fn_80297798 g game post manage
802979D0 SetCameraTarget fn_802979D0 g game set camera target
80297AB0 Crypt fn_80297AB0 g game crypt
80297FF4 Final fn_80297FF4 g game final
802982F8 Transform fn_802982F8 g game transform
80298D88 RebuildFile fn_80298D88 g game rebuild file
80298ECC SetRequest fn_80298ECC g game set request
80298F98 StepVerify fn_80298F98 g game step verify
802990AC StepDelete fn_802990AC g game step delete
80299130 StepSave fn_80299130 g game step save
8029937C StepLoadChecked fn_8029937C g game step load checked
802994A0 StepLoad fn_802994A0 g game step load
80299598 StepFormat fn_80299598 g game step format
80299618 StepReadSlot fn_80299618 g game step read slot
80299780 StepSearch fn_80299780 g game step search
8029986C StepCreate fn_8029986C g game step create
8029A078 CheckSaveData fn_8029A078 g game check save data
8029A104 SignSaveData fn_8029A104 g game sign save data
8029A164 CryptSaveData fn_8029A164 g game crypt save data
8029A228 SetGameCode fn_8029A228 g game set game code
8029A278 PollSearch fn_8029A278 g game poll search
8029A39C StartSearch fn_8029A39C g game start search
8029A3E4 PollSetStatus fn_8029A3E4 g game poll set status
8029A468 StartSetStatus fn_8029A468 g game start set status
8029A4DC PollFreeBlocks fn_8029A4DC g game poll free blocks
8029A578 StartFreeBlocks fn_8029A578 g game start free blocks
8029A5C0 PollWrite fn_8029A5C0 g game poll write
8029A728 StartWrite fn_8029A728 g game start write
8029A7A0 PollRead fn_8029A7A0 g game poll read
8029A824 StartRead fn_8029A824 g game start read
8029A89C PollDelete fn_8029A89C g game poll delete
8029A920 StartDelete fn_8029A920 g game start delete
8029A990 PollCreate fn_8029A990 g game poll create
8029AA70 StartCreate fn_8029AA70 g game start create
8029AAE8 PollFormat fn_8029AAE8 g game poll format
8029AB6C StartFormat fn_8029AB6C g game start format
8029ABD4 PollGetStatus fn_8029ABD4 g game poll get status
8029AD00 StartGetStatus fn_8029AD00 g game start get status
8029AD94 PollOpen fn_8029AD94 g game poll open
8029AE7C StartOpen fn_8029AE7C g game start open
8029AF10 PollCheck fn_8029AF10 g game poll check
8029B020 StartCheck fn_8029B020 g game start check
8029B088 PollMount fn_8029B088 g game poll mount
8029B15C StartMount fn_8029B15C g game start mount
8029B1D0 PollError fn_8029B1D0 g game poll error
8029B278 PollReady fn_8029B278 g game poll ready
8029B320 PollIdle fn_8029B320 g game poll idle
8029B3E0 CheckCard fn_8029B3E0 g game check card
8029B498 SetError fn_8029B498 g game set error
8029B540 Fail fn_8029B540 g game fail
8029B62C SetCommand fn_8029B62C g game set command
8029B868 RequestFreeBlocks fn_8029B868 g game request free blocks
8029B8BC RequestSearch fn_8029B8BC g game request search
8029B93C RequestWrite fn_8029B93C g game request write
8029B9B8 RequestRead fn_8029B9B8 g game request read
8029BA34 RequestDelete fn_8029BA34 g game request delete
8029BAA0 RequestCreate fn_8029BAA0 g game request create
8029BB24 RequestFormat fn_8029BB24 g game request format
8029BB78 BeginRequest fn_8029BB78 g game begin request
8029BBDC HasRoom fn_8029BBDC g game has room
8029BC04 GetMatchCount fn_8029BC04 g game get match count
8029BC18 IsBusy fn_8029BC18 g game is busy
8029BC20 GetStatus fn_8029BC20 g game get status
8029BE10 GetIconAnim fn_8029BE10 g game get icon anim
8029BE2C GetIconSpeed fn_8029BE2C g game get icon speed
8029BE5C GetIconFormat fn_8029BE5C g game get icon format
8029BE70 GetBannerFormat fn_8029BE70 g game get banner format
8029C16C MemoryCardFile_Create fn_8029C16C g game memory card file create
8029C750 GetAcceleration fn_8029C750 g game get acceleration
8029C75C WasHit fn_8029C75C g game was hit
8029C764 StopBoostEffect fn_8029C764 g game stop boost effect
8029C7D0 StartBoostEffect fn_8029C7D0 g game start boost effect
8029C870 StopJetEffect fn_8029C870 g game stop jet effect
8029C8DC StartJetEffect fn_8029C8DC g game start jet effect
8029C97C DeleteBelt fn_8029C97C g game delete belt
8029C9BC CreateBelt fn_8029C9BC g game create belt
8029CDD0 ClearLockon fn_8029CDD0 g game clear lockon
8029CE00 Lockon fn_8029CE00 g game lockon
8029E0B8 GetFallingState fn_8029E0B8 g game get falling state
8029E5D0 GetHomingJumpState fn_8029E5D0 g game get homing jump state
8029EAB0 GetRejectHomingState fn_8029EAB0 g game get reject homing state
8029EEBC GetMissileAttackState fn_8029EEBC g game get missile attack state
8029F0FC GetJumpState fn_8029F0FC g game get jump state
802A3018 PlaceHitEffect fn_802A3018 g game place hit effect
802A3070 GetAngles fn_802A3070 g game get angles
802A31A4 UpdateMuzzle fn_802A31A4 g game update muzzle
802A3490 GetThrowVelocity fn_802A3490 g game get throw velocity
802A4780 AcceptIronBallHit fn_802A4780 g game accept iron ball hit
802A5F48 GetCameraRequest fn_802A5F48 g game get camera request
802A9800 Tick511 fn_802A9800 g game tick 511
802A9938 CanShoot fn_802A9938 g game can shoot
802A9AF0 IsFacing2 fn_802A9AF0 g game is facing 2
802A9B60 Tick310 fn_802A9B60 g game tick 310
802AB15C CalcJump fn_802AB15C g game calc jump
802AC26C IsAttacking fn_802AC26C g game is attacking
802AC9A4 GetWaitMotion fn_802AC9A4 g game get wait motion
802AD404 FindWarpPoint fn_802AD404 g game find warp point
802AD62C IsFloor fn_802AD62C g game is floor
802AD778 NextWarpPoint fn_802AD778 g game next warp point
802AD798 GetDisappearTime fn_802AD798 g game get disappear time
802AE208 GetMoveDisappearState fn_802AE208 g game get move disappear state
802AEB94 GetWaitInterval fn_802AEB94 g game get wait interval
802AEE94 GetWaitWarpState fn_802AEE94 g game get wait warp state
802AF7D4 UpdateSize fn_802AF7D4 g game update size
802AF888 GetCorePosition fn_802AF888 g game get core position
802AF8E0 ReleaseChibis fn_802AF8E0 g game release chibis
802AFA44 Gather fn_802AFA44 g game gather
802AFC0C IsTargetNear fn_802AFC0C g game is target near
802AFD14 GetChibiLife fn_802AFD14 g game get chibi life
802AFD80 TakeHit fn_802AFD80 g game take hit
802B0DC8 StretchCallback fn_802B0DC8 g game stretch callback
802B10C4 FollowCallback fn_802B10C4 g game follow callback
802B112C ScaleCallback fn_802B112C g game scale callback
802B1C94 Scatter fn_802B1C94 g game scatter
802B1D20 RandomPoint fn_802B1D20 g game random point
802B39E0 GetAttackStrechState fn_802B39E0 g game get attack strech state
802B3A8C GetAttackRollingState fn_802B3A8C g game get attack rolling state
802B3BC0 GetWaitChibiState fn_802B3BC0 g game get wait chibi state
802B7F30 SetupMenu fn_802B7F30 g game setup menu
802B840C IsChanged fn_802B840C g game is changed
802B87A8 DrawList fn_802B87A8 g game draw list
802B8E14 ChangeLanguage fn_802B8E14 g game change language
802B8F14 Commit fn_802B8F14 g game commit
802B8F78 LoadData fn_802B8F78 g game load data
802B9230 UpdateList fn_802B9230 g game update list
802B95D4 Revert fn_802B95D4 g game revert
802B9638 UpdateGrid fn_802B9638 g game update grid
802BA0B0 DrawEndings fn_802BA0B0 g game draw endings
802BA1CC ShowPageNumbers fn_802BA1CC g game show page numbers
802BA738 CountEndings fn_802BA738 g game count endings
802BA838 ShowEndingRoute fn_802BA838 g game show ending route
802BAA2C ShowLastRoute fn_802BAA2C g game show last route
802BABD4 ShowRouteMap fn_802BABD4 g game show route map
802BB190 ShowMenu fn_802BB190 g game show menu
802BB3E4 HasLastStory fn_802BB3E4 g game has last story
802BB408 HasLibrary fn_802BB408 g game has library
802BB430 CanContinue fn_802BB430 g game can continue
802BB45C StartLastStory fn_802BB45C g game start last story
802BB4C4 StartEnding fn_802BB4C4 g game start ending
802BB584 StartNewStory fn_802BB584 g game start new story
802BBB2C ShowSynopsis fn_802BBB2C g game show synopsis
802BBD48 UpdateLibrary fn_802BBD48 g game update library
802BC468 UpdateMenu fn_802BC468 g game update menu
802BCC8C CanPlay2P fn_802BCC8C g game can play 2 p
802BD2C4 StartHard fn_802BD2C4 g game start hard
802BD464 Play2P fn_802BD464 g game play 2 p
802BD4E8 Demo fn_802BD4E8 g game demo
802BD510 HardMenu fn_802BD510 g game hard menu
802BD808 StoryMenu fn_802BD808 g game story menu
802BDB18 MainMenu fn_802BDB18 g game main menu
802BDE90 TitleScreen fn_802BDE90 g game title screen
802BE08C WaitCard fn_802BE08C g game wait card
802BF494 PlaceMeteorPoints fn_802BF494 g game place meteor points
802BF5F0 PlaceDiskPoints fn_802BF5F0 g game place disk points
802C0F94 StartBattle fn_802C0F94 g game start battle
802C1024 Values fn_802C1024 g game values
802C1028 UpdateDisplay fn_802C1028 g game update display
802C1A14 MoveCursor fn_802C1A14 g game move cursor
802C1BA0 SelectArena fn_802C1BA0 g game select arena
802C2238 SelectCharacters fn_802C2238 g game select characters
802C4828 Back fn_802C4828 g game back
802C485C DrawTexts fn_802C485C g game draw texts
802C4F28 ShowIcons fn_802C4F28 g game show icons
802C5304 ShowKeys fn_802C5304 g game show keys
802C54A0 ShowStage fn_802C54A0 g game show stage
802C5F60 ShowStage2 fn_802C5F60 g game show stage 2
802C6784 ShowBoss fn_802C6784 g game show boss
802C6FB0 UpdateMap fn_802C6FB0 g game update map
802C7300 Select fn_802C7300 g game select
802C7E9C ResetCursor fn_802C7E9C g game reset cursor
802C8F14 SetMotionArg fn_802C8F14 g game set motion arg
802C8F60 RequestPause fn_802C8F60 g game request pause
802C92B4 UpdateTurn fn_802C92B4 g game update turn
802C9308 UpdateSteer fn_802C9308 g game update steer
802C93EC UpdateFly fn_802C93EC g game update fly
802CA11C UpdateDrift fn_802CA11C g game update drift
802CA2C0 ClampToPath fn_802CA2C0 g game clamp to path
802CA378 AlignToPath fn_802CA378 g game align to path
802CA4C0 GetPathMatrix fn_802CA4C0 g game get path matrix
802CA594 UpdatePathMove fn_802CA594 g game update path move
802CA898 UpdateMove fn_802CA898 g game update move
802CB3F4 UpdateLaunch fn_802CB3F4 g game update launch
802CC364 ReleaseWeapon fn_802CC364 g game release weapon
802CC464 UpdateMuzzles fn_802CC464 g game update muzzles
802CC588 UpdateWeapon fn_802CC588 g game update weapon
802CCDDC PlayShotSound fn_802CCDDC g game play shot sound
802CF1D4 GetCurrent fn_802CF1D4 g game get current
802CF1DC SetNext fn_802CF1DC g game set next
802D0F70 GetEnding fn_802D0F70 g game get ending
802D1118 StartSave fn_802D1118 g game start save
802D13A8 PlayEvents fn_802D13A8 g game play events
802D1970 ChooseNext fn_802D1970 g game choose next
802D1C5C PlayRouteEvents fn_802D1C5C g game play route events
802D1F60 ShowRoute fn_802D1F60 g game show route
802D2D38 GetMovieStatus fn_802D2D38 g game get movie status
802D3934 PlaceCharacters fn_802D3934 g game place characters
802D49D0 IsOtherAlive fn_802D49D0 g game is other alive
802D53A0 IsTargetOnRight fn_802D53A0 g game is target on right
802D5BB8 AddDesires fn_802D5BB8 g game add desires
802D5F24 SendAction fn_802D5F24 g game send action
802D5FB0 TickChildren fn_802D5FB0 g game tick children
802D6444 SetAttackKinds fn_802D6444 g game set attack kinds
802D6C18 CreateCapsules fn_802D6C18 g game create capsules
802D6ED8 UpdateColliders fn_802D6ED8 g game update colliders
802D70B0 HandleMotionEvents fn_802D70B0 g game handle motion events
802D8044 InstantiateRight fn_802D8044 g game instantiate right
802D80A0 InstantiateLeft fn_802D80A0 g game instantiate left
802D8CAC ReleaseBoss fn_802D8CAC g game release boss
802D8F54 CreateBoss fn_802D8F54 g game create boss
802D911C SetOtherCharacter fn_802D911C g game set other character
802DA29C SwitchBehavior fn_802DA29C g game switch behavior
802DA5D8 CreateBehavior fn_802DA5D8 g game create behavior
802DA7AC GetModelFlags fn_802DA7AC g game get model flags
802DA7DC SetParentMatrix fn_802DA7DC g game set parent matrix
802DA7E8 GetParentMatrix fn_802DA7E8 g game get parent matrix
802DA800 GetMotionIndex fn_802DA800 g game get motion index
802DA80C SetMotionSpeed fn_802DA80C g game set motion speed
802DABEC StoreNodes fn_802DABEC g game store nodes
802DAE5C SetupMotion fn_802DAE5C g game setup motion
802DBBE0 PlayEntry fn_802DBBE0 g game play entry
802DDCC8 AddPosition fn_802DDCC8 g game add position
802DEECC Alpha fn_802DEECC g game alpha
802DEEDC Vertices fn_802DEEDC g game vertices
802E0548 GetCache fn_802E0548 g game get cache
802E06A8 ReleaseTexture fn_802E06A8 g game release texture
802E06E0 AddTexture fn_802E06E0 g game add texture
802E12B8 pop_front fn_802E12B8 g game pop front
802E1594 DrawLayer2 fn_802E1594 g game draw layer 2
802E1780 DrawLayer1 fn_802E1780 g game draw layer 1
802E192C DrawLayer0 fn_802E192C g game draw layer 0
802E2A2C SetAtomicSettings fn_802E2A2C g game set atomic settings
802E2A60 SetSettings fn_802E2A60 g game set settings
802E2B98 RednerDraw fn_802E2B98 g game redner draw
802E477C SetResult fn_802E477C g game set result
802E478C SetCardUsable fn_802E478C g game set card usable
802E4C58 DrawWindow fn_802E4C58 g game draw window
802E4F60 DrawText fn_802E4F60 g game draw text
802E5220 Input fn_802E5220 g game input
802EC130 ShowOnState fn_802EC130 g game show on state
802ED870 CompareCount fn_802ED870 g game compare count
802EEB9C GetMessageCount fn_802EEB9C g game get message count
802EEBF8 GetMessageInfos fn_802EEBF8 g game get message infos
802EF60C CompareTime fn_802EF60C g game compare time
802F08F8 StopChargeEffect fn_802F08F8 g game stop charge effect
802F0974 StartChargeEffect fn_802F0974 g game start charge effect
802F28A8 ShowLevelUpHint fn_802F28A8 g game show level up hint
802F2B40 ShowGreeting fn_802F2B40 g game show greeting
802F2C1C ShowLevelHint fn_802F2C1C g game show level hint
802F68C4 SetModel fn_802F68C4 g game set model
802F75F8 CatchPlayer fn_802F75F8 g game catch player
802F7880 OnColliDetectBack fn_802F7880 g game on colli detect back
802F78A4 OnColliDetectFront fn_802F78A4 g game on colli detect front
802F78C8 HangCharacter fn_802F78C8 g game hang character
802F79A4 UpdateTilt fn_802F79A4 g game update tilt
802F7C28 UpdateCircle fn_802F7C28 g game update circle
802F7CF8 UpdateStraight fn_802F7CF8 g game update straight
802FAA58 ShowEntry fn_802FAA58 g game show entry
802FAAB8 GetEntry fn_802FAAB8 g game get entry
802FAB88 ShowBossHint fn_802FAB88 g game show boss hint
802FAC7C IsStopped fn_802FAC7C g game is stopped
802FACE8 SpawnEffect fn_802FACE8 g game spawn effect
802FB430 GetWeakPtr fn_802FB430 g game get weak ptr
802FB504 GetPlayerOffset fn_802FB504 g game get player offset
802FB644 StopSound fn_802FB644 g game stop sound
802FB670 OnMotionEvent fn_802FB670 g game on motion event
802FBDE4 SetupCollider fn_802FBDE4 g game setup collider
802FC574 SetupRender fn_802FC574 g game setup render
802FCB10 SetupCommand fn_802FCB10 g game setup command
802FCE30 GetSharedPtr fn_802FCE30 g game get shared ptr
802FCE60 IsReady fn_802FCE60 g game is ready
802FCEDC StartFever fn_802FCEDC g game start fever
802FCFBC UnlockState fn_802FCFBC g game unlock state
802FCFD0 LockState fn_802FCFD0 g game lock state
802FD2F8 CheckDeath fn_802FD2F8 g game check death
802FD384 OnSlotStop fn_802FD384 g game on slot stop
802FDAC8 ShowResultHint fn_802FDAC8 g game show result hint
8030152C AttachParticle fn_8030152C g game attach particle
80301674 Lower fn_80301674 g game lower
803028B0 Toggle fn_803028B0 g game toggle
80305260 DeleteLauncher fn_80305260 g game delete launcher
80305AF0 SetEnabled fn_80305AF0 g game set enabled
80306FEC GetWingAngle fn_80306FEC g game get wing angle
803102A8 GetObject14 fn_803102A8 g game get object 14
803102B0 GetPartF8 fn_803102B0 g game get part f 8
803102B8 GetTimer fn_803102B8 g game get timer
80311710 GetSlot fn_80311710 g game get slot
80311900 UpdateMoveMotion fn_80311900 g game update move motion
80312090 PlayEventSound fn_80312090 g game play event sound
80312584 StartPlayerEffect2 fn_80312584 g game start player effect 2
803125B4 StartPlayerEffect fn_803125B4 g game start player effect
80312600 AddScore fn_80312600 g game add score
803127CC GetTimeLeft fn_803127CC g game get time left
80314190 IsAllDifferent fn_80314190 g game is all different
8031601C CreateLocal fn_8031601C g game create local
80316068 CreateExpress fn_80316068 g game create express
8031641C UpdateTransforms fn_8031641C g game update transforms
8031675C IsGunLiftPath fn_8031675C g game is gun lift path
8031A058 SetPitchLimits fn_8031A058 g game set pitch limits
8031A95C Limit fn_8031A95C g game limit
8031AA4C SetBossRange fn_8031AA4C g game set boss range
8031AA60 SetBossOffset fn_8031AA60 g game set boss offset
8031AAA0 SetPlayerRange fn_8031AAA0 g game set player range
8031AAB4 SetPlayerOffset fn_8031AAB4 g game set player offset
8031BB70 GetFrontDistance fn_8031BB70 g game get front distance
8031C240 IsTargetOutOfRange fn_8031C240 g game is target out of range
8031C61C StopHitEffect fn_8031C61C g game stop hit effect
8031C698 UpdateHitEffect fn_8031C698 g game update hit effect
8031C74C StopCharge fn_8031C74C g game stop charge
8031D4CC StartBeam fn_8031D4CC g game start beam
8031E3B0 StartGroundEffect fn_8031E3B0 g game start ground effect
80322B0C Float fn_80322B0C g game float
80322BCC GetHome fn_80322BCC g game get home
80324070 UpdateAngles fn_80324070 g game update angles
80325734 Vanish fn_80325734 g game vanish
80325A3C EndCharge fn_80325A3C g game end charge
80327680 ResetGroups fn_80327680 g game reset groups
803281B0 AttachFrame fn_803281B0 g game attach frame
8032DE1C ShowResult fn_8032DE1C g game show result
80330E54 CountSavePoints fn_80330E54 g game count save points
80330FAC GetSelected fn_80330FAC g game get selected
803311D4 IsInterrupted fn_803311D4 g game is interrupted
803312B0 UpdateClose fn_803312B0 g game update close
80331388 UpdateSelect fn_80331388 g game update select
80332FC4 GetPadState fn_80332FC4 g game get pad state
803334F0 IsLineDrawn fn_803334F0 g game is line drawn
80333540 IsLanding fn_80333540 g game is landing
80333568 ClearOnGround fn_80333568 g game clear on ground
80333700 SetTrackGround fn_80333700 g game set track ground
80333708 TickGround fn_80333708 g game tick ground
803337EC Settle fn_803337EC g game settle
80334734 GetPlacement fn_80334734 g game get placement
803348FC IsVehiclePath fn_803348FC g game is vehicle path
80335A80 GetDamageCallback fn_80335A80 g game get damage callback
80335D6C GetEndCallback fn_80335D6C g game get end callback
80335FFC GetHitCallback fn_80335FFC g game get hit callback
8033637C GetCallback fn_8033637C g game get callback
80337300 SetFlag fn_80337300 g game set flag
80338560 KeepAway fn_80338560 g game keep away
80338C74 Nearest fn_80338C74 g game nearest
80338D38 Offset fn_80338D38 g game offset
80338DAC Distance fn_80338DAC g game distance
80339D8C EndDodge fn_80339D8C g game end dodge
80339DF0 StartDodge fn_80339DF0 g game start dodge
8033A1CC CanAttack fn_8033A1CC g game can attack
8033AE90 PlaceInViewport fn_8033AE90 g game place in viewport
8033D7E4 GetRestartPoint fn_8033D7E4 g game get restart point
8033DE98 EndGuard fn_8033DE98 g game end guard
8033DF68 StartGuard fn_8033DF68 g game start guard
8033E09C RemoveEffect fn_8033E09C g game remove effect
8033FC58 RemoveCollider fn_8033FC58 g game remove collider
80340EFC BuildLines fn_80340EFC g game build lines
803413D0 UpdatePattern fn_803413D0 g game update pattern
80341E00 Scroll fn_80341E00 g game scroll
803424B0 ParseEscape fn_803424B0 g game parse escape
80342794 DrawLogo fn_80342794 g game draw logo
80342960 DrawGlyph fn_80342960 g game draw glyph
80342B94 DrawLine fn_80342B94 g game draw line
80342CDC BindTexture fn_80342CDC g game bind texture
80342E90 BuildList fn_80342E90 g game build list
8034306C DrawFade fn_8034306C g game draw fade
80343228 DrawFrame fn_80343228 g game draw frame
80343568 UpdateMovie fn_80343568 g game update movie
80344140 WaitFade fn_80344140 g game wait fade
80344E78 ShowItem fn_80344E78 g game show item
80344F70 CreateTask fn_80344F70 g game create task
8034781C ShowAlways fn_8034781C g game show always
8034785C HideWithCamera fn_8034785C g game hide with camera
80347888 StopAim fn_80347888 g game stop aim
803478B4 StartAim fn_803478B4 g game start aim
803478E0 StopFire fn_803478E0 g game stop fire
8034790C StartFire fn_8034790C g game start fire
803481C0 TurnGun fn_803481C0 g game turn gun
80348388 ReadBarrel fn_80348388 g game read barrel
80348404 MoveSlide fn_80348404 g game move slide
803484BC FindAim fn_803484BC g game find aim
80348F40 GetTask fn_80348F40 g game get task
80349800 IsRepeated fn_80349800 g game is repeated
8034A1D4 GetMouse fn_8034A1D4 g game get mouse
8034A6E4 AddRequestWithPos fn_8034A6E4 g game add request with pos
8034B214 IsValidPlayer fn_8034B214 g game is valid player
8034B25C GetUnit fn_8034B25C g game get unit
8034B280 GetPad fn_8034B280 g game get pad
8034D0D4 Falloff fn_8034D0D4 g game falloff
8034D144 IsEnded fn_8034D144 g game is ended
8034F01C SetLevel fn_8034F01C g game set level
8034F1D0 StartBurst fn_8034F1D0 g game start burst
80350870 OnProjectLoaded fn_80350870 g game on project loaded
803546C0 Front fn_803546C0 g game front
8035562C Is fn_8035562C g game
80355DAC Bind fn_80355DAC g game bind
80358908 GetStickRange fn_80358908 g game get stick range
80358AE8 GetPadCount fn_80358AE8 g game get pad count
80358B64 ConvertSticks fn_80358B64 g game convert sticks
803591BC ThreadMain fn_803591BC g game thread main
8035925C OnExit fn_8035925C g game on exit
8035947C Reap fn_8035947C g game reap
80359510 Unregister fn_80359510 g game unregister
8035B014 ShowUnlocks fn_8035B014 g game show unlocks
8035BA0C PackFloat2 fn_8035BA0C g game pack float 2
8035BA28 FindIndex fn_8035BA28 g game find index
8035BA84 FindNode fn_8035BA84 g game find node
8035BEDC HasSeparator fn_8035BEDC g game has separator
8035BF94 CopyHead fn_8035BF94 g game copy head
8035C294 InitCast fn_8035C294 g game init cast
8035C3C4 CompareName fn_8035C3C4 g game compare name
8035C3EC CompareName2 fn_8035C3EC g game compare name 2
8035C414 GetAttribute fn_8035C414 g game get attribute
8035C574 GetAllAttributes fn_8035C574 g game get all attributes
8035C5CC SplitPatternFrame fn_8035C5CC g game split pattern frame
8035C770 MakePatternFrame fn_8035C770 g game make pattern frame
8035C7D4 InterpolateColor fn_8035C7D4 g game interpolate color
8035C8D8 InterpolateHermite fn_8035C8D8 g game interpolate hermite
8035C9D4 InterpolateLinear fn_8035C9D4 g game interpolate linear
8035CA64 InterpolateConst fn_8035CA64 g game interpolate const
8035CA70 Interpolate fn_8035CA70 g game interpolate
8035CAE0 EvaluateTrack fn_8035CAE0 g game evaluate track
8035D2C8 TransformCast fn_8035D2C8 g game transform cast
8035D464 ApplyCastColor fn_8035D464 g game apply cast color
8035D5A8 SetCornerColors fn_8035D5A8 g game set corner colors
8035D66C UpdateCast fn_8035D66C g game update cast
8035DAA8 EvaluateCast fn_8035DAA8 g game evaluate cast
8035DC68 UpdateCastFrame fn_8035DC68 g game update cast frame
8035DE60 UpdateCastTree fn_8035DE60 g game update cast tree
8035E104 FindMotionIndex fn_8035E104 g game find motion index
8035E15C UpdateScene fn_8035E15C g game update scene
8035E528 SwapEndian fn_8035E528 g game swap endian
8035E564 DrawQuads fn_8035E564 g game draw quads
8035E7F8 DrawSprite fn_8035E7F8 g game draw sprite
8035E9B4 TransformVertex fn_8035E9B4 g game transform vertex
8035E9F8 DrawCast fn_8035E9F8 g game draw cast
8035EAEC DrawScene fn_8035EAEC g game draw scene
8035EE80 Invalidate fn_8035EE80 g game invalidate
8035EF3C SetTextured fn_8035EF3C g game set textured
8035F25C GetRenderState fn_8035F25C g game get render state
8035F394 Shutdown fn_8035F394 g game shutdown
8035F574 RelocateFile fn_8035F574 g game relocate file
8035F6C8 PrepareLayer fn_8035F6C8 g game prepare layer
8035F724 PrepareScene fn_8035F724 g game prepare scene
8035F778 PrepareTree fn_8035F778 g game prepare tree
8035F7F8 PrepareProject fn_8035F7F8 g game prepare project
8035F84C Top fn_8035F84C g game top
8035F8A4 ScaleMatrix fn_8035F8A4 g game scale matrix
8035FA00 RotateMatrix fn_8035FA00 g game rotate matrix
8035FBFC TranslateMatrix1 fn_8035FBFC g game translate matrix 1
8035FD58 TranslateMatrix2 fn_8035FD58 g game translate matrix 2
8035FEB4 TranslateMatrix0 fn_8035FEB4 g game translate matrix 0
80360000 TranslateMatrix3 fn_80360000 g game translate matrix 3
80360144 LoadMatrix fn_80360144 g game load matrix
80360200 PopMatrix fn_80360200 g game pop matrix
8036025C PushMatrix fn_8036025C g game push matrix
803602F8 ShutdownMatrix fn_803602F8 g game shutdown matrix
803603F4 InitMatrix fn_803603F4 g game init matrix
803605E8 ResetMatrixPool fn_803605E8 g game reset matrix pool
803605F8 SetMatrixPool fn_803605F8 g game set matrix pool
80360614 MarkCastTree fn_80360614 g game mark cast tree
80360804 MarkLayer fn_80360804 g game mark layer
80360838 CountMatrices fn_80360838 g game count matrices
803609D4 ClearCastDone fn_803609D4 g game clear cast done
80360A6C DestroyCast fn_80360A6C g game destroy cast
80360ADC DestroyScene fn_80360ADC g game destroy scene
80360BB4 AllocMatrices fn_80360BB4 g game alloc matrices
80360C18 InitCastTree fn_80360C18 g game init cast tree
80360D18 InitTextCast fn_80360D18 g game init text cast
8036127C InitSpriteCast fn_8036127C g game init sprite cast
80361380 InitCastFromInfo fn_80361380 g game init cast from info
803613D8 InitLayerTree fn_803613D8 g game init layer tree
80361418 InitLayers fn_80361418 g game init layers
803614D8 InitScene fn_803614D8 g game init scene
80361674 GetSceneStateSize fn_80361674 g game get scene state size
803616B4 CompareInt fn_803616B4 g game compare int
803616E4 GetWrapT fn_803616E4 g game get wrap t
803616F0 GetWrapS fn_803616F0 g game get wrap s
803616FC IsFlipY fn_803616FC g game is flip y
80361708 IsFlipX fn_80361708 g game is flip x
80361714 GetFilter fn_80361714 g game get filter
80361720 GetAlphaMode fn_80361720 g game get alpha mode
8036172C GetBlendMode fn_8036172C g game get blend mode
803618F0 MakePath fn_803618F0 g game make path
803619F8 SetFileSystem fn_803619F8 g game set file system
80361A24 GetScreenAspect fn_80361A24 g game get screen aspect
80361A34 ScaleToScreen fn_80361A34 g game scale to screen
80361A5C GetLayoutOffset fn_80361A5C g game get layout offset
80361A78 GetScreenOffset fn_80361A78 g game get screen offset
80361AB4 GetScreenBase fn_80361AB4 g game get screen base
80361ACC GetScreenSize fn_80361ACC g game get screen size
80361AE4 GetCharSize fn_80361AE4 g game get char size
80361B30 ToLayout fn_80361B30 g game to layout
80361B7C ScaleCorner fn_80361B7C g game scale corner
80361BB8 FromLayout fn_80361BB8 g game from layout
80361BF4 SetScreen fn_80361BF4 g game set screen
80361C6C SetScreenSize fn_80361C6C g game set screen size
80361CF8 Terminate fn_80361CF8 g game terminate
80361E80 EndPlatform fn_80361E80 g game end platform
80361EC4 BeginPlatform fn_80361EC4 g game begin platform
80361F14 GetPlatform fn_80361F14 g game get platform
80361F24 SetPlatform fn_80361F24 g game set platform
80361F30 LoadTexList fn_80361F30 g game load tex list
80362220 RegisterTexList fn_80362220 g game register tex list
80362328 ShutdownTexList fn_80362328 g game shutdown tex list
80362444 InitTexList fn_80362444 g game init tex list
80362E74 BeginTextured fn_80362E74 g game begin textured
80362E78 BeginColored fn_80362E78 g game begin colored
80362E7C Print fn_80362E7C g game print
80363198 SetAlphaTestOff fn_80363198 g game set alpha test off
803631DC DrawTextured fn_803631DC g game draw textured
803632A0 SetAlphaTest fn_803632A0 g game set alpha test
80363B54 CollectRaster fn_80363B54 g game collect raster
80363B70 CountTexture fn_80363B70 g game count texture
80363BE8 IsSwapped fn_80363BE8 g game is swapped
80363BF0 InitializeRW fn_80363BF0 g game initialize rw
80364474 GetMotionEndFrame fn_80364474 g game get motion end frame
803644E4 GetMotionStartFrame fn_803644E4 g game get motion start frame
8036450C RebuildState fn_8036450C g game rebuild state
803649F8 SetFrameTime fn_803649F8 g game set frame time
80365424 GetFrameCount fn_80365424 g game get frame count
80365958 Detach fn_80365958 g game detach
803659D4 GetEndMode fn_803659D4 g game get end mode
80365B74 SetHide fn_80365B74 g game set hide
80365BA0 GetAspect fn_80365BA0 g game get aspect
8036635C IsParentVisible fn_8036635C g game is parent visible
80366640 FindNodeEntry fn_80366640 g game find node entry
80366730 GetStartFrame fn_80366730 g game get start frame
8036674C InitFrames fn_8036674C g game init frames
8036679C GetInfo fn_8036679C g game get info
80366F78 GetObserverCount fn_80366F78 g game get observer count
80366FD0 InitState fn_80366FD0 g game init state
80367148 FindMotion fn_80367148 g game find motion
80367A70 OnSubjectDestroyed fn_80367A70 g game on subject destroyed
803687C0 CreatePattern fn_803687C0 g game create pattern
80368B9C SetDealloc fn_80368B9C g game set dealloc
80368C34 DeleteState fn_80368C34 g game delete state
80368C70 OverrideScaleY fn_80368C70 g game override scale y
80368D2C OverrideScaleX fn_80368D2C g game override scale x
80368DE8 OverrideY fn_80368DE8 g game override y
80368EA4 OverrideX fn_80368EA4 g game override x
80368F60 OverrideParam fn_80368F60 g game override param
8036908C ClearCornerColorOverride fn_8036908C g game clear corner color override
803690E8 OverrideCornerColor fn_803690E8 g game override corner color
80369230 OverridePattern fn_80369230 g game override pattern
80369368 ClearColorOverride fn_80369368 g game clear color override
803693B8 OverrideColor fn_803693B8 g game override color
803694C0 GetScale fn_803694C0 g game get scale
80369574 OverrideRotation fn_80369574 g game override rotation
803696F0 ClearHideOverride fn_803696F0 g game clear hide override
80369740 OverrideHide fn_80369740 g game override hide
803697E0 OverridePosition fn_803697E0 g game override position
8036A1CC DeleteCast fn_8036A1CC g game delete cast
8036A29C GetScaleY fn_8036A29C g game get scale y
8036A2F0 GetScaleX fn_8036A2F0 g game get scale x
8036A320 SetY fn_8036A320 g game set y
8036A370 GetY fn_8036A370 g game get y
8036A3B8 SetX fn_8036A3B8 g game set x
8036A408 GetX fn_8036A408 g game get x
8036A44C ApplyLink fn_8036A44C g game apply link
8036A954 NotifyObservers fn_8036A954 g game notify observers
8036ADC0 GetNodeAttribute fn_8036ADC0 g game get node attribute
8036C3AC ProcessRemovals fn_8036C3AC g game process removals
8036C8E0 Reorder fn_8036C8E0 g game reorder
8036CB58 ProcessReorders fn_8036CB58 g game process reorders
8036CDB0 RemoveOrder fn_8036CDB0 g game remove order
8036CE94 RemoveName fn_8036CE94 g game remove name
8036D054 RemoveScene fn_8036D054 g game remove scene
8036D0BC AddScene fn_8036D0BC g game add scene
8036D1B0 AddListScene fn_8036D1B0 g game add list scene
8036D238 AddListScenes fn_8036D238 g game add list scenes
8036D700 RequestRemove fn_8036D700 g game request remove
8036DEB0 SetData fn_8036DEB0 g game set data
8036F970 OnPostUpdate fn_8036F970 g game on post update
8036F974 OnDraw fn_8036F974 g game on draw
8036F978 OnPostDraw fn_8036F978 g game on post draw
803CFCB8 sfxcnv_ExecCopyAlphaByCbFunc fn_803CFCB8 g cri sfxcnv exec copy alpha by cb func
803CFE18 sfxcnv_MakeCftSrcBuf fn_803CFE18 g cri sfxcnv make cft src buf
80406F64 mwPlyPause fn_80406F64 g cri mw ply pause
8040AC40 GetFreeSize fn_8040AC40 g game get free size
8040AC68 Reallocate fn_8040AC68 g game reallocate
8040AD38 GetLargestFreeSize fn_8040AD38 g game get largest free size
8040AE10 AllocateZeroed fn_8040AE10 g game allocate zeroed
8040D20C Virtual10 fn_8040D20C g game virtual 10
8040D230 Virtual0C fn_8040D230 g game virtual 0 c
8040E310 SetModifier fn_8040E310 g game set modifier
8040E3A0 SetDefaults fn_8040E3A0 g game set defaults
8040E454 BindModifier fn_8040E454 g game bind modifier
8040E488 BindKey fn_8040E488 g game bind key
8040EABC GetInt fn_8040EABC g game get int
8040EB10 GetFloat fn_8040EB10 g game get float
8040ED20 GetFloatClosed fn_8040ED20 g game get float closed
804220CC CountCommands fn_804220CC g game count commands
80425860 Relocate fn_80425860 g game relocate
8042A444 PoolFree fn_8042A444 g game pool free
8042A50C PoolAlloc fn_8042A50C g game pool alloc
8042A5C0 SetPool fn_8042A5C0 g game set pool
8042B938 AddPoints fn_8042B938 g game add points
8042BD8C StartCommands fn_8042BD8C g game start commands
8042F29C Blur fn_8042F29C g game blur
8042F800 SetQuad fn_8042F800 g game set quad
80431310 Layout fn_80431310 g game layout
80431D18 SetParts fn_80431D18 g game set parts
804364A0 BuildGrid fn_804364A0 g game build grid
80439B18 BuildVertices fn_80439B18 g game build vertices
804AA5C0 s_kinds lbl_804AA5C0 f:src/Game/CameraShake.cpp game kinds
804AAEA8 s_zeroTriple lbl_804AAEA8 g game zero triple
804AB138 s_movieTypes lbl_804AB138 g game movie types
804AB7B0 s_logoPositions lbl_804AB7B0 g game logo positions
804AB7D0 s_logoUVs lbl_804AB7D0 g game logo u vs
804ACA4C s_effectSet lbl_804ACA4C f:src/Game/WeaponAntiAircraftRifle.cpp game effect set
804ACA5C s_itemEffects lbl_804ACA5C f:src/Game/WeaponAntiAircraftRifle.cpp game item effects
804ACA74 s_itemEffectSet lbl_804ACA74 f:src/Game/WeaponAntiAircraftRifle.cpp game item effect set
804ACB30 s_sounds lbl_804ACB30 f:src/Game/WeaponAntiTankMissile.cpp game sounds
804ACB3C s_effectSet lbl_804ACB3C f:src/Game/WeaponAntiTankMissile.cpp game effect set
804ACB4C s_itemEffects lbl_804ACB4C f:src/Game/WeaponAntiTankMissile.cpp game item effects
804ACB7C s_itemEffectSet lbl_804ACB7C f:src/Game/WeaponAntiTankMissile.cpp game item effect set
804ACC1C s_effectSet lbl_804ACC1C f:src/Game/WeaponAutoRifle.cpp game effect set
804ACC2C s_itemEffects lbl_804ACC2C f:src/Game/WeaponAutoRifle.cpp game item effects
804ACC44 s_itemEffectSet lbl_804ACC44 f:src/Game/WeaponAutoRifle.cpp game item effect set
804ACD00 s_effectSet lbl_804ACD00 f:src/Game/WeaponBazooka.cpp game effect set
804ACD10 s_itemEffects lbl_804ACD10 f:src/Game/WeaponBazooka.cpp game item effects
804ACD40 s_itemEffectSet lbl_804ACD40 f:src/Game/WeaponBazooka.cpp game item effect set
804ACDBC s_effectSubs lbl_804ACDBC f:src/Game/WeaponBigBarrel.cpp game effect subs
804ACE28 s_effectSet lbl_804ACE28 f:src/Game/WeaponBigBarrel.cpp game effect set
804ACE38 s_itemEffects lbl_804ACE38 f:src/Game/WeaponBigBarrel.cpp game item effects
804ACE98 s_itemEffectSet lbl_804ACE98 f:src/Game/WeaponBigBarrel.cpp game item effect set
804ACF1C s_effectSubs lbl_804ACF1C f:src/Game/WeaponBlackBarrel.cpp game effect subs
804ACF88 s_effectSet lbl_804ACF88 f:src/Game/WeaponBlackBarrel.cpp game effect set
804ACF98 s_itemEffects lbl_804ACF98 f:src/Game/WeaponBlackBarrel.cpp game item effects
804ACFF8 s_itemEffectSet lbl_804ACFF8 f:src/Game/WeaponBlackBarrel.cpp game item effect set
804AD0AC s_effectSet lbl_804AD0AC f:src/Game/WeaponBlackSword.cpp game effect set
804AD0BC s_itemEffects lbl_804AD0BC f:src/Game/WeaponBlackSword.cpp game item effects
804AD0EC s_itemEffectSet lbl_804AD0EC f:src/Game/WeaponBlackSword.cpp game item effect set
804AD1DC s_effectSubs lbl_804AD1DC f:src/Game/WeaponFlashShot.cpp game effect subs
804AD230 s_effectSet lbl_804AD230 f:src/Game/WeaponFlashShot.cpp game effect set
804AD240 s_itemEffects lbl_804AD240 f:src/Game/WeaponFlashShot.cpp game item effects
804AD288 s_itemEffectSet lbl_804AD288 f:src/Game/WeaponFlashShot.cpp game item effect set
804AD310 s_effectSet lbl_804AD310 f:src/Game/WeaponGrenade.cpp game effect set
804AD320 s_itemEffects lbl_804AD320 f:src/Game/WeaponGrenade.cpp game item effects
804AD338 s_itemEffectSet lbl_804AD338 f:src/Game/WeaponGrenade.cpp game item effect set
804AD3D8 s_effectSubs lbl_804AD3D8 f:src/Game/WeaponHandGun.cpp game effect subs
804AD408 s_effectSet lbl_804AD408 f:src/Game/WeaponHandGun.cpp game effect set
804AD418 s_itemEffects lbl_804AD418 f:src/Game/WeaponHandGun.cpp game item effects
804AD430 s_itemEffectSet lbl_804AD430 f:src/Game/WeaponHandGun.cpp game item effect set
804AD4BC s_effectSubs lbl_804AD4BC f:src/Game/WeaponLightShot.cpp game effect subs
804AD4F8 s_effectSet lbl_804AD4F8 f:src/Game/WeaponLightShot.cpp game effect set
804AD508 s_itemEffects lbl_804AD508 f:src/Game/WeaponLightShot.cpp game item effects
804AD538 s_itemEffectSet lbl_804AD538 f:src/Game/WeaponLightShot.cpp game item effect set
804AD8C8 s_effectSet lbl_804AD8C8 f:src/Game/WeaponRingShot.cpp game effect set
804AD8D8 s_itemEffects lbl_804AD8D8 f:src/Game/WeaponRingShot.cpp game item effects
804AD920 s_itemEffectSet lbl_804AD920 f:src/Game/WeaponRingShot.cpp game item effect set
804AD9AC s_effects4 lbl_804AD9AC g game effects 4
804AD9DC s_sounds4 lbl_804AD9DC g game sounds 4
804AD9F4 s_effectSet4 lbl_804AD9F4 g game effect set 4
804ADA04 s_itemEffects4 lbl_804ADA04 g game item effects 4
804ADA34 s_itemEffectSet4 lbl_804ADA34 g game item effect set 4
804ADA54 s_effects8 lbl_804ADA54 g game effects 8
804ADA84 s_sounds8 lbl_804ADA84 g game sounds 8
804ADAAC s_effectSet8 lbl_804ADAAC g game effect set 8
804ADABC s_itemEffects8 lbl_804ADABC g game item effects 8
804ADAEC s_itemEffectSet8 lbl_804ADAEC g game item effect set 8
804ADB84 s_effectsSurvivalKnife lbl_804ADB84 g game effects survival knife
804ADB9C s_effectSetSurvivalKnife lbl_804ADB9C g game effect set survival knife
804ADBAC s_itemEffectsSurvivalKnife lbl_804ADBAC g game item effects survival knife
804ADBC4 s_itemEffectSetSurvivalKnife lbl_804ADBC4 g game item effect set survival knife
804ADBE0 s_effectsEggSpear lbl_804ADBE0 g game effects egg spear
804ADBF8 s_effectSetEggSpear lbl_804ADBF8 g game effect set egg spear
804ADC08 s_itemEffectsEggSpear lbl_804ADC08 g game item effects egg spear
804ADC20 s_itemEffectSetEggSpear lbl_804ADC20 g game item effect set egg spear
804ADC3C s_effectsStick0100 lbl_804ADC3C g game effects stick 0100
804ADC54 s_effectSetStick0100 lbl_804ADC54 g game effect set stick 0100
804ADC64 s_itemEffectsStick0100 lbl_804ADC64 g game item effects stick 0100
804ADC7C s_itemEffectSetStick0100 lbl_804ADC7C g game item effect set stick 0100
804ADC98 s_effectsStick0200 lbl_804ADC98 g game effects stick 0200
804ADCC8 s_effectSetStick0200 lbl_804ADCC8 g game effect set stick 0200
804ADCD8 s_itemEffectsStick0200 lbl_804ADCD8 g game item effects stick 0200
804ADD08 s_itemEffectSetStick0200 lbl_804ADD08 g game item effect set stick 0200
804ADD24 s_effectsStick0201 lbl_804ADD24 g game effects stick 0201
804ADD3C s_effectSetStick0201 lbl_804ADD3C g game effect set stick 0201
804ADD4C s_itemEffectsStick0201 lbl_804ADD4C g game item effects stick 0201
804ADD64 s_itemEffectSetStick0201 lbl_804ADD64 g game item effect set stick 0201
804ADD80 s_effectsStick0202 lbl_804ADD80 g game effects stick 0202
804ADD98 s_effectSetStick0202 lbl_804ADD98 g game effect set stick 0202
804ADDA8 s_itemEffectsStick0202 lbl_804ADDA8 g game item effects stick 0202
804ADDC0 s_itemEffectSetStick0202 lbl_804ADDC0 g game item effect set stick 0202
804ADDDC s_effectsStick0301 lbl_804ADDDC g game effects stick 0301
804ADE0C s_effectSetStick0301 lbl_804ADE0C g game effect set stick 0301
804ADE1C s_itemEffectsStick0301 lbl_804ADE1C g game item effects stick 0301
804ADE4C s_itemEffectSetStick0301 lbl_804ADE4C g game item effect set stick 0301
804ADE68 s_effectsStick0302 lbl_804ADE68 g game effects stick 0302
804ADE80 s_effectSetStick0302 lbl_804ADE80 g game effect set stick 0302
804ADE90 s_itemEffectsStick0302 lbl_804ADE90 g game item effects stick 0302
804ADEA8 s_itemEffectSetStick0302 lbl_804ADEA8 g game item effect set stick 0302
804ADEC4 s_effectsStick0400 lbl_804ADEC4 g game effects stick 0400
804ADEDC s_effectSetStick0400 lbl_804ADEDC g game effect set stick 0400
804ADEEC s_itemEffectsStick0400 lbl_804ADEEC g game item effects stick 0400
804ADF04 s_itemEffectSetStick0400 lbl_804ADF04 g game item effect set stick 0400
804ADF20 s_effectsStick0401 lbl_804ADF20 g game effects stick 0401
804ADF50 s_effectSetStick0401 lbl_804ADF50 g game effect set stick 0401
804ADF60 s_itemEffectsStick0401 lbl_804ADF60 g game item effects stick 0401
804ADF90 s_itemEffectSetStick0401 lbl_804ADF90 g game item effect set stick 0401
804ADFAC s_effectsStick0402 lbl_804ADFAC g game effects stick 0402
804ADFC4 s_effectSetStick0402 lbl_804ADFC4 g game effect set stick 0402
804ADFD4 s_itemEffectsStick0402 lbl_804ADFD4 g game item effects stick 0402
804ADFEC s_itemEffectSetStick0402 lbl_804ADFEC g game item effect set stick 0402
804AE008 s_effectsStick0403 lbl_804AE008 g game effects stick 0403
804AE038 s_effectSetStick0403 lbl_804AE038 g game effect set stick 0403
804AE048 s_itemEffectsStick0403 lbl_804AE048 g game item effects stick 0403
804AE078 s_itemEffectSetStick0403 lbl_804AE078 g game item effect set stick 0403
804AE094 s_effectsStick0404 lbl_804AE094 g game effects stick 0404
804AE0C4 s_effectSetStick0404 lbl_804AE0C4 g game effect set stick 0404
804AE0D4 s_itemEffectsStick0404 lbl_804AE0D4 g game item effects stick 0404
804AE104 s_itemEffectSetStick0404 lbl_804AE104 g game item effect set stick 0404
804AE120 s_effectsStick0501 lbl_804AE120 g game effects stick 0501
804AE138 s_effectSetStick0501 lbl_804AE138 g game effect set stick 0501
804AE148 s_itemEffectsStick0501 lbl_804AE148 g game item effects stick 0501
804AE160 s_itemEffectSetStick0501 lbl_804AE160 g game item effect set stick 0501
804AE17C s_effectsStick0502 lbl_804AE17C g game effects stick 0502
804AE194 s_effectSetStick0502 lbl_804AE194 g game effect set stick 0502
804AE1A4 s_itemEffectsStick0502 lbl_804AE1A4 g game item effects stick 0502
804AE1BC s_itemEffectSetStick0502 lbl_804AE1BC g game item effect set stick 0502
804AE1D8 s_effectsStick0503 lbl_804AE1D8 g game effects stick 0503
804AE208 s_effectSetStick0503 lbl_804AE208 g game effect set stick 0503
804AE218 s_itemEffectsStick0503 lbl_804AE218 g game item effects stick 0503
804AE248 s_itemEffectSetStick0503 lbl_804AE248 g game item effect set stick 0503
804AE264 s_effectsStick0504 lbl_804AE264 g game effects stick 0504
804AE294 s_effectSetStick0504 lbl_804AE294 g game effect set stick 0504
804AE2A4 s_itemEffectsStick0504 lbl_804AE2A4 g game item effects stick 0504
804AE2D4 s_itemEffectSetStick0504 lbl_804AE2D4 g game item effect set stick 0504
804AE2F0 s_effectsStick0600 lbl_804AE2F0 g game effects stick 0600
804AE308 s_effectSetStick0600 lbl_804AE308 g game effect set stick 0600
804AE318 s_itemEffectsStick0600 lbl_804AE318 g game item effects stick 0600
804AE330 s_itemEffectSetStick0600 lbl_804AE330 g game item effect set stick 0600
804AE34C s_effectsStick0601 lbl_804AE34C g game effects stick 0601
804AE364 s_effectSetStick0601 lbl_804AE364 g game effect set stick 0601
804AE374 s_itemEffectsStick0601 lbl_804AE374 g game item effects stick 0601
804AE38C s_itemEffectSetStick0601 lbl_804AE38C g game item effect set stick 0601
804AE3A8 s_effectsStick0602 lbl_804AE3A8 g game effects stick 0602
804AE3C0 s_effectSetStick0602 lbl_804AE3C0 g game effect set stick 0602
804AE3D0 s_itemEffectsStick0602 lbl_804AE3D0 g game item effects stick 0602
804AE3E8 s_itemEffectSetStick0602 lbl_804AE3E8 g game item effect set stick 0602
804AE404 s_effectsStick0603 lbl_804AE404 g game effects stick 0603
804AE434 s_effectSetStick0603 lbl_804AE434 g game effect set stick 0603
804AE444 s_itemEffectsStick0603 lbl_804AE444 g game item effects stick 0603
804AE474 s_itemEffectSetStick0603 lbl_804AE474 g game item effect set stick 0603
804AE490 s_effectsStick0604 lbl_804AE490 g game effects stick 0604
804AE4A8 s_effectSetStick0604 lbl_804AE4A8 g game effect set stick 0604
804AE4B8 s_itemEffectsStick0604 lbl_804AE4B8 g game item effects stick 0604
804AE4D0 s_itemEffectSetStick0604 lbl_804AE4D0 g game item effect set stick 0604
804AE4EC s_effectsStick0700 lbl_804AE4EC g game effects stick 0700
804AE504 s_effectSetStick0700 lbl_804AE504 g game effect set stick 0700
804AE514 s_itemEffectsStick0700 lbl_804AE514 g game item effects stick 0700
804AE52C s_itemEffectSetStick0700 lbl_804AE52C g game item effect set stick 0700
804AE6E8 s_effectSet lbl_804AE6E8 f:src/Game/WeaponSubMachineGun.cpp game effect set
804AE6F8 s_itemEffects lbl_804AE6F8 f:src/Game/WeaponSubMachineGun.cpp game item effects
804AE710 s_itemEffectSet lbl_804AE710 f:src/Game/WeaponSubMachineGun.cpp game item effect set
804AE7C4 s_effectSet lbl_804AE7C4 f:src/Game/WeaponTankCannon.cpp game effect set
804AE7D4 s_itemEffects lbl_804AE7D4 f:src/Game/WeaponTankCannon.cpp game item effects
804AE7EC s_itemEffectSet lbl_804AE7EC f:src/Game/WeaponTankCannon.cpp game item effect set
804AE860 s_subs lbl_804AE860 g game subs
804AE890 s_effectSet lbl_804AE890 f:src/Game/WeaponVulcan.cpp game effect set
804AE8A0 s_itemEffects lbl_804AE8A0 f:src/Game/WeaponVulcan.cpp game item effects
804AE8B8 s_itemEffectSet lbl_804AE8B8 f:src/Game/WeaponVulcan.cpp game item effect set
804B18DC s_names lbl_804B18DC g game names
804B25B0 s_cameraMotions lbl_804B25B0 g game camera motions
804B25BC s_jetNodes lbl_804B25BC g game jet nodes
804B25CC s_defaultGroundEffects lbl_804B25CC g game default ground effects
804B26CC s_rangeKinds lbl_804B26CC g game range kinds
804B2904 s_awakeKinds lbl_804B2904 g game awake kinds
804B2B30 sButtonMasks lbl_804B2B30 g game s button masks
804B2CB0 sWeaponEffects lbl_804B2CB0 g game s weapon effects
804B36A0 s_handModels lbl_804B36A0 g game hand models
804B36C8 s_poses lbl_804B36C8 g game poses
804B377C s_slotModels lbl_804B377C g game slot models
804B4738 s_stages lbl_804B4738 f:src/Game/folderStoryRoute.cpp game stages
804B4AE0 s_lines lbl_804B4AE0 g game lines
804B5174 s_files lbl_804B5174 f:src/Game/TGiHdGage.cpp game files
804B6728 s_zeros lbl_804B6728 f:src/Game/FleetHolder.cpp game zeros
804B67F4 s_battleNodes lbl_804B67F4 g game battle nodes
804B6800 s_battleSmoke lbl_804B6800 g game battle smoke
804B680C s_motherNodes lbl_804B680C g game mother nodes
804B682C s_motherSmoke lbl_804B682C g game mother smoke
804B7198 s_particleIds lbl_804B7198 g game particle ids
804B7424 s_objHealth lbl_804B7424 g game obj health
804B7918 s_flatNodes lbl_804B7918 g game flat nodes
804B792C s_slopeNodes lbl_804B792C g game slope nodes
804B7940 s_airNodes lbl_804B7940 g game air nodes
804B8438 s_descs lbl_804B8438 g game descs
804B8CE8 s_xAxis lbl_804B8CE8 f:src/Game/VehicleBatteryArmy.cpp game x axis
804B8CF4 s_yAxis lbl_804B8CF4 f:src/Game/VehicleBatteryArmy.cpp game y axis
804B8D0C s_frameIds lbl_804B8D0C f:src/Game/VehicleBatteryArmy.cpp game frame ids
804B8F74 s_frameIds lbl_804B8F74 f:src/Game/VehicleBatteryBlackKiller.cpp game frame ids
804BB98C s_xAxis lbl_804BB98C f:src/Game/HintRing.cpp game x axis
804BB998 s_yAxis lbl_804BB998 f:src/Game/HintRing.cpp game y axis
804BB9A4 s_zAxis lbl_804BB9A4 f:src/Game/HintRing.cpp game z axis
804BB9B0 s_zeros lbl_804BB9B0 f:src/Game/HintRing.cpp game zeros
804C1684 s_vineSequences lbl_804C1684 g game vine sequences
804C16AC s_seedSequences lbl_804C16AC g game seed sequences
804C27B8 s_zeros lbl_804C27B8 f:src/Game/GadgetModelInfo.cpp game zeros
804C2844 s_xAxis lbl_804C2844 f:src/Game/GadgetModelInfo.cpp game x axis
804C2850 s_yAxis lbl_804C2850 f:src/Game/GadgetModelInfo.cpp game y axis
804C285C s_zAxis lbl_804C285C f:src/Game/GadgetModelInfo.cpp game z axis
804C2874 s_colliderKinds lbl_804C2874 g game collider kinds
804C2880 s_colliderGroups lbl_804C2880 g game collider groups
804C28AC s_renderLayers lbl_804C28AC g game render layers
804C28EC s_partAreas lbl_804C28EC g game part areas
804C5CD0 s_zeros lbl_804C5CD0 f:src/Game/StageManager.cpp game zeros
804C5D90 s_zeros3 lbl_804C5D90 g game zeros 3
804C60A0 s_zeros lbl_804C60A0 f:src/Game/EggPawn.cpp game zeros
804C8380 s_zeros lbl_804C8380 f:src/Game/BkLarva.cpp game zeros
804C882C s_zeros lbl_804C882C f:src/Game/BkSoldier.cpp game zeros
804C88B8 s_xAxis lbl_804C88B8 f:src/Game/BkSoldier.cpp game x axis
804C88C4 s_yAxis lbl_804C88C4 f:src/Game/BkSoldier.cpp game y axis
804C88D0 s_zAxis lbl_804C88D0 f:src/Game/BkSoldier.cpp game z axis
804C88DC s_zeroVector lbl_804C88DC g game zero vector
804CC01C s_typeCounts lbl_804CC01C g game type counts
804CC260 s_kinds lbl_804CC260 f:src/Game/EnemyParamCommon.cpp game kinds
804CC29C s_bones lbl_804CC29C f:src/Game/EnemyParamCommon.cpp game bones
804CC2BC s_bodies lbl_804CC2BC g game bodies
804CC5C8 s_values lbl_804CC5C8 g game values
804CC6B8 s_hitBonesGunSoldier lbl_804CC6B8 g game hit bones gun soldier
804CC6C8 s_hitBonesBkSoldier lbl_804CC6C8 g game hit bones bk soldier
804CC6D8 s_hitBonesEggPawn lbl_804CC6D8 g game hit bones egg pawn
804CC6E8 s_hitBonesGunBeetle lbl_804CC6E8 g game hit bones gun beetle
804CC6F8 s_hitBonesBkWingsmall lbl_804CC6F8 g game hit bones bk wingsmall
804CC708 s_hitBonesBkWinglarge lbl_804CC708 g game hit bones bk winglarge
804CC718 s_hitBonesBkLarva lbl_804CC718 g game hit bones bk larva
804CC728 s_hitBonesGunRobot lbl_804CC728 g game hit bones gun robot
804CC740 s_hitBonesGunBigfoot lbl_804CC740 g game hit bones gun bigfoot
804CC758 s_hitBonesBkWorm lbl_804CC758 g game hit bones bk worm
804CC770 s_hitBonesBkGiant lbl_804CC770 g game hit bones bk giant
804CC788 s_hitBonesBkChaos lbl_804CC788 g game hit bones bk chaos
804CC798 s_hitBonesBkNinja lbl_804CC798 g game hit bones bk ninja
804CC7B0 s_hitBonesEggPierrot lbl_804CC7B0 g game hit bones egg pierrot
804CC7C0 s_hitBonesEggShadowandroid lbl_804CC7C0 g game hit bones egg shadowandroid
804CC9A0 s_sphereShapes lbl_804CC9A0 g game sphere shapes
804CD08C s_effectSubs lbl_804CD08C f:src/Game/VehicleAirSaucer.cpp game effect subs
804CD0C8 s_effectSet lbl_804CD0C8 f:src/Game/VehicleAirSaucer.cpp game effect set
804CE270 s_files lbl_804CE270 f:src/Game/VehicleCarResource.cpp game files
804CE3C4 s_axisX lbl_804CE3C4 g game axis x
804CE3D0 s_axisY lbl_804CE3D0 g game axis y
804CE3DC s_axisZ lbl_804CE3DC g game axis z
804CF480 s_zeros lbl_804CF480 f:src/Game/PJSCameraFactory.cpp game zeros
804D0294 s_effectFiles lbl_804D0294 g game effect files
804D04E0 s_voiceIds lbl_804D04E0 g game voice ids
804D0C98 s_collisionTable lbl_804D0C98 g game collision table
804D1424 s_levels lbl_804D1424 g game levels
804EB3D4 s_effectSet lbl_804EB3D4 f:src/Game/WeaponEggBazooka.cpp game effect set
804EB3E4 s_itemEffects lbl_804EB3E4 f:src/Game/WeaponEggBazooka.cpp game item effects
804EB414 s_itemEffectSet lbl_804EB414 f:src/Game/WeaponEggBazooka.cpp game item effect set
804EB4B8 s_effectSet lbl_804EB4B8 f:src/Game/WeaponEggGun.cpp game effect set
804EB4C8 s_itemEffects lbl_804EB4C8 f:src/Game/WeaponEggGun.cpp game item effects
804EB4F8 s_itemEffectSet lbl_804EB4F8 f:src/Game/WeaponEggGun.cpp game item effect set
804EBE00 s_cameraPaths lbl_804EBE00 g game camera paths
804ECE6C s_timeColors lbl_804ECE6C g game time colors
804EE3B8 s_kind5Sets lbl_804EE3B8 g game kind 5 sets
804EE408 s_kind5Ids lbl_804EE408 g game kind 5 ids
804EE420 s_kind5Table lbl_804EE420 g game kind 5 table
804EE43C s_otherSets lbl_804EE43C g game other sets
804EE48C s_otherIds lbl_804EE48C g game other ids
804EE4A4 s_otherTable lbl_804EE4A4 g game other table
804EF174 s_runTailStates lbl_804EF174 g game run tail states
804F0FB4 s_debris10500 lbl_804F0FB4 g game debris 10500
804F0FF8 s_debris10503 lbl_804F0FF8 g game debris 10503
804F11DC s_effectSubs lbl_804F11DC f:src/Game/WeaponReflector.cpp game effect subs
804F1230 s_effectSet lbl_804F1230 f:src/Game/WeaponReflector.cpp game effect set
804F1240 s_itemEffects lbl_804F1240 f:src/Game/WeaponReflector.cpp game item effects
804F1288 s_itemEffectSet lbl_804F1288 f:src/Game/WeaponReflector.cpp game item effect set
804F1334 s_effectSubs lbl_804F1334 f:src/Game/WeaponSplitter.cpp game effect subs
804F1388 s_effectSet lbl_804F1388 f:src/Game/WeaponSplitter.cpp game effect set
804F1398 s_itemEffects lbl_804F1398 f:src/Game/WeaponSplitter.cpp game item effects
804F13E0 s_itemEffectSet lbl_804F13E0 f:src/Game/WeaponSplitter.cpp game item effect set
804F148C s_effectSubs0 lbl_804F148C g game effect subs 0
804F14B0 s_effectSubs1 lbl_804F14B0 g game effect subs 1
804F1534 s_effectSet lbl_804F1534 f:src/Game/WeaponVacuumPod.cpp game effect set
804F1544 s_itemEffects lbl_804F1544 f:src/Game/WeaponVacuumPod.cpp game item effects
804F15A4 s_itemEffectSet lbl_804F15A4 f:src/Game/WeaponVacuumPod.cpp game item effect set
804F2458 s_sounds lbl_804F2458 f:src/Game/UnkMotion_8022F058.cpp game sounds
804F26B0 s_bodyShapes lbl_804F26B0 f:src/Game/BlackBull0210.cpp game body shapes
804F26D0 s_eyeShapes lbl_804F26D0 f:src/Game/BlackBull0210.cpp game eye shapes
804F26F0 s_otherShapes lbl_804F26F0 f:src/Game/BlackBull0210.cpp game other shapes
804F34CC s_effectSet lbl_804F34CC f:src/Game/WeaponTorch.cpp game effect set
804F34DC s_itemEffects lbl_804F34DC f:src/Game/WeaponTorch.cpp game item effects
804F34F4 s_itemSounds lbl_804F34F4 f:src/Game/WeaponTorch.cpp game item sounds
804F3500 s_itemEffectSet lbl_804F3500 f:src/Game/WeaponTorch.cpp game item effect set
804F3830 s_bodyShapes lbl_804F3830 f:src/Game/BlackBull0412.cpp game body shapes
804F3850 s_eyeShapes lbl_804F3850 f:src/Game/BlackBull0412.cpp game eye shapes
804F3870 s_otherShapes lbl_804F3870 f:src/Game/BlackBull0412.cpp game other shapes
804F4290 s_bodyShapes lbl_804F4290 f:src/Game/HeavyDog0410.cpp game body shapes
804F42B0 s_canopyShapes lbl_804F42B0 f:src/Game/HeavyDog0410.cpp game canopy shapes
804F47E8 s_bodyShapes lbl_804F47E8 f:src/Game/HeavyDog0510.cpp game body shapes
804F4808 s_canopyShapes lbl_804F4808 f:src/Game/HeavyDog0510.cpp game canopy shapes
804F6E08 s_wormMarkEffects lbl_804F6E08 g game worm mark effects
804F6E20 s_wormMarkEffectSet lbl_804F6E20 g game worm mark effect set
804F6E30 s_wormEffects lbl_804F6E30 g game worm effects
804F6E78 s_wormSounds lbl_804F6E78 g game worm sounds
804F6E84 s_wormEffectSet lbl_804F6E84 g game worm effect set
804F6E94 s_wormItemEffects lbl_804F6E94 g game worm item effects
804F6EDC s_wormItemEffectSet lbl_804F6EDC g game worm item effect set
804F6EFC s_wideMarkEffects lbl_804F6EFC g game wide mark effects
804F6F14 s_wideMarkEffectSet lbl_804F6F14 g game wide mark effect set
804F6F24 s_wideEffects lbl_804F6F24 g game wide effects
804F6F6C s_wideSounds lbl_804F6F6C g game wide sounds
804F6F88 s_wideEffectSet lbl_804F6F88 g game wide effect set
804F6F98 s_wideItemEffects lbl_804F6F98 g game wide item effects
804F6FE0 s_wideItemEffectSet lbl_804F6FE0 g game wide item effect set
804F7000 s_bigMarkEffects lbl_804F7000 g game big mark effects
804F7018 s_bigMarkEffectSet lbl_804F7018 g game big mark effect set
804F7028 s_bigEffects lbl_804F7028 g game big effects
804F7070 s_bigSounds lbl_804F7070 g game big sounds
804F707C s_bigEffectSet lbl_804F707C g game big effect set
804F708C s_bigItemEffects lbl_804F708C g game big item effects
804F70D4 s_bigItemEffectSet lbl_804F70D4 g game big item effect set
804F71B0 s_effectSet lbl_804F71B0 f:src/Game/WeaponSpecialHealCannon.cpp game effect set
804F71C0 s_itemEffects lbl_804F71C0 f:src/Game/WeaponSpecialHealCannon.cpp game item effects
804F7208 s_itemEffectSet lbl_804F7208 f:src/Game/WeaponSpecialHealCannon.cpp game item effect set
804F72D0 s_effectSet lbl_804F72D0 f:src/Game/WeaponSpecialKatana.cpp game effect set
804F72E0 s_itemEffects lbl_804F72E0 f:src/Game/WeaponSpecialKatana.cpp game item effects
804F7310 s_itemEffectSet lbl_804F7310 f:src/Game/WeaponSpecialKatana.cpp game item effect set
804F73A8 s_effectSet lbl_804F73A8 f:src/Game/WeaponSpecialOmochaoGun.cpp game effect set
804F73B8 s_itemEffects lbl_804F73B8 f:src/Game/WeaponSpecialOmochaoGun.cpp game item effects
804F73D0 s_itemEffectSet lbl_804F73D0 f:src/Game/WeaponSpecialOmochaoGun.cpp game item effect set
804F74A8 s_effectSet lbl_804F74A8 f:src/Game/WeaponSpecialSatelliteLaser.cpp game effect set
804F74B8 s_itemEffects lbl_804F74B8 f:src/Game/WeaponSpecialSatelliteLaser.cpp game item effects
804F74E8 s_itemEffectSet lbl_804F74E8 f:src/Game/WeaponSpecialSatelliteLaser.cpp game item effect set
804F758C s_effectSubs lbl_804F758C f:src/Game/WeaponSpecialShadowRifle.cpp game effect subs
804F75F8 s_effectSet lbl_804F75F8 f:src/Game/WeaponSpecialShadowRifle.cpp game effect set
804F7608 s_itemEffects lbl_804F7608 f:src/Game/WeaponSpecialShadowRifle.cpp game item effects
804F7668 s_itemEffectSet lbl_804F7668 f:src/Game/WeaponSpecialShadowRifle.cpp game item effect set
804F7708 s_effectSet lbl_804F7708 f:src/Game/WeaponSpecialVacuumEgg.cpp game effect set
804F7718 s_itemEffects lbl_804F7718 f:src/Game/WeaponSpecialVacuumEgg.cpp game item effects
804F7748 s_itemEffectSet lbl_804F7748 f:src/Game/WeaponSpecialVacuumEgg.cpp game item effect set
804F8100 s_partModels lbl_804F8100 g game part models
804F8110 s_models lbl_804F8110 f:src/Game/PlayerShadowSuper.cpp game models
804F82F0 s_colliShapes lbl_804F82F0 f:src/Game/BlackDoom.cpp game colli shapes
804F8DB0 s_zeros lbl_804F8DB0 f:src/Game/EggPierrot.cpp game zeros
804FAB98 s_initialPermL lbl_804FAB98 g game initial perm l
804FAC18 s_initialPermR lbl_804FAC18 g game initial perm r
804FAC98 s_finalPerm lbl_804FAC98 g game final perm
804FAD98 s_expansion lbl_804FAD98 g game expansion
804FAE58 s_perm lbl_804FAE58 g game perm
804FAED8 s_sbox lbl_804FAED8 g game sbox
804FB6D8 s_keyChoice1 lbl_804FB6D8 g game key choice 1
804FB7B8 s_keyChoice2 lbl_804FB7B8 g game key choice 2
804FB878 s_keyRotation lbl_804FB878 g game key rotation
804FB8FC s_digits lbl_804FB8FC g game digits
804FC00C s_jumpMotions lbl_804FC00C g game jump motions
804FE688 s_languageValues lbl_804FE688 g game language values
804FE6B4 s_soundValues lbl_804FE6B4 g game sound values
804FE6D8 s_itemGrid lbl_804FE6D8 g game item grid
804FF688 s_storyStages lbl_804FF688 g game story stages
804FF700 s_storyStages2 lbl_804FF700 g game story stages 2
804FF778 s_bossStages lbl_804FF778 g game boss stages
804FF7F4 s_matchStages lbl_804FF7F4 g game match stages
805015B4 g_eventInfo lbl_805015B4 g game event info
80501798 g_idleInfo lbl_80501798 g game idle info
805019CC s_colliders lbl_805019CC g game colliders
80501B38 s_modelDesc lbl_80501B38 g game model desc
80501D38 s_leftEffects lbl_80501D38 g game left effects
80501D50 s_rightEffects lbl_80501D50 g game right effects
80501D68 s_leftModel lbl_80501D68 g game left model
80501D80 s_rightModel lbl_80501D80 g game right model
80501E08 s_headModel lbl_80501E08 g game head model
80501E80 s_shoulderNodes lbl_80501E80 g game shoulder nodes
80501E90 s_shoulderModel lbl_80501E90 g game shoulder model
805020F8 s_vectorSounds lbl_805020F8 g game vector sounds
80502200 s_vectorVoices lbl_80502200 g game vector voices
80502500 s_amySounds lbl_80502500 g game amy sounds
80502608 s_amyVoices lbl_80502608 g game amy voices
80502908 s_beeSounds lbl_80502908 g game bee sounds
80502A10 s_beeVoices lbl_80502A10 g game bee voices
80502D10 s_doomsEyeSounds lbl_80502D10 g game dooms eye sounds
80502E18 s_doomsEyeVoices lbl_80502E18 g game dooms eye voices
80503118 s_eggMonitorSounds lbl_80503118 g game egg monitor sounds
80503220 s_eggMonitorVoices lbl_80503220 g game egg monitor voices
80503520 s_espioSounds lbl_80503520 g game espio sounds
80503628 s_espioVoices lbl_80503628 g game espio voices
80503928 s_knucklesSounds lbl_80503928 g game knuckles sounds
80503A30 s_knucklesVoices lbl_80503A30 g game knuckles voices
80503D30 s_mariaSounds lbl_80503D30 g game maria sounds
80503E38 s_mariaVoices lbl_80503E38 g game maria voices
80504138 s_omegaSounds lbl_80504138 g game omega sounds
80504240 s_omegaVoices lbl_80504240 g game omega voices
80504540 s_rougeSounds lbl_80504540 g game rouge sounds
80504648 s_rougeVoices lbl_80504648 g game rouge voices
80504948 s_sonicSounds lbl_80504948 g game sonic sounds
80504A50 s_sonicVoices lbl_80504A50 g game sonic voices
80504D50 s_tailsSounds lbl_80504D50 g game tails sounds
80504E58 s_tailsVoices lbl_80504E58 g game tails voices
80505158 s_shadowSounds lbl_80505158 g game shadow sounds
80505260 s_shadowVoices lbl_80505260 g game shadow voices
805055A8 s_shape lbl_805055A8 f:src/Game/EnemyAttack.cpp game shape
80505A00 s_unused lbl_80505A00 f:src/Game/DebugDispCapsule.cpp game unused
80506388 s_unused lbl_80506388 f:src/Game/SaveCycleMessage.cpp game unused
805063C8 s_messages lbl_805063C8 f:src/Game/SaveCycleMessage.cpp game messages
80507018 g_beamInfo lbl_80507018 g game beam info
80507140 g_bombInfo lbl_80507140 g game bomb info
80507268 g_wipeInfo lbl_80507268 g game wipe info
805079F8 s_bodyShapes lbl_805079F8 f:src/Game/EggMeca511.cpp game body shapes
80507A80 s_bodyShapes lbl_80507A80 f:src/Game/EggMeca411.cpp game body shapes
80507AE8 s_bodyShapes lbl_80507AE8 f:src/Game/EggMeca310.cpp game body shapes
80507EF8 s_mission1Hints lbl_80507EF8 g game mission 1 hints
80507F88 s_mission12Hints lbl_80507F88 g game mission 12 hints
80508018 s_mission6Hints lbl_80508018 g game mission 6 hints
80508048 s_mission14Hints lbl_80508048 g game mission 14 hints
805082D0 s_mission13Hints lbl_805082D0 g game mission 13 hints
805083D8 s_mission4Hints lbl_805083D8 g game mission 4 hints
80508450 s_mission18Hints lbl_80508450 g game mission 18 hints
80508528 s_mission17Hints lbl_80508528 g game mission 17 hints
80508600 s_mission3Hints lbl_80508600 g game mission 3 hints
80508618 s_mission20Hints lbl_80508618 g game mission 20 hints
80508678 s_mission19Hints lbl_80508678 g game mission 19 hints
805086F0 s_mission7Hints lbl_805086F0 g game mission 7 hints
80508768 s_mission10Hints lbl_80508768 g game mission 10 hints
805087E0 s_mission26Hints lbl_805087E0 g game mission 26 hints
80508810 s_mission16Hints lbl_80508810 g game mission 16 hints
80508900 s_mission22Hints lbl_80508900 g game mission 22 hints
80508960 s_mission28Hints lbl_80508960 g game mission 28 hints
805089F0 s_mission27Hints lbl_805089F0 g game mission 27 hints
80508A98 s_mission34Hints lbl_80508A98 g game mission 34 hints
80508B40 s_mission33Hints lbl_80508B40 g game mission 33 hints
80508BD0 s_mission23Hints lbl_80508BD0 g game mission 23 hints
80508C00 s_mission30Hints lbl_80508C00 g game mission 30 hints
80508C48 s_mission32Hints lbl_80508C48 g game mission 32 hints
80508CC0 s_messageTable lbl_80508CC0 g game message table
80508E08 s_mission7HintsMode5 lbl_80508E08 g game mission 7 hints mode 5
80508E38 s_messageTableMode5 lbl_80508E38 g game message table mode 5
8050922C s_effectSubs lbl_8050922C f:src/Game/WeaponDarkHammer.cpp game effect subs
80509268 s_effectSet lbl_80509268 f:src/Game/WeaponDarkHammer.cpp game effect set
80509278 s_itemEffects lbl_80509278 f:src/Game/WeaponDarkHammer.cpp game item effects
805092A8 s_itemEffectSet lbl_805092A8 f:src/Game/WeaponDarkHammer.cpp game item effect set
80509324 s_effectSubs lbl_80509324 f:src/Game/WeaponHeavyShot.cpp game effect subs
80509360 s_effectSet lbl_80509360 f:src/Game/WeaponHeavyShot.cpp game effect set
80509370 s_itemEffects lbl_80509370 f:src/Game/WeaponHeavyShot.cpp game item effects
805093A0 s_itemEffectSet lbl_805093A0 f:src/Game/WeaponHeavyShot.cpp game item effect set
805095A8 s_hintSets lbl_805095A8 g game hint sets
80509D08 s_levelHints lbl_80509D08 g game level hints
8050A230 s_types lbl_8050A230 f:src/Game/CityGadget.cpp game types
8050A7E8 s_stage5 lbl_8050A7E8 g game stage 5
8050A810 s_stage7 lbl_8050A810 g game stage 7
8050A838 s_stage8 lbl_8050A838 g game stage 8
8050A860 s_stage12 lbl_8050A860 g game stage 12
8050A888 s_stage13 lbl_8050A888 g game stage 13
8050A8B0 s_stage16 lbl_8050A8B0 g game stage 16
8050A8D8 s_stage18 lbl_8050A8D8 g game stage 18
8050A900 s_stage21 lbl_8050A900 g game stage 21
8050A928 s_stage22 lbl_8050A928 g game stage 22
8050A9B0 s_resultEvents lbl_8050A9B0 g game result events
8050A9D0 s_resultHints lbl_8050A9D0 g game result hints
8050AC48 s_shotBones lbl_8050AC48 g game shot bones
8050AE20 s_dataFile lbl_8050AE20 g game data file
8050BBB0 s_colliShapes lbl_8050BBB0 f:src/Game/DevilDoom.cpp game colli shapes
8050C3B0 s_results0 lbl_8050C3B0 g game results 0
8050C3C4 s_results1 lbl_8050C3C4 g game results 1
8050C630 s_specs lbl_8050C630 g game specs
8050CCF0 g_moveInfo lbl_8050CCF0 g game move info
8050D710 s_groupTypes lbl_8050D710 g game group types
8050D7A8 s_heights lbl_8050D7A8 g game heights
8050D7B4 s_radii lbl_8050D7B4 g game radii
8050D7C0 s_closedHeights lbl_8050D7C0 g game closed heights
8050D888 s_frameEffects lbl_8050D888 g game frame effects
8050E8E0 s_effectSubs lbl_8050E8E0 f:src/Game/NpcTailsTail.cpp game effect subs
8050E9F4 s_effectSet lbl_8050E9F4 f:src/Game/NpcTailsTail.cpp game effect set
8050EA20 s_effectSubs lbl_8050EA20 f:src/Game/NpcBeeFeather.cpp game effect subs
8050EA44 s_effectSet lbl_8050EA44 f:src/Game/NpcBeeFeather.cpp game effect set
8050EA70 s_symbolFrames lbl_8050EA70 g game symbol frames
8050F038 s_animations lbl_8050F038 g game animations
8050FD98 s_bones lbl_8050FD98 f:src/Game/EggLastMechEffects.cpp game bones
80510EEC s_songLengths lbl_80510EEC g game song lengths
80510F80 s_movieEvents lbl_80510F80 g game movie events
80510FF4 s_movieLengths lbl_80510FF4 g game movie lengths
805110C8 s_defaultEffects lbl_805110C8 g game default effects
8051124C s_corners lbl_8051124C f:src/Game/ItemIconManagerTask.cpp game corners
80511618 s_repeatMasks lbl_80511618 g game repeat masks
80511B20 s_effectIds lbl_80511B20 g game effect ids
80512C30 s_buttonMap lbl_80512C30 g game button map
80512C60 s_channelMasks lbl_80512C60 g game channel masks
80513038 g_noDirectory lbl_80513038 g game no directory
80514558 adxt_build lbl_80514558 g cri adxt build
805146A8 skg_banner lbl_805146A8 g cri skg banner
805146D8 skg_prime lbl_805146D8 g cri skg prime
80514ED8 skg_fmt lbl_80514ED8 g cri skg fmt
80514F24 skg_name lbl_80514F24 g cri skg name
80515A40 adxf_build lbl_80515A40 g cri adxf build
80516100 cvfs_build lbl_80516100 g cri cvfs build
80517690 mfci_build lbl_80517690 g cri mfci build
805176C0 mfci_build_ptr lbl_805176C0 g cri mfci build ptr
80517928 gcci_build lbl_80517928 g cri gcci build
80517B60 axrna_build lbl_80517B60 g cri axrna build
80517B8C axrna_build_ptr lbl_80517B8C g cri axrna build ptr
80517B98 axrna_onoff lbl_80517B98 g cri axrna onoff
80517DA8 sud_build lbl_80517DA8 g cri sud build
80517DDC sud_flag_d lbl_80517DDC g cri sud flag d
80517DE0 sud_flag_c lbl_80517DE0 g cri sud flag c
80517DE4 sud_tag_start lbl_80517DE4 g cri sud tag start
80517DE8 sud_tag lbl_80517DE8 g cri sud tag
80517DF8 sfx_tag_sfxz lbl_80517DF8 g cri sfx tag sfxz
80517E00 sfx_tag_sfxinfe lbl_80517E00 g cri sfx tag sfxinfe
80517FB8 sfx_build lbl_80517FB8 g cri sfx build
80518270 mps_build lbl_80518270 g cri mps build
805182C4 mps_endian lbl_805182C4 g cri mps endian
80519400 mwsfcre_trn_all lbl_80519400 g cri mwsfcre trn all
80519424 mwsfcre_trn_vid lbl_80519424 g cri mwsfcre trn vid
80519448 mwsfcre_trn_sfd lbl_80519448 g cri mwsfcre trn sfd
80519950 mwsfd_build lbl_80519950 g cri mwsfd build
805199A4 mwsfd_trn lbl_805199A4 g cri mwsfd trn
805199E0 mwsfd_sfdcfg lbl_805199E0 g cri mwsfd sfdcfg
8051A258 cft_build lbl_8051A258 g cri cft build
8051CB50 s_hitTable lbl_8051CB50 f:src/Game/RangeCapsule.cpp game hit table
8051CBC8 s_hitTable lbl_8051CBC8 f:src/Game/RangeCylinder.cpp game hit table
8051CC48 s_hitTable lbl_8051CC48 f:src/Game/RangePlane.cpp game hit table
8051D3F8 s_xAxis lbl_8051D3F8 f:src/Game/UnkRenderer_800289B0.cpp game x axis
8051D404 s_yAxis lbl_8051D404 f:src/Game/UnkRenderer_800289B0.cpp game y axis
8051D410 s_defaultSetting lbl_8051D410 g game default setting
8051D444 s_defaultSetting16 lbl_8051D444 g game default setting 16
8051DF38 s_types lbl_8051DF38 f:src/Game/WeaponTable.cpp game types
8051E3B8 s_specialTypes lbl_8051E3B8 g game special types
8051FB1C s_turnSteps lbl_8051FB1C g game turn steps
805217E0 s_groundEffects lbl_805217E0 g game ground effects
80521ED4 s_default lbl_80521ED4 g game default
80521EF8 s_3AAC lbl_80521EF8 g game 3 aac
80521F1C s_38C8 lbl_80521F1C g game 38 c 8
80521F40 s_36F8 lbl_80521F40 g game 36 f 8
80521F64 s_3624 lbl_80521F64 g game 3624
80521F88 s_3538 lbl_80521F88 g game 3538
80521FAC s_34E0 lbl_80521FAC g game 34 e 0
80521FD0 s_33D8 lbl_80521FD0 g game 33 d 8
80522000 s_334C lbl_80522000 g game 334 c
80522024 s_31E0 lbl_80522024 g game 31 e 0
80522048 s_30F8 lbl_80522048 g game 30 f 8
8052206C s_2F48 lbl_8052206C g game 2 f 48
80522090 s_2EA4 lbl_80522090 g game 2 ea 4
805220B4 s_2E28 lbl_805220B4 g game 2 e 28
805220D8 s_2D38 lbl_805220D8 g game 2 d 38
805220FC s_2C70 lbl_805220FC g game 2 c 70
80522120 s_2C0C lbl_80522120 g game 2 c 0 c
80522144 s_2B48 lbl_80522144 g game 2 b 48
80522174 s_2A84 lbl_80522174 g game 2 a 84
80522198 s_2A18 lbl_80522198 g game 2 a 18
805221BC s_2844 lbl_805221BC g game 2844
805221E0 s_2814 lbl_805221E0 g game 2814
80522204 s_27E4 lbl_80522204 g game 27 e 4
8052221C s_none lbl_8052221C g game none
805224C8 s_textLayout lbl_805224C8 g game text layout
805224D8 s_iconNodes lbl_805224D8 f:src/Game/folderStoryRoute.cpp game icon nodes
805224F0 s_panels lbl_805224F0 g game panels
80522CC8 s_types lbl_80522CC8 f:src/Game/FleetHolder.cpp game types
80523370 s_debrisFiles lbl_80523370 f:src/Game/RollCircle.cpp game debris files
80538338 s_stageNames lbl_80538338 g game stage names
8053A3C8 s_typeNames lbl_8053A3C8 g game type names
8053AA40 s_hitBones lbl_8053AA40 g game hit bones
8053B788 s_vehicles lbl_8053B788 g game vehicles
8053C9C0 s_lensFlareParts lbl_8053C9C0 g game lens flare parts
8053CCB8 s_bossEffectFiles lbl_8053CCB8 g game boss effect files
8053CD28 s_jingles lbl_8053CD28 g game jingles
8053CD58 s_stageSongs lbl_8053CD58 g game stage songs
8053CE00 s_soundIds lbl_8053CE00 g game sound ids
8053CE14 s_pans lbl_8053CE14 g game pans
8053CEB0 s_loopPoints lbl_8053CEB0 g game loop points
8053CF20 s_stageBanks lbl_8053CF20 g game stage banks
8053DC18 s_layerNames lbl_8053DC18 g game layer names
8053DC64 s_systemLayers lbl_8053DC64 g game system layers
8053DC7C s_gameLayers lbl_8053DC7C g game game layers
8053E530 g_discFileList lbl_8053E530 g game disc file list
80542690 s_layoutNormal lbl_80542690 g game layout normal
805426A0 s_layoutB1 lbl_805426A0 g game layout b 1
805426B0 s_layoutAlt lbl_805426B0 g game layout alt
80542978 s_heroTable lbl_80542978 g game hero table
80542F98 s_darkTable lbl_80542F98 g game dark table
805435B8 s_normalTable lbl_805435B8 g game normal table
80543A50 s_bossTable lbl_80543A50 g game boss table
80543BD8 s_tables lbl_80543BD8 f:src/Game/ResultTask.cpp game tables
80543BE8 s_openMotions lbl_80543BE8 g game open motions
80543C30 s_files lbl_80543C30 f:src/Game/NpcNameDisplay.cpp game files
80546768 s_charaNames lbl_80546768 g game chara names
80547068 s_colors lbl_80547068 f:src/Game/MissionClearCollision.cpp game colors
80547260 s_collis lbl_80547260 f:src/Game/BlackBull0210.cpp game collis
805472F0 s_targets lbl_805472F0 f:src/Game/BlackBull0210.cpp game targets
8054732C s_def lbl_8054732C f:src/Game/BlackBull0210.cpp game def
805482F0 s_collis lbl_805482F0 f:src/Game/BlackBull0412.cpp game collis
80548380 s_targets lbl_80548380 f:src/Game/BlackBull0412.cpp game targets
805483BC s_def lbl_805483BC f:src/Game/BlackBull0412.cpp game def
80549098 s_collis lbl_80549098 f:src/Game/HeavyDog0410.cpp game collis
80549104 s_targets lbl_80549104 f:src/Game/HeavyDog0410.cpp game targets
8054911C s_def lbl_8054911C f:src/Game/HeavyDog0410.cpp game def
80549968 s_collis lbl_80549968 f:src/Game/HeavyDog0510.cpp game collis
805499D4 s_targets lbl_805499D4 f:src/Game/HeavyDog0510.cpp game targets
805499EC s_def lbl_805499EC f:src/Game/HeavyDog0510.cpp game def
80549B10 s_frameIds lbl_80549B10 f:src/Game/EscapePlane.cpp game frame ids
8054A230 s_pairs lbl_8054A230 g game pairs
8054A388 s_stageEvents lbl_8054A388 g game stage events
8054B4CC s_voiceEvents lbl_8054B4CC g game voice events
8054B66C s_bossVoiceEvents lbl_8054B66C g game boss voice events
8054CCC0 s_layouts lbl_8054CCC0 g game layouts
8054E250 s_collis lbl_8054E250 f:src/Game/BlackDoom.cpp game collis
8054E298 s_targets lbl_8054E298 f:src/Game/BlackDoom.cpp game targets
8054E2B0 s_def lbl_8054E2B0 f:src/Game/BlackDoom.cpp game def
805505B0 s_bombParts lbl_805505B0 g game bomb parts
805528C0 s_iconNames lbl_805528C0 g game icon names
80557838 s_items lbl_80557838 f:src/Game/AdvOption.cpp game items
805578B0 s_textNodes lbl_805578B0 g game text nodes
80557910 s_menuNodes lbl_80557910 g game menu nodes
80557940 s_mainItems lbl_80557940 g game main items
8055794C s_storyItems lbl_8055794C g game story items
805579E0 s_colors lbl_805579E0 f:src/Game/AdvMessage.cpp game colors
80557A60 s_boxNames lbl_80557A60 g game box names
80557A98 s_rankNames lbl_80557A98 g game rank names
80557B68 s_tracks lbl_80557B68 g game tracks
80557BD4 s_lineTable lbl_80557BD4 g game line table
80557BE4 s_sphereColors lbl_80557BE4 g game sphere colors
80557BF4 s_lineColors lbl_80557BF4 g game line colors
80558710 g_params611 lbl_80558710 g game params 611
805587F4 g_params613 lbl_805587F4 g game params 613
805588D8 g_paramsDefault lbl_805588D8 g game params default
80558AF0 s_levelEffects lbl_80558AF0 g game level effects
80559428 s_singleResults lbl_80559428 g game single results
80559458 s_choiceResults lbl_80559458 g game choice results
80559740 s_collis lbl_80559740 f:src/Game/EggMeca511.cpp game collis
805597AC s_targets lbl_805597AC f:src/Game/EggMeca511.cpp game targets
805597C4 s_def lbl_805597C4 f:src/Game/EggMeca511.cpp game def
80559880 s_collis lbl_80559880 f:src/Game/EggMeca411.cpp game collis
805598EC s_targets lbl_805598EC f:src/Game/EggMeca411.cpp game targets
80559904 s_def lbl_80559904 f:src/Game/EggMeca411.cpp game def
805599A8 s_collis lbl_805599A8 f:src/Game/EggMeca310.cpp game collis
80559A14 s_targets lbl_80559A14 f:src/Game/EggMeca310.cpp game targets
80559A2C s_def lbl_80559A2C f:src/Game/EggMeca310.cpp game def
8055B6A8 s_collis lbl_8055B6A8 f:src/Game/DevilDoom.cpp game collis
8055B738 s_targets lbl_8055B738 f:src/Game/DevilDoom.cpp game targets
8055B75C s_def lbl_8055B75C f:src/Game/DevilDoom.cpp game def
8055C970 s_groupCounts lbl_8055C970 g game group counts
8055C9B0 s_widths lbl_8055C9B0 g game widths
8055C9C0 s_objects lbl_8055C9C0 g game objects
8055D130 s_english lbl_8055D130 g game english
8055D144 s_german lbl_8055D144 g game german
8055D158 s_french lbl_8055D158 g game french
8055D16C s_spanish lbl_8055D16C g game spanish
8055D180 s_italian lbl_8055D180 g game italian
8055D194 s_dutch lbl_8055D194 g game dutch
8055D220 s_iconNodes lbl_8055D220 f:src/Game/EggLastMechSlotDisp2D.cpp game icon nodes
8055D22C s_reelScenes lbl_8055D22C g game reel scenes
8055DCC0 s_endingMessages lbl_8055DCC0 g game ending messages
8055DDAC s_stageEntries lbl_8055DDAC g game stage entries
8055E0B8 s_messageEntries lbl_8055E0B8 g game message entries
8055ED88 s_songs lbl_8055ED88 g game songs
8055EDD8 s_movieFiles lbl_8055EDD8 g game movie files
8055EDF8 s_moviePositions lbl_8055EDF8 g game movie positions
8055F020 s_textureNames lbl_8055F020 g game texture names
8055F218 s_patterns lbl_8055F218 g game patterns
8055F600 s_stages lbl_8055F600 f:src/Game/StageSequencePlayHard.cpp game stages
8055F680 s_defaultButtons lbl_8055F680 g game default buttons
8055FAB0 s_root lbl_8055FAB0 g game root
8055FCF8 s_frameTime lbl_8055FCF8 g game frame time
80568EA0 mfci_vtbl lbl_80568EA0 g cri mfci vtbl
80568F08 gcci_vtbl lbl_80568F08 g cri gcci vtbl
80568F70 gcci_sync lbl_80568F70 g cri gcci sync
80568F78 axrna_src_type lbl_80568F78 g cri axrna src type
80568F7C axrna_pan_tbl lbl_80568F7C g cri axrna pan tbl
80569E38 cft_mtx lbl_80569E38 g cri cft mtx
8056B090 s_levelDecibels lbl_8056B090 g game level decibels
8056D098 s_volumeSteps lbl_8056D098 g game volume steps
8056D198 s_regionPans lbl_8056D198 g game region pans
8056D1B8 s_panSteps lbl_8056D1B8 g game pan steps
8056D238 s_levelSteps lbl_8056D238 g game level steps
8056D278 s_panGains lbl_8056D278 g game pan gains
8056D2F8 s_attackTimes lbl_8056D2F8 g game attack times
8056D3F8 s_decayTimes lbl_8056D3F8 g game decay times
8056D4F8 s_spanGains lbl_8056D4F8 g game span gains
8056ED40 s_padManagerRecord lbl_8056ED40 g game pad manager record
8056ED4C s_padManagerObject lbl_8056ED4C g game pad manager object
8056EE08 s_cameraManagerRecord lbl_8056EE08 g game camera manager record
8056EE14 s_cameraManagerObject lbl_8056EE14 g game camera manager object
8056EE50 s_screenRecord lbl_8056EE50 g game screen record
8056EEF0 s_clumpManagerRecord lbl_8056EEF0 g game clump manager record
8056EEFC s_adbManagerRecord lbl_8056EEFC g game adb manager record
8056EF08 s_taskRegistry lbl_8056EF08 g game task registry
80570B10 s_clumpManager lbl_80570B10 g game clump manager
80570B40 s_adbManager lbl_80570B40 g game adb manager
80571188 s_player lbl_80571188 g game player
805731E0 s_queues lbl_805731E0 g game queues
80573220 s_texDicts lbl_80573220 g game tex dicts
80573270 s_handlesRecord lbl_80573270 g game handles record
8057327C s_handles lbl_8057327C g game handles
80575CE0 s_memoryFunctions lbl_80575CE0 g game memory functions
80575EA8 s_fade lbl_80575EA8 g game fade
80576780 s_rightHand lbl_80576780 g game right hand
80576798 s_leftHand lbl_80576798 g game left hand
805767B0 s_holdOffset lbl_805767B0 g game hold offset
80576928 s_aimOffset lbl_80576928 g game aim offset
8057A810 s_path lbl_8057A810 f:src/Game/TGameInfomation.cpp game path
8057A868 s_setManagerRecord lbl_8057A868 g game set manager record
8057D7F0 s_battleTarget lbl_8057D7F0 g game battle target
8057D7FC s_motherTarget lbl_8057D7FC g game mother target
8057D808 s_coreColors lbl_8057D808 g game core colors
8057D818 s_glowColors lbl_8057D818 g game glow colors
8057D840 s_unused lbl_8057D840 f:src/Game/PoleHolder.cpp game unused
8057FA20 s_colliSize lbl_8057FA20 g game colli size
8057FFA8 s_unused lbl_8057FFA8 f:src/Game/Weight.cpp game unused
8057FFB4 s_modelSize lbl_8057FFB4 g game model size
8057FFC0 s_triggerSize lbl_8057FFC0 g game trigger size
8057FFCC s_pressSize lbl_8057FFCC g game press size
8057FFD8 s_unusedBlock lbl_8057FFD8 g game unused block
805800A0 s_flameOffset lbl_805800A0 g game flame offset
805800AC s_flameDirection lbl_805800AC f:src/Game/CandleStick.cpp game flame direction
805800F8 s_colliderSize lbl_805800F8 g game collider size
80580104 s_colliderOffset lbl_80580104 g game collider offset
80580260 s_vibrationRecord lbl_80580260 g game vibration record
8058026C s_objectRecord lbl_8058026C g game object record
80580278 s_vibrationObject lbl_80580278 g game vibration object
80580290 s_objectObject lbl_80580290 g game object object
80580530 s_unusedBss lbl_80580530 f:src/Game/BkSoldierAI.cpp game unused bss
80580B50 s_unknownBss0 lbl_80580B50 g game unknown bss 0
80580C28 s_cutterPosition lbl_80580C28 g game cutter position
80580C34 s_cutterRotation lbl_80580C34 g game cutter rotation
80580C40 s_cutterParam lbl_80580C40 g game cutter param
80580C78 s_unknownBss1 lbl_80580C78 g game unknown bss 1
80581038 s_lineName lbl_80581038 g game line name
80581080 s_jeepAnchor lbl_80581080 g game jeep anchor
8058108C s_jeepSize lbl_8058108C g game jeep size
80581098 s_jeepCamera lbl_80581098 g game jeep camera
805810A4 s_openAnchor lbl_805810A4 g game open anchor
805810B0 s_openSize lbl_805810B0 g game open size
805810BC s_openCamera lbl_805810BC g game open camera
805810C8 s_gunAnchor lbl_805810C8 g game gun anchor
805810D4 s_gunSize lbl_805810D4 g game gun size
805810E0 s_gunCamera lbl_805810E0 g game gun camera
805810EC s_bikeAnchor lbl_805810EC g game bike anchor
805810F8 s_bikeSize lbl_805810F8 g game bike size
80581104 s_bikeCamera lbl_80581104 g game bike camera
80581110 s_unusedBss lbl_80581110 f:src/Game/TVehicleCarMove.cpp game unused bss
80581394 s_launchers lbl_80581394 g game launchers
805813D0 s_song lbl_805813D0 g game song
80581430 s_partition lbl_80581430 g game partition
80583918 s_stageTitleRecord lbl_80583918 g game stage title record
80583924 s_lightColliStateRecord lbl_80583924 g game light colli state record
80583930 s_elecPanelTablesRecord lbl_80583930 g game elec panel tables record
8058393C s_csdCacheRecord lbl_8058393C g game csd cache record
80583948 s_phaseManagerRecord lbl_80583948 g game phase manager record
80583954 s_manager801E5D48Record lbl_80583954 g game manager 801 e 5 d 48 record
80583960 s_pairRecord lbl_80583960 g game pair record
8058396C s_stageTitle lbl_8058396C g game stage title
805839C8 s_lightColliState lbl_805839C8 g game light colli state
80583A08 s_object801E64A8 lbl_80583A08 g game object 801 e 64 a 8
80583A14 s_object801E6488 lbl_80583A14 g game object 801 e 6488
80583A44 s_elecPanelTables lbl_80583A44 g game elec panel tables
80583A74 s_object801E606C lbl_80583A74 g game object 801 e 606 c
80583A80 s_buildDate lbl_80583A80 g game build date
80583AC0 s_csdCache lbl_80583AC0 g game csd cache
80583ACC s_phaseManager lbl_80583ACC g game phase manager
80583ADC s_manager801E5D48 lbl_80583ADC g game manager 801 e 5 d 48
80583AE8 s_object801E5C34 lbl_80583AE8 g game object 801 e 5 c 34
80583B88 s_request lbl_80583B88 f:src/Game/ResultTask.cpp game request
80583BA0 s_request lbl_80583BA0 f:src/Game/NpcNameDisplay.cpp game request
80583BB8 s_unused lbl_80583BB8 f:src/Game/BlackBull0210.cpp game unused
80583BE8 s_bodySphere lbl_80583BE8 f:src/Game/BlackBull0210.cpp game body sphere
80583BF8 s_eyeSphere lbl_80583BF8 f:src/Game/BlackBull0210.cpp game eye sphere
80583C08 s_otherSphere lbl_80583C08 f:src/Game/BlackBull0210.cpp game other sphere
80583C18 s_target lbl_80583C18 f:src/Game/BlackBull0210.cpp game target
80583C24 s_focusPoint lbl_80583C24 f:src/Game/BlackBull0210.cpp game focus point
80583C30 s_unused2 lbl_80583C30 f:src/Game/BlackBull0210.cpp game unused 2
80583CC8 s_points lbl_80583CC8 g game points
80583D28 s_flameDirection lbl_80583D28 f:src/Game/GiantLantern.cpp game flame direction
80583D38 s_recoilLimit lbl_80583D38 g game recoil limit
80583D48 s_unused lbl_80583D48 f:src/Game/BlackBull0412.cpp game unused
80583D78 s_bodySphere lbl_80583D78 f:src/Game/BlackBull0412.cpp game body sphere
80583D88 s_eyeSphere lbl_80583D88 f:src/Game/BlackBull0412.cpp game eye sphere
80583D98 s_otherSphere lbl_80583D98 f:src/Game/BlackBull0412.cpp game other sphere
80583DA8 s_target lbl_80583DA8 f:src/Game/BlackBull0412.cpp game target
80583DB4 s_unused2 lbl_80583DB4 f:src/Game/BlackBull0412.cpp game unused 2
80583E48 s_effectDirection lbl_80583E48 f:src/Game/GravityChangeSwitch.cpp game effect direction
80583E58 s_effectDirection lbl_80583E58 f:src/Game/GravityChangeZone.cpp game effect direction
80583E68 s_unused lbl_80583E68 f:src/Game/HeavyDog0410.cpp game unused
80583E98 s_bodySphere lbl_80583E98 f:src/Game/HeavyDog0410.cpp game body sphere
80583EA8 s_canopySphere lbl_80583EA8 f:src/Game/HeavyDog0410.cpp game canopy sphere
80583EB8 s_target lbl_80583EB8 f:src/Game/HeavyDog0410.cpp game target
80583EC4 s_focusPoint lbl_80583EC4 f:src/Game/HeavyDog0410.cpp game focus point
80583ED0 s_unused2 lbl_80583ED0 f:src/Game/HeavyDog0410.cpp game unused 2
80583F68 s_unused lbl_80583F68 f:src/Game/HeavyDog0510.cpp game unused
80583F98 s_bodySphere lbl_80583F98 f:src/Game/HeavyDog0510.cpp game body sphere
80583FA8 s_canopySphere lbl_80583FA8 f:src/Game/HeavyDog0510.cpp game canopy sphere
80583FB8 s_target lbl_80583FB8 f:src/Game/HeavyDog0510.cpp game target
80583FC4 s_unused2 lbl_80583FC4 f:src/Game/HeavyDog0510.cpp game unused 2
80584058 s_pivot lbl_80584058 g game pivot
80584078 s_path lbl_80584078 f:src/Game/StageTriggerEventTask.cpp game path
805840B8 s_effectDirection lbl_805840B8 f:src/Game/ArkLaser.cpp game effect direction
80584104 s_viewports lbl_80584104 g game viewports
805841F4 s_unusedBss lbl_805841F4 f:src/Game/ScreenViewport.cpp game unused bss
80584268 s_noAcceleration lbl_80584268 f:src/Game/ThrowContainer.cpp game no acceleration
80584288 s_corners lbl_80584288 f:src/Game/BlackDoomCtrlUnit.cpp game corners
805842B8 s_sphere lbl_805842B8 g game sphere
805842C8 s_target lbl_805842C8 f:src/Game/BlackDoom.cpp game target
805843B8 s_iconTextures lbl_805843B8 g game icon textures
805844C0 s_data lbl_805844C0 f:src/Game/AdvOption.cpp game data
80584590 s_rotation lbl_80584590 g game rotation
805845A0 s_unused lbl_805845A0 f:src/Game/DebugMissionClearCollision.cpp game unused
805845AC s_line0 lbl_805845AC g game line 0
805845C4 s_line1 lbl_805845C4 g game line 1
805845DC s_line2 lbl_805845DC g game line 2
805845F4 s_line3 lbl_805845F4 g game line 3
8058460C s_unusedBss lbl_8058460C f:src/Game/DebugMissionClearCollision.cpp game unused bss
80584974 s_newOpaque lbl_80584974 g game new opaque
8058498C s_newTranslucent lbl_8058498C g game new translucent
805849A4 s_newLayer2 lbl_805849A4 g game new layer 2
805849BC s_keptOpaque lbl_805849BC g game kept opaque
805849D4 s_keptTranslucent lbl_805849D4 g game kept translucent
805849EC s_keptLayer2 lbl_805849EC g game kept layer 2
80584A04 s_onceOpaque lbl_80584A04 g game once opaque
80584A1C s_onceTranslucent lbl_80584A1C g game once translucent
80584A34 s_onceLayer2 lbl_80584A34 g game once layer 2
80584A40 s_unusedBss lbl_80584A40 f:src/Game/DebugDisp.cpp game unused bss
80584B18 s_bodySphere lbl_80584B18 f:src/Game/EggMeca511.cpp game body sphere
80584B28 s_target lbl_80584B28 f:src/Game/EggMeca511.cpp game target
80584B38 s_bodySphere lbl_80584B38 f:src/Game/EggMeca411.cpp game body sphere
80584B48 s_target lbl_80584B48 f:src/Game/EggMeca411.cpp game target
80584B58 s_bodySphere lbl_80584B58 f:src/Game/EggMeca310.cpp game body sphere
80584B68 s_target lbl_80584B68 f:src/Game/EggMeca310.cpp game target
80584B78 s_unused lbl_80584B78 f:src/Game/Helicopter.cpp game unused
80584B84 s_frontSkid lbl_80584B84 g game front skid
80584B90 s_backSkid lbl_80584B90 g game back skid
80584B9C s_frontSegment lbl_80584B9C g game front segment
80584BB4 s_backSegment lbl_80584BB4 g game back segment
80584BCC s_unusedBss lbl_80584BCC f:src/Game/Helicopter.cpp game unused bss
80584CE0 s_switchStates lbl_80584CE0 g game switch states
80584D10 s_unused lbl_80584D10 f:src/Game/DevilDoom.cpp game unused
80584D40 s_smallSphere lbl_80584D40 g game small sphere
80584D50 s_largeSphere lbl_80584D50 g game large sphere
80584D60 s_target lbl_80584D60 f:src/Game/DevilDoom.cpp game target
80584D6C s_unused2 lbl_80584D6C f:src/Game/DevilDoom.cpp game unused 2
80584E00 s_eventPosition lbl_80584E00 g game event position
80584E0C s_eventRotation lbl_80584E0C g game event rotation
80584EF4 s_awayOffset lbl_80584EF4 g game away offset
80584F38 s_muzzle lbl_80584F38 g game muzzle
80584F44 s_eye lbl_80584F44 g game eye
80584F5C s_entries lbl_80584F5C g game entries
805857B8 s_noAcceleration lbl_805857B8 f:src/Game/ThrowVacuumBomb.cpp game no acceleration
805857C8 s_textures lbl_805857C8 g game textures
805857F0 s_vertices lbl_805857F0 g game vertices
80585850 s_mouseRecord lbl_80585850 g game mouse record
8058585C s_mouseObject lbl_8058585C g game mouse object
80585898 s_request lbl_80585898 f:src/Game/CsdOneShot.cpp game request
805858B0 s_defaultsSet lbl_805858B0 g game defaults set
805858F0 s_cachedIndex lbl_805858F0 g game cached index
805858F4 s_cachedAttribute lbl_805858F4 g game cached attribute
805858F8 s_cachedMask lbl_805858F8 g game cached mask
805858FC s_allAttributes lbl_805858FC g game all attributes
80585958 s_stack lbl_80585958 g game stack
8058595C s_identity lbl_8058595C g game identity
80585988 s_allocator lbl_80585988 g game allocator
80585990 s_matrixPool lbl_80585990 g game matrix pool
80585994 s_matrixPoolSize lbl_80585994 g game matrix pool size
80585998 s_matrixPoolUsed lbl_80585998 g game matrix pool used
805859E0 g_chunkInfo lbl_805859E0 g game chunk info
805859E4 g_chunkTexList lbl_805859E4 g game chunk tex list
805859E8 g_chunkObject lbl_805859E8 g game chunk object
805859EC g_chunkMotion lbl_805859EC g game chunk motion
805859F0 g_chunkMM lbl_805859F0 g game chunk mm
805859F4 g_chunkMC lbl_805859F4 g game chunk mc
805859F8 g_chunkML lbl_805859F8 g game chunk ml
805859FC g_chunkMA lbl_805859FC g game chunk ma
80585A00 g_chunkLI lbl_80585A00 g game chunk li
80585A04 g_chunkCA lbl_80585A04 g game chunk ca
80585A08 g_chunkMT lbl_80585A08 g game chunk mt
80585A0C g_chunkNN lbl_80585A0C g game chunk nn
80585A10 g_chunkOffsets lbl_80585A10 g game chunk offsets
80585A14 g_chunkEnd lbl_80585A14 g game chunk end
80585A18 s_platform lbl_80585A18 g game platform
80585A20 s_factories lbl_80585A20 g game factories
80585B50 s_freeTag lbl_80585B50 g game free tag
805B3608 adxf_init_cnt lbl_805B3608 g cri adxf init cnt
805B360C adxf_ld_stat lbl_805B360C g cri adxf ld stat
805B3610 adxf_ld_ptid lbl_805B3610 g cri adxf ld ptid
805B3614 adxf_ld_hn lbl_805B3614 g cri adxf ld hn
805B3618 adxf_ld_idx lbl_805B3618 g cri adxf ld idx
805B361C adxf_trc_idx lbl_805B361C g cri adxf trc idx
805B3620 adxf_trc_cnt lbl_805B3620 g cri adxf trc cnt
805B3640 adxf_trc lbl_805B3640 g cri adxf trc
805B3740 adxf_dcinv lbl_805B3740 g cri adxf dcinv
805B3744 adxf_ptinfo lbl_805B3744 g cri adxf ptinfo
805B3B44 adxf_hn lbl_805B3B44 g cri adxf hn
805B3F84 adxf_build_ptr lbl_805B3F84 g cri adxf build ptr
805B3F88 adxf_ld_tmpbuf lbl_805B3F88 g cri adxf ld tmpbuf
805B3F8C adxf_ld_tbsize lbl_805B3F8C g cri adxf ld tbsize
805B3F90 adxf_ldbuf lbl_805B3F90 g cri adxf ldbuf
805B6018 cvfs_curvol lbl_805B6018 g cri cvfs curvol
805B601C cvfs_vol lbl_805B601C g cri cvfs vol
805B6354 cvfs_hn lbl_805B6354 g cri cvfs hn
805B6494 cvfs_x484 lbl_805B6494 g cri cvfs x 484
805C00F8 mfci_err_func lbl_805C00F8 g cri mfci err func
805C00FC mfci_err_obj lbl_805C00FC g cri mfci err obj
805C0AF0 cri_nval lbl_805C0AF0 g cri cri nval
805C0AF4 cri_val lbl_805C0AF4 g cri cri val
805C0AF8 gcci_stat lbl_805C0AF8 g cri gcci stat
805C0B04 gcci_err_obj lbl_805C0B04 g cri gcci err obj
805C0B08 gcci_err_func lbl_805C0B08 g cri gcci err func
805C0B0C gcci_hn lbl_805C0B0C g cri gcci hn
805C1AAC gcci_build_ptr lbl_805C1AAC g cri gcci build ptr
805C1AB0 gcci_root lbl_805C1AB0 g cri gcci root
805C1BB0 axrna_err_func lbl_805C1BB0 g cri axrna err func
805C1BB4 axrna_err_obj lbl_805C1BB4 g cri axrna err obj
805C1BB8 axrna_err_msg lbl_805C1BB8 g cri axrna err msg
805C1CB8 axrna_init_cnt lbl_805C1CB8 g cri axrna init cnt
805C1CBC axrna_zero lbl_805C1CBC g cri axrna zero
805C1CC0 axrna_out_mode lbl_805C1CC0 g cri axrna out mode
805C1CC4 axrna_unused lbl_805C1CC4 g cri axrna unused
805C1CC8 axrna_log_idx lbl_805C1CC8 g cri axrna log idx
805C1CCC axrna_log lbl_805C1CCC g cri axrna log
805C1D4C axrna_zero_area lbl_805C1D4C g cri axrna zero area
805C2D8C axrna_hn lbl_805C2D8C g cri axrna hn
805C3C50 axrna_res_cnt lbl_805C3C50 g cri axrna res cnt
805C3C54 axrna_res_ext lbl_805C3C54 g cri axrna res ext
805C3C58 axrna_res_num lbl_805C3C58 g cri axrna res num
805C3C5C axrna_res_size lbl_805C3C5C g cri axrna res size
805C3C60 axrna_res_aram lbl_805C3C60 g cri axrna res aram
805C3C64 axrna_res lbl_805C3C64 g cri axrna res
805C3DE8 sud_init_count lbl_805C3DE8 g cri sud init count
805C3DEC sud_version lbl_805C3DEC g cri sud version
805C3DF0 sfx_init_count lbl_805C3DF0 g cri sfx init count
805C3DF4 sfx_state lbl_805C3DF4 g cri sfx state
805C3DF8 sfx_pool lbl_805C3DF8 g cri sfx pool
805C42E0 sfx_version lbl_805C42E0 g cri sfx version
805C42E8 sfxa_pool lbl_805C42E8 g cri sfxa pool
805C4410 sfxz_pool lbl_805C4410 g cri sfxz pool
805C8C98 mps_cur lbl_805C8C98 g cri mps cur
805C8C9C mps_version lbl_805C8C9C g cri mps version
805C8CA0 mps_work lbl_805C8CA0 g cri mps work
805DD808 mwsfcre_nUsrBuf lbl_805DD808 g cri mwsfcre n usr buf
805DD80C mwsfcre_usrBufSize lbl_805DD80C g cri mwsfcre usr buf size
805DD810 mwsfcre_usrBuf lbl_805DD810 g cri mwsfcre usr buf
805DD850 mwsfcre_wk48 lbl_805DD850 g cri mwsfcre wk 48
805DD854 mwsfcre_wk4C lbl_805DD854 g cri mwsfcre wk 4 c
805DD858 mwsfcre_wk50 lbl_805DD858 g cri mwsfcre wk 50
805DD85C mwsfcre_wk54 lbl_805DD85C g cri mwsfcre wk 54
805DD860 mwsfcre_wk58 lbl_805DD860 g cri mwsfcre wk 58
805DD864 mwsfcre_wk5C lbl_805DD864 g cri mwsfcre wk 5 c
805DD868 mwsfcre_wk60 lbl_805DD868 g cri mwsfcre wk 60
805DD86C mwsfcre_wk64 lbl_805DD86C g cri mwsfcre wk 64
805DD870 mwsfcre_mpvWk lbl_805DD870 g cri mwsfcre mpv wk
805DD874 mwsfcre_wk6C lbl_805DD874 g cri mwsfcre wk 6 c
805DD878 mwsfd_init_cnt lbl_805DD878 g cri mwsfd init cnt
805DD880 mwsfd_err_sfd lbl_805DD880 g cri mwsfd err sfd
805DD884 mwsfd_err_ply lbl_805DD884 g cri mwsfd err ply
805DD888 mwsfd_err_msg lbl_805DD888 g cri mwsfd err msg
805DD988 mwsfd_err_n lbl_805DD988 g cri mwsfd err n
805DD98C mwsfd_err_code lbl_805DD98C g cri mwsfd err code
805DD9CC mwsfd_work lbl_805DD9CC g cri mwsfd work
805DEF78 mwsfd_version lbl_805DEF78 g cri mwsfd version
805DEFA0 cft_coef lbl_805DEFA0 g cri cft coef
805E03C0 cft_x lbl_805E03C0 g cri cft x
805E03E4 cft_inv lbl_805E03E4 g cri cft inv
805E0408 cft_tbl2 lbl_805E0408 g cri cft tbl 2
805E040C cft_tbl1 lbl_805E040C g cri cft tbl 1
805E0410 cft_tbl0 lbl_805E0410 g cri cft tbl 0
805E0414 cft_ramp2 lbl_805E0414 g cri cft ramp 2
805E0514 cft_ramp1 lbl_805E0514 g cri cft ramp 1
805E0614 cft_ramp0 lbl_805E0614 g cri cft ramp 0
805E0714 cft_y lbl_805E0714 g cri cft y
805E0718 cft_build_ptr lbl_805E0718 g cri cft build ptr
805E1508 s_system lbl_805E1508 g game system
805E36A0 s_hitTable lbl_805E36A0 f:src/Game/RangeBox.cpp game hit table
805E36F0 s_hitTable lbl_805E36F0 f:src/Game/RangeSphere.cpp game hit table
805E38B8 s_rwLightTypes lbl_805E38B8 g game rw light types
805E38C8 s_char lbl_805E38C8 g game char
805E39C0 s_defaultVideoMode lbl_805E39C0 g game default video mode
805E39E8 s_step lbl_805E39E8 g game step
805E3A60 s_turnRate lbl_805E3A60 f:src/Game/BulletHoming.cpp game turn rate
805E3A64 s_playerTurnRate lbl_805E3A64 g game player turn rate
805E3A68 s_playerTurnAccel lbl_805E3A68 g game player turn accel
805E3A6C s_fastTurnRate lbl_805E3A6C g game fast turn rate
805E3A70 s_fastTurnAccel lbl_805E3A70 g game fast turn accel
805E3D18 s_reloadTime lbl_805E3D18 g game reload time
805E3D1C s_name4 lbl_805E3D1C g game name 4
805E3D20 s_ammo4 lbl_805E3D20 g game ammo 4
805E3D24 s_name8 lbl_805E3D24 g game name 8
805E3D28 s_ammo8 lbl_805E3D28 g game ammo 8
805E3D50 s_nameSurvivalKnife lbl_805E3D50 g game name survival knife
805E3D54 s_nameEggSpear lbl_805E3D54 g game name egg spear
805E3D58 s_nameStick0100 lbl_805E3D58 g game name stick 0100
805E3D5C s_nameStick0200 lbl_805E3D5C g game name stick 0200
805E3D60 s_nameStick0201 lbl_805E3D60 g game name stick 0201
805E3D64 s_nameStick0202 lbl_805E3D64 g game name stick 0202
805E3D68 s_nameStick0301 lbl_805E3D68 g game name stick 0301
805E3D6C s_nameStick0302 lbl_805E3D6C g game name stick 0302
805E3D70 s_nameStick0400 lbl_805E3D70 g game name stick 0400
805E3D74 s_nameStick0401 lbl_805E3D74 g game name stick 0401
805E3D78 s_nameStick0402 lbl_805E3D78 g game name stick 0402
805E3D7C s_nameStick0403 lbl_805E3D7C g game name stick 0403
805E3D80 s_nameStick0404 lbl_805E3D80 g game name stick 0404
805E3D84 s_nameStick0501 lbl_805E3D84 g game name stick 0501
805E3D88 s_nameStick0502 lbl_805E3D88 g game name stick 0502
805E3D8C s_nameStick0503 lbl_805E3D8C g game name stick 0503
805E3D90 s_nameStick0504 lbl_805E3D90 g game name stick 0504
805E3D94 s_nameStick0600 lbl_805E3D94 g game name stick 0600
805E3D98 s_nameStick0601 lbl_805E3D98 g game name stick 0601
805E3D9C s_nameStick0602 lbl_805E3D9C g game name stick 0602
805E3DA0 s_nameStick0603 lbl_805E3DA0 g game name stick 0603
805E3DA4 s_nameStick0604 lbl_805E3DA4 g game name stick 0604
805E3DA8 s_nameStick0700 lbl_805E3DA8 g game name stick 0700
805E3EEC s_clampLow lbl_805E3EEC g game clamp low
805E3EF0 s_clampHigh lbl_805E3EF0 g game clamp high
805E4264 s_maxRatio lbl_805E4264 g game max ratio
805E43C4 s_maxStep lbl_805E43C4 g game max step
805E4484 s_maxRollSpeed lbl_805E4484 g game max roll speed
805E4580 s_dragAcross lbl_805E4580 g game drag across
805E4584 s_dragAlong lbl_805E4584 g game drag along
805E4588 s_dragFrozen lbl_805E4588 g game drag frozen
805E458C s_dragState2 lbl_805E458C g game drag state 2
805E4590 s_dragState7 lbl_805E4590 g game drag state 7
805E4594 s_maxSlope lbl_805E4594 g game max slope
805E4598 s_minTurnSpeed lbl_805E4598 g game min turn speed
805E459C s_maxTilt lbl_805E459C g game max tilt
805E4960 sMaxIdleTime lbl_805E4960 g game s max idle time
805E4988 sBlendMin lbl_805E4988 g game s blend min
805E498C sBlendMax lbl_805E498C g game s blend max
805E4990 sAlphaMin lbl_805E4990 g game s alpha min
805E4994 sAlphaMax lbl_805E4994 g game s alpha max
805E4BE8 s_smallScale lbl_805E4BE8 g game small scale
805E4BEC s_players lbl_805E4BEC g game players
805E5058 s_debrisFiles lbl_805E5058 f:src/Game/StoneStatue.cpp game debris files
805E61B4 s_crackSuffix lbl_805E61B4 g game crack suffix
805E625C s_clumpFile lbl_805E625C g game clump file
805E6260 s_animFile lbl_805E6260 g game anim file
805E6368 s_renderName lbl_805E6368 g game render name
805E63AC s_vineName lbl_805E63AC g game vine name
805E63B0 s_seedName lbl_805E63B0 g game seed name
805E640C s_typeLabels lbl_805E640C f:src/Game/ElecBar.cpp game type labels
805E6494 s_typeLabels lbl_805E6494 f:src/Game/ElecSearchLight.cpp game type labels
805E83D4 s_walkerName lbl_805E83D4 g game walker name
805E83E0 s_cannonName lbl_805E83E0 g game cannon name
805E84D8 s_warnTime lbl_805E84D8 g game warn time
805E84DC s_deleteTime lbl_805E84DC g game delete time
805E84E8 s_noLife lbl_805E84E8 g game no life
805E8528 s_follow lbl_805E8528 g game follow
805E8578 s_bounceScale lbl_805E8578 g game bounce scale
805E857C s_bounceLimit lbl_805E857C g game bounce limit
805E8580 s_springDamp lbl_805E8580 g game spring damp
805E8584 s_springPull lbl_805E8584 g game spring pull
805E8588 s_bounceTime lbl_805E8588 g game bounce time
805E858C s_slowSpeed lbl_805E858C f:src/Game/TVehicleCarMove.cpp game slow speed
805E8590 s_stuckTime lbl_805E8590 g game stuck time
805E8594 s_radiusMargin lbl_805E8594 g game radius margin
805E8598 s_pushScale lbl_805E8598 g game push scale
805E859C s_steerRate lbl_805E859C g game steer rate
805E85A0 s_accelRiseRate lbl_805E85A0 g game accel rise rate
805E85A4 s_accelFallRate lbl_805E85A4 g game accel fall rate
805E85A8 s_boostRiseRate lbl_805E85A8 g game boost rise rate
805E85AC s_boostFallRate lbl_805E85AC g game boost fall rate
805E85B0 s_brakeRiseRate lbl_805E85B0 g game brake rise rate
805E85B4 s_brakeFallRate lbl_805E85B4 g game brake fall rate
805E8B10 s_bgm lbl_805E8B10 g game bgm
805E8B18 s_bgmWork lbl_805E8B18 g game bgm work
805E8B20 s_serif lbl_805E8B20 g game serif
805E8B28 s_serifWork lbl_805E8B28 g game serif work
805E8B30 s_voiceSet lbl_805E8B30 g game voice set
805E8B34 s_voiceFileJ lbl_805E8B34 g game voice file j
805E8B38 s_voiceFileE lbl_805E8B38 g game voice file e
805E8D1C s_firstChoice lbl_805E8D1C g game first choice
805E8D20 s_lastChoice lbl_805E8D20 g game last choice
805E9298 s_fullTurnSpeed lbl_805E9298 g game full turn speed
805E9A28 s_debris lbl_805E9A28 g game debris
805E9B08 s_pathFile lbl_805E9B08 g game path file
805E9D18 s_focus lbl_805E9D18 f:src/Game/BlackBull0210.cpp game focus
805EA290 s_focus lbl_805EA290 f:src/Game/HeavyDog0410.cpp game focus
805EA420 s_progressMin lbl_805EA420 f:src/Game/VacuumContainer.cpp game progress min
805EA424 s_progressMax lbl_805EA424 f:src/Game/VacuumContainer.cpp game progress max
805EA498 s_typeLabels lbl_805EA498 f:src/Game/BaseDoor.cpp game type labels
805EAA38 s_wormName lbl_805EAA38 g game worm name
805EAA3C s_wormAmmo lbl_805EAA3C g game worm ammo
805EAA40 s_wideName lbl_805EAA40 g game wide name
805EAA44 s_wideAmmo lbl_805EAA44 g game wide ammo
805EAA48 s_bigName lbl_805EAA48 g game big name
805EAA4C s_bigAmmo lbl_805EAA4C g game big ammo
805EAA68 s_name01 lbl_805EAA68 f:src/Game/WeaponSpecialHealCannon.cpp game name 01
805EAA6C s_name02 lbl_805EAA6C f:src/Game/WeaponSpecialHealCannon.cpp game name 02
805EAA88 s_name01 lbl_805EAA88 f:src/Game/WeaponSpecialKatana.cpp game name 01
805EAA8C s_name02 lbl_805EAA8C f:src/Game/WeaponSpecialKatana.cpp game name 02
805EAAA8 s_name01 lbl_805EAAA8 f:src/Game/WeaponSpecialOmochaoGun.cpp game name 01
805EAAAC s_name02 lbl_805EAAAC f:src/Game/WeaponSpecialOmochaoGun.cpp game name 02
805EAAD0 s_fireInterval lbl_805EAAD0 g game fire interval
805EAAD4 s_name01 lbl_805EAAD4 f:src/Game/WeaponSpecialSatelliteLaser.cpp game name 01
805EAAD8 s_name02 lbl_805EAAD8 f:src/Game/WeaponSpecialSatelliteLaser.cpp game name 02
805EAB28 s_name01 lbl_805EAB28 f:src/Game/WeaponSpecialVacuumEgg.cpp game name 01
805EAB2C s_name02 lbl_805EAB2C f:src/Game/WeaponSpecialVacuumEgg.cpp game name 02
805EAC98 s_minAlpha lbl_805EAC98 g game min alpha
805EAFE8 s_type lbl_805EAFE8 f:src/Game/EggPierrot.cpp game type
805EB160 s_levelMax lbl_805EB160 g game level max
805EB164 s_levelMin lbl_805EB164 g game level min
805EB800 s_rest lbl_805EB800 g game rest
805EB980 s_modelFile lbl_805EB980 g game model file
805EBDB8 s_models lbl_805EBDB8 f:src/Game/GiMissionTarget.cpp game models
805EBE98 s_csdFile lbl_805EBE98 f:src/Game/AdvOption.cpp game csd file
805EBEC8 s_csdFile lbl_805EBEC8 f:src/Game/AdvStoryLibrary.cpp game csd file
805EBECC s_disabledColor lbl_805EBECC g game disabled color
805EBED8 s_lineColor lbl_805EBED8 g game line color
805EBEDC s_stageColor lbl_805EBEDC g game stage color
805EBEE0 s_endingColor lbl_805EBEE0 g game ending color
805EBEE4 s_routeColor lbl_805EBEE4 g game route color
805EBEE8 s_lastLineColor lbl_805EBEE8 g game last line color
805EBEEC s_clearedColor lbl_805EBEEC g game cleared color
805EBEF0 s_keyColor lbl_805EBEF0 g game key color
805EBEF4 s_firstLeft lbl_805EBEF4 g game first left
805EBEF8 s_firstRight lbl_805EBEF8 g game first right
805EBEFC s_lastLeft lbl_805EBEFC g game last left
805EBF00 s_lastRight lbl_805EBF00 g game last right
805EBF04 s_middleLeft lbl_805EBF04 g game middle left
805EBF08 s_middleRight lbl_805EBF08 g game middle right
805EBF0C s_onlyLeft lbl_805EBF0C g game only left
805EBF10 s_onlyRight lbl_805EBF10 g game only right
805EBF2C s_hardItems lbl_805EBF2C g game hard items
805EBF48 s_clearColor lbl_805EBF48 g game clear color
805EBF84 s_select2pOff lbl_805EBF84 g game select 2p off
805EBF88 s_select2pShadowOff lbl_805EBF88 g game select 2p shadow off
805EBF8C s_chosen1pOff lbl_805EBF8C g game chosen 1p off
805EBF90 s_chosen2pOn lbl_805EBF90 g game chosen 2p on
805EBF94 s_chosen1pShadowOff lbl_805EBF94 g game chosen 1p shadow off
805EBF98 s_chosen2pShadowOn lbl_805EBF98 g game chosen 2p shadow on
805EBF9C s_cancel1pOn lbl_805EBF9C g game cancel 1p on
805EBFA0 s_cancel2pOff lbl_805EBFA0 g game cancel 2p off
805EBFA4 s_cancel1pShadowOn lbl_805EBFA4 g game cancel 1p shadow on
805EBFA8 s_cancel2pShadowOff lbl_805EBFA8 g game cancel 2p shadow off
805EBFAC s_done1pOn lbl_805EBFAC g game done 1p on
805EBFB0 s_done2pOn lbl_805EBFB0 g game done 2p on
805EBFB4 s_done1pShadowOn lbl_805EBFB4 g game done 1p shadow on
805EBFB8 s_done2pShadowOn lbl_805EBFB8 g game done 2p shadow on
805EBFBC s_arena1MatchOn lbl_805EBFBC g game arena 1 match on
805EBFC0 s_arena3MatchOn lbl_805EBFC0 g game arena 3 match on
805EBFC4 s_shadowNames lbl_805EBFC4 g game shadow names
805EBFCC s_cursorNames lbl_805EBFCC g game cursor names
805EBFD4 s_matchShown lbl_805EBFD4 g game match shown
805EBFD8 s_matchHidden lbl_805EBFD8 g game match hidden
805EBFDC s_arenaHidden lbl_805EBFDC g game arena hidden
805EBFE0 s_arenaShown lbl_805EBFE0 g game arena shown
805EC000 s_bossColor lbl_805EC000 g game boss color
805EC004 s_linesColor lbl_805EC004 g game lines color
805EC170 s_next lbl_805EC170 g game next
805EC5C0 s_prefix lbl_805EC5C0 g game prefix
805EC644 s_yesChosen lbl_805EC644 g game yes chosen
805EC648 s_noOther lbl_805EC648 g game no other
805EC64C s_yesOther lbl_805EC64C g game yes other
805EC650 s_noChosen lbl_805EC650 g game no chosen
805EC654 s_noShown lbl_805EC654 g game no shown
805EC658 s_yesShown lbl_805EC658 g game yes shown
805EC6E0 s_textColor lbl_805EC6E0 g game text color
805EC6E4 s_choiceColor lbl_805EC6E4 g game choice color
805EC6E8 s_selectedColor lbl_805EC6E8 g game selected color
805EC6EC s_dimColor lbl_805EC6EC g game dim color
805EC6F0 s_windowColor lbl_805EC6F0 g game window color
805EC6F8 s_shadeColor lbl_805EC6F8 g game shade color
805EC6FC s_lightColor lbl_805EC6FC g game light color
805ECA68 s_maxLevel lbl_805ECA68 g game max level
805ED090 s_results lbl_805ED090 g game results
805ED0F8 s_expressName lbl_805ED0F8 g game express name
805ED0FC s_localName lbl_805ED0FC g game local name
805ED330 s_heightMin lbl_805ED330 g game height min
805ED334 s_heightMax lbl_805ED334 g game height max
805ED4B0 s_boxScene lbl_805ED4B0 g game box scene
805ED4B4 s_iconScene lbl_805ED4B4 g game icon scene
805ED4B8 s_shadowScene lbl_805ED4B8 g game shadow scene
805ED6CC s_ratioLow lbl_805ED6CC g game ratio low
805ED6D0 s_ratioHigh lbl_805ED6D0 g game ratio high
805ED6D4 s_tLow lbl_805ED6D4 g game t low
805ED6D8 s_tHigh lbl_805ED6D8 g game t high
805ED6DC s_volumeLow lbl_805ED6DC g game volume low
805ED6E0 s_volumeHigh lbl_805ED6E0 g game volume high
805ED798 s_progressMin lbl_805ED798 f:src/Game/VacuumBomb.cpp game progress min
805ED79C s_progressMax lbl_805ED79C f:src/Game/VacuumBomb.cpp game progress max
805ED7F8 s_csdFile lbl_805ED7F8 f:src/Game/AdvSynopsis.cpp game csd file
805ED840 s_txdName lbl_805ED840 g game txd name
805EDA68 s_motion lbl_805EDA68 g game motion
805EDD38 s_maxPads lbl_805EDD38 g game max pads
805EDF90 s_padManagerInitialized lbl_805EDF90 g game pad manager initialized
805EDFB0 s_screenGuard lbl_805EDFB0 g game screen guard
805EDFE0 s_taskRegistryInitialized lbl_805EDFE0 g game task registry initialized
805EDFE4 s_texDictManager lbl_805EDFE4 g game tex dict manager
805EDFE5 s_clumpManagerInitialized lbl_805EDFE5 g game clump manager initialized
805EDFE6 s_adbManagerInitialized lbl_805EDFE6 g game adb manager initialized
805EDFE8 s_clumpManagerInstance lbl_805EDFE8 g game clump manager instance
805EDFEC s_adbManagerInstance lbl_805EDFEC g game adb manager instance
805EDFF0 s_taskRegistryInstance lbl_805EDFF0 g game task registry instance
805EDFF4 s_texDictManagerInstance lbl_805EDFF4 g game tex dict manager instance
805EE000 s_largeBounds lbl_805EE000 g game large bounds
805EE008 g_pathManager lbl_805EE008 g game path manager
805EE0A8 s_raster lbl_805EE0A8 f:src/Game/TMovieManager.cpp game raster
805EE0B4 s_movieType lbl_805EE0B4 g game movie type
805EE0B8 s_initialized lbl_805EE0B8 f:src/Game/TMovieManager.cpp game initialized
805EE0BC s_pal lbl_805EE0BC g game pal
805EE0C0 s_volume lbl_805EE0C0 g game volume
805EE0C4 s_keepWork lbl_805EE0C4 g game keep work
805EE12C s_fader lbl_805EE12C g game fader
805EE13C s_paused lbl_805EE13C g game paused
805EE158 s_screenPosition lbl_805EE158 g game screen position
805EE160 s_screenSize lbl_805EE160 f:src/Game/ScreenRect.cpp game screen size
805EE184 s_srcBlend lbl_805EE184 g game src blend
805EE188 s_destBlend lbl_805EE188 g game dest blend
805EE18C s_vertexAlpha lbl_805EE18C g game vertex alpha
805EE1A0 s_busy lbl_805EE1A0 g game busy
805EE1AC s_position lbl_805EE1AC g game position
805EE1BC s_colors lbl_805EE1BC f:src/Game/UnkGlobals_8004DEDC.cpp game colors
805EE1E8 s_paramCount lbl_805EE1E8 g game param count
805EE1F0 s_heap lbl_805EE1F0 g game heap
805EE224 s_slowSpeed lbl_805EE224 f:src/Game/BulletCannon.cpp game slow speed
805EE228 s_gravity lbl_805EE228 f:src/Game/BulletCannon.cpp game gravity
805EE258 s_slowSpeed lbl_805EE258 f:src/Game/BulletGun.cpp game slow speed
805EE270 s_turnAccel lbl_805EE270 g game turn accel
805EE274 s_playerSpeed lbl_805EE274 g game player speed
805EE2D4 s_segmentLength lbl_805EE2D4 g game segment length
805EE35C s_jumpSpeed lbl_805EE35C g game jump speed
805EE390 s_maxScale lbl_805EE390 g game max scale
805EE3B8 s_airKnockSpeed lbl_805EE3B8 g game air knock speed
805EE3CC s_drop lbl_805EE3CC g game drop
805EE3E8 s_edgeDown lbl_805EE3E8 g game edge down
805EE3EC s_edgeUp lbl_805EE3EC g game edge up
805EE3F8 s_sideReach lbl_805EE3F8 g game side reach
805EE3FC s_aheadReach lbl_805EE3FC g game ahead reach
805EE410 s_stopSpeed lbl_805EE410 g game stop speed
805EE418 s_slideSpeed lbl_805EE418 g game slide speed
805EE468 s_levelUp lbl_805EE468 g game level up
805EE46C s_levelAhead lbl_805EE46C g game level ahead
805EE470 s_uprightUp lbl_805EE470 g game upright up
805EE474 s_uprightAhead lbl_805EE474 g game upright ahead
805EE4A8 s_handsUp lbl_805EE4A8 g game hands up
805EE4AC s_handsBack lbl_805EE4AC g game hands back
805EE4DC s_wallReach lbl_805EE4DC g game wall reach
805EE500 s_shadowScale lbl_805EE500 g game shadow scale
805EE504 s_shadowRange lbl_805EE504 g game shadow range
805EE524 s_skin lbl_805EE524 f:src/Game/PlayerCharaColliImpl.cpp game skin
805EE528 s_standTime lbl_805EE528 g game stand time
805EE544 s_itemIcons lbl_805EE544 g game item icons
805EE548 s_cameras lbl_805EE548 g game cameras
805EE54C s_commands lbl_805EE54C g game commands
805EE59C s_endRange lbl_805EE59C g game end range
805EE5A0 s_startRange lbl_805EE5A0 g game start range
805EE5A4 s_jointRange lbl_805EE5A4 g game joint range
805EE5B8 s_value274 lbl_805EE5B8 f:src/Game/PlayerShadow.cpp game value 274
805EE5E4 s_landHeight lbl_805EE5E4 g game land height
805EE5F8 s_stageTable lbl_805EE5F8 g game stage table
805EE630 s_raster lbl_805EE630 f:src/Game/TGiNumberDisplay.cpp game raster
805EE634 s_texture lbl_805EE634 g game texture
805EE659 s_show lbl_805EE659 g game show
805EE65C s_ratio lbl_805EE65C g game ratio
805EE694 s_pause lbl_805EE694 g game pause
805EE6C8 s_viewMargin lbl_805EE6C8 g game view margin
805EE6D0 s_setManagerInitialized lbl_805EE6D0 g game set manager initialized
805EE6D4 s_setManagerObject lbl_805EE6D4 g game set manager object
805EE6DC s_setManager lbl_805EE6DC g game set manager
805EE6F8 s_switchBank lbl_805EE6F8 g game switch bank
805EE70C s_battleHeight lbl_805EE70C g game battle height
805EE710 s_motherHeight lbl_805EE710 g game mother height
805EE714 s_battleRadius lbl_805EE714 g game battle radius
805EE718 s_motherRadius lbl_805EE718 g game mother radius
805EE71C s_shotOffset lbl_805EE71C g game shot offset
805EE720 s_shotRadius lbl_805EE720 g game shot radius
805EE724 s_shotSpeed lbl_805EE724 g game shot speed
805EE728 s_shotNear lbl_805EE728 g game shot near
805EE72C s_shotRange lbl_805EE72C g game shot range
805EE774 s_soundHeight lbl_805EE774 f:src/Game/PowerDeviceCage.cpp game sound height
805EE778 s_soundRange lbl_805EE778 f:src/Game/PowerDeviceCage.cpp game sound range
805EE79C s_targetHeight lbl_805EE79C f:src/Game/PowerDeviceNaked.cpp game target height
805EE7A0 s_soundHeight lbl_805EE7A0 f:src/Game/PowerDeviceNaked.cpp game sound height
805EE7A4 s_soundRange lbl_805EE7A4 f:src/Game/PowerDeviceNaked.cpp game sound range
805EE7DC s_stoneRadius lbl_805EE7DC g game stone radius
805EE7E0 s_poleHeight lbl_805EE7E0 g game pole height
805EE824 s_rangeOffset lbl_805EE824 g game range offset
805EE858 s_beamTop lbl_805EE858 g game beam top
805EE85C s_pushDistance lbl_805EE85C g game push distance
805EE860 s_beamLength lbl_805EE860 g game beam length
805EE864 s_beamRadius lbl_805EE864 f:src/Game/CityLaser.cpp game beam radius
805EE874 s_maxType lbl_805EE874 g game max type
805EE9CC s_angle lbl_805EE9CC g game angle
805EEB0C s_targetRadius lbl_805EEB0C f:src/Game/Fire.cpp game target radius
805EEC04 s_targetRadius lbl_805EEC04 f:src/Game/PoisonGas.cpp game target radius
805EEC8C s_saveHeight lbl_805EEC8C g game save height
805EECF0 s_openRangeSq lbl_805EECF0 g game open range sq
805EEDC4 s_targetRadius lbl_805EEDC4 f:src/Game/TurnOver.cpp game target radius
805EEDE4 s_returnStep lbl_805EEDE4 g game return step
805EEDE8 s_halfTurn lbl_805EEDE8 f:src/Game/UpDownReel.cpp game half turn
805EEE28 s_cachedTable lbl_805EEE28 g game cached table
805EEE6C s_modelHeight lbl_805EEE6C g game model height
805EEE70 s_colliRadius lbl_805EEE70 g game colli radius
805EEE74 s_soundHeight lbl_805EEE74 f:src/Game/ChaoHolder.cpp game sound height
805EEE78 s_soundRange lbl_805EEE78 f:src/Game/ChaoHolder.cpp game sound range
805EEE7C s_walkSpeed lbl_805EEE7C g game walk speed
805EEF54 s_frontDepth lbl_805EEF54 g game front depth
805EEF58 s_initialLead lbl_805EEF58 g game initial lead
805EEF5C s_leadStep lbl_805EEF5C g game lead step
805EEF60 s_motionSpeed lbl_805EEF60 g game motion speed
805EEFEC s_modelSet lbl_805EEFEC g game model set
805EF054 s_unused lbl_805EF054 f:src/Game/EggBalloon.cpp game unused
805EF064 s_controller lbl_805EF064 f:src/Game/EggBalloon.cpp game controller
805EF094 s_soundSpeed lbl_805EF094 g game sound speed
805EF0BC s_halfTurn lbl_805EF0BC f:src/Game/StretchGrass.cpp game half turn
805EF0C0 s_holder lbl_805EF0C0 f:src/Game/StretchGrass.cpp game holder
805EF14C s_yellow lbl_805EF14C f:src/Game/ElecSearchLight.cpp game yellow
805EF150 s_white lbl_805EF150 f:src/Game/ElecSearchLight.cpp game white
805EF1E0 s_random lbl_805EF1E0 g game random
805EF1E4 s_lifeBase lbl_805EF1E4 g game life base
805EF1E8 s_blinkTime lbl_805EF1E8 g game blink time
805EF1EC s_lifeRandom lbl_805EF1EC g game life random
805EF1F0 s_object0 lbl_805EF1F0 g game object 0
805EF1F4 s_object1 lbl_805EF1F4 g game object 1
805EF1FC s_debrisParams lbl_805EF1FC g game debris params
805EF200 s_foundAtomic lbl_805EF200 g game found atomic
805EF210 s_sharedFlags lbl_805EF210 g game shared flags
805EF238 s_rangeMargin lbl_805EF238 g game range margin
805EF310 s_flag lbl_805EF310 g game flag
805EF318 s_archive lbl_805EF318 g game archive
805EF31C s_pathData lbl_805EF31C g game path data
805EF324 s_path lbl_805EF324 f:src/Game/StageManager.cpp game path
805EF328 s_flagObject lbl_805EF328 g game flag object
805EF32C s_messageDeleter lbl_805EF32C g game message deleter
805EF32D s_vibrationInitialized lbl_805EF32D g game vibration initialized
805EF330 s_fogDeleter lbl_805EF330 g game fog deleter
805EF331 s_objectInitialized lbl_805EF331 g game object initialized
805EF654 s_generators lbl_805EF654 g game generators
805EF658 s_lastFrame lbl_805EF658 g game last frame
805EF6C8 s_hintDistanceSq lbl_805EF6C8 g game hint distance sq
805EF708 s_angle240 lbl_805EF708 g game angle 240
805EF70C s_angle120 lbl_805EF70C g game angle 120
805EF77C s_height lbl_805EF77C f:src/Game/VehicleWalker.cpp game height
805EF780 s_attackRadius lbl_805EF780 f:src/Game/VehicleWalker.cpp game attack radius
805EF7A4 s_hoverHeight lbl_805EF7A4 g game hover height
805EF7A8 s_height lbl_805EF7A8 f:src/Game/VehicleAirSaucer.cpp game height
805EF7AC s_pathRange lbl_805EF7AC g game path range
805EF860 s_skin lbl_805EF860 f:src/Game/TVehicleCarMove.cpp game skin
805EF868 s_skin lbl_805EF868 f:src/Game/VehicleSweep.cpp game skin
805EF87C s_height lbl_805EF87C f:src/Game/CameraModeFixLook2.cpp game height
805EF880 s_unused lbl_805EF880 f:src/Game/CameraModeGeneral.cpp game unused
805EF884 s_lookHeight lbl_805EF884 g game look height
805EF888 s_lowDistance lbl_805EF888 g game low distance
805EF890 s_height lbl_805EF890 f:src/Game/CameraModeGeneral.cpp game height
805EF898 s_maxOffset lbl_805EF898 g game max offset
805EF8A0 s_offsetSpeed lbl_805EF8A0 g game offset speed
805EF8A8 s_offsetMinSpeed lbl_805EF8A8 g game offset min speed
805EF8AC s_offsetMaxSpeed lbl_805EF8AC g game offset max speed
805EF8B0 s_minDistance lbl_805EF8B0 g game min distance
805EF8B4 s_maxDistance lbl_805EF8B4 g game max distance
805EF8B8 s_stickMinDistance lbl_805EF8B8 g game stick min distance
805EF8BC s_stickMaxDistance lbl_805EF8BC g game stick max distance
805EF8C0 s_stickMaxHeight lbl_805EF8C0 g game stick max height
805EF8C4 s_maxHeight lbl_805EF8C4 f:src/Game/CameraModeGeneral.cpp game max height
805EF8C8 s_runMinSpeed lbl_805EF8C8 g game run min speed
805EF8CC s_runMaxSpeed lbl_805EF8CC g game run max speed
805EF8D0 s_runDistanceSpeed lbl_805EF8D0 g game run distance speed
805EF8D4 s_runHeightSpeed lbl_805EF8D4 g game run height speed
805EF8D8 s_stickDistanceSpeed lbl_805EF8D8 g game stick distance speed
805EF8DC s_stickHeightSpeed lbl_805EF8DC g game stick height speed
805EF8E0 s_stickHeightSpeed2 lbl_805EF8E0 g game stick height speed 2
805EF8E4 s_stillSpeed lbl_805EF8E4 g game still speed
805EF8F8 s_lookAhead lbl_805EF8F8 g game look ahead
805EF8FC s_eyeDistance lbl_805EF8FC g game eye distance
805EF900 s_eyeHeight lbl_805EF900 g game eye height
805EF904 s_minSpeed lbl_805EF904 g game min speed
805EF92C s_fadeFar lbl_805EF92C g game fade far
805EF930 s_fadeNear lbl_805EF930 g game fade near
805EF958 s_stageId lbl_805EF958 g game stage id
805EF95C s_playing lbl_805EF95C g game playing
805EF978 s_crossFade lbl_805EF978 g game cross fade
805EFA08 s_object801E68A4 lbl_805EFA08 g game object 801 e 68 a 4
805EFA09 s_stageTitleInitialized lbl_805EFA09 g game stage title initialized
805EFA0A s_lightColliStateInitialized lbl_805EFA0A g game light colli state initialized
805EFA0B s_object801E64A8Initialized lbl_805EFA0B g game object 801 e 64 a 8 initialized
805EFA0C s_elecPanelTablesInitialized lbl_805EFA0C g game elec panel tables initialized
805EFA0D s_resetInitialized lbl_805EFA0D g game reset initialized
805EFA10 s_reset lbl_805EFA10 g game reset
805EFA11 s_object801E606CInitialized lbl_805EFA11 g game object 801 e 606 c initialized
805EFA12 s_buildDateInitialized lbl_805EFA12 g game build date initialized
805EFA13 s_csdCacheInitialized lbl_805EFA13 g game csd cache initialized
805EFA14 s_phaseManagerInitialized lbl_805EFA14 g game phase manager initialized
805EFA15 s_manager801E5D48Initialized lbl_805EFA15 g game manager 801 e 5 d 48 initialized
805EFA16 s_holderInitialized lbl_805EFA16 g game holder initialized
805EFA18 s_holder lbl_805EFA18 f:src/Game/UnkSystemManager_801E2128.cpp game holder
805EFA1C s_bgmPlayerInitialized lbl_805EFA1C g game bgm player initialized
805EFA20 s_bgmPlayer lbl_805EFA20 g game bgm player
805EFA24 s_object801E5C8C lbl_805EFA24 g game object 801 e 5 c 8 c
805EFA2C s_object801E5C34Initialized lbl_805EFA2C g game object 801 e 5 c 34 initialized
805EFA2D s_pairInitialized lbl_805EFA2D g game pair initialized
805EFA30 s_pair lbl_805EFA30 g game pair
805EFA38 s_cardCtrlHolderInitialized lbl_805EFA38 g game card ctrl holder initialized
805EFA3C s_cardCtrlHolder lbl_805EFA3C g game card ctrl holder
805EFA44 s_object801E5C8CInstance lbl_805EFA44 g game object 801 e 5 c 8 c instance
805EFA48 s_bgmPlayerInstance lbl_805EFA48 g game bgm player instance
805EFA4C s_holderInstance lbl_805EFA4C g game holder instance
805EFA50 s_manager801E5D48Instance lbl_805EFA50 g game manager 801 e 5 d 48 instance
805EFA54 s_phaseManagerInstance lbl_805EFA54 g game phase manager instance
805EFA58 s_csdCacheInstance lbl_805EFA58 g game csd cache instance
805EFA5C s_elecPanelTablesInstance lbl_805EFA5C g game elec panel tables instance
805EFC18 s_noEvent lbl_805EFC18 g game no event
805EFC2C s_file lbl_805EFC2C f:src/Game/ScoreData.cpp game file
805EFC30 s_table lbl_805EFC30 f:src/Game/ScoreData.cpp game table
805EFC34 s_rows lbl_805EFC34 g game rows
805EFC38 s_searchRange lbl_805EFC38 g game search range
805EFC3C s_maxTurn lbl_805EFC3C g game max turn
805EFC78 s_gravity lbl_805EFC78 f:src/Game/ThrowBomb.cpp game gravity
805EFCB4 s_bombDeleter lbl_805EFCB4 g game bomb deleter
805EFCB8 s_vacuumDeleter lbl_805EFCB8 g game vacuum deleter
805EFCD0 s_value274 lbl_805EFCD0 f:src/Game/NpcKnuckles.cpp game value 274
805EFCD8 s_value274 lbl_805EFCD8 f:src/Game/NpcSonic.cpp game value 274
805EFCE0 s_value274 lbl_805EFCE0 f:src/Game/NpcEggMonitor.cpp game value 274
805EFCF0 s_value274 lbl_805EFCF0 f:src/Game/NpcDoomsEye.cpp game value 274
805EFCF8 s_value274 lbl_805EFCF8 f:src/Game/NpcMaria.cpp game value 274
805EFD28 s_value274 lbl_805EFD28 f:src/Game/NpcBee.cpp game value 274
805EFDDC s_targetHeight lbl_805EFDDC f:src/Game/DefenseSystem.cpp game target height
805EFDE0 s_soundHeight lbl_805EFDE0 f:src/Game/DefenseSystem.cpp game sound height
805EFDE4 s_soundRange lbl_805EFDE4 f:src/Game/DefenseSystem.cpp game sound range
805EFE1C s_closedWidth lbl_805EFE1C g game closed width
805EFE34 s_sunkDepth lbl_805EFE34 g game sunk depth
805EFE54 s_soundHeight lbl_805EFE54 f:src/Game/MagmaGuard.cpp game sound height
805EFE68 s_depth lbl_805EFE68 g game depth
805EFE74 s_defaultLength lbl_805EFE74 g game default length
805EFE78 s_beamTrim lbl_805EFE78 g game beam trim
805EFE7C s_unused lbl_805EFE7C f:src/Game/SecurityLaser.cpp game unused
805EFE94 s_soundHeight lbl_805EFE94 f:src/Game/SuperComputer.cpp game sound height
805EFE98 s_targetHeight lbl_805EFE98 f:src/Game/SuperComputer.cpp game target height
805EFEB8 s_darkColor lbl_805EFEB8 g game dark color
805EFEBC s_normalColor lbl_805EFEBC g game normal color
805EFEC0 s_heroColor lbl_805EFEC0 g game hero color
805EFEC4 s_soundHeight lbl_805EFEC4 f:src/Game/MissionClearCollision.cpp game sound height
805EFED4 s_soundHeight lbl_805EFED4 f:src/Game/GiantLantern.cpp game sound height
805EFED8 s_soundRange lbl_805EFED8 f:src/Game/GiantLantern.cpp game sound range
805EFEEC s_weaponPull lbl_805EFEEC g game weapon pull
805EFEF0 s_ownerPull lbl_805EFEF0 g game owner pull
805EFF10 s_releaseSpeed lbl_805EFF10 g game release speed
805EFF2C s_homingRange lbl_805EFF2C g game homing range
805EFF4C s_attackRadius lbl_805EFF4C f:src/Game/WeaponTorch.cpp game attack radius
805EFF88 s_white lbl_805EFF88 f:src/Game/ElecAccessPanel.cpp game white
805EFFB0 s_scale lbl_805EFFB0 f:src/Game/VacuumContainer.cpp game scale
805EFFB4 s_tilt lbl_805EFFB4 g game tilt
805EFFC4 s_targetRange lbl_805EFFC4 g game target range
805EFFC8 s_soundHeight lbl_805EFFC8 f:src/Game/EscapePlane.cpp game sound height
805EFFD8 s_controller lbl_805EFFD8 f:src/Game/EscapePlane.cpp game controller
805EFFF4 s_colors lbl_805EFFF4 f:src/Game/RailSwitch.cpp game colors
805F0028 s_registryBusy lbl_805F0028 g game registry busy
805F0050 s_turnLimit lbl_805F0050 g game turn limit
805F0118 s_riseSpeed lbl_805F0118 g game rise speed
805F011C s_riseLimit lbl_805F011C g game rise limit
805F012C s_modelLength lbl_805F012C f:src/Game/ArkLaser.cpp game model length
805F0130 s_beamRadius lbl_805F0130 f:src/Game/ArkLaser.cpp game beam radius
805F0134 s_pushSpeed lbl_805F0134 g game push speed
805F0150 s_screenSize0 lbl_805F0150 g game screen size 0
805F0158 s_viewWindow lbl_805F0158 g game view window
805F0168 s_screenSize2 lbl_805F0168 f:src/Game/CameraScreenSet.cpp game screen size 2
805F0180 s_screenSize lbl_805F0180 f:src/Game/ScreenViewport.cpp game screen size
805F0188 s_screenSize2 lbl_805F0188 f:src/Game/ScreenViewport.cpp game screen size 2
805F0190 s_aspect lbl_805F0190 g game aspect
805F01C0 s_trailColor lbl_805F01C0 g game trail color
805F01C8 s_markColor lbl_805F01C8 f:src/Game/WeaponSpecialSatelliteLaser.cpp game mark color
805F0218 s_gravity lbl_805F0218 f:src/Game/ThrowContainer.cpp game gravity
805F022C s_unused lbl_805F022C f:src/Game/ThrowObject.cpp game unused
805F032C s_probeLength lbl_805F032C g game probe length
805F0348 s_value274 lbl_805F0348 f:src/Game/BossSonic.cpp game value 274
805F0388 s_bannerTexture lbl_805F0388 g game banner texture
805F038C s_cardActive lbl_805F038C g game card active
805F0390 s_saveData lbl_805F0390 g game save data
805F0398 s_beltColor lbl_805F0398 g game belt color
805F0484 s_rollRange lbl_805F0484 g game roll range
805F05B8 s_width lbl_805F05B8 f:src/Game/DebugMissionClearCollision.cpp game width
805F05BC s_darkLine lbl_805F05BC g game dark line
805F05C0 s_darkSphere lbl_805F05C0 g game dark sphere
805F05C4 s_normalLine lbl_805F05C4 g game normal line
805F05C8 s_normalSphere lbl_805F05C8 g game normal sphere
805F05CC s_heroLine lbl_805F05CC g game hero line
805F05D0 s_heroSphere lbl_805F05D0 g game hero sphere
805F05D4 s_bossLine lbl_805F05D4 g game boss line
805F05D8 s_bossSphere lbl_805F05D8 g game boss sphere
805F05F0 s_markColor lbl_805F05F0 f:src/Game/WeaponAirBolt.cpp game mark color
805F069C s_height lbl_805F069C f:src/Game/DiablonPartsBody.cpp game height
805F0708 s_cardUsable lbl_805F0708 g game card usable
805F0760 s_height lbl_805F0760 f:src/Game/DiablonPartsBarrier.cpp game height
805F077C s_pullRange lbl_805F077C g game pull range
805F07D0 s_file lbl_805F07D0 f:src/Game/HintController.cpp game file
805F07D4 s_reader lbl_805F07D4 g game reader
805F07D8 s_script lbl_805F07D8 g game script
805F07EC s_soundHeight lbl_805F07EC f:src/Game/CityBombBig.cpp game sound height
805F07F0 s_soundRange lbl_805F07F0 f:src/Game/CityBombBig.cpp game sound range
805F0814 s_vacuumLength lbl_805F0814 g game vacuum length
805F0818 s_soundHeight lbl_805F0818 f:src/Game/CityBombSmall.cpp game sound height
805F081C s_soundRange lbl_805F081C f:src/Game/CityBombSmall.cpp game sound range
805F0884 s_soundHeight lbl_805F0884 f:src/Game/SecretDisk.cpp game sound height
805F08CC s_unused lbl_805F08CC f:src/Game/BAGunShip.cpp game unused
805F090C s_targetHeight lbl_805F090C f:src/Game/BASwitch.cpp game target height
805F0910 s_soundHeight lbl_805F0910 f:src/Game/BASwitch.cpp game sound height
805F0930 s_defaultDistance lbl_805F0930 g game default distance
805F093C s_targetRadius lbl_805F093C f:src/Game/SuctionPillar.cpp game target radius
805F0940 s_maxHeight lbl_805F0940 f:src/Game/SuctionPillar.cpp game max height
805F0950 s_flag_805F0950 lbl_805F0950 g game flag 805 f 0950
805F097C s_effectRadius lbl_805F097C g game effect radius
805F0A14 s_awayRange lbl_805F0A14 g game away range
805F0A84 s_soundHeight lbl_805F0A84 f:src/Game/Researcher.cpp game sound height
805F0A88 s_soundRange lbl_805F0A88 f:src/Game/Researcher.cpp game sound range
805F0ADC s_modelLength lbl_805F0ADC f:src/Game/DiablonPartsBeam.cpp game model length
805F0AE0 s_maxLength lbl_805F0AE0 g game max length
805F0AFC s_modelRadius lbl_805F0AFC g game model radius
805F0B00 s_startRadius lbl_805F0B00 g game start radius
805F0B14 s_unused lbl_805F0B14 f:src/Game/BKTank.cpp game unused
805F0B24 s_controller lbl_805F0B24 f:src/Game/BKTank.cpp game controller
805F0B59 s_fadeLocked lbl_805F0B59 g game fade locked
805F0C04 s_swingSpeed lbl_805F0C04 g game swing speed
805F0C39 s_enabled lbl_805F0C39 g game enabled
805F0C50 s_progressive lbl_805F0C50 g game progressive
805F0C58 s_skin lbl_805F0C58 f:src/Game/VehicleColliMove.cpp game skin
805F0C68 s_border lbl_805F0C68 g game border
805F0CD4 s_near lbl_805F0CD4 g game near
805F0CD8 s_far lbl_805F0CD8 g game far
805F0CDC s_scale lbl_805F0CDC f:src/Game/VehicleArrow.cpp game scale
805F0D30 s_gravity lbl_805F0D30 f:src/Game/ThrowVacuumBomb.cpp game gravity
805F0D38 s_scale lbl_805F0D38 f:src/Game/VacuumBomb.cpp game scale
805F0D68 s_restartDistance lbl_805F0D68 g game restart distance
805F0D6C s_restartAngle lbl_805F0D6C g game restart angle
805F0D74 s_txd lbl_805F0D74 g game txd
805F0D90 s_turnRate lbl_805F0D90 f:src/Game/VehicleGun.cpp game turn rate
805F0DA8 s_mouseInitialized lbl_805F0DA8 g game mouse initialized
805F0DC0 s_fullDistance lbl_805F0DC0 g game full distance
805F0DC4 s_noDistance lbl_805F0DC4 g game no distance
805F0E38 s_pad lbl_805F0E38 g game pad
805F0E3C s_buttons lbl_805F0E3C g game buttons
805F0E44 s_task lbl_805F0E44 g game task
805F18F4 kSegmentBackX lbl_805F18F4 g game k segment back x
805F18F8 kSegmentBackY lbl_805F18F8 g game k segment back y
805F18FC kSegmentBackZ lbl_805F18FC g game k segment back z
805F19C8 kRotatedX lbl_805F19C8 g game k rotated x
805F19C9 kRotatedY lbl_805F19C9 g game k rotated y
805F19CA kRotatedZ lbl_805F19CA g game k rotated z
805F1C70 s_foreground lbl_805F1C70 g game foreground
805F1C74 s_background lbl_805F1C74 g game background
805F1CA0 s_wideScale lbl_805F1CA0 g game wide scale
805F1CA8 s_scale lbl_805F1CA8 f:src/Game/TMessageDisp.cpp game scale
805F1E40 s_sounds lbl_805F1E40 f:src/Game/WeaponAntiAircraftRifle.cpp game sounds
805F1E48 s_itemSounds lbl_805F1E48 f:src/Game/WeaponAntiAircraftRifle.cpp game item sounds
805F1E60 s_itemSounds lbl_805F1E60 f:src/Game/WeaponAntiTankMissile.cpp game item sounds
805F1E78 s_sounds lbl_805F1E78 f:src/Game/WeaponAutoRifle.cpp game sounds
805F1E80 s_itemSounds lbl_805F1E80 f:src/Game/WeaponAutoRifle.cpp game item sounds
805F1EB0 s_sounds lbl_805F1EB0 f:src/Game/WeaponBazooka.cpp game sounds
805F1EB8 s_itemSounds lbl_805F1EB8 f:src/Game/WeaponBazooka.cpp game item sounds
805F1EC8 s_sounds lbl_805F1EC8 f:src/Game/WeaponBigBarrel.cpp game sounds
805F1ED0 s_itemSounds lbl_805F1ED0 f:src/Game/WeaponBigBarrel.cpp game item sounds
805F1EE0 s_sounds lbl_805F1EE0 f:src/Game/WeaponBlackBarrel.cpp game sounds
805F1EE8 s_itemSounds lbl_805F1EE8 f:src/Game/WeaponBlackBarrel.cpp game item sounds
805F1EF8 s_sounds lbl_805F1EF8 f:src/Game/WeaponBlackSword.cpp game sounds
805F1F00 s_itemSounds lbl_805F1F00 f:src/Game/WeaponBlackSword.cpp game item sounds
805F1F70 s_sounds lbl_805F1F70 f:src/Game/WeaponFlashShot.cpp game sounds
805F1F74 s_itemSounds lbl_805F1F74 f:src/Game/WeaponFlashShot.cpp game item sounds
805F1F90 s_sounds lbl_805F1F90 f:src/Game/WeaponGrenade.cpp game sounds
805F1F94 s_itemSounds lbl_805F1F94 f:src/Game/WeaponGrenade.cpp game item sounds
805F1FB0 s_sounds lbl_805F1FB0 f:src/Game/WeaponHandGun.cpp game sounds
805F1FB8 s_itemSounds lbl_805F1FB8 f:src/Game/WeaponHandGun.cpp game item sounds
805F1FE0 s_sounds lbl_805F1FE0 f:src/Game/WeaponLightShot.cpp game sounds
805F1FE4 s_itemSounds lbl_805F1FE4 f:src/Game/WeaponLightShot.cpp game item sounds
805F2058 s_sounds lbl_805F2058 f:src/Game/WeaponRingShot.cpp game sounds
805F205C s_itemSounds lbl_805F205C f:src/Game/WeaponRingShot.cpp game item sounds
805F2070 s_itemSounds4 lbl_805F2070 g game item sounds 4
805F2078 s_itemSounds8 lbl_805F2078 g game item sounds 8
805F2088 s_soundsSurvivalKnife lbl_805F2088 g game sounds survival knife
805F2090 s_itemSoundsSurvivalKnife lbl_805F2090 g game item sounds survival knife
805F2098 s_soundsEggSpear lbl_805F2098 g game sounds egg spear
805F20A0 s_itemSoundsEggSpear lbl_805F20A0 g game item sounds egg spear
805F20A8 s_soundsStick0100 lbl_805F20A8 g game sounds stick 0100
805F20B0 s_itemSoundsStick0100 lbl_805F20B0 g game item sounds stick 0100
805F20B8 s_soundsStick0200 lbl_805F20B8 g game sounds stick 0200
805F20C0 s_itemSoundsStick0200 lbl_805F20C0 g game item sounds stick 0200
805F20C8 s_soundsStick0201 lbl_805F20C8 g game sounds stick 0201
805F20D0 s_itemSoundsStick0201 lbl_805F20D0 g game item sounds stick 0201
805F20D8 s_soundsStick0202 lbl_805F20D8 g game sounds stick 0202
805F20E0 s_itemSoundsStick0202 lbl_805F20E0 g game item sounds stick 0202
805F20E8 s_soundsStick0301 lbl_805F20E8 g game sounds stick 0301
805F20F0 s_itemSoundsStick0301 lbl_805F20F0 g game item sounds stick 0301
805F20F8 s_soundsStick0302 lbl_805F20F8 g game sounds stick 0302
805F2100 s_itemSoundsStick0302 lbl_805F2100 g game item sounds stick 0302
805F2108 s_soundsStick0400 lbl_805F2108 g game sounds stick 0400
805F2110 s_itemSoundsStick0400 lbl_805F2110 g game item sounds stick 0400
805F2118 s_soundsStick0401 lbl_805F2118 g game sounds stick 0401
805F2120 s_itemSoundsStick0401 lbl_805F2120 g game item sounds stick 0401
805F2128 s_soundsStick0402 lbl_805F2128 g game sounds stick 0402
805F2130 s_itemSoundsStick0402 lbl_805F2130 g game item sounds stick 0402
805F2138 s_soundsStick0403 lbl_805F2138 g game sounds stick 0403
805F2140 s_itemSoundsStick0403 lbl_805F2140 g game item sounds stick 0403
805F2148 s_soundsStick0404 lbl_805F2148 g game sounds stick 0404
805F2150 s_itemSoundsStick0404 lbl_805F2150 g game item sounds stick 0404
805F2158 s_soundsStick0501 lbl_805F2158 g game sounds stick 0501
805F2160 s_itemSoundsStick0501 lbl_805F2160 g game item sounds stick 0501
805F2168 s_soundsStick0502 lbl_805F2168 g game sounds stick 0502
805F2170 s_itemSoundsStick0502 lbl_805F2170 g game item sounds stick 0502
805F2178 s_soundsStick0503 lbl_805F2178 g game sounds stick 0503
805F2180 s_itemSoundsStick0503 lbl_805F2180 g game item sounds stick 0503
805F2188 s_soundsStick0504 lbl_805F2188 g game sounds stick 0504
805F2190 s_itemSoundsStick0504 lbl_805F2190 g game item sounds stick 0504
805F2198 s_soundsStick0600 lbl_805F2198 g game sounds stick 0600
805F21A0 s_itemSoundsStick0600 lbl_805F21A0 g game item sounds stick 0600
805F21A8 s_soundsStick0601 lbl_805F21A8 g game sounds stick 0601
805F21B0 s_itemSoundsStick0601 lbl_805F21B0 g game item sounds stick 0601
805F21B8 s_soundsStick0602 lbl_805F21B8 g game sounds stick 0602
805F21C0 s_itemSoundsStick0602 lbl_805F21C0 g game item sounds stick 0602
805F21C8 s_soundsStick0603 lbl_805F21C8 g game sounds stick 0603
805F21D0 s_itemSoundsStick0603 lbl_805F21D0 g game item sounds stick 0603
805F21D8 s_soundsStick0604 lbl_805F21D8 g game sounds stick 0604
805F21E0 s_itemSoundsStick0604 lbl_805F21E0 g game item sounds stick 0604
805F21E8 s_soundsStick0700 lbl_805F21E8 g game sounds stick 0700
805F21F0 s_itemSoundsStick0700 lbl_805F21F0 g game item sounds stick 0700
805F2230 s_sounds lbl_805F2230 f:src/Game/WeaponSubMachineGun.cpp game sounds
805F2238 s_itemSounds lbl_805F2238 f:src/Game/WeaponSubMachineGun.cpp game item sounds
805F2250 s_sounds lbl_805F2250 f:src/Game/WeaponTankCannon.cpp game sounds
805F2254 s_itemSounds lbl_805F2254 f:src/Game/WeaponTankCannon.cpp game item sounds
805F2278 s_sounds lbl_805F2278 f:src/Game/WeaponVulcan.cpp game sounds
805F2280 s_itemSounds lbl_805F2280 f:src/Game/WeaponVulcan.cpp game item sounds
805F2A08 kNotWater lbl_805F2A08 g game k not water
805F2A0C kWater lbl_805F2A0C g game k water
805F2CB0 s_idleMotions lbl_805F2CB0 g game idle motions
805F2FBC s_reachedColor lbl_805F2FBC g game reached color
805F2FC0 s_unreachedColor lbl_805F2FC0 g game unreached color
805F2FC8 s_unplayedColor lbl_805F2FC8 g game unplayed color
805F30D8 s_setMagic lbl_805F30D8 g game set magic
805F30F8 s_health lbl_805F30F8 g game health
805F31F8 s_thunderSounds lbl_805F31F8 g game thunder sounds
805F4160 s_chirps lbl_805F4160 g game chirps
805F4498 kHorrorModelCount lbl_805F4498 g game k horror model count
805F449C kCircusModelCount lbl_805F449C g game k circus model count
805F4798 s_vineStand lbl_805F4798 g game vine stand
805F47A0 s_vineAttack lbl_805F47A0 g game vine attack
805F47A8 s_vineHit lbl_805F47A8 g game vine hit
805F47B0 s_vineDie lbl_805F47B0 g game vine die
805F47B8 s_vineRevive lbl_805F47B8 g game vine revive
805F47C0 s_vineTable lbl_805F47C0 g game vine table
805F47C8 s_seedDrop lbl_805F47C8 g game seed drop
805F47D0 s_seedRevive lbl_805F47D0 g game seed revive
805F47D8 s_seedTable lbl_805F47D8 g game seed table
805F4B38 s_categoryName lbl_805F4B38 g game category name
805F4B3C s_effectIdName lbl_805F4B3C g game effect id name
805F4B40 s_flagsName lbl_805F4B40 g game flags name
805F4B44 s_attrIdName lbl_805F4B44 g game attr id name
805F4B70 s_labelFormat lbl_805F4B70 g game label format
805F4B78 s_objParm lbl_805F4B78 g game obj parm
805F4B7C s_worldParm lbl_805F4B7C g game world parm
805F4C28 s_asobiTag lbl_805F4C28 g game asobi tag
805F4C30 s_txdExtension lbl_805F4C30 g game txd extension
805F4C38 s_adbExtension lbl_805F4C38 g game adb extension
805F5800 s_defaultSteps lbl_805F5800 g game default steps
805F5808 s_defaultSequences lbl_805F5808 g game default sequences
805F5810 s_defaultSequenceTable lbl_805F5810 g game default sequence table
805F5920 s_sounds lbl_805F5920 f:src/Game/VehicleAirSaucer.cpp game sounds
805F5928 kMaxPushRatio lbl_805F5928 g game k max push ratio
805F5940 kMaxDamage lbl_805F5940 g game k max damage
805F5990 kMaxDrift lbl_805F5990 g game k max drift
805F5E08 kChannelStarted lbl_805F5E08 g game k channel started
805F6498 g_discFileCount lbl_805F6498 g game disc file count
805F64A0 s_sounds lbl_805F64A0 f:src/Game/WeaponEggBazooka.cpp game sounds
805F64A8 s_itemSounds lbl_805F64A8 f:src/Game/WeaponEggBazooka.cpp game item sounds
805F64C0 s_sounds lbl_805F64C0 f:src/Game/WeaponEggGun.cpp game sounds
805F64C8 s_itemSounds lbl_805F64C8 f:src/Game/WeaponEggGun.cpp game item sounds
805F6E68 s_sounds lbl_805F6E68 f:src/Game/WeaponReflector.cpp game sounds
805F6E6C s_itemSounds lbl_805F6E6C f:src/Game/WeaponReflector.cpp game item sounds
805F6E80 s_sounds lbl_805F6E80 f:src/Game/WeaponSplitter.cpp game sounds
805F6E84 s_itemSounds lbl_805F6E84 f:src/Game/WeaponSplitter.cpp game item sounds
805F6E98 s_sounds lbl_805F6E98 f:src/Game/WeaponVacuumPod.cpp game sounds
805F6E9C s_itemSounds lbl_805F6E9C f:src/Game/WeaponVacuumPod.cpp game item sounds
805F7368 s_sounds lbl_805F7368 f:src/Game/WeaponTorch.cpp game sounds
805F7558 kMaxLaunchers lbl_805F7558 g game k max launchers
805F77F8 s_pair00 lbl_805F77F8 g game pair 00
805F7800 s_pair01 lbl_805F7800 g game pair 01
805F7808 s_pair02 lbl_805F7808 g game pair 02
805F7810 s_pair03 lbl_805F7810 g game pair 03
805F7818 s_pair04 lbl_805F7818 g game pair 04
805F7820 s_pair05 lbl_805F7820 g game pair 05
805F7828 s_pair06 lbl_805F7828 g game pair 06
805F7830 s_pair07 lbl_805F7830 g game pair 07
805F7838 s_pair08 lbl_805F7838 g game pair 08
805F7840 s_pair09 lbl_805F7840 g game pair 09
805F7848 s_pair10 lbl_805F7848 g game pair 10
805F7850 s_pair11 lbl_805F7850 g game pair 11
805F7858 s_pair12 lbl_805F7858 g game pair 12
805F7860 s_pair13 lbl_805F7860 g game pair 13
805F7868 s_pair14 lbl_805F7868 g game pair 14
805F7870 s_pair15 lbl_805F7870 g game pair 15
805F7878 s_pair16 lbl_805F7878 g game pair 16
805F7880 s_pair17 lbl_805F7880 g game pair 17
805F7888 s_pair18 lbl_805F7888 g game pair 18
805F7890 s_pair19 lbl_805F7890 g game pair 19
805F7898 s_pair20 lbl_805F7898 g game pair 20
805F78A0 s_pair21 lbl_805F78A0 g game pair 21
805F78A8 s_pair22 lbl_805F78A8 g game pair 22
805F78B0 s_pair23 lbl_805F78B0 g game pair 23
805F78B8 s_pair24 lbl_805F78B8 g game pair 24
805F78C0 s_pair25 lbl_805F78C0 g game pair 25
805F78C8 s_pair26 lbl_805F78C8 g game pair 26
805F78D0 s_pair27 lbl_805F78D0 g game pair 27
805F78D8 s_pair28 lbl_805F78D8 g game pair 28
805F78E0 s_pair29 lbl_805F78E0 g game pair 29
805F78E8 s_pair30 lbl_805F78E8 g game pair 30
805F78F0 s_pair31 lbl_805F78F0 g game pair 31
805F78F8 s_pair32 lbl_805F78F8 g game pair 32
805F7900 s_pair33 lbl_805F7900 g game pair 33
805F7908 s_pair34 lbl_805F7908 g game pair 34
805F7910 s_pair35 lbl_805F7910 g game pair 35
805F7918 s_pair36 lbl_805F7918 g game pair 36
805F7920 s_pair37 lbl_805F7920 g game pair 37
805F7928 s_pair38 lbl_805F7928 g game pair 38
805F7930 s_pair39 lbl_805F7930 g game pair 39
805F7938 s_pair40 lbl_805F7938 g game pair 40
805F7940 s_pair41 lbl_805F7940 g game pair 41
805F7948 s_pair42 lbl_805F7948 g game pair 42
805F7950 s_pair43 lbl_805F7950 g game pair 43
805F7958 s_pair44 lbl_805F7958 g game pair 44
805F7960 s_pair45 lbl_805F7960 g game pair 45
805F7968 s_pair46 lbl_805F7968 g game pair 46
805F7970 s_pair47 lbl_805F7970 g game pair 47
805F7978 s_pair48 lbl_805F7978 g game pair 48
805F7980 s_pair49 lbl_805F7980 g game pair 49
805F7988 s_pair50 lbl_805F7988 g game pair 50
805F7990 s_pair51 lbl_805F7990 g game pair 51
805F7998 s_pair52 lbl_805F7998 g game pair 52
805F79A0 s_pair53 lbl_805F79A0 g game pair 53
805F79A8 s_pair54 lbl_805F79A8 g game pair 54
805F79B0 s_pair55 lbl_805F79B0 g game pair 55
805F79B8 s_pair56 lbl_805F79B8 g game pair 56
805F79C0 s_pair57 lbl_805F79C0 g game pair 57
805F79C8 s_pair58 lbl_805F79C8 g game pair 58
805F79D0 s_pair59 lbl_805F79D0 g game pair 59
805F79D8 s_pair60 lbl_805F79D8 g game pair 60
805F79E0 s_pair61 lbl_805F79E0 g game pair 61
805F79E8 s_pair62 lbl_805F79E8 g game pair 62
805F79F0 s_pair63 lbl_805F79F0 g game pair 63
805F79F8 s_pair64 lbl_805F79F8 g game pair 64
805F7A00 s_pair65 lbl_805F7A00 g game pair 65
805F7A08 s_pair66 lbl_805F7A08 g game pair 66
805F7A10 s_pair67 lbl_805F7A10 g game pair 67
805F7A18 s_pair68 lbl_805F7A18 g game pair 68
805F7A20 s_pair69 lbl_805F7A20 g game pair 69
805F7A28 s_pair70 lbl_805F7A28 g game pair 70
805F7A30 s_pair71 lbl_805F7A30 g game pair 71
805F7A38 s_pair72 lbl_805F7A38 g game pair 72
805F7A40 s_pair73 lbl_805F7A40 g game pair 73
805F7A48 s_pair74 lbl_805F7A48 g game pair 74
805F7A50 s_pair75 lbl_805F7A50 g game pair 75
805F7A58 s_pair76 lbl_805F7A58 g game pair 76
805F7A60 s_pair77 lbl_805F7A60 g game pair 77
805F7A68 s_pair78 lbl_805F7A68 g game pair 78
805F7A70 s_pair79 lbl_805F7A70 g game pair 79
805F7A78 s_pair80 lbl_805F7A78 g game pair 80
805F7A80 s_pair81 lbl_805F7A80 g game pair 81
805F7A88 s_pair82 lbl_805F7A88 g game pair 82
805F7A90 s_pair83 lbl_805F7A90 g game pair 83
805F7A98 s_pair84 lbl_805F7A98 g game pair 84
805F7AA0 s_pair85 lbl_805F7AA0 g game pair 85
805F7EA8 s_layout0 lbl_805F7EA8 g game layout 0
805F7EB0 s_layout1 lbl_805F7EB0 g game layout 1
805F7EB8 s_layout2 lbl_805F7EB8 g game layout 2
805F7F20 s_wormItemSounds lbl_805F7F20 g game worm item sounds
805F7F28 s_wideItemSounds lbl_805F7F28 g game wide item sounds
805F7F30 s_bigItemSounds lbl_805F7F30 g game big item sounds
805F7F48 s_sounds lbl_805F7F48 f:src/Game/WeaponSpecialHealCannon.cpp game sounds
805F7F4C s_itemSounds lbl_805F7F4C f:src/Game/WeaponSpecialHealCannon.cpp game item sounds
805F7F60 s_sounds lbl_805F7F60 f:src/Game/WeaponSpecialKatana.cpp game sounds
805F7F68 s_itemSounds lbl_805F7F68 f:src/Game/WeaponSpecialKatana.cpp game item sounds
805F7F88 s_sounds lbl_805F7F88 f:src/Game/WeaponSpecialOmochaoGun.cpp game sounds
805F7F8C s_itemSounds lbl_805F7F8C f:src/Game/WeaponSpecialOmochaoGun.cpp game item sounds
805F7FA0 s_sounds lbl_805F7FA0 f:src/Game/WeaponSpecialSatelliteLaser.cpp game sounds
805F7FA8 s_itemSounds lbl_805F7FA8 f:src/Game/WeaponSpecialSatelliteLaser.cpp game item sounds
805F7FB8 s_sounds lbl_805F7FB8 f:src/Game/WeaponSpecialShadowRifle.cpp game sounds
805F7FBC s_itemSounds lbl_805F7FBC f:src/Game/WeaponSpecialShadowRifle.cpp game item sounds
805F7FD0 s_sounds lbl_805F7FD0 f:src/Game/WeaponSpecialVacuumEgg.cpp game sounds
805F7FD8 s_itemSounds lbl_805F7FD8 f:src/Game/WeaponSpecialVacuumEgg.cpp game item sounds
805F81E8 kAlterEgoCount lbl_805F81E8 g game k alter ego count
805F8420 s_rollSounds lbl_805F8420 g game roll sounds
805F842C s_voices lbl_805F842C g game voices
805F85D8 s_makerCode lbl_805F85D8 g game maker code
805F85DC s_gameCodeJapan lbl_805F85DC g game game code japan
805F85E0 s_gameCodeAmerica lbl_805F85E0 g game game code america
805F85E4 s_gameCodeEurope lbl_805F85E4 g game game code europe
805F89C8 s_voiceValues lbl_805F89C8 g game voice values
805F89D0 s_vibrationValues lbl_805F89D0 g game vibration values
805F89D8 s_loadValues lbl_805F89D8 g game load values
805F8F30 s_shoulderMotions lbl_805F8F30 g game shoulder motions
805F8F60 kMaxCharge lbl_805F8F60 f:src/Game/Diablon.cpp game k max charge
805F8F90 s_vectorTable lbl_805F8F90 g game vector table
805F8F98 s_amyTable lbl_805F8F98 g game amy table
805F8FA0 s_beeTable lbl_805F8FA0 g game bee table
805F8FA8 s_doomsEyeTable lbl_805F8FA8 g game dooms eye table
805F8FB0 s_eggMonitorTable lbl_805F8FB0 g game egg monitor table
805F8FB8 s_espioTable lbl_805F8FB8 g game espio table
805F8FC0 s_knucklesTable lbl_805F8FC0 g game knuckles table
805F8FC8 s_mariaTable lbl_805F8FC8 g game maria table
805F8FD0 s_omegaTable lbl_805F8FD0 g game omega table
805F8FD8 s_rougeTable lbl_805F8FD8 g game rouge table
805F8FE0 s_sonicTable lbl_805F8FE0 g game sonic table
805F8FE8 s_tailsTable lbl_805F8FE8 g game tails table
805F8FF0 s_shadowTable lbl_805F8FF0 g game shadow table
805F93B4 kMaxCharge lbl_805F93B4 f:src/Game/WeaponChaosSpear.cpp game k max charge
805F93C0 s_sounds lbl_805F93C0 f:src/Game/WeaponDarkHammer.cpp game sounds
805F93C8 s_itemSounds lbl_805F93C8 f:src/Game/WeaponDarkHammer.cpp game item sounds
805F93E0 s_sounds lbl_805F93E0 f:src/Game/WeaponHeavyShot.cpp game sounds
805F93E4 s_itemSounds lbl_805F93E4 f:src/Game/WeaponHeavyShot.cpp game item sounds
805F9558 s_ids5a lbl_805F9558 g game ids 5a
805F9560 s_ids5b lbl_805F9560 g game ids 5b
805F9568 s_ids7a lbl_805F9568 g game ids 7a
805F9570 s_ids7b lbl_805F9570 g game ids 7b
805F9578 s_ids8a lbl_805F9578 g game ids 8a
805F9580 s_ids8b lbl_805F9580 g game ids 8b
805F9588 s_ids12a lbl_805F9588 g game ids 12a
805F9590 s_ids12b lbl_805F9590 g game ids 12b
805F9598 s_ids13a lbl_805F9598 g game ids 13a
805F95A0 s_ids13b lbl_805F95A0 g game ids 13b
805F95A8 s_ids16a lbl_805F95A8 g game ids 16a
805F95B0 s_ids16b lbl_805F95B0 g game ids 16b
805F95B8 s_ids18a lbl_805F95B8 g game ids 18a
805F95C0 s_ids18b lbl_805F95C0 g game ids 18b
805F95C8 s_ids21a lbl_805F95C8 g game ids 21a
805F95D0 s_ids21b lbl_805F95D0 g game ids 21b
805F95D8 s_ids22a lbl_805F95D8 g game ids 22a
805F95E0 s_ids22b lbl_805F95E0 g game ids 22b
805F95E8 s_ids4 lbl_805F95E8 g game ids 4
805F95EC s_ids3 lbl_805F95EC g game ids 3
805F95F0 s_ids2 lbl_805F95F0 g game ids 2
805F99B8 s_lineMasks lbl_805F99B8 g game line masks
805F9A10 s_localCruiseAccel lbl_805F9A10 g game local cruise accel
805F9A14 s_localCruiseSpeed lbl_805F9A14 g game local cruise speed
805F9A18 s_localAccel lbl_805F9A18 g game local accel
805F9A1C s_localMaxSpeed lbl_805F9A1C g game local max speed
805F9A20 s_expressCruiseAccel lbl_805F9A20 g game express cruise accel
805F9A24 s_expressCruiseSpeed lbl_805F9A24 g game express cruise speed
805F9A28 s_expressAccel lbl_805F9A28 g game express accel
805F9A2C s_expressMaxSpeed lbl_805F9A2C g game express max speed
805F9E50 s_movieDirectory lbl_805F9E50 g game movie directory
805F9E54 s_movieExtension lbl_805F9E54 g game movie extension
805F9E5C s_statusFormat lbl_805F9E5C g game status format
805FA218 s_white lbl_805FA218 f:src/Game/AdvStaffRollFont.cpp game white
805FA290 s_white lbl_805FA290 f:src/Game/AdvStaffRollText.cpp game white
805FA294 s_yellow lbl_805FA294 f:src/Game/AdvStaffRollText.cpp game yellow
805FA2A0 s_movieFile lbl_805FA2A0 g game movie file
805FA370 kPadCount lbl_805FA370 g game k pad count
"""




def lead(name):
    """The identifier that names a symbol: its plain name, or the member part of a mangled name."""
    m = re.match(r"^@\d+@(?:\d+@)?", name)
    if m:
        name = name[m.end():]
    i = 2 if name.startswith("__") else 1
    while i < len(name):
        c = name[i]
        if c in "<$":
            return name[:i]
        if name.startswith("__", i) and i + 2 < len(name) and (name[i + 2].isdigit() or name[i + 2] in "QFC"):
            return name[:i]
        i += 1
    return name


def uses(name, ident):
    return lead(name) == ident


def source_files():
    for top in ("src", "include"):
        for p in sorted((ROOT / top).rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(ROOT).as_posix()
            if rel.startswith("include/boost/"):
                continue
            if p.suffix.lower() in SRC_EXTS or (p.suffix == "" and "/Include/" in rel):
                yield rel, p


def code_tokens(text):
    """Identifiers in code (not in literals, comments or #include lines)."""
    for m in TOKEN.finditer(text):
        t = m.group()
        if t[0] in "#/\"'":
            continue
        yield t


def rewrite(text, mapping):
    count = 0

    def sub(m):
        nonlocal count
        t = m.group()
        if t[0] in "#/\"'":
            return t
        new = mapping.get(t)
        if new is None:
            return t
        count += 1
        return new
    return TOKEN.sub(sub, text), count


def read(p):
    return p.read_bytes().decode("latin1")


def write(p, text, dry):
    if not dry:
        p.write_bytes(text.encode("latin1"))


def comment_line(text, new, words, is_func):
    """Insert '// new: words' above new's definition (else its declaration). Returns (text, inserted)."""
    tag = "// %s: " % new
    if tag in text:
        return text, False
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    if is_func:
        pat = re.compile(r"^(?P<pre>[ \t]*[A-Za-z_][\w \t*&:<>,]*?[\s*&:]|[ \t]*)%s\s*\(" % re.escape(new))
    else:
        pat = re.compile(r"^(?P<pre>[ \t]*[A-Za-z_][\w \t*&:<>,]*?[\s*&:])%s\s*(\[[^\]]*\]\s*)*(=|;|\[|\{|$)"
                         % re.escape(new))
    bad_pre = re.compile(r"\b(return|if|while|for|switch|case|else|delete|new|goto)\b")
    defn = decl = None
    in_block = False
    for i, l in enumerate(lines):
        s = l.strip()
        if in_block:
            if "*/" in s:
                in_block = False
            continue
        if s.startswith("/*") and "*/" not in s:
            in_block = True
            continue
        if s.startswith(("//", "/*", "*", "#")):
            continue
        m = pat.match(l)
        if not m or bad_pre.search(m.group("pre")):
            continue
        if is_func and not m.group("pre").strip():
            continue  # a bare call statement, not a declaration
        if not is_func or not s.endswith(";"):
            defn = i
            break
        if decl is None:
            decl = i
    best = defn if defn is not None else decl
    if best is None or (best > 0 and lines[best - 1].rstrip().endswith("\\")):
        return text, False
    indent = re.match(r"[ \t]*", lines[best]).group()
    lines.insert(best, indent + tag + words)
    return nl.join(lines), True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-comments", action="store_true")
    ap.add_argument("--version", default="GUPE8P")
    ap.add_argument("--root", help="repository to work on (default: the one holding this script)")
    args = ap.parse_args()
    global ROOT
    if args.root:
        ROOT = Path(args.root).resolve()
    dry = args.dry_run

    sym_path = ROOT / "config" / args.version / "symbols.txt"
    sym_lines = sym_path.read_text().splitlines()
    parsed = []
    for i, l in enumerate(sym_lines):
        m = LINE.match(l)
        if m:
            parsed.append((i, m.group(1), int(m.group(3), 16), "type:function" in l))
    by_addr = {}
    for i, n, a, f in parsed:
        by_addr.setdefault(a, []).append((i, n, f))

    # identifier -> files that use it in code; identifier -> addresses of symbols named by it
    files = dict(source_files())
    ident_files = {}
    texts = {}
    for rel, p in files.items():
        t = read(p)
        texts[rel] = t
        for tok in set(code_tokens(t)):
            ident_files.setdefault(tok, set()).add(rel)

    entries = []
    for l in PLAN.strip().splitlines():
        parts = l.split(" ", 5)
        addr, old, new, scope, lib = int(parts[0], 16), parts[1], parts[2], parts[3], parts[4]
        entries.append((addr, old, new, scope, lib, parts[5] if len(parts) > 5 else ""))
    olds = {e[1] for e in entries}
    users = {}
    tails = {}  # identifier -> mangled names of functions whose local statics name them
    for i, n, a, f in parsed:
        ld = lead(n)
        if ld in olds:
            users.setdefault(ld, set()).add(a)
        if "$" in n:
            tail = n.rpartition("$")[2]
            if lead(tail) in olds:
                tails.setdefault(lead(tail), set()).add(tail)

    global_map, file_maps, sym_renames, cfg_renames, comments, skipped = {}, {}, {}, {}, [], []
    done = 0
    for addr, old, new, scope, libname, words in entries:
        here = by_addr.get(addr, [])
        cur = [(i, n, f) for i, n, f in here if uses(n, old)]
        fin = [(i, n, f) for i, n, f in here if uses(n, new)]
        if not cur and not fin:
            skipped.append("%08X %s: the symbol there is now %s" % (addr, old, ", ".join(n for _, n, _ in here) or "gone"))
            continue
        libdirs = LIB_DIRS + (CRI_DIRS if libname == "game" else ())
        lib = [f for f in ident_files.get(old, ()) if f.startswith(libdirs)]
        if scope == "g":
            other = users.get(old, set()) - {addr}
            if other:
                skipped.append("%08X %s: identifier now also names %s" % (addr, old, ", ".join("%08X" % a for a in sorted(other))))
                continue
            own = {n for _, n, _ in cur} | {old + n[len(new):] for _, n, _ in fin}
            foreign = tails.get(old, set()) - own
            if foreign:
                skipped.append("%08X %s: identifier also names %s (an inline function with local statics)" %
                               (addr, old, ", ".join(sorted(foreign))))
                continue
            if lib:
                skipped.append("%08X %s: identifier used in library code (%s)" % (addr, old, ", ".join(sorted(lib)[:3])))
                continue
            global_map[old] = new
        else:
            path = scope[2:]
            hdr = [f for f in ident_files.get(old, ()) if f.endswith((".h", ".hpp", ".inc"))]
            if hdr:
                skipped.append("%08X %s: file-static name now in headers (%s)" % (addr, old, ", ".join(sorted(hdr)[:3])))
                continue
            if path != "-":
                file_maps.setdefault(path, {})[old] = new
        for i, n, f in cur + fin:
            oldname = old + n[len(new):] if (i, n, f) in fin else n
            newname = new + n[len(old):] if (i, n, f) in cur else n
            if (i, n, f) in cur:
                sym_renames[i] = newname
            cfg_renames[oldname] = newname
            # sources that spell the whole mangled name (extern "C" stand-ins, asm references)
            if IDENT.fullmatch(oldname) and oldname != old:
                if scope == "g":
                    global_map[oldname] = newname
                elif scope[2:] != "-":
                    file_maps.setdefault(scope[2:], {})[oldname] = newname
        if not cur:
            done += 1
        if words and not args.no_comments:
            unit_src = scope[2:] if scope.startswith("f:") else None
            comments.append((addr, new, words, (cur or fin)[0][2], unit_src))

    # symbols.txt
    for i, newname in sym_renames.items():
        l = sym_lines[i]
        m = LINE.match(l)
        sym_lines[i] = newname + m.group(2) + m.group(3) + m.group(4)
    # Local statics of inline functions are named <var>$localstatic<N>$<function's mangled name>.
    for i, l in enumerate(sym_lines):
        m = LINE.match(l)
        if m and "$" in m.group(1):
            head, _, tail = m.group(1).rpartition("$")
            if tail in cfg_renames and cfg_renames[tail] != tail:
                nn = head + "$" + cfg_renames[tail]
                sym_lines[i] = nn + m.group(2) + m.group(3) + m.group(4)
                sym_renames[i] = nn
    for a, name in RTTI_LABELS.items():
        for i, n, f in by_addr.get(a, []):
            if n.startswith("__RTTI__") and n != name:
                m = LINE.match(sym_lines[i])
                sym_lines[i] = name + m.group(2) + m.group(3) + m.group(4)
                sym_renames[i] = name
    for old, new in CLASS_RENAMES:
        for i, l in enumerate(sym_lines):
            m = LINE.match(l)
            if m and old in m.group(1):
                nn = rename_mangled(m.group(1), old, new)
                if nn != m.group(1):
                    sym_lines[i] = nn + m.group(2) + m.group(3) + m.group(4)
                    sym_renames[i] = nn

    # sources
    class_map = {o: n for o, n in CLASS_RENAMES}
    changed_files = {}
    n_tok = 0
    for rel, t in texts.items():
        mapping = dict(global_map)
        mapping.update(class_map)
        mapping.update(file_maps.get(rel, {}))
        if not any(tok in mapping for tok in ident_files_rev(rel, ident_files, mapping)):
            continue
        nt, k = rewrite(t, mapping)
        if k:
            texts[rel] = nt
            changed_files[rel] = True
            n_tok += k

    # unit source of each global entry: the file that defines the symbol's address range
    unit_of = unit_sources(args.version)
    n_com = 0
    for addr, new, words, is_func, unit_src in comments:
        src = unit_src or unit_of(addr)
        if not src or src not in texts:
            continue
        nt, ins = comment_line(texts[src], new, words, is_func)
        if ins:
            texts[src] = nt
            changed_files[src] = True
            n_com += 1

    for rel in changed_files:
        write(ROOT / rel, texts[rel], dry)
    if sym_renames and not dry:
        sym_path.write_text("\n".join(sym_lines) + "\n", newline="\n")

    # configure.py tail_code lists and config.yml force_active lists
    n_cfg = 0
    for path, fmt in ((ROOT / "configure.py", '"%s"'), (ROOT / "config" / args.version / "config.yml", "- %s")):
        if not path.exists():
            continue
        t = path.read_text()
        nt = t
        for o, n in cfg_renames.items():
            if fmt % o in nt:
                nt = re.sub(r"(?<![\w$@])" + re.escape(fmt % o) + r"(?![\w$@<>])", lambda _m: fmt % n, nt)
        if nt != t:
            n_cfg += 1
            if not dry:
                path.write_text(nt, newline="\n" if "\r\n" not in t else "\r\n")

    print("%d plan entries: %d symbols renamed in symbols.txt, %d already done, %d skipped" %
          (len(entries), len(sym_renames), done, len(skipped)))
    print("%d identifier uses rewritten in %d files, %d comments added, %d config files updated%s" %
          (n_tok, len(changed_files), n_com, n_cfg, " (dry run)" if dry else ""))
    for s in skipped:
        print("  skipped " + s)


def ident_files_rev(rel, ident_files, mapping):
    for tok in mapping:
        if rel in ident_files.get(tok, ()):
            yield tok


def unit_sources(version):
    """address -> src/<unit> for the split unit that holds it (when that source exists)."""
    ranges = []
    unit = None
    for l in (ROOT / "config" / version / "splits.txt").read_text().splitlines():
        if l and not l[0].isspace() and l.rstrip().endswith(":") and not l.startswith("Sections"):
            unit = l.rstrip()[:-1]
        elif unit and "start:" in l:
            p = l.split()
            ranges.append((int(p[1].split(":")[1], 16), int(p[2].split(":")[1], 16), unit))

    def find(a):
        for s, e, u in ranges:
            if s <= a < e:
                rel = "src/" + u
                return rel if (ROOT / rel).exists() else None
        return None
    return find


if __name__ == "__main__":
    main()
