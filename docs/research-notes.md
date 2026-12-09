# Research notes and local tooling

Findings gathered while setting up this checkout. They supplement the build flag
comments in `configure.py`.



























































































## Retail DOL provenance

`orig/GUPE8P/sys/main.dol` (SHA-1 `118ef49ebd45b371b6f514e0e1b6d1ba7cf12904`) can also be
recovered from a Ghidra program imported with a GameCube loader extension (language
`PowerPC:BE:32:Gekko_Broadway`). The loader keeps no original file bytes, so the DOL is rebuilt
from the 2 text and 8 data blocks placed back to back after a 0x100 header, with the entry point
at 0x80003154 and BSS from 0x8056ED40 to 0x805FB564. Check the SHA-1 afterwards.



























































































## Evidence behind the toolchain choices

- **CodeWarrior 3.0 is ruled out.** The game's build-date string is `Oct 10 2005`. The CodeWarrior
  3.0a3 compiler build number 51213 is a date, 2005‑12‑13, which postdates the game.
- **Game code uses `-O4,s -use_lmw_stmw on`.** `main` at 0x80050FD4, the RenderWare skeleton's
  `main`, matches byte for byte with these flags under GC 1.3.2, 2.0, 2.6 and 2.7. It does not
  match with `-O4,p` or with 3.0a3. The rect fields must be assigned one statement each
  (`r.x = 0; r.y = 0;`), and `r.w`/`r.h` are read back from `RsGlobal`.
- **RenderWare is 3.7.0.2.** `RwEngineGetVersion` at 0x80485D6C returns `0x37002`. RenderWare
  source that circulates online is leaked material; never use it as a reference.



























































































## Open question: the game compiler is slightly newer than GC/2.7 build 108

**Corrected in wave 41: the shared conversion slot below is a source shape, not a compiler
floor.** GC/2.7 shares the slot, and numbers the float registers as retail does, when the
interpolation keeps the difference to the next table entry in a variable of its own reduced with
`-=` (see "Source levers measured in wave 41"). Every `HitCharacter` named in this section now
matches under GC/2.7, and the units that were held back by it link. The text below is kept as the
record of what was tried; the other differences it lists (tail calls, the `.sdata2` order,
`checked_delete`, `ScatteringRing`) are not affected by the correction.

Functions that convert between float and int show a code-generation detail that no compiler in
the decomp.dev package reproduces together with the rest of the game. Examples are the
speed-table interpolation in `HitCharacter` of JumpBoard (0x8010F028) and of LongSpring
(0x80110320).

- **What the original does.** It reuses one 8-byte stack slot for every conversion temporary: the
  `fctiwz`/`stfd` slot also serves the `0x43300000` int→float sequence.
- **GC 1.3.2 through 2.7.** Every one of these compilers gives each conversion its own slot for the
  one-expression interpolation (`speed += (table[level + 1] - speed) * (x - level);`). The
  stack frame grows by 0x10 and the float register numbering changes. No `-opt` sub-option
  (`lifetimes`, `cse`, `prop`, `deadstore`, ...) changes this; the `-=` spelling of wave 41 does.
- **GC 3.0a3/3.0a5.** These reuse the slot like the original. However, they also tail-call
  (`b fn_8006B50C` where the original keeps a frame) and inline differently. Boost 1.32 also takes
  its newer `enable_if` path under them. Together that breaks 18 of 22 other JumpBoard functions.
- **What was ruled out.** Union-based conversion helpers compiled with 2.7 produce
  `fsub`/`frsp`, which the original does not have.

So the original was taken to be a CodeWarrior build between 2.7 (build 108, 2.4.7) and 3.0a3
(build 51213, Dec 2005). That fits the game's Oct 10 2005 build date, but no such build is
public. (Wave 41: the slot is a source shape, and these functions match under GC/2.7; what is left
of the argument rests on the other differences below.)

Further evidence:

- **3.0a3 always tail-calls.** A one-call hook compiles to `b` under every flag tried
  (`-O2` … `-O4,p`, `-opt noschedule/nopeephole`, `-ipa off/file`). The original hooks keep a frame,
  so those units were not built with 3.0a3. GC/2.7 rejects `-ipa`.
- **GC/2.7 shares the slot for some shapes only.** Every shape tried before wave 41 kept separate
  slots: a named int variable, an int temporary passed straight to a call (the shape of
  `fn_80036464`), an explicit cast, and brace-less `if` bodies. The difference reduced with `-=`
  shares it (wave 41).
- **The DOL mixes both behaviours.** A scan of the dtk assembly found 56 game functions that hold
  both conversion kinds. 23 of them share the slot (e.g. `fn_80036464`, `fn_800A4944`, JumpBoard,
  LongSpring and DashRing `HitCharacter`, Effect code at 0x804230xx). The other 33 keep them
  separate, as GC/2.7 does.
  - This was read as translation units built with at least two code generators, or with a
    2.7-like build whose allocator changed. Wave 41 shows one compiler doing both, depending on
    how the expression is written.
  - Reimplementations of MWCC (rayanht/mwcc, zcanann/mwcc-rs) might eventually allow a patched
    build.

A second, independent difference points the same way: **the order of float constants in
`.sdata2` under deferred inlining.**

- Units whose constructor inlines small helpers can match every function under GC/2.7 and still
  fail to link as written, because their float constants come out in a different order.
- The original pools them in **source definition order**: the constants of the helpers the
  constructor inlines come first, followed by those of the functions defined after it. Functions
  are still emitted in reverse definition order.
- GC/2.7 build 108 pools them in reverse definition order, the same order it emits functions in.
- Dropping `deferred` and writing the source in address order does not help. Every function still
  matches, but the constant order stays wrong and the strings move behind the floats.
- Workaround: an unused out-of-line function that inlines the helpers in the needed order makes
  the compiler pool the constants in retail order; the linker drops it. `Game/ElecSmallCube.cpp`
  and `Game/ScatteringWeapon.cpp` use this.

A third difference shows up in `Game/EnergyCore.cpp`:

- **Out-of-line `boost::checked_delete<T>` with the destructor in its normal place.** Retail keeps
  `checked_delete<EnergyCore>` out of line (0x80101368) and emits `~EnergyCore` where its definition
  is (0x80101A10).
- GC/2.7 keeps `checked_delete` out of line only when `~EnergyCore` is inline, and then emits the
  destructor right after it, moving 0x6C bytes. A non-inline destructor, out-of-class `inline`,
  class order, a class `operator delete` and `#pragma dont_inline` don't change that.
- About 110 out-of-line `checked_delete` copies in the DOL suggest this is how the game's compiler
  behaves generally, not a quirk of one unit.
- Workaround (source level): keep the destructor non-inline, add an inline helper that does the
  `delete`, and give `boost::checked_delete<T>` an explicit inline specialization that calls the
  helper. GC/2.7 then keeps `checked_delete` out of line with retail's code and leaves the
  destructor at its definition position. `Game/Rocket.cpp`, `Game/EnergyCore.cpp` and
  `Game/SetWeapon.cpp` (`Arms`) link this way. It reproduces retail's output but says nothing
  about how the original source was written or how the game's compiler behaved.

A fourth difference shows up in `Game/ScatteringRing.cpp` (`ScatteringRing::Instantiate`):

- Retail loads `request.count` after storing the launch direction to the stack. GC/1.3.2 through
  2.7 schedule that load above the stores; 3.0a3 and 3.0a5 keep it after them, as retail does.
  About 25 source shapes were tried without changing it.

These effects fit one later 2.7-era compiler build. If someone in the decomp community has a
CodeWarrior for GameCube build between 2.4.7 build 108 and 3.0a3, test it here first. Look for a
"2.7 patch", or early 3.0 alphas (a1/a2), with JumpBoard `HitCharacter` and ElecSmallCube. It would
probably let many otherwise-finished units link.



























































































## Symbol map caveat

The community `GUPE8P.map` and older Ghidra databases name about 13k functions by signature
matching against unrelated games. Examples are `cPlayer::PostPhysicsUpdate`,
`cFielder::UpdatePlay` and `FormationOffensive` (from *Mario Strikers*), `nw4hbm::*`,
`_J3DGraphBase::*`, `_TRK_Hollywood_Revolution::*` and `_os::OSGetStackPointer` on tiny getters.
These names are wrong for this game. Names backed by RTTI strings (`Player::Behavior::*`,
`Weapon::*`, `SonicteamUSA::*`) or by hand analysis are reliable.



























































































## Local tools (`.tools/`, not tracked)

| Tool | Command | Notes |
| ---- | ------- | ----- |
| objdiff GUI | `.tools/objdiff-windows-x86_64.exe` | Set the project directory to the repo root |
| m2c | `.tools/venv/Scripts/m2c.exe build/GUPE8P/asm/<unit>.s -f fn_XXXXXXXX` | First-draft C |
| REA | `.tools/rea.cmd analyze <exe> --provider ghidra` | Ghidra-backed analysis of the Sonic Heroes PC exe (x86 PE) for cross-reference; REA cannot open DOLs |

REA needs Node 24 (it rejects Node 25) and a JDK 21 in `JAVA_HOME`, and it refuses Ghidra install
paths containing `&`; a wrapper script can pin those and pass the install's 8.3 short path.



























































































## Repository tools added here

- `tools/cctest.py`: compiles one function under several compiler versions and flag sets, then
  compares it with the retail DOL with relocations masked.
  Example: `python tools/cctest.py f.c fn 0x80050FD4 --versions 2.6 2.7 "--flags=-O4,s|-O4,p" --show`.
- `tools/doldiff.py`: run after a SHA-1 failure; it lists the differing address ranges in the built
  DOL.
- `tools/pair_symbols.py`: pairs a unit's compiled functions with the retail ones and proposes
  names for the placeholders they reference (`--apply` writes them).
- `tools/reset_symbols.py`: turns names back into placeholders (`--match <substring>`, or
  `--stale Game/<Unit>`) so `pair_symbols.py` can pair them again after a type changes name.
- `tools/rename_symbols.py`: applies `0xADDR=Name` renames to `symbols.txt`.
- `tools/class_catalog.py`: lists the game's C++ classes from their vtables and RTTI records.
- `tools/unitstatus.py`, `tools/fndiff.py`: per-unit and per-function match status from objdiff.
  `unitstatus.py --flip` lists the units whose every function and data symbol is matched, which are
  the only units that can become `Matching` (see "Which units can be flipped today"), and it prints
  each unit's signed section-size drift against its `splits.txt` ranges.
- `tools/flipcheck.py`: relinks once per candidate unit and keeps only the ones whose `main.dol`
  hashes to retail's, so a flip is decided by the byte check rather than by inference (it compares
  SHA-1 itself, because `tools/doldiff.py` only prints and always exits 0).
- `tools/flipsym.py`: our object versus the retail split object of a whole unit, symbol by symbol,
  for the units that fail that check.
- `tools/dolwhy.py`: flips one unit, relinks, and explains the difference in `main.dol` word by
  word - differing ranges first, then branch targets resolved through `symbols.txt`, which is how a
  moved function is told apart from shifted code.
- `tools/textorder.py`: walks a unit's own `.text` in MWCC's emission order against retail's
  addresses and prints the functions that would not land where retail had them.
- `tools/fnstatus.py`: one row per symbol below 100% (address, size, match %), units ranked by the
  bytes still unmatched, so the cheapest unit to finish is at the top.
- `tools/fnside.py`: our object versus the retail split object of one symbol, instruction by
  instruction (`-c N` context, `-a` whole function). Both objects are relocatable and use the same
  symbol names, so the diff is symbol-relative and needs no addresses.
- `tools/uprobe.py` + `probes/<unit>.py`: replaces one function body with a spelling from a probe
  table, rebuilds only that unit's object and scores the instruction rows left against retail. The
  source is restored unless `--keep NAME` names the winner; `-p TABLE` runs a later round against
  the same unit. Tables also serve as the record of what was tried.
- `tools/pprobe.py`: `uprobe.py`'s tables compiled side by side from patched copies of the unit (the
  real source is untouched unless `--keep`); it adds whole-file replacements (`REPL`), header
  replacements (`HDR`) and renamed symbols (`SCORE` pairs) to the table format.
- `tools/shapesearch.py` (wave 44): the automatic search for one function on top of `pprobe.py`
  and `fnside.py`: scoped pragmas, declaration moves, splits and hoists, type toggles, side-table
  alternatives, flag sets and compiler versions, singly, as cross products (`--depth`) or by hill
  climbing (`--climb`), ranked by differing rows, rows ignoring branch targets and register-blind
  rows. See `docs/matching-gadgets.md` ("Shape search") and `--help`. `pprobe.py` now reads every
  build statement of `build.ninja` in one pass (`unit_builds()`), including those ninja wraps
  after `build $`, and takes the source path from it.
- `tools/symfill.py`: annotates the data symbols our object defines inside a unit's split that
  retail left unnamed in `config/GUPE8P/symbols.txt` (small-data accesses carry no relocation, so
  `pair_symbols.py` cannot pair them).
- `tools/ghidra/ImportDtkSymbols.java`: applies the non-placeholder names in `symbols.txt` to a
  Ghidra program, in headless or GUI mode.



























































































## Which units can be flipped today

A unit's `Object(...)` status follows its match percentages, and the link only has to keep
`main.dol` byte-identical: `build/GUPE8P/ldscript.lcf` has a single `MEMORY` origin and lays the
inputs out in `configure.py` order, section by section, with no per-unit addresses, so
`config/GUPE8P/splits.txt` ranges constrain the split objects and the report, not the link. Section
sizes therefore do not have to equal the retail split's - mwldeppc merges the same-named sections of
the objects, keeps one copy of duplicated template instantiations and drops code nothing references
(which is what the `FORCEACTIVE` list in the script exists to prevent). `Game/AdvSynopsis.cpp` is the
surprising case: its object has 3060 bytes of `.text` the retail split object does not have
(template instantiations of `Chao::CSD::RCPtr` and `boost` that retail's build put in neighbouring
units), and the relink is still byte-identical.

So the work list is not "units whose sizes already line up" but **units whose every function and
data symbol is matched**: `python tools/unitstatus.py --flip` prints them, ten of the 190
non-matching units when this was written, and `python tools/flipcheck.py <unit>.cpp ...` decides
each one by relinking. Only `Game/AdvSynopsis.cpp` passed, and it is now `Matching`.

For the failing units the difference is **placement inside the unit**, not how much code we have.
Each of our objects carries a single `.text` section (MWCC keeps the whole translation unit in one
section and puts a function's address in its symbol value; there are no per-function
`.text.<symbol>` sections), so MWLD can only lay a unit out where the compiler put things, and a
flip works when MWCC's emission order for the unit puts every function back at retail's address.
Two shapes show up once `tools/flipcheck.py` names the differing addresses:

- **The unit's own functions come out in another order.** Flipping `Game/EnemyMotion.cpp` changes 172
  words, all of them inside its own `.text` range `0x801A4430..0x801A54E8`, and each one is a branch
  whose target moved: retail keeps `__cl__Q25boost78function1<v,R19EnemyMotionEventArg,...>` at
  `0x801A5020`, between `UnkTree::find` and the tree's allocators, while GC/2.7 emits it after the
  tree's constructor instances. The instruction streams are identical, so objdiff never sees it, and
  `tools/textorder.py` is what shows it: it walks our object's `.text` in MWCC's emission order
  against retail's addresses and reports 31 of the unit's 70 functions in place.
  Much of what `tools/flipsym.py` calls "extra" belongs to this shape: the names exist in retail too,
  just in other units (`clear__Q25boost78function1<v,R19EnemyMotionEventArg,...>` is at
  `0x801A1A30`, `__ct__Q25boost17bad_function_callFv` at `0x80009FF4`), so our copies fold against
  them and their size costs nothing in itself - but MWCC emits them at the *end* of our unit, and
  those 0x22c bytes push the unit's own last functions (`insert_node`, `construct`, `allocate`,
  `size`) past retail's `0x801A54E8`, which is what actually breaks the link. The same holds in
  reverse for the `gap_*` records `flipsym.py` lists as missing: they are retail's unnamed records,
  not evidence of source we dropped.
- **The unit really does have code retail's unit did not have.** `Game/ResourceManagerTask.cpp` used to
  add the 8-byte `ResourceType__Fv` and `TaskType__Fv` `typeid` helpers (they existed only to create
  the RTTI records retail keeps in `.sdata`); nothing else in retail has those names, so they could
  not fold, and the 16 bytes shifted everything behind them. Including `<map_impl>` after `Tick`
  instead writes those records and the two `insert_unique` flags as data, which took the unit to
  retail's 64 functions, retail's size for every one of them and retail's 0x1720 for `.text`.
- **Two shared functions are generated at a different point of the template-instance run.** With
  `tools/fnorder.py` on that unit, 62 of the 64 functions stand in retail's order and only
  `fn_80012E90` (retail index 37, ours 32) and `fn_80013398` (retail 56, ours 33) are out of place,
  so all of `.text` is right except for those two addresses and the branches that reach them. Retail
  emits them inside the run of `__tree<std::pair<int, Resource*>, ...>` instances - after `comp__` and
  after `erase__` - as if they were members generated at their use point. GC/2.7 does not let the
  source move them there: written as ordinary `extern "C"` functions the two come out as one adjacent
  pair wherever their definitions stand (at the head of the unit they land at 32/33, after `Tick` at
  the end of the instance run, at the end of the file first of all); written `inline` they stay a
  pair; written as friends of a scratch class template with the untouched out-of-line member of
  `Game/CameraFactory.cpp` - the shape that does put that file's `fn_8000CF60`/`fn_8000CF6C` group
  where retail has it - they separate, but to 24 and 66 of 68, with four functions too many. Their
  place follows the compiler's generation order, not the source's.

Retail's split objects carry no `WEAK` symbols at all while ours mark their duplicate template
instantiations `WEAK` (23 in `Game/csdRW`, 8 in `Game/ResourceManagerTask`); mwldeppc folds those
against the unit that names them, which is why their bytes cost nothing while their place costs
everything.

So the remaining candidates are an emission-order puzzle plus, in most of them, retail's unnamed data
tails. Measuring that order needs `tools/fnorder.py`, which reads the function symbol values of our
single `.text` and lines them up against retail's sorted range (mwldeppc lays a unit out in that
order and folds duplicates, which is why `tools/textorder.py`'s size-only view is not enough);
`tools/dataorder.py` does the same for one data section of one unit. The drift table, re-measured
with those tools:

| Unit | `.text` drift | other section drift |
| ---- | ------------- | ------------------- |
| `Game/EnemyMotion` | +532 | `.data` +80, `.rodata` +106, `.sdata` +24, `.sbss` +9, `.sdata2` -4 |
| `Game/CameraManagerUnit` | +1780 | `.data` +68, `.rodata` +46, `.sdata` +16, `.sbss` -3, `.sdata2` -4 |
| `Game/ResourceManagerTask` | +0 | `.bss` -4, `.rodata` -2, `.sdata2` -3 |
| `Game/TextureUVAnimManagerTask` | +164 | `.data` -4, `.rodata` -5, `.sdata` -2, `.sdata2` -4 |
| `Game/CameraManager` | +944 | `.data` +36, `.rodata` +10, `.sbss` -3 |
| `Game/WeaponLockonBase` | +2668 | `.data` +128, `.rodata` +125, `.sdata` +32, `.sbss` +1 |
| `Game/ItemIconManagerTask` | +1164 | `.sbss` +25, `.data` +24, `.sdata` -4, `.rodata` -2 |
| `Game/AdvFolder` | +732 | `.data` +24, `.rodata` -10, `.sbss` -7, `.sdata2` -4 |
| `Game/csdRW` | +568 | `.data` +152, `.rodata` -6, `.bss` -7 |

`Game/EnemyMotion` and `Game/ResourceManagerTask` remained the two to attack (wave 42 flipped the
second, and `Game/AdvFolder`; see "Levers measured in wave 42"). The first is pure
(Wave 42: `Game/CameraManagerUnit`, `Game/WeaponLockonBase` and `Game/csdRW` now link; see "Link
blockers resolved in wave 42" below. `csdRW`'s hole was a second translation unit.)

`Game/EnemyMotion` and `Game/ResourceManagerTask` remain the two to attack. The first is pure
placement in a unit whose functions all match, so the question there is how to make GC/2.7 emit the
same set of inline definitions in that translation unit as retail's did (retail emits only
`__cl__Q25boost78function1...` inside the range and keeps `__dt__`, `clear__`, the `std::exception`
and `boost::bad_function_call` members in the units that name them at `0x801A19E8` and `0x80009FF4`).
The second is down to the two shared helpers above plus nine bytes of retail's data tails, measured by
`tools/dataorder.py`: 2 B after the last string pool entry of `.rodata`, 4 B after the manager object
in `.bss`, 3 B after the pool constant in `.sdata2`, and in `.sdata` the two `insert_unique` flags
where retail has them after the three RTTI records instead of before them. `Game/csdRW` is the third
candidate and a different shape: its `.data` is 152 bytes short of retail's because retail's copy
holds three Chao/CSD vtables (`__vt__CPlatformRW`, `__vt__CMemoryAllocRW`, `__vt__CTexListRW2`, with a
4-byte hole between the second and third) whose classes no header of the repo declares, and flipping
it shrinks the DOL's own header by 32 bytes - the first differing words are in `_rom_copy_info` and
`__init_registers`, so a flip there has to keep the section table exactly as it is.



























































































## Code-generation floors found by probing

Spelled-out in `probes/`; each floor was confirmed by compiling many source spellings, not by
reading the disassembly once. In all of them our object has retail's instruction count, immediate
values and call targets, and only the scheduler order or the saved-register choice differs, which
GC/2.7 does not expose to the source.

| Unit | Symbol | Rows left (of) | Shapes tried | Residual |
| ---- | ------ | -------------- | ------------ | -------- |
| `Game/MemoryCardCrypt` | `Crypt__7CardDesFPCcPci` | 18 (218) | ~170 | MWCC list-scheduler order in the S-box gather |
| `Game/PadButtons` | `fn_80356190` | 5 (33) | 16 | counter and pad parameter trade saved slots |
| `Game/PadButtons` | `fn_80356260` | 15 (88) | 28 | saved-register permutation of the loop locals |

(Wave 44: both `Game/PadButtons` rows were source shapes and the unit links; see "Levers measured
in wave 44".)

`Game/TGiNumberDisplay` is the counter-example worth remembering: two spelling changes (the
bottom edge added at the store, and `-total / 2.0f` instead of `-total * 0.5f`) took `fn_800BC7BC`
from 17 mismatched rows to 0 of its 220 instructions, so always probe before writing a floor.

Two measured callback levers now account for several exact matches. If retail preserves an input
pointer in `r3`, a source declaration that returns that pointer can be required: the `void` form
lets GC/2.7 reuse `r3` for a temporary and changes the whole allocation. This matched helpers in
`Game/RwCpp07`, `RwCpp09`, `RwCpp17`, `RwCpp18`, `RwCpp19`, `RwCpp25` and `RwCpp46`. Likewise, a
wrapper that drops an existing argument or an indirect callee's result often shifts every temporary
one register down. Forward the argument and result explicitly, using cross-unit declarations where
available; `Game/TMessageDisp.cpp`'s declaration of `fn_80473CE0` identified its `path` argument and
`RtCharset *` result. Check callers after these corrections: the right signature should not add
instructions at the call site.

`#pragma scheduling off` is useful but not universal. It made `Game/RwCpp16`'s `fn_804533E0` and
`Game/EffectScreenBlurRW3`'s `GetParam` instruction-identical, while regressing the prologue and
call setup of `Game/RwCpp16`'s `fn_804535C8` and the axis rotation in
`Game/UnkAxisRotation_80049778`. Keep it scoped to one function and measure each use.



























































































## Source levers measured in wave 39

Each of these took a function from a few rows to zero, and most of them finished a unit. The probe
tables in `probes/` keep the shapes that were tried; `python tools/pprobe.py -u Game/<Unit>` runs a
table's variants side by side (it also takes whole-file and header replacements, see its
docstring).

- **Saved registers go to the locals in declaration order, then to the parameters.** The first
  local declared gets the highest free register, the next one the next, and `this` and the other
  parameters come after them. `Game/PlayerPath.cpp` (`ChooseBranch`: the branch pointer declared
  before the result), `Game/TTextureChange.cpp` (`GetFrame`: the frame table declared after the
  counter; the same holds for the scratch registers r5 to r8) and `Game/CameraMotion.cpp` match
  through it. A parameter that retail keeps *between* two locals is a local too: a typed pointer
  made from a `void *` parameter is one (`fn_8000F9E8`), a copy of a parameter of the same type is
  merged back into the parameter and does not count.
- **`const` on the pointee decides whether loads may move above stores.** Through a pointer to
  const GC/2.7 moves a load above an unrelated store (the prologue's `stw r0`/`stmw`, a member
  store); through a pointer to non-const it leaves the load where it is written. The const-ness is
  read from the *parameter's declaration*: no cast or local in the body hides it. Retail has it both
  ways, so each case names the true signature: `const` added for `fn_800A9E1C`
  (`Game/PlayerMotion.cpp`), `fn_80173CD4` (`Game/PjsEventActionManager.cpp`) and `fn_8000F9E8`;
  `const` removed for `Chao::CSD::CProject::iterator::operator*` and for the description parameter
  of the `EffectGlobalParam`, `EffectLensFlare`, `EffectArranger` and `EffectShimmer` constructors
  (a constructor's `this` is never const, so the member stores and the description loads only stay
  in source order when the description is non-const too).
- **A value read through an inline function is a compiler temporary, and it is coloured apart from
  a named local.** `fn_8016F4E8` (`Game/SaveRecord.cpp`) needed the stage id from an inline getter
  to get r30, `GoalAction::SaveResult` the table entry from an inline lookup to get r5.
- **An inline call among a call's arguments is evaluated first.** `fn_80193790`
  (`Game/FlyerCommonBase.cpp`) forms its third argument before its second because the third is the
  inline `Enemy::GetHomeRotation()`. The same shows from the other side in
  `WeaponStickBase::fn_80067918`: the flags' address is formed after the bit is loaded because the
  test stands in an inline member that calls the out-of-line bit test directly.
- **A float constant in a product or sum is loaded first unless it has a name.**
  `float speed = -50.0f; z += dt * speed;` loads `dt` first, `z += dt * -50.0f` loads the constant
  first whatever the operand order (`MoveSlide` in `Game/VehicleGun.cpp`, `MakeSearch` in
  `Game/PlayerPath.cpp`).
- **A default assigned before a test, with the tested value in a local of its own**
  (`fn_80228348`, `Game/GrindGadget.cpp`) gives `li` default / load / compare / `li` override where a
  ternary or an if/else swaps the two registers.
- **An unused trailing parameter is visible at the call site.** `folderPause`'s constructor keeps
  the player in r5 across another load because it passes it to `InitScenes`, which never reads it.
- **Where a function is emitted tells what kind of function it is.** After each function GC/2.7
  emits the inline functions that function referenced first, last reference first; after the unit's
  last function come the out-of-line members of class template instances and the inline virtuals
  that a late vtable needs. `Game/PlayerBase.cpp` would not link until `CharInfo`'s slot 0x0C was an
  inline virtual taking its parameter and the player's state bits were an instance of a class
  template with a non-inline constructor (`Game/UnkWords_8007A4D4.h`, probably the library's bit
  set).
- **GC/2.7 calls the right operand of `|` first** (`PathImpl::Search`).
- **objdiff's 100% does not compare relocation targets or branch senses closely enough to trust.**
  `Game/EffectArranger.cpp` had a condition inverted (`beq` for `bne`), `Game/EffectShimmer.cpp` a
  shift of 10 for 22 and `Game/PlayerPath.cpp` two calls in the other order while their functions
  showed as matched. Flipping a unit whose functions all match and running `tools/doldiff.py` names
  the words that differ.

- **The stores of one statement run may be reordered, the registers are not.** GC/2.7 moved the
  store of the winner above the two counters' stores in `Result2PAction`'s constructor, but numbered
  the scratch registers in source order; only the source order `rounds++; wins[n]++; winner = n`
  gives retail's registers (24 orders probed, `probes/Game_Result2PAction.py`).
- **A member read through an inline function keeps the conversion of its return type.**
  `FindFreeChannel` (`Game/AudioManagerTask.cpp`) narrows the channel's priority again before the
  equality test (`clrlwi r0,r0,24`) and keeps the age in r0 only when both are read through inline
  getters; the back end's calls behind a null test load their arguments first only as inline
  functions. Its two loops also needed their locals declared in the order of retail's scratch
  registers with the assignments in another order.
- **An unset tail of a struct shows only in the frame size.** `Result2PAction`'s constructor had a
  frame 16 bytes short until its local load request got the sixth word the file system's request
  has (`Game/TBGRead.h`).
- **A copy-constructed local orders a call's arguments.** `Helicopter::CatchPlayer` sets the result
  pointer before the line's address only when the line is a local built with the struct's
  out-of-line copy constructor; a reference to the temporary or the nested call swaps them or moves
  the result's stack slot.
- **A `float` return type instead of `double` removes a rounding before the store.**
  `fn_8040F8FC` returns `float` for `Helicopter::UpdateTilt` (`stfs` before `frsp`).
- **A grouping decides the register of a sum's operand.** `next = motion + (base - 1); step++;`
  (`ShadowMotion::Step800B2EA4`) is the only one of some sixty forms that keeps the motion in r5
  and adds base to it in retail's operand order.
- **A class's out-of-line constructor and destructor are emitted where they are defined.**
  `Game/PlayerShadowMotion.cpp` has the IK slot's constructor and destructor, each followed by the
  inline functions it calls, between two ordinary functions; written in the class they come out
  behind the owner's constructor. An `inline` definition outside the class does not move them.
- **Function template instances at the end of a unit come out in the reverse of the order of the
  templates' first declarations**, behind the members of class template instances
  (`Game/EggPawn.cpp`: a forward declaration ahead of the header that declares the others).
- **A dead reference orders weak copies.** `if (false) { GetPosition(); }` ahead of the statement
  that calls `GetRotation()` first makes GC/2.7 emit the two weak functions in retail's order
  without code (`EggPawnBase::vfSet_0x1C`); `(void)&Enemy::GetPosition;` does the same but leaves
  a member pointer in `.data`.
- **Duplicate strings and 8-byte padding inside a unit's sections mean several translation
  units.** `Game/Mission.cpp` held two copies of `"Mission::Mission"` and of
  `"Memory allocation failure"`, a second RTTI record of `Mission` and a zero word that no source
  produced: retail has four units there (`Game/CountMission.cpp`, `Game/Mission.cpp`,
  `Game/MissionTable.cpp`, `Game/MissionManagerTask.cpp`), each section padded to 8 bytes. Split
  that way, three of them match without the `typeid` helper functions the combined unit needed.
- **An inherited inline virtual is emitted behind the class's own virtuals.** The address two
  vtables shared (0x8017B5A0) was `EnemyMoveFunc::vfMove_0x24`, emitted in `Game/EggPawn.cpp` for
  `EnemyMoveCommon`'s vtable, which does not override it; a label alias in `symbols.txt` had hidden
  that until the unit was linked from source.

Residuals that no shape changed, each seen in more than one unit (so probably the later compiler
build described above):

- a loop's strength-reduced offset initialised by copying the zeroed counter (`li r29,0` ...
  `mr r31,r29`), where GC/2.7 emits a second `li`: `Game/ClumpUpdater.cpp` (`fn_80015570`),
  `Game/folderTargetWindow.cpp` (constructor), `Game/TTextureChange.cpp` (`Setup`). This one is
  a source shape after all, see "Levers measured in wave 40": `Game/DiablonExecuter.cpp` and the
  two pool getters of `Game/UnkCollisionQuery_80020D40.cpp` match with the loop in an inline
  function, so the three units left here are worth the same try;
- `this` in r31 and a pooled `.rodata` base in r30 (`Game/GiGameOver.cpp`,
  `Game/TGiCommandWindow.cpp`): a string that goes through a value of its own flips the pair but
  then takes a scratch register from a constant (wave 43: `TGiCommandWindow` matches with the RCPtr's own test
  written out instead of its inline `Get()`, see "Source levers measured in wave 43");
- `this` or a float parameter in the first saved register with declared locals after it
  (`EggShadowAndroid::vfDisp_0x64`, `fn_8029EB5C`);
- a switch whose arms were still separate blocks when it was lowered and were joined afterwards
  (`MemoryCard::PollOpen`), and two constant returns kept as branches (`fn_801E7094` in
  `Game/Target.cpp`). (Wave 43: `PollOpen` matches with a dead store in each of the
  arms and `opt_dead_assignments` and `opt_propagation` off around it.)



























































































## Source levers measured in wave 40

- **Two "floors" were the const lever.** `Game/EnemyArea.cpp`'s `Contains` and `fn_801A69A0` (26
  shapes each in wave 39, once listed above as prologue scheduling) match with the point and the
  character declared as pointers to const: the loads then move above the prologue's stores. The
  other way round, `EffectParticleRW3`'s and `EffectLensFlareRW3`'s constructors need a description
  that is *not* const in the constructor's own parameter (the callers cast), whatever an inline
  reader further down takes. Try both const-nesses of every pointer parameter before writing a
  scheduling floor.
- **An inline function for a doubly indirect value orders two scratch registers.** The tree
  rebalancing `fn_8000CD64` (`Game/CameraFactory.cpp`) keeps the parent in r4 and the grandparent
  in r5 only when the grandparent comes from an inline function of its own (`Grand(x)`), not from
  `Parent(Parent(x))` or from named locals (31 earlier shapes).
- **A callee that rounds its own result returns float.** `fn_80016260` ends in `frsp`; declared
  `float`, `Event::Tick` (`Game/EggLastMechAIState.cpp`) stores the angle unrounded (`stfs f1`) and
  rounds a second copy for the subtraction, as retail does. `Game/ArkCannon.cpp`'s `Aim` gets the
  same store with `fn_8040F8FC` as float but then differs in more float registers.
- **`#pragma pool_data off` around one function** gives a `lis`/`addi` pair per constant where the
  rest of the unit reaches its constants through one pool base (`EffectParticle3DRW3`'s
  constructor).
- **A const local pointer is not merged back into what it copies.** `Impl *const self = this;`
  with `s32 *const value = data;` gives `ProcessEvents` (`Game/UnkMotion_8022F058.cpp`) retail's
  saved registers in declaration order (this above the value); the plain copies are merged away.
  A const copy of an ordinary local is still merged (`fn_8009339C`, `Game/PlayerUtil.cpp`).
- **Function-local statics show in `.sbss`.** A flip of `Game/EggLastMechAIState.cpp` failed on
  r13 displacements only: a guarded static of a class type is laid out guard first and numbered
  two apart (`s_state$417`, `init$419`), a guarded `float` value first and numbered one apart
  (`s_time$719`, `init$720`), and a 4-byte hole behind an instance means the class has a member
  nothing reads. `tools/dataorder.py --section .sbss` shows all three.
- **An exception record out of step with the code.** In `Game/EffectLensFlareRW3.cpp` and
  `Game/EffectManagerRW3.cpp` retail has one function's code last in the unit and its `extab`
  record right behind the record of the first function that calls it. GC/2.7 puts both where the
  function is defined (out of line) or both behind the caller (inline); no shape tried splits
  them, and it is all that keeps the two units from linking. (Wave 42: the records are in
  GC/2.7's own generation order; see "Exception records out of step with the code".)



























































































## Levers measured in wave 40

Several residuals that the sections above put down to the later compiler build were source shapes.
Try these before recording a floor:

- **Prologue and store scheduling is the `const` lever, in both directions.** A load that retail
  has *behind* the prologue's `stw r31` or behind member stores means the object is reached through
  a pointer or reference to non-const; a load retail has *above* them means const.
  `EnemyStatusCommon`'s slot 0x98 (attacker as `boost::shared_ptr<CharInfo> &`, which flipped the
  unit), `EffectObject`'s constructor (description as a pointer to non-const: the four colour
  loads stay behind the stores) and `fn_8003FAC4` of `Game/TPjsCsd.cpp` (`const TPjsCsd &`) were
  all recorded as compiler differences. `ScatteringRing::Instantiate` (the "fourth difference"
  above), `Game/EnemyArea.cpp` and `Game/EnemyParamCommon.cpp` describe the same symptom and have
  not been retried with it.
- **`mr` from the zeroed counter means the loop was in an inline function.** Written in place,
  GC/2.7 starts the loop's second induction variable with its own `li`; inlined from a function
  (`LinkPool` in `Game/UnkCollisionQuery_80020D40.cpp`, `SetUpBehaviors`/`TearDownBehaviors` in
  `Game/DiablonExecuter.cpp`) it copies the zero that is already in a register. That flipped
  `Game/DiablonExecuter.cpp`.
- **A member read into a local decides the operand registers of a comparison.**
  `int area = m_area; if (area != m_baseArea) { m_area = m_baseArea; ...` loads `m_area` into r3
  and `m_baseArea` into r0 (`UnkModel_801A3E9C::Part::SetAlpha`); the two members compared
  directly, or two locals, swap them.
- **`new T(...)` and operator new plus the constructor called by its symbol colour differently.**
  The compiler's temporary for a `new` expression took r29 in `StageManager::Start`; a local that
  receives `operator new` and then the constructor's result took retail's r28.
- **`x += a + b` and `x = x + a + b` add in different orders** (`EffectObject`'s constructor:
  the first adds the constant last, as retail does).
- **Members of class template instances are emitted template by template, in the order the class
  templates were first declared, and inside one template instance by instance.** With one class
  holding all of a vector's out-of-line members, a unit with two vector types gets all the members
  of one vector and then the other's. Retail's `Game/StageCameraPostProcess.cpp` has `erase`,
  `insert_n` and `reserve` of both vectors first and `destroy_all`, the destructor and `data` of
  both after them: two class templates, the growing members in the class between the vector and
  its storage. `MSL_VECTOR_MIDDLE_MEMBERS` in `<vector>` does that (the middle class is forward
  declared ahead of the storage class, which is what puts its members first) and gives that unit
  retail's function order. `Game/ItemIconManagerTask.cpp` records the same symptom.
- **Exception tables are written in code order, always.** `Game/EffectObject.cpp` has every
  function matching and retail's code order within reach (the two operator deletes defined out of
  line ahead of `~EffectCommandExec` under `#pragma auto_inline on`, so that the deleting
  destructors still inline them), but retail's tables are in another order than its code
  (`Update`, `~EffectCommandExec`, `ParseCommands`, ...), so the unit differs in `extab` and
  `extabindex` either way. `Game/EffectManager.cpp` shows the same. (Wave 42: true of GC/2.7, but
  the linker is not bound by it; see "Exception records out of step with the code".)
- **`fnside.py` rows that differ only in a branch's printed target are not differences**: the
  target is printed as an offset in the object, and it moves when the function order differs.



























































































## Source levers measured in wave 41

- **The shared float/int conversion slot is a source shape (A).** The speed-table interpolation
  written in one expression, `speed += (table[level + 1] - speed) * (x - level);`, gives the
  float-to-int conversion of the level and the int-to-float conversion back their own stack slots
  (the frame grows by 0x10 and the float registers renumber). Written
  `float delta = table[level + 1]; delta -= speed; speed += delta * (x - level);`, GC/2.7 shares
  one slot and numbers the float registers as retail does (the level's value f2, the difference
  f3). This was the "compiler version" blocker of the open question above. It flipped
  `Game/LongSpring`, `CircusBall`, `DashPanel` and `TGiHdGage`, and then `Game/DashRing`,
  `JumpBoard` (both of its interpolations), `Spring`, `SpringPanel`, `Catapult` and `StretchGrass`.
  Expect `@N` renumbering in the unit after the change (`tools/pair_symbols.py --apply`).
- **Conversion slots are handed out in argument-evaluation order (B).** Right to left, except that a
  first argument computed in place goes ahead of the second; masking that value into a named
  local first restores the strict order (`Game/EffectObjectUSA.cpp`: blue, green, red, then alpha
  in the highest slot). In `Game/EffectParticleUSA.cpp` the same colour block had retail's slots but
  two scratch registers swapped (the alpha byte and the clump's offset, r7/r8) with the alpha
  local as `u32`, `unsigned long`, `int` or `const`, declared anywhere, with copy propagation on or
  off; **the local's type decides it**: as `u8` (or `u16`) holding the masked byte it takes r7.
- **A struct returned by value and then copied into a local costs a copy and frame space.**
  `Mtx34f inverse = f(&matrix); g(&inverse, ...)` copies the call's return slot into the local
  (a 48-byte word loop); `g(&(const Mtx34f &)f(&matrix), ...)` passes the return slot on, as retail
  does. That copy was the 0x30-byte frame difference of `EffectLocusRW3::BuildVertices`, which its
  header had put down to the conversion slot; once the frame is right its twelve conversions take
  retail's slots.
- **Variables that the cases of a switch share are declared together at the top.**
  `Effect::System::EffectRay::Generate` and `EffectParticle::Generate` got retail's saved
  registers once the shape pointer (and EffectRay's description) were declared ahead of the count,
  and retail's float registers once the spread, angle and size floats were declared at the top of
  the function (ahead of EffectParticle's speed) and assigned in the cases; declared in each case,
  every case numbers them differently. Three smaller shapes in the same functions:
  `angle -= spread / 2.0f` (the `* 0.5f` form swaps the `fnmsubs` operands); the height's `0.0f`
  assigned between the sine and the cosine calls (it lands in the angle's register there); and the
  radius pick as a conditional expression (`float r = c ? a : a * Random();`), which loads the
  radius straight into the result's register where an if/else copies it with `fmr`. Their
  conversions share slots as retail's without lever A.
- **The constructor lever (wave 40) again.** `EffectRay`'s constructor keeps every description load
  behind the store before it only with the description parameter non-const (its caller casts; the
  mangled name in `symbols.txt` follows the declaration).
- **An inline destructor whose code sits in the middle of a unit was defined out of line.**
  `EffectParticleUSA`'s destructor is between its `Update` and its constructor in retail; written
  in the class, GC/2.7 emits it after the unit's last function (a late vtable's inline virtual);
  defined out of line between the two, it lands where retail has it and the unit links. The
  out-of-line declaration stands behind `EFFECT_PARTICLE_USA_IMPLEMENTATION` in
  `Game/EffectManagerPJS.h`: taking an inline function out of a header that many units include
  renumbers the compiler's `@N` locals of all of them (by two here).
- **An unused function that orders constants must not instantiate anything.** `Game/StretchGrass`'s
  `LaunchDirectionOutOfLine` (the unused-function trick for `.sdata2` order) built its vector as a
  temporary, `*d = Vec3f(0.0f, 0.0f, 1.0f)`; the temporary calls the weak `__ct__5Vec3fFfff`, which
  the linker then placed in this unit (first in link order) ahead of the copy
  `Game/ElecSecurityCode.cpp` places at 0x80157A5C, 0x10 bytes too many. A local
  (`Vec3f v(0.0f, 0.0f, 1.0f); *d = v;`) is built inline and pools the same constants.
- **Exception records out of code order, two more units.** `Game/EffectRay.cpp` and
  `Game/EffectParticle.cpp` now match every function but have retail's executor `operator delete`
  code last in the unit with its `extab` record right behind `Generate`'s, the shape of
  `Game/EffectObject.cpp`; they stay NonMatching. (All six link since wave 42, below.)
- **`#pragma opt_propagation off` (the wave 41 lever) did not help here.** Around
  `EffectParticle3DUSA::Update` it took the function from 5 rows to 19 (the inline setter's
  parameter copies keep float registers of their own), with or without named copies of the alpha,
  the counter, the particle, the model or the scale; around `EffectLocusRW3::BuildVertices` it
  changed nothing.



























































































## Levers measured in wave 42 (link blockers)

Five units whose functions all matched now link: `Game/NpcControlNoControl`,
`Game/DeltaMorphAnimManagerTask`, `Game/HeavyDogCtrlUnit`, `Game/ItemIconManagerTask` and
`Game/csdmProject`. Their header comments give the details.

- **When GC/2.7 makes a vtable.** A class with a key function (its first virtual that is neither
  inline nor pure) gets its vtable, RTTI record, base list and RTTI name when the key function is
  compiled, so in reverse definition order under deferred inlining. A class without one got them,
  in a probe, at the first compiled function that inlines its constructor (between the vtables of
  the two key functions compiled around it), and in `Game/NpcControlNoControl` (no constructor
  inlined, only its destructor) behind every other vtable. A class template instance gets them
  when it is first used in compiled code as well, and a key function does not change that (a
  destructor declared in the template and explicitly specialized: the vtable stayed where it
  was). An explicit specialization of the whole class is an ordinary class and follows the
  key-function rule.
- **A base class whose virtuals are inline weak copies.** `ControlBase`'s destructor, its slot
  0x18 and its vtable sit in `Game/NpcControlNoControl`, the first unit in link order that uses
  them, and retail has NpcNoControl's vtable and RTTI name ahead of ControlBase's. Defining
  ControlBase's virtuals `inline` out of the class in that unit (the shared header keeps them out
  of line for everyone else) removes its key function there, so its vtable comes last, as in
  retail. The `shared_ptr` destructors are left inline in that unit (no
  `BOOST_SP_EXTERN_COUNTED_DESTRUCTORS`), which keeps `~ControlBase` out of line in
  `~NpcNoControl` as retail has it; their weak copies fold into the earlier units'.
- **Pragmas do not scope inlining under deferred code generation.** `#pragma inline_depth`,
  `dont_inline`, `always_inline` and `inline_bottom_up` around a function change nothing; the
  state at the end of the file applies to every deferred function. So GC/2.7 inlines an inline
  function at every call or at none. `Game/DeltaMorphAnimManagerTask`'s `fn_801DE0EC` needed the
  pair's destructor inlined for one temporary while the tree calls it out of line: the temporary
  is built as a stand-in struct with the value's layout and a trivially destroyed second member,
  and a dead `if (false)` value of the real type keeps the pair's destructor emitted behind the
  function.
- **`#pragma defer_codegen off` compiles a function at once.** Its code is emitted ahead of every
  deferred function (and the linker drops it when nothing calls it), and the constants it pools
  are pooled at that point. A namespace-scope const that code reads from `.sdata2` is emitted when
  its definition is read, ahead of every literal that deferred code generation pools; an unused
  function compiled at once at the top of the file pools the unit's literals first, and the const
  defined at the end of the file then lands behind them (`Game/HeavyDogCtrlUnit`'s
  `kMaxLaunchers`, the `.sdata2` difference that held the unit since wave 40). The int-to-float
  conversion constant is pooled after the literals of its function, so a double literal that
  follows it needs a function of its own. (Placed at the end of that large file, the block came
  out behind the deferred functions instead and the const moved to `.sdata`; at the top it works.)
- **Two vector types: two class templates.** `MSL_VECTOR_MIDDLE_MEMBERS` (wave 40) also linked
  `Game/ItemIconManagerTask`; its `push_back`, `insert_n` and `reserve` symbols are `__vec_middle`'s.
- **A member template instance that another unit calls.** GC/2.7 emits member template instances
  as local copies. `Game/csdmSceneList.cpp` calls `Game/csdmProject.cpp`'s pair conversion to the
  multimap's value, so linking csdmProject from source failed (undefined symbol). With
  `MSL_PAIR_CONST_FIRST` the conversion is a constructor of the value type's own, a weak global,
  and the symbol was renamed to it.
- **Stand-ins for functions the linker dropped, in bulk.** csdmProject's remaining order
  differences were all inline functions that retail emits behind functions it later dropped. One
  unused function per place, defined where retail emits the group and referencing the group's
  members in the reverse of their emitted order (deferred inlining emits a function's out-of-line
  callees last reference first, each followed by its own), put every one of them back.
- **One end node constructor shared by several trees.** With `MSL_TREE_END_NODE_NAME` every tree
  of a unit shares one end-node constructor, emitted behind the first tree whose members the unit
  instantiates. csdmProject instantiates CScene's node map (whose members the linker drops) before
  the scene list's map, so the constructor came too early; `MSL_TREE_END_NODE_PER_TREE` gives each
  tree its own.
- **Still blocked: `Game/EggMecaModeCtrlUnit`.** An explicit specialization of the bombs' control
  block class with its destructor as key function puts that vtable where retail has it, but two
  RTTI names stay early: `typeid` in a non-template function creates its record when it is read
  (retail creates checked_deleter's when the template's `get_deleter` is compiled, last), and
  sp_counted_base's late vtable is made at the control block's inlined base constructor (retail
  names it behind the control block). See the unit's header comment. (Wave 43: it links with weak
  mode vtables and the plain boost control block; see "Levers measured in wave 43".)



























































































## Exception records out of step with the code (wave 42)

Seven units with exception tables have one or more functions whose code stands after the unit's
own functions while the function's `extab` record stands right behind the record of the function
that first needed it: `Game/EffectRay`, `EffectParticle`, `EffectLocus` (the executors' operator
delete, named by `Generate`'s or `AddPoints`' DELETEPOINTER action), `EffectManagerRW3`
(`EffectElement::operator delete`, behind `CreateElement`), `EffectLensFlareRW3` (the lens flare
parameters' constructor, behind the element's constructor), `EffectObject` (`~EffectCommandExec`
behind `Update`, the two operator deletes behind `ParseCommands` and the constructor) and
`EffectManager` (four boost template instances behind `Launch`). A scan of the dtk assembly
(index entries whose records are not in ascending order) finds no other unit among the 61 that
have exception tables.

- **The records are in GC/2.7's own order.** With the natural source (inline operator deletes,
  emitted behind their first user), `EffectRay`, `EffectParticle` and `EffectLocus` already had
  retail's record order exactly; only the code of the out-of-line copy differs, and the index
  (`extabindex`) follows the code, not the records.
- **The linker makes exactly this split.** A probe whose function is put in a code section of its
  own (`#pragma section RX ".text$5"`, `__declspec(section ".text$5")`) links with that
  function's code after all of `.text` while its record stays where the compiler wrote it, and
  its index entry moves with the code: mwldeppc keeps `extab` in input order and lays `extabindex`
  out in code order. The original build evidently emitted these copies into sections of their own
  that its link put right after the unit's code; dtk's link script puts any second code section
  after all of `.text`, so that cannot be reproduced from the source.
- **GC/2.7 cannot split them.** Probed and ruled out (all give code and record together): every
  compiler from GC/1.2.5n to 3.0a5.2 (3.0a3 with `-ipa file`/`function` too); deferred and
  non-deferred inlining; `#pragma defer_codegen`, `inline_bottom_up`, `auto_inline`,
  `dont_inline`, `internal`, `force_active`, `no_tfuncinline`, `def_inline_tfuncs`, `optEH`,
  `optEH2` (`delete_exception off` drops the action and the copy); `__declspec(section ".text")`
  and `#pragma section` with `.text` (merged into the one section); the function as a member of a
  class template (in class: behind the user; out of class: code and record at the end), explicit
  instantiation, `inline` on the declaration or the definition, definitions before or after the
  first use. MWLD keeps a dropped function's record out (also when a strong definition elsewhere
  wins), keeps the first of two weak copies in two objects in place, and of two weak definitions
  of one name in one object keeps the last with its own record; a partial link (`-r`) keeps the
  first copy in place.
- **The fix: `tools/tailcode.py`,** a post-compile step (`tail_code` in `configure.py`, the way
  `tools/extabpad.py` patches `Gecko_ExceptionPPC`). It moves the named functions' code to the end
  of the object's `.text` in the order given and updates the symbol values, the `.text` relocations
  and the order of `extabindex`; `extab` and every instruction stay as compiled. The source is
  written so that GC/2.7 generates the functions in retail's record order: the inline operator
  deletes as they are (`EffectRay`, `EffectParticle`, `EffectLocus`); `EffectElement::operator
  delete` defined between the destructor and `CreateElement` (`EffectManagerRW3`); the parameters'
  constructor `inline`, defined ahead of its callers (`EffectLensFlareRW3`; defined out of line
  right before the element's constructor instead, its 12-byte aggregate initializer, which GC/2.7
  creates where it parses the function, moves behind the unit's other `.rodata`);
  `~EffectCommandExec` defined right before `Update` (`EffectObject`). All six units link.
  `Game/EffectManager.cpp` has the same shape for its boost instances and could use the step too.

Two data-order rules came out of the same units:

- **Weak vtables first.** GC/2.7 writes a unit's weak vtables (classes whose virtuals are all
  inline), each with its RTTI and followed by its inline virtuals, ahead of the strong ones, in the
  order the functions first need them (inside one function, last reference first). A class's RTTI
  name comes before its base's when the base's RTTI is created with it. `EffectRay` needed its six
  command destructors inline (the top and last ones through `EFFECT_RAY_COMMANDS` in
  `Effect/System/EffectCommandExec.h`) so that their vtables precede `EffectRayExecUnit`'s, and the
  generation quantity and friction commands' destructors declared there so that it refers to the
  particle unit's vtables instead of writing weak copies whose RTTI came first and put
  `EffCmdSingleExec`'s name ahead of the width command's.
- **The first strong vtable early in `.data`.** Of a unit's strong vtables, the one whose key
  function (the class's first *declared* non-inline virtual) is compiled first is written ahead of
  the data the compiled functions create (jump tables), the rest at the end of `.data`, in
  key-function compile order (a probe with two classes and two functions with jump tables).
  Compiling `~EffectCommandExec` second put its vtable first in `EffectObject`; declaring `Update`
  before `~EffectObject` (both override `EffectElement`'s slots, so the vtable is unchanged) makes
  `Update` the key function and restores retail's order.



























































































## Levers measured in wave 42

Four of six link blockers flipped (`Game/ResourceManagerTask`, `Game/AdvFolder` with the new
`Game/AdvPhaseManager`, `Game/VibrationManagerTask`). The emission rules below were measured with small
test units compiled with the game's flags, then confirmed in the units.

- **How GC/2.7 orders a unit's template instances.** After the unit's ordinary functions (reverse
  definition order, each followed by the inline functions it referenced, last reference first) come
  the out-of-line members of class template instances: class by class in the order the classes were
  instantiated, inside a class its ordinary members in declaration order and then its member
  template instances in reverse declaration order. A member whose inline members are not
  instantiated yet is put back on a stack; inline functions that a generated member references go
  on the same stack, and when the round is over the stack is popped last in, first out, each popped
  function pushing its own inline callees. That is why `find<i>`'s inline members follow it, why a
  plain inline function referenced only from the tail comes out late, and why members first needed
  by the tail (`erase`, `insert_node`, `increment` of the tree) form a second round. Two levers
  follow from it: declaring a member earlier in the class moves its instance (`MSL_TREE_INSERT_NODE_FIRST`
  in `<map>`: `insert_node` ahead of `erase`, so that `erase`'s inline helper `fn_80013398` comes
  out right behind `erase`), and an unused member whose body references an inline function pushes
  it at the member's place in the round (`MSL_TREE_STEP_ANCHOR`, which puts `fn_80012E90` between
  `comp` and `destroy`; the linker drops the member and the unused function that needs it).
- **Whether an inline call is expanded is decided while the callee has no body yet.** An inline
  function that calls a function with no body is expanded, and keeps that status: the tree
  iterator's `operator++` is expanded into `fn_80012A30` only while `fn_80012E90` has none. The same
  holds for an implicit destructor, which GC/2.7 builds once at its first use: a member destructor
  given an inline body later in the file changes nothing (`Game/TextureUVAnimManagerTask`).
- **`extern "C"` declarations in two namespaces are two functions to GC/2.7 and one symbol to the
  linker.** `ResourceManagerTask` defines `fn_80012E90` as an inline function in a namespace of its
  own, so the tree code in `std` (and every other unit) keeps calling the bodiless declaration.
- **An unused ordinary function orders weak copies too.** `VibrationManagerTask`'s
  `VibrationHandleOrderAnchor`, defined between `fn_8034AF24` and `AddRequest`, makes GC/2.7 emit the
  handle's shared_ptr instances where retail has them, and that alone also fixed the order of the
  control blocks' `dispose`/`get_deleter`, of the `checked_deleter` type_info records in `.sdata` and
  of their guard bytes in `.sbss`.
- **Constants a template binds to a reference follow the RTTI records** when left to the compiler:
  `insert_unique`'s two `bool`s land after the unit's three RTTI records as in retail;
  `MSL_TREE_BOOL_OBJECTS` (named objects) had put them first.
- **8-byte padding at the end of a data section inside one split is a unit boundary**, as with
  `Game/Mission.cpp`: retail's `Game/AdvFolder.cpp` range held the folder (its `.rodata` is the
  task name padded to 8, its `.sdata2` a 5-byte string and a float padded to 16) and the phase
  manager, whose `.rodata` starts with the 8-aligned control block name. Split into two units, both
  link.
- **The vtable of a base class without a key function is created with the first derived vtable**
  (`Game/HeavyDog0510ModeCtrlUnit`): placing the base's inline constructor or destructor anywhere does
  not move it; only a key function of the base generated last does. Thunks come out in the reverse
  order of the vtables. Retail has the base's vtable after all derived ones, so the unit stays
  NonMatching. (Wave 43: it links once the derived classes' vtables are weak too; see "Levers
  measured in wave 43".)
- **The link drops unreferenced local data in a section it does not keep whole.** `Game/BkSoldierAI`'s
  retail `.bss` starts with 0x90 bytes nothing references; GC/2.7's object has the records (eleven
  EnemyBaseAI state getters it reads but never calls, plus GoHome's) and the link drops the unused
  ones. An unused `s_unused[0x90]` is dropped too, and so is an unused function that reaches `.bss`
  through its pool base, together with that reference. Defining `GetGoHomeState` outside the class
  moves its record behind the other eleven, which makes the rest of the section retail's.
- **Units whose functions all match can still have a stale stand-in name**: two units defining the same
  global stand-in (`UnusedAllocationFailure` in `SavedataAnalyzer` and `TextureUVAnimManagerTask`)
  link only while one of them is NonMatching; give stand-ins unit-specific names.



























































































## Link blockers resolved in wave 42

Six units whose functions all matched but whose relink was not byte-identical now link:
`Game/WeaponLockonBase`, `GunSoldierAI`, `ThrowBomb`, `CameraManagerUnit`, `NowLoading` and
`csdRW`; two of them turned out to be two translation units each (`Game/NowLoadingScreen.cpp`,
`Game/csdTexListRW2.cpp`). The findings, most general first:

- **A hole of 1 to 7 bytes in the middle of a split, with the next object 8-byte aligned, means two
  translation units.** `Game/NowLoading` had 7 zero bytes behind the project name in `.rodata` and 4
  ahead of "Task" in `.sdata2`; `Game/csdRW` a 4-byte hole between `CMemoryAllocRW`'s and
  `CTexListRW2`'s vtables in `.data`. Both are the 8-byte alignment of one object's sections ahead
  of the next object's. Cut at the hole (the three `NowLoadingScreen` functions, and the '.RW2'
  texture list's four), each pair links without any other change, and the earlier notes' "RTTI name
  placed after the constants" there was only the second object's data. Check this before reaching
  for an ordering lever (see also `Game/Mission.cpp` in wave 39).
- **The vtable (and RTTI) of the class whose key function is defined last in the file is made as
  soon as the file is parsed; the other classes' after the functions are generated.** Measured in
  `Game/NowLoading.cpp`: a polymorphic class whose key function is defined at the end of the file
  takes that place, one defined at the top does not. So that class's RTTI names, and its bases'
  ("Task"), come ahead of every constant the functions create. This is the symptom recorded for
  `Game/FadeTask.cpp` and `Game/SecretKey.cpp`; when it is not a second unit (above), a never-called
  class whose key function is defined last moves the early slot away from the real class.
- **Weak vtables are emitted in reverse order of their first use in the generated code (functions
  in emission order), each with its RTTI records.** In `Game/ThrowBomb.cpp` the `PickupCharInfo`
  control block's vtable (whose base list makes `sp_counted_base`'s record) was first used by
  `CreatePickup`, ThrowBomb's later by `~ThrowBombImpl`, so ThrowBomb's record came first.
  `UnkCountedStandin`, defined first and therefore generated last, uses one more control block
  class: its vtable comes first and `sp_counted_base`'s record lands ahead of ThrowBomb's, as in
  retail; the linker drops the class, its vtable, its records and the function.
- **The order of the control blocks' `dispose`/`get_deleter` at the end of a unit follows the order
  in which the class template instances were made, last made first** (measured in
  `Game/CameraManagerUnit`, whose two blocks have function-pointer deleters): made by the shared_ptr
  constructors, the request's block came first and its virtuals last; two `sizeof` typedefs at the
  top of the file make the mode's block and then the request's, which gives retail's order (the
  deleters' type_info records follow it). Retail has this order reversed against the vtables' in
  nearly every unit with two blocks; `Game/GadgetModelInfo` (function-pointer deleters too) is the
  other one that GC/2.7 got wrong, and is worth the same try.
- **What GC/2.7 emits after the unit's last function, in order** (`Game/WeaponLockonBase`,
  `Game/DiablonBehaviorEvent`, probes): the inline virtual destructors of the late vtables; inline
  virtuals of non-template classes (`what`); out-of-line members of class templates whose bodies
  call nothing still pending, in order of first use (a never-called function's uses count); the
  class templates' other inline virtuals (`dispose`, `get_deleter`); then what had to wait: members
  that call a pending function (`__vec_base::erase`, `function1::operator()`, any member calling a
  friend defined late) and friends of class templates defined during that phase. A C-linkage
  function therefore cannot take the place of a class template's member there:
  `WeaponLockonBase`'s `fn_8006127C` (the flag word's clear, a template member in the game, called
  by C name from over 100 units) is defined first in the file, so it is generated last of the
  unit's own functions, and the never-called `UnkControlBlockDtors` calls the two control blocks'
  destructors (qualified, so not through the vtable) so that they are emitted just ahead of it.
- **Function order of a unit whose inline copies were scattered** (`WeaponLockonBase`): destructors,
  accessors and constructors that retail emits at their own place are out-of-line definitions
  (the search's and its targets' destructors, the targets' `Count`, `Clear`, `At` and constructor,
  `LockonTarget`'s destructor, `SetTarget`, `ResetTarget`, `ReleaseMark`); the `checked_delete`
  specialization of `Game/EnergyCore.cpp` keeps `checked_delete` out of line once they are;
  `MSL_VECTOR_DESTROY_ALL_LATE` + `_FIRST` + `_OUTLINE` put `destroy_all` with the vector's late
  members; and two never-called functions stand where retail's unit used the vector's `begin`/`end`
  and a `boost::function1` destructor first.
- **A function-local static's guard is numbered, and placed in `.sbss`, where its inline function
  is defined.** `WeaponLockonBase`'s target manager getter moved between `Hold` and `SearchTarget`
  puts the guard between the two `checked_deleter` temporaries those functions create.
- **Our link strips unreferenced local data that the game's link kept.** `GunSoldierAI`'s `.bss`
  starts with the twelve 12-byte destructor records of `EnemyBaseAI`'s state getters, which nothing
  references (dtk's 0x90-byte `pad_08_805808A0_bss`). `ENEMY_BASE_AI_STATES` materialises them
  (MWCC makes an inline member's statics at the closing brace of its class) and
  `ENEMY_BASE_AI_KEEP_RECORDS` spans that brace with `#pragma force_active` (`Game/EnemyAI.h`).
  The pragma's state is read when an object is made; for constants and literals that is when the
  functions are generated, at the end of the file, so it cannot single those out. A pool base
  (`...bss.0`) used only by a stripped function does not keep the section either.
  `Game/BkSoldierAI` has the same 0x90 bytes at the head of its `.bss` (not tried).
- **Weak duplicate data folds like weak functions.** The `.sbss` guard pairs GC/2.7 materialises
  from inline base-class members (`GunSoldierAI`'s old note: `.sbss` 140 bytes against 112) are weak
  and disappear in the link; they were not the blocker.
- `tools/textorder.py` misses functions whose `symbols.txt` size has upper-case hex digits and,
  under Python 3.14 on Windows, cannot start `objdump` through its forward-slash relative path;
  a walk that drops the duplicates retail keeps elsewhere and the never-referenced functions is
  what predicted these flips.



























































































## Levers measured in wave 43

Two of six link blockers flipped (`Game/BkSoldierAI`, `Game/TextureUVAnimManagerTask`); the other
four are pinned down to one difference each and documented in their headers with the probe tables
(`probes/*_W43.py`). Small test units compiled with the game's flags (a few classes and functions,
the object's symbol order read back) were used throughout; they answer "when does GC/2.7 make this
object" faster than the unit.

- **An unreferenced hole in `.bss` can be a kept array.** `Game/BkSoldierAI`'s 0x90 bytes ahead of
  its records are not EnemyBaseAI's state records: `ENEMY_BASE_AI_KEEP_RECORDS` (the shape
  `Game/GunSoldierAI` links with) keeps twelve records with GoHome's among them, at 0x80580584
  where retail references it at 0x805805C0, and leaves `.bss` 12 bytes short. A plain
  `static unsigned char s_unusedBss[0x90]` ahead of the includes, between `#pragma force_active on`
  and `reset`, is kept by the link (wave 42 saw the same array dropped without the pragma) and
  comes ahead of every record GC/2.7 makes at the class closing braces; the unit links. Name the
  hole in `symbols.txt` after the stand-in (`s_unused...`) so the report pairs it.
- **The DeltaMorph lever (wave 42) carries over to its twin.** `Game/TextureUVAnimManagerTask`'s
  `fn_801EB660` builds the inserted pair as a stand-in struct with a trivially destroyed clump and
  keeps a dead value of the real pair type; the unit links unchanged otherwise.
- **The frame looks sorted by size, with the named locals of one size above its temporaries.** In
  `StageRouteDisplay`'s constructor the RCPtr locals `scene`, `node` and `cursor` sit above the
  fourteen RCPtr call temporaries, each group in order, in retail and under GC/2.7. Retail's 8-byte
  render pointer temporary stands above the named 8-byte cursor position, which GC/2.7 does only
  when the pointer is named (a const reference, 2 rows, because GC/2.7 then forms the reference's
  value when it binds it) or the position is a temporary (2 rows, its address formed right after
  the call). Flipped, only those six words differ.
- **A base class without a key function gets its vtable with its first derived class's**, whatever
  the inheritance (virtual or not), the destructor's spelling (inline declaration, in the class,
  inline out of the class, implicit) or which function is the derived class's key function, and
  with no constructor compiled. Its virtual-base thunks follow (thunks come out in the reverse
  order of the vtables). A non-inline destructor defined first in the file (generated last) puts
  vtable and thunk where retail has them in `Game/HeavyDog0510ModeCtrlUnit` but moves the
  destructor's code to the end of the unit; retail's compiler evidently made that vtable at the
  end of the unit while it emitted the inline destructor behind its first caller. Left NonMatching.
  (Follow-up: not a compiler difference; the derived classes' vtables were weak too, see "Every
  vtable of a unit weak" below. The unit links.)
- **Objects made while reading the file come ahead of objects made while generating code.** A
  `typeid` in a non-template function makes its record (`.sdata`), name (`.rodata`) and, for a
  class, base list (`.data`) when the function is read, wherever it stands in the file (also after
  the last function), and all such objects are written ahead of the vtables, records and pooled
  constants made during code generation. Only a template body instantiated after the file is read
  (a function template declared ahead of its use and defined at the end) moves a record behind
  them, and that call is then not expanded (three forms: with and without `inline` on the
  declaration, and as a class template's static member), the decision being taken when the caller
  is read.
  Class template members referenced from a non-template body are instantiated at once (wave 42).
- **A compiled virtual call of an inline virtual makes the vtable.** In a test unit,
  `p->weak_release()` (which calls the inline virtual `destroy()` through the vtable) makes
  `sp_counted_base`'s vtable, record and name and emits `destroy` and the destructor behind the
  caller; a call of the pure `dispose()` or of a non-virtual inline member does not. Declaring one
  inline virtual out of line in a unit (the game has shared copies: `destroy` at 0x800094C8, the
  destructor at 0x80009500) gives the class a key function there and keeps the vtable out; for
  `sp_counted_base` that is `destroy()` declared only (`BOOST_SP_EXTERN_DESTROY` in
  `probes/Game_EggMecaModeCtrlUnit_W43.py`, a header patch beside `BOOST_SP_EXTERN_BASE_DESTRUCTOR`;
  not added to the header, no unit links with it yet), which keeps the base destructor inline in
  derived destructors where `BOOST_SP_EXTERN_BASE_DESTRUCTOR` calls it out of line.
- **A class's inline virtuals come out in the reverse of their declaration order in the class**,
  not in the vtable's slot order: an explicit specialization of a control block that declares
  `get_deleter` ahead of `dispose` (both override `sp_counted_base`'s slots, so the vtable is
  unchanged) emits `dispose` first, as retail. With this, the `destroy()` declaration and wave 42's
  explicit specialization of the bombs' control block, `Game/EggMecaModeCtrlUnit` relinks with one
  difference left: `typeid(checked_deleter<EggMecaCtrlUnit_Bomb>)` comes first where
  retail has it last (previous point). Left NonMatching. (Follow-up: the unit links without the
  specialization and without `BOOST_SP_EXTERN_DESTROY`, see "Every vtable of a unit weak" below.)
- **A register choice with no interference behind it.** `StageCameraManager`'s `ChangeState` keeps
  the mode pointer across the handle's call in r27 (retail r26) with the first switch removed, the
  handle switch's other cases removed and in 15 more spellings; no other variable of the function
  holds r26 there, so the pick is GC/2.7's allocator's. Flipped, only those six words differ. The
  function-scoped optimizer pragmas that closed four units this wave (`opt_common_subs`,
  `opt_loop_invariants`, `opt_lifetimes`, `opt_propagation` off, `opt_pointer_analysis` on, and
  pairs) change neither this choice nor `StageRouteDisplay`'s two slots (2 rows at best).

Follow-up in the same wave: `Game/HeavyDog0510ModeCtrlUnit`, `Game/csdmNode` and
`Game/EggMecaModeCtrlUnit` link. The variants were compared by section order (each variant's object
read back, weak copies that fold elsewhere left out) and each winner confirmed by a flip.

- **Every vtable of a unit weak.** A class whose virtuals are all inline in the unit (no key
  function) has a weak vtable, and GC/2.7 writes weak vtables in the reverse order of their first
  use in the generated code, each with its RTTI and base list, its inline virtuals coming out with
  it (Tick before the destructor: the reverse of their declaration order). When the mode units'
  Ticks and destructors are defined `inline` (out of the class, at their usual places), their first
  uses are the constructors behind `CreateMode`, emitted last-referenced first, so the vtables come
  out in the order `CreateMode` names them and the Ticks and destructors follow the constructors
  in that order: exactly retail's mode units. In `Game/HeavyDog0510ModeCtrlUnit` the base
  `HeavyDog0510CtrlUnit` (inline constructor and destructor) is first used earlier still, by its
  destructor behind `~HeavyDog0510ModeCtrlUnit`, so its vtable comes last and its thunk first, the
  shape the two notes above put down to a compiler difference. In `Game/EggMecaModeCtrlUnit` the
  bombs' control block (the plain boost template) is first used by its constructor behind
  ATK_BOMB's, so its vtable falls between ATK_MOVE's and ATK_BOMB's with its destructor there, its
  `dispose`/`get_deleter` stay at the end of the unit, and as a template member `get_deleter`
  makes `typeid(checked_deleter<...>)` during code generation, last, as retail: no explicit
  specialization and no boost patch. The owner's vtable stays strong (its destructor is its key
  function) and is written ahead of `CreateMode`'s jump table, as retail. Units whose classes'
  virtuals sit in definition order but whose vtables stand in constructor order are worth this try.
- **An inline function defined out of its class does not expand a class template member that only
  it references.** With WAIT's Tick inline out of the class, `shared_ptr<CharInfo>::operator bool`
  is called out of line from it (3 rows, and a weak copy no unit has, which grew `.text` by 0x20);
  defined in the class it is expanded (an unused ordinary function using the operator does the
  same: it instantiates the member at once).
- **Class template members are emitted template by template in the order the class templates were
  first declared** (wave 40's vector rule) - and that includes a template's inline member whose
  address is taken. `CObserver<CNode>::RemoveSubject` (taken by `~CNode`) came after the map's tree
  members because `Game/CsdScene.h` includes `<map>` before it declares `CObserver`; with `<map>`
  read after the observer templates (`CSD_MAP_AFTER_OBSERVER`, `Game/csdmNode.cpp` only) it falls
  between the list's members and the tree's, as retail, and the unit links. What earlier notes
  read as "at the very end of the unit" was the tree being the last template declared.
- **The order a call loads its arguments names the declaration order.** GC/2.7 loads arguments
  that sit in memory in declaration order (float and integer registers alike), so a caller that
  loads `r3, r4, f1` was compiled against `(int, int, float)`. That fixed `MakePatternFrame`
  (0x8035C770, `Game/csdLoader.cpp`): its inferred `(float, long, long)` was renamed
  `MakePatternFrame__Q24Chao3CSDFllf` (the callee and the copy `EvaluateTrack` inlines compile the
  same under every order, `probes/Game_csdLoader_W43K2.py`), and `ApplyLink` matches without a cast.



























































































## Source levers measured in wave 43 (long tail and RenderWare)

The long-tail and RenderWare passes of wave 43 flipped 22 units (with the link blockers above and
MetroTRK's vector table, 28 this wave). What closed them, by kind:

- **Optimizer pragmas scoped to one function.** `#pragma <name> off` before one definition and
  `#pragma <name> reset` after it changes that function only, and closed functions that had
  resisted every source shape:
  - `opt_common_subs off`: `Game/LightColli`'s `fn_801EEB2C`. Common-subexpression elimination
    had made the pooled `.data` base a long-lived variable, coloured after every temporary; with
    the pass off it is an ordinary temporary in retail's r4. It also halves `RenderWare/RpWorldStream`'s
    `fn_80454CE4` and `DevilDoomCtrlUnit_PsychoObjectControl::Tick` without closing them.
  - `opt_loop_invariants off`: `Game/StageCameraPostProcess`'s `Tick` (loop counter and iterator
    swapped) and `RenderWare/RwImage`'s `fn_804893B8` (with a declaration order).
  - `opt_lifetimes off`, always together with declaration-order changes:
    `StageManager::OnStageDataLoaded`, `Game/ClumpUpdater`'s `fn_80015B60`.
  - `opt_dead_assignments off`: `PlayerCharaColliImpl::Update`; with `opt_propagation off` and a
    dead store in each of three switch arms, `MemoryCard::PollOpen` (the stores keep the arms
    apart while the switch is lowered and are dropped afterwards; either pragma alone does
    nothing).
  - `opt_propagation off` (wave 40's lever): `ArkCannon::Aim`, `BkChaos::StretchCallback`,
    `RenderWare/RpClump`'s `fn_80456560`.
  - `opt_pointer_analysis` is OFF by default in this build; `on` took `Game/MotionLib`'s
    `fn_804210E4` from 19 rows to 4.
  - Accepted but no use found: `float_constants`, `pool_strings`, `readonly_strings`,
    `ppc_opt_bclr_bcctr`. `peephole off` around one function changes no code in the game units
    (only the file-wide form does; it works per function in `Game/csdMotionPalette`, which has
    other flags). `opt_strength_reduction off` changed no game-unit code, but took `RenderWare/RpSkinGameCube`'s
    `fn_8044DD1C` from 41 rows to 21. Check that a pragma changes some code before trusting a
    no-effect result: GC/2.7 warns about an unknown one only under `-w all`.
- **The callee's declaration steers the caller.** Arguments are generated in declaration order,
  and their types count: `Coaster::Behave` matches once `fn_8001C91C` takes its byte as `u8` (the
  `const u8` to `u8` conversion makes the `lbz` more urgent) with the float parameter declared
  first. `ArkCannon::Aim` needed `fn_8040F8FC` to return `float`.
- **An inline call among a call's arguments is evaluated first** (`Game/BossSonicDesireMove`: an
  inline `ScaleVector(const Vec3f &, float)` re-reads `target->` after the vector calls and loads
  the speed into f31 before `Normalize`, as retail).
- **A temporary's constructor comes out of line when the call that takes it is itself an argument
  of an inline call** (the implicit assignment, or the copy constructor of `Vec2f d = f(...)`).
  Binding the result to a const reference first keeps it inline
  (`EggMecaCtrlUnit_IronBall::GetThrowVelocity`).
- **Const-ness and integer types change evaluation order.** `BalloonGenerator::Spawn` reads pi
  through `Game/MathConstants.h`'s const float; through `GadgetUtil.h`'s non-const
  `lbl_805FAD38` GC/2.7 computes pi / 180 ahead of 360 / total (other units reading pi through
  `GadgetUtil.h` may have the same residue). `Game/BulletGun`'s bullet records are const, so the
  static initializer's stores move freely, as retail's. `int` instead of `s32` (`long`) on a field
  decides whether a load is reused (`TGiCommandWindowImpl::UpdateWindow`).
- **Writing an inline's body out changes the register order** (`TGiCommandWindowImpl::InitProject`:
  the RCPtr's own test instead of its `Get()`; `Game/GiGameOver.cpp`'s constructor has the same
  pool-base residue).
- **Two functions of equal size can trade places unseen.** objdiff matches functions by name, so
  `MemoryCard::RequestFormat` and `RequestFreeBlocks` read 100% each while their code sat in each
  other's places; the relink failed until their definitions were swapped.
- **Data:** `MSL_RUNTIME_ERROR_IMPL` instead of `_STRING` puts "_RefCountedPtr out of memory" at
  the end of `.rodata`, and a second trailing null entry gives the gadget table retail's 4-byte
  hole (`Game/GadgetModelInfo`); an uncalled `UnkRuntimeErrorUser` (the `Game/Spring.cpp` trick)
  restores `std::runtime_error`'s base list and vtables (`Game/EggMecaCtrlUnit`, whose own
  constructor and destructor are inline so that its vtable is weak, see "Every vtable of a unit
  weak"); `MakeShake` as an ordinary function instead of an inline one gives retail's
  control-block order (`Game/CameraManager`); an uncalled function at the end of the file places
  the zeroed `sp_counted_base` vtable (`Game/BkChaos`).
- **RenderWare (C):**
  - Saved registers follow the declaration order of the locals (GC/1.3.2 files).
  - `glyphs[n++]` gives retail's two induction registers. Indexing by the loop counter instead of
    walking pointers gives the strength-reduced copies retail's registers (`RtFSyst`).
  - A byte copy through a static inline function puts the loads before the stores. Four products
    then four sums avoid `fmadds`. Vector maths through inline functions (dot product, squared
    length) gives retail's float registers where the same code in place does not (`RwMatrix`).
  - Whether a helper is a nested inline or written in place changes which variable is coloured
    first (`RwStreamIo`).
  - `index = 0; ... index++` stays out of constant propagation where `index = 1` is folded into
    the addresses (`RpDMorphGameCube`'s `fn_80444A2C`). A constant kept in a variable and
    multiplied with `*=` gives `li` + `mullw`; a product with the constant gives `mulli`
    (`RpHAnim`'s `fn_80446780`).
  - Local array initializers inside an inline function are laid out in ascending stack order, a
    function's own arrays descending.
  - C puts a const scalar in `.sdata`; a one-element static const array goes to `.sdata2`
    (`RpTriStrip`'s `lbl_805FB170`).
  - Unsolved: GC/2.7 turns `(u == v) ? v : 0` into a branchless select where retail branches
    (`RpMatFX`'s `fn_804A1A08`).
  - The hand-written assembly routines of `RwMatrix` and `RwV3d` do not switch the peephole
    optimizer off for the rest of their files in retail.
- **Inline assembler:** GC/2.7's has no data, fill or alignment directive; `opword` places one
  word. MetroTRK's vector table (`TRK_MINNOW_DOLPHIN/.../__exception.c`) writes its zero fill as
  zero words and its banner as four-character constants.
- **Tools:** `tools/fnside.py` stripped objdump's `<symbol+offset>` annotation up to the first `>`,
  so template names left text behind and `tools/pprobe.py` counted every branch and call of such
  functions as a difference; fixed this wave. `tools/pprobe.py` does not find build statements
  that ninja wraps after `build $` (`strtold`); a wrapper worked around it (fixed in wave 44).



























































































## Levers measured in wave 44 (g4: CSD library, pooled bases, register rank)

Found with small test units compiled with the unit's flags (`build/t` scripts of the wave, not
tracked; the probe tables named below are) and, for the pooling rule, by reading GC/2.7's
`mwcceppc.exe` (the pragma table gives `pool_data`'s offset in the option block; the functions that
test it are the pooled-object predicate and the reference counter of `TOC.c`).

- **A section gets its pooled base only when its first object is not weak.** This is the
  "constant-pooling blocker" of the Chao CSD library (`Game/csdAccess.cpp` and the units after it):
  retail addresses every string and float constant of those units on its own (`lis`/`addi`, or
  `lis`/`lfs @l`) and still reaches three or more statics through one base register. How GC/2.7
  pools: while it rewrites a function's expressions it turns each float constant and string into
  an object reference and counts the distinct objects referenced per section (in 64 KB windows);
  at the third (the fourth beyond the first window) the section's base (`...rodata.0`,
  `...bss.0`, `...data.0`) becomes a local variable of the function. An object is never pooled
  when it is a function, lies in a small-data section (`.sdata`, `.sbss`, `.sdata2`, `.sbss2`,
  `.PPC.EMB.sdata0`/`sbss0`), or is weak, and **a section whose first emitted object is weak has
  no base at all**: `__declspec(weak) extern const s32 k = 0;` ahead of the first constant (or the
  `static const` local of an inline function that is used) leaves `.rodata` unpooled for the whole
  unit while `.bss` and `.data` keep their bases. The linker drops the unreferenced weak object,
  so retail shows no trace of it. `kCsdWeakRodataHead` stands for whatever the library's headers
  put first (`Game/csdAccess.cpp` links with it; `Game/csdLoader.cpp` and
  `Game/csdMotionPalette.cpp` use it instead of the `#pragma pool_data off`/`on` pairs of waves 41
  to 43, which could give a function either the constants or the pooled statics, never both).
  Ruled out on the way: every compiler from 1.0 to 3.0a5 and the Wii builds pool the constants;
  `-pool`, `-opt`, `-str`, `-sym`, `-proc`, about 150 pragmas and `#pragma section` forms (a
  section named `.rodata` is always poolable; `.sdata2` with `data_mode=far_abs` is not pooled but
  is the wrong section); a `.bss` object beyond 32 KB of the unit's section is addressed alone;
  named `const` floats (static, extern, class members) are folded like literals.
  The effect library's units (`cflags_effect_lib`, `-pool off`) and RTTI-carrying units without
  small data are the same case seen from the other side: their first `.rodata` object is a weak
  RTTI name.
- **Rank among the saved registers.** GC/2.7 hands out r31 downwards in this order: the
  optimizer's own temporaries for hoisted loop-invariant loads; the pooled bases; the function's
  locals in declaration order (those of an expanded inline function in reverse); the parameters,
  last one first. So a named local holding a table pointer sits below the pooled base, while the
  same load left in the loop (`info->m_layers[i]`, `info` a pointer to const, hoisted by the
  optimizer) sits above it: that was `InitScene`'s last difference (`Game/csdMotionPalette.cpp`,
  `probes/Game_csdMotionPalette_W44b.py`). Strength-reduction temporaries do not follow one rule
  (above everything in `DrawLayer`, below the parameters in `InitScene`).
- **`p += n; p += 8;` on a byte pointer keeps the variable in place; `p = (T *)((u8 *)p + n);`
  twice is merged into a temporary and loses the variable's rank** (`RelocateFile`,
  `Game/csdLoader.cpp`: 15 rows to 0, `probes/Game_csdLoader_W44c.py`).
- **Two induction temporaries of the same step mean two counters in the source.** Retail's
  `InitTextCast` steps a quad count, `n * 4` and two temporaries of 80 inside each branch; one
  counter indexed twice (`&v[n * 4]`, `v[n * 4 + 2]`, a byte offset, a quad struct) always gives
  one temporary, a quad count plus a vertex index stepped by 4 gives retail's two
  (`probes/Game_csdMotionPalette_W44c.py`).
- **Locals of their own in each branch** instead of one pointer and size shared by the branches
  give `LoadFile` (`Game/csdLoader.cpp`) retail's registers: each branch's variables are coloured
  after the parameters and take the registers of parameters that are dead in that branch.



























































































## Levers measured in wave 44 (RenderWare plugins, agent w1)

Seven functions closed and three units flipped (`RenderWare/RpDMorphGeometry`,
`RenderWare/RpPTankGameCube`, `RenderWare/RpSkin`); all of them had been through the declaration and pragma sweeps.

- **A working model of the instruction scheduler** (it ran before register colouring in every case
  here: `#pragma scheduling off` also changes which registers the block gets). Within a basic
  block GC/2.7 issues two instructions per clock, at most one load per clock, and an instruction
  is ready when its operands' producers have finished (load 2 clocks, `mulli` 2, everything else
  1). Among the ready instructions it takes the one with the longest path to the end of the block
  (the sum of those latencies along its dependants); ties go to the instruction that frees more
  dependants, then to the earlier one in generation order. Generation order for a call is: the
  argument values, the copies into r3.., then the callee's address. So when retail's order differs
  from ours by which of two independent chains goes first, retail's chain was one instruction
  longer or shorter, and the missing instruction is usually a register copy that colouring removed
  afterwards. Reading the block this way says what to look for in the source:
  - `RpDMorphGeometry`'s `fn_80442C24`: retail issues the allocation hint's `lis` ahead of the
    size's `mulli`. With the size in an `s32` and the allocator's parameter `u32` the argument goes
    through a temporary (`mulli v; mr t,v; mr r3,t`), the multiplication's result is no longer the
    only thing its `mr r3` waits for, and the tie falls to the hint. Zero rows; `u32` to
    `unsigned long` does nothing, the signedness has to differ. The same change in
    `R1DMorphAtomicCreateAnimation` took `RpDMorph`'s `fn_804443A0` from 30 rows to 20.
  - `RpSkinGameCube`'s `fn_8044DA3C`: retail copies the parameter (`mr r30,r3`) before it forms a
    global's address, so the address takes r3. The parameter's chain (copy, load) was one shorter
    than the address's (`lis`, `addi`, load). Returning the `void *` parameter instead of its
    typed copy keeps both alive, the chain becomes copy, copy, load, the tie goes to the earlier
    instruction, and colouring merges the two copies again.
- **A call's result kept in a temporary: `mr r0,r3` ... `mr r31,r0`.** When the result is
  converted on its way into the variable (an inline function returning `void *` whose result is
  cast, or a `void *` local assigned from the call and cast), the pcode has two copies; the second
  is needed only after the next call, so the scheduler puts it behind that call's argument copies,
  and the variable can then share a register with an argument that dies there. `RpHAnim`'s
  `fn_804472AC` (the new hierarchy takes the key frame size's r31) closed with the free list's
  allocation in an inline function returning `void *`. A cast written directly on the call
  expression does not do it, nor does a `void *` local fed from a field instead of a call.
- **An inline function's locals take registers in the reverse of their declaration order**, a
  function's own locals in declaration order (the volatile registers upward from r3/r4, overflowing
  into the lowest free saved registers). Compiler temporaries (strength-reduced pointers and
  offsets) come before the function's own locals but after an inlined function's. `RpSkin`'s
  `fn_8044C8C0` matches with its used-bone scan in an inline function whose locals are declared
  last register first.
- **The copied zero (`li r7,0` ... `mr r11,r7`)** for a second induction variable of a loop appears
  when the loop is in an inline function; the same loop written in the function itself gets two
  `li` in every spelling (`a = b = 0`, `b = a`, typed copies, block-scoped initialisers).
  `opt_propagation off` leaves the shift of the zeroed register instead.
- **A counter and its strength-reduced offset trade saved registers** when code around them moves
  into an inline function. Writing the offset as a variable of its own (declared after the counter,
  initialised after it, stepped ahead of it in the `for`) fixes both the registers and the order of
  the two `addi` (`fn_8044C8C0`'s bone-matrix loop).
- **Declaration order still decides whole allocations in GC/2.7 C files**: `RpPTankGameCube`'s
  `fn_80448850` (29 rows, about 250 hand-made shapes in three waves) matches with one local, the
  geometry, declared first; `tools/shapesearch.py` found it in its first run. Its `hoist` and
  `decl` mutators work on an inline helper too when `-f <helper>` names the helper and `-s` the
  function it is expanded in.
- **An inline function that updates the caller's variable takes it by pointer.** `*&count` folds
  back to the variable, which stays in its own register (`RpSkin`'s `fn_8044BDF0`: the bone count in
  the parameter's r26). A helper that returns the count copies it out through another register, a
  per-vertex helper copies it in and out, and with the `if` inside the helper the count is one
  register but ranks with the helper's variables. Mind `(*count)++`. The same function wanted
  `SkinAllocate`'s size unsigned again: signed, it took r22 for retail's r23.
- Unsolved, for the next pass: `RpDMorph`'s `fn_80444088` and `fn_804443A0` and `RpSkinGameCube`'s `fn_80451BCC` are register
  ranks that no declaration order, wrapper or helper tried moves; `RpSkinGameCube`'s `fn_8044F740`
  is one reassociated sum.



























































































## The register allocator (wave 44)

Register-order residues ("same instructions, other callee-saved registers", "f0 and f1 swapped")
are not GC/2.7's whim. `python tools/alloctrace.py -u Game/Unit -s symbol` runs the compiler under
the Windows debug API, reads its interference graph, costs, simplification stack and colours for
one function, and replays the algorithm on them (`--ir` prints the instructions with their virtual
registers, `--node N` a node's neighbours). What it showed, checked against small test units:

- **Colouring.** There are K = 29 general registers (32 float). Passes over the nodes in ascending
  index push every node with fewer than K neighbours, until a pass pushes nothing; then the node
  with the lowest cost/degree goes (cost: uses plus definitions under `-O4,s`, no loop weights;
  ties: the highest index) and the passes resume. Nodes are coloured in reverse push order, each
  with the lowest-numbered free register among the volatile ones and the callee-saved ones already
  handed out, else the next new callee-saved one (r31 down). So r31 goes to the node pushed last,
  and a later node reuses the lowest free saved register, not the highest.
- **Degree counts dead copies.** A node's neighbours include the physical registers (12 for a
  value that lives across a call, so 17 more are the limit) and every virtual register it ever
  interfered with, also those coalesced away: the copy of each call result that is kept
  (`MR vT, r3; MR var, vT`), the return value of an expanded inline wrapper, the address of a
  global passed as an argument. Those are never pushed. A long-lived variable is therefore stuck
  until its other neighbours go, and one copy more or less changes the pass it is pushed in.
- **Indices.** Parameters in order; declared locals above them in reverse declaration order
  (nested blocks included); above those the value temporaries of statements with cleanup and of
  new expressions, in reverse order of appearance (a declared variable initialised by such a
  statement is that temporary); above those the locals of expanded inline calls; then the back
  end's temporaries in creation order. In a small function everything is pushed in one pass, which
  gives the known rule (locals in declaration order from r31, then the parameters backwards).
- **What follows for sources.** (1) Float temporaries are coloured in descending index: a value
  that retail has in a higher register than the products made from it was a local declared after
  them (`fn_800201D4`: `float px; float py; float pz; float nd = -depth;`). (2) A class's
  `operator new` written as an inline wrapper round a C-named function costs one coalesced copy
  per new expression; `CollisionResult::operator new` is the real function at 0x80026518 now, which
  matched `fn_800201D4` and took `Game/CharaColliManager`'s five open functions from 350 rows to
  171. (3) A new expression emulated as `p = allocate(); if (p) p = construct(p)` leaves `p` a
  declared local, numbered below the temporaries; the conditional the compiler itself makes
  (`p = p ? construct(p, ...) : p`) or an inline function returning it moves it up
  (`fn_800C4DE0`, `fn_800C5478`, `fn_800C5D74`). Units that reach pool allocators and
  constructors by C name (`fn_8001FC88`, `fn_8002686C`, `fn_800267B0`, `fn_8001FADC`,
  `fn_800270CC`, `fn_8001FFA4`) would be better served by real members; that rename spans
  `Game/RangeBase.h` and several linked units and was not done. (4) An `int` parameter passed to
  a `u32` parameter of an inline call is a second node with its own register (`fn_800C5938`).
  (5) Before recording a register floor, diff the stack offsets too: `fn_800201D4` and
  `fn_8001EE0C` were listed as register-only for three waves while two locals stood in the other
  order and a vector was a named local instead of a temporary.



























































































## Levers measured in wave 44 (motion and sound libraries, agent g3)

Four units flipped (`Game/UnkMotion_8022F058`, `Game/PadButtons`, `Game/gcaxSndPlayer`,
`Game/gcaxSndSequence`). Both `Game/PadButtons` rows of the floor table above were source shapes:
that table is history, not a list of floors. Small test units (one function, the game's flags,
the saved registers read back) found most of these in a few minutes each where the unit's probe
tables had not in three waves.

- **A const copy of `this` used beside `this` moves a hoisted constant behind the parameter
  moves.** `ProcessEvents` (`Game/UnkMotion_8022F058`) switches on 0xD004, which the loop hoists
  as `lis`/`addi`. Retail copies `this` to r30 and then forms the constant in r3; GC/2.7 formed it
  first, in r5. `#pragma scheduling off` showed why: the scheduler runs once before register
  colouring and once after, and the first pass lifts the `lis` (two instructions deep) above the
  parameter moves (one deep), so its temporary overlaps r3 and r4. With `this` used for the
  members and a const copy of it (`void *const soundKey = this;`) passed to one call, both live
  through the loop, `this` gets a move of its own with the copy behind it, the move is as deep as
  the `lis`, stays first, and the temporary takes r3. All 30 mixtures of the two tried gave zero
  rows where at least one use of each stood on the right side; the scheduler's processor models
  (`#pragma scheduling 401` to `8260`) change nothing, and `801`, `821`, `823`, `850` and `860`
  hang the compiler.
- **A conversion between `int` and `long` types is an expression the loop hoists.**
  `fn_80356190` (`Game/PadButtons`) passes its `int pad` to a function declared with `u32 pad`:
  the conversion costs no code but is hoisted like the sibling's `pad * 40`, and the hoisted copy
  takes that value's register (above the locals) where the parameter itself ranks below them. The
  reverse in `Game/gcaxSndVoice`'s `fn_8043C89C`: the callee was declared with `u32` for an `int`
  and for three pointers, and each showed as a late `mr` or a value formed in r3 and copied. When
  a parameter's saved copy sits in the loop preheader instead of the prologue, or a parameter
  ranks among the optimizer's temporaries, compare its type with the callee's declaration.
- **The parameter order of an inline function and a named local for one of its arguments renumber
  every saved register.** `LoadParts` (`Game/UnkMotion_8022F058`) had the part pointer in the
  lowest register under 45 shapes; `SetWorldClump(stage->GetWorld(area), part->m_clump)` (world
  first, as RenderWare's own `RpWorldAddClump`, the clump read in the call) gives retail's eleven
  registers, `SetClumpWorld(clump, world)` with a named `clump` the old ones, and the clump read
  in the call with the old parameter order swaps two. In functions with a dozen values live
  across calls the allocation does not follow the declaration order alone, so try the shape of
  each helper call before the declaration orders.
- **A value read through an inline accessor, again.** `fn_80356260` (`Game/PadButtons`) needed
  its mask read through `inline u32 GetMask(int button, int index)` to rank above the two hoisted
  offsets (wave 39's lever; 28 shapes had been tried without it).
- **An inlined loop over the array, with the element named in the loop.**
  `fn_8043E0E8` (`Game/gcaxSndPlayer`) has the `mr` from the zeroed counter (wave 40) only with
  its loop in an inline function, and retail's counter and channel registers only when that
  function takes the channel array and declares `GcaxChannel *c = &channels[j];` inside the loop;
  the player as the parameter, indexing in place or `c` declared ahead of the counter swap them.
- **A peephole folds `addi rA,rB,N` into a later `N(rB)` store while rB is intact**, so a store
  "through the wrong pointer" can be a register question: `fn_8043FDF8` (`Game/gcaxSndSequence`)
  stored through 72(player) because the file pointer took the table's register and left the
  player's alone. Declared first, the file is coloured first and takes the dead player's r30
  (found by `tools/shapesearch.py` in one run; two waves of spellings of the address had not).
- **The code generator has its own value numbering, and it follows a block into a successor
  that has no other predecessor.** It removes repeated loads through pointers to const and
  repeated instruction sequences that the optimizer did not unite (the optimizer does not unite
  loads through two pointer variables that hold the same address). This is what makes a value
  shared across one `if` and reloaded behind a join: `fn_8040BCD4` (`Game/SonicteamMatrix`: the
  determinant through the inline's const parameter, the results through a const alias; loads and
  two whole cofactors shared across the test, the third cofactor's products not) and the pad
  manager's read (the state reloaded in the default case only). Operand order matters to the
  optimizer's own sharing too: `a * b` and `b * a` are not the same expression to it.
- **Sums written without inner parentheses.** `(a << 16) + (b << 8) + c` loads its bytes in
  retail's order in `fn_8043FF5C` (`Game/gcaxSndSequence`); `(a << 16) + ((b << 8) + c)` gives the
  same two `add` instructions with the loads in another order, and the four-part message built
  with an inner group adds in another order.
- **Twelve results in named locals are formed left to right; as the arguments of an inline call,
  right to left** (`fn_8040BCD4`: 137 instructions against 141).
- **Not closed.** `Game/MotionLib`'s `fn_804210E4` (a hoisted address in a block at the end of the
  function, entered by a `bne` and left by a `b` to the loop guard: a split loop-entry edge that
  no loop form reproduced; the SDK's `DoMount` shows the same tail blocks behind unrolled loops)
  and the float register numbering of `fn_8040BCD4` and `Game/MotionHalfKeyTrack`'s `fn_80415530`,
  which the declaration order of the named locals does not steer.



























































































## The vector class (wave 44)

`fn_800091EC` and `fn_800091D0`, which about 330 units call as C functions on `Vec3f`, are the copy
constructor and the assignment operator of the game's three-float vector class, and the two
functions beside them belong to it too. The class is `Vector3` in `include/Game/Vector3.h` (the
game's name for it is not known), and `symbols.txt` names the four as its functions:

| address | was | is | what |
| ------- | --- | -- | ---- |
| 0x80008E1C | `fn_80008E1C` | `__ct__7Vector3Ffff` | `Vector3(float, float, float)` |
| 0x800091A4 | `fn_800091A4` | `__ml__FRC7Vector3f` | `operator*(const Vector3 &, float)` (operator inferred) |
| 0x800091D0 | `fn_800091D0` | `__as__7Vector3FRC7Vector3` | `operator=(const Vector3 &)` |
| 0x800091EC | `fn_800091EC` | `__ct__7Vector3FRC7Vector3` | `Vector3(const Vector3 &)` |

Evidence, from dtk's assembly (`build/t/scan_vec.py` counted the calls and what follows each):

- **Use.** 0x800091EC is called 1443 times in 344 units; in 1206 of them the destination is a fresh
  stack slot (`addi r3,r1,N`), the rest are members under construction. 0x800091D0 is called 2043
  times, mostly on members and on locals already built. Both return their first argument, and
  callers use it: 106 calls of the constructor and 60 of the assignment hand `r3` straight to the
  next call, a few copy it (`mr r6,r3` in `Game/TargetManageTask`'s bind callers). 0x80008E1C
  (48 calls) is always handed a stack slot and returns it; 0x800091A4 (175 calls) takes the result
  slot in `r3`, the vector in `r4` and the scale in `f1` and passes all three unchanged to the
  library's `fn_8040CDA8`.
- **Where they are.** All four sit in `Game/CameraModeMtnViewer`, the first game unit of the link,
  behind the functions that use them: the component constructor behind `OnSwitch`, and the
  product, the assignment and the copy constructor behind `Update`, in the reverse of the order
  `Update` first uses them. That is where GC/2.7 puts the out-of-line copies of *inline* functions
  (each behind the function that first needs it, last needed first), and the link keeps the first
  unit's copies. They are not defined there by anyone.
- **Why they are out of line.** Under the game's `-inline level=1` a function whose body calls
  another inline function is never expanded. A class written

  ```cpp
  Vector3(const Vector3 &from) { Set(from.x, from.y, from.z); }
  Vector3 &operator=(const Vector3 &from) { Set(from.x, from.y, from.z); return *this; }
  void Set(float x_, float y_, float z_) { x = x_; y = y_; z = z_; }
  ```

  makes GC/2.7 emit exactly retail's two functions (`lfs f0; lfs f1; stfs f0; lfs f0; stfs f1;
  stfs f0; blr`) as weak copies in every unit that copies a vector, and call them everywhere. The
  component constructor and the product are ordinary inline functions: expanded in place, and
  called out of line only where the level limit says so (an argument of an inline call, as in
  `OnSwitch`'s `SetLookAt(this, Vector3(0.0f, 10.0f, 20.0f), ...)` and `Update`'s
  `AddVector(eye, direction * speed)`).
- **The copy constructor is inline, not merely declared.** With it only declared,
  `boost::_bi::value<Vector3>`'s implicit copy constructor (a function that then calls no inline)
  is expanded into its callers, where retail keeps it out of line (0x801E83C4, 0x801EA234: a frame
  and one `bl 0x800091EC`). With the inline form above it comes out as retail has it. The same
  holds for any class with a vector member: its implicit copy constructor, and an inline getter
  that returns a vector by value, are themselves never expanded.

`Game/CameraModeMtnViewer.cpp` now uses the class and defines none of the four; the compiler's
weak copies land at retail's addresses and the unit still links. Units that do not use the class
are untouched: `Game/MathTypes.h` maps the four placeholder names to the mangled ones with
name-only macros (`#define fn_800091EC __ct__7Vector3FRC7Vector3`), so every existing declaration
and call binds to the new symbol, whatever types the unit declared it with (the name of an
`extern "C"` function is its symbol). A unit can hold the macro's `extern "C"` declaration and the
class's member of the same symbol name at once; GC/2.7 writes one symbol. `Game/SweepMove.cpp`,
the one caller that does not include the header, repeats three of the macros. The macros are
transitional: remove each when no unit spells its placeholder any more.

What the class does under GC/2.7 (small test units, the game's flags), which is what the explicit
spellings in the units have been imitating:

| source | code |
| ------ | ---- |
| `Vector3 a = f(...);` or `Vector3 a(f(...));`, `f` returning by value (inline or not) | result in a temporary, then `bl` copy constructor (`a`, temporary): no elision |
| `Vector3 a = *p;`, `Vector3 a = obj.Ref();` | `bl` copy constructor (`a`, source) |
| `a = f(...);` | result in a temporary, then `bl` assignment |
| `g(*p)` with `g(Vector3)` | copy constructor into a temporary, its address passed |
| `g(f(...))` with `g(Vector3)` | `f`'s result temporary passed, no copy |
| `return m_member;` in a function returning `Vector3` | `bl` copy constructor into the result slot |
| `return f(...);` | `f` called on the result slot, no copy |
| inline `Vector3 Get() const { return m_v; }` | never expanded: a weak `Get`, called, then a copy from its temporary |
| `Vector3 a;` | nothing |
| `Vector3 a(x, y, z);` | three `stfs`; `bl 0x80008E1C` as an argument of an inline call |

So `fn_800091EC(&a, &(const Vec3f &)f(...))` in today's sources is `Vector3 a = f(...);`, and the
two compile to the same instructions and registers (`BossCtrlUnit_StageObject::Tick` rewritten
with the class in six ways: 8 rows each time, as before; `probes/Game_BossCtrlUnit_W44.py`).
Rewriting a function with the class is therefore a matter of truth and of fewer casts, not a
lever on its own. Where it decides a match is where the compiler makes the copy itself: bound
values, by-value arguments of templates, members copied by an implicit constructor.

Notes for converting a unit:

- A class derived from `Vec3f` would convert to it for free, but `Vec3f` has a user-written
  default constructor, and a derived `Vector3() {}` then calls an inline and is itself called out
  of line for every local (`bl __ct__7Vector3Fv`), which retail never does. `Vector3` therefore
  stands alone; `AsVector3`/`AsVec3f` cross over, and a unit may declare the library routines on
  `Vector3` for itself. Do not use `AsVector3` in an argument of an inline call (it is then called
  out of line and a weak copy stays in the unit); a `reinterpret_cast` there is free.
- `fn_8040CDA8` and its siblings are declared per unit, mostly on `Vec3f`, and GC/2.7 refuses a
  second `extern "C"` declaration with other types ("illegal function overloading"). The header
  calls `fn_8040CDA8` through a cast for that reason.
- Other classes already named in `symbols.txt` belong to the same family and were not touched:
  `__ct__5Vec3fFv` (0x80028BA0, `blr`: a default constructor emitted for array construction),
  `__ct__5Vec3fFfff` (0x80157A5C, a second copy of the component constructor's code, so the
  constructor of a *different* class with three floats), `__mi__FRC5Vec3fRC5Vec3f` (0x8000AD64,
  the same wrapper shape as the product, around `fn_8040CD74`) and `__dv__FRC5Vec3ff`. Whether
  `Vec3f` and `Vector3` end as one class or as two is for the wave that converts the callers.

### Game/TargetManageTask links

With `Vector3` bound by value, `fn_801E7FB4`, `fn_801E81B0` and `fn_801E8218` match (the copy of
the placeholder `_1`, then `bl 0x800091EC` with its result passed on). The flip then failed on
function order, twice, and both times the cause was an instance that retail has behind a function
the link dropped:

- `std::list<weak_ptr<Target>>::size()` and `sz()` stand between the registering function's
  instances and the manager's destructor (0x801E7BE0), while their only caller left is
  `TargetSearchList`'s constructor, much later.
- the vectors' const `begin()` trio stands behind `fn_801E848C`, ahead of the destructor of
  `TargetSearchList`, while `fn_801E848C` itself calls the non-const ones.

Instances come out behind the function that asks for them first, in emission order; an uncalled
function at the right place in the file (`UnusedTargetCount`, `UnusedHasNoTargets`) asks first and
is dropped by the link, exactly as retail's must have been. `tools/fnorder.py` shows such a case as
instances of the same class far from their only caller.

### Registers: locals declared at the top

Three of the collision sweeps and a filter callback were written off as "retail gives the locals
the high saved registers, GC/2.7 the parameters". Two sweeps and the callback are closed, by source:

- **Locals declared at the top of the function get the saved registers in declaration order,
  r31 downward, ahead of the parameters.** Declared where they are first set, the parameters get
  the high registers. `Game/TVehicleCarMove.cpp`'s `Sweep` (retail: object r31, node r30, hits
  r29, previous r28, landed r27, touched r26, hit r25, again r24) and
  `Game/VehicleColliMove.cpp`'s `Sweep` (object, node, world, hits, previous, mode, attributes,
  kind, onGround, again: r31 to r22) match with their scalars declared at the top in exactly that
  order. Reading the order off retail's registers is the whole method; a variable that retail
  keeps on the stack (the car sweep's `world`) goes last.
- **The loop variable assigned in the loop's test.** Retail loads the contact iterator's node once,
  in the test, into the register the body uses (`lwz r30,28(r1); cmplw r30,r3; bne body`):
  `for (...; (node = it.m_node) != end; ...)`. Assigned at the top of the body the node is loaded
  twice.
- **A reference parameter keeps its argument in memory.** The vehicle's hit callback takes the
  node by reference; passing the loop's node itself kept it on the stack for the whole loop
  (reloaded at each use), where retail stores a copy just before the call
  (`UnkColliContactIter_8001EDFC touchedIt(node); vehicle->vf_0x40(touchedIt.m_node);`).
- **The filter through a pointer** declared ahead of the loop (`const Filter *self = &filter;`):
  GC/2.7 then forms `&filter` ahead of the other arguments, as retail does.
- **The frame is ordered by size, so the stack says nothing about declaration order; the
  constructor calls do.** The car sweep's filter (0x18 bytes) lies above the sphere and the
  vectors and had been declared first for that reason; retail calls its constructor fifth, after
  the ground normal's copy. Declared there, 246 rows fell to 45 before anything else was changed
  (wave 43 had put those rows down to scheduling).

- **One local is enough to turn a function.** `Game/PlayerCharaColliImpl.cpp`'s `AcceptHit` kept
  its candidate (a parameter) in r31 and the filter in r30 through three waves; with the loop's
  collider local declared at the top, ahead of the filter, 13 rows fell to 2
  (`tools/shapesearch.py`'s `hoist` found it in a second), and a candidate that points to const
  closed the rest: GC/2.7 then moves the collider's load above the iterator's store, as in
  `Game/VehicleColliMove.cpp`'s `AcceptHit`. The callback type was the unit's own typedef, so
  nothing stood against the const (`AcceptHit__FPC32UnkPlayerColliCandidate_80099088`).
- **Two locals that share a register in retail may be one variable, and a local's place among
  the declarations is its place among the registers.** `BossCtrlUnit_StageObject::Tick` (8 rows
  of registers through four waves and some 200 shapes) links: the area's world declared ahead of
  the first line test gives the hits r27 (`tools/shapesearch.py`, a declaration moved four
  statements up), and one clump variable for both branches of the loop, declared at the top,
  gives the clump r28. `Game/BossCtrlUnit` is Matching.
- **A common subexpression that retail keeps in a low register is a named local.** GC/2.7 colours
  its own common subexpressions ahead of the locals around them; `Game/RangeCylinder.cpp`'s
  `fn_800315C4` shares `c1.x * c1.x` between two tests, and as the local `xx` declared behind the
  four sizes it has retail's f24 (58 rows to 12).

The method has limits. `Game/VehicleSweep.cpp`'s sweep has its parameters *between* two groups of
locals in retail (previous, hit, again r31-r29; parameters r28-r23; world, hits, node, object,
&filter r21-r17), so no declaration order is simply retail's register order: the best of 5040 +
280 orders is 11 rows (21 before). `Game/VehicleColliMove.cpp`'s `Settle` is at 13 (20 before)
after 3000 sampled orders. `Game/PlayerCharaColliImpl.cpp`'s sweep (`fn_800986F0`) needs a ninth
saved value: retail loads the player once ahead of the contact loop (`lwz r31,0(r17)`) and adds
the member offsets inside it for two of the sixteen uses; a local for it makes GC/2.7 hoist the
two additions as well (two more registers, a parameter spilled), and with
`#pragma opt_loop_invariants off` the instruction count is retail's (551) but the registers go
back to the parameters-first pattern (119 rows; `probes/Game_PlayerCharaColliImpl_W44.py`).
`TVehicleCarMove::Move` and `UpdateModel` gain from single hoists (76 rows to 57 with
`rearAddress` at the top, 152 to 92 with `model` and `frame`), but have `this` between the locals
in retail's order (state r31, body r30, model r29, this r28 in `UpdateModel`), and the orders
tried do not put it there.



























































































## How GC/2.7 colours saved registers (wave 44)

Measured with small test units compiled with the game's flags (one family of functions per
question, the registers read back from the object), then confirmed in the units: it linked
`Game/StageCameraManager`, `Game/StageRouteDisplay`, `Game/GiGameOver` and `Game/FadeTask`, each of
which had been through 60 to 100 source shapes. The allocator is a graph colourer, and what the
source controls is the order in which values are coloured and how many neighbours each has.

**Which register a value takes.** A value that is live across a call takes the lowest-numbered
saved register that is free among those the function already uses; only when none is free does it
open the next one down (r31, r30, ...). So "first coloured, highest register" holds only while
everything interferes: a later value whose neighbours have died reuses the *lowest* free register,
not the highest (`data` in `ChangeState` took r26 with r27 and r31 free).

**The order.** Values are coloured in this order:

1. values with 19 or more interference neighbours (see below), last numbered first: for
   parameters that is last parameter first, which is why a long function has `this` *below* its
   other parameters (r28 to r31 for four);
2. the pool base (`lis`/`addi` base of pooled `.rodata`/`.data` references);
3. the locals and parameters of expanded inline functions, the earlier expansion first, inside one
   expansion in the *reverse* of their declaration order, locals ahead of parameters;
4. the results of expanded one-expression inline functions (`return x;` getters, `operator->`),
   the earlier expansion first. A named local initialised from one *is* that result
   (`T *p = sp.get();` is coloured here, not with the locals) unless it is declared const, cast,
   or assigned on more than one path;
5. the function's own named locals, in declaration order wherever their blocks are;
6. its parameters, last first.

A named local that receives a call's result and is later only stored or used in arithmetic is
coloured with the call's temporary (latest call first), not in declaration order; one that is
later passed as a plain argument keeps its declaration place and is then moved through r0 when the
next call's arguments are set up behind it (`mr r0,r3; mr r3,r31; mr r30,r0`). An inline getter
around the call gives the straight `mr r30,r3` (kind 4).

**The 19-neighbour rule.** A value's neighbours are the other values (scratch temporaries
included, each definition that is not folded into an argument register is one) defined while it is
live. The colourer sets aside every value with 19 or more, colours the rest later, and treats the
set-aside ones first. Two consequences:

- `this` against the pool base. With neither set aside, the base is coloured first (r31). With
  `this` at 19 or more and the base at 18 or fewer, `this` comes first (r31) and the base takes
  r30. With both at 19 or more the base is first again. Retail's `this` r31 / base r30 in
  `GiGameOver`'s constructor was the middle case: the base had exactly 19 under GC/2.7 and taking
  any one value out of its range (a constant, a reload, an inner call's result) gave retail's
  pair, which earlier waves had read as "a weight".
- An inline function's result used as a call argument is a value of its own; the same expression
  written out is not. That one value was `GiGameOver`'s difference (`scene.Get()` against the
  RCPtr's test written out), and it is why "writing an inline's body out" moved registers in
  `TGiCommandWindow`.

Instruction scheduling runs before colouring, so a move that the scheduler lifts to the top of a
block (an argument register loaded early) ends that value's range there.

**How to use it.** Read the saved registers of the retail function as a colouring order, find the
first value that is out of place, and ask which kind it must have been:

- a value coloured ahead of the function's locals was an inline function's local or result. In
  `StageCameraManager`'s `ChangeState` the mode pointer of the handle tests (kind 4, `operator->`)
  found r26 in use, so the area's flag word and the flags made from it were coloured before it:
  they are the locals of an inline function (`AreaRequestFlags`, which the slot's `GetFlags`
  expands too). Six rows, 60 shapes in four waves, none of which could move a kind.
- a function is expanded only when its body calls no inline function (`-inline level=1`), and an
  inline call among an inline call's arguments is called out of line: write `Get()` out inside such
  a helper, or read the pointers into locals first.
- `tools/shapesearch.py` moves declarations and toggles pragmas; it cannot change a value's kind
  or the neighbour count, so try these by hand when it reports only register rows (`regb` 0).

**The frame follows the same kinds.** Stack objects are sorted by size and, inside one size, the
function's named locals are highest (in declaration order, downwards), its expression temporaries
below them (in order of creation), and the locals of expanded inline functions lowest. An
expression temporary has its address formed when the expression is evaluated, a local when it is
used. `StageRouteDisplay`'s constructor needed an 8-byte value *below* a temporary and addressed
late: the local of an expanded inline function (`CopyPosition`).

**Data order met on the way** (`Game/GiGameOver`, `Game/FadeTask`):

- Of the classes with a key function, GC/2.7 makes the vtable, RTTI record and RTTI name of the
  one whose key function was read *last* ahead of every function's literals and constants, and
  those of the others behind the last function (in the order their key functions are compiled).
  Retail does the same (`Game/NowLoading` starts its `.rodata` with `CNowLoadingThread`), so a unit
  whose literals come ahead of every RTTI name had one more class, which the link dropped;
  `Game/FadeTask` reproduces it with an unused class whose name is short enough for `.sdata2`
  (`.rodata` was kept whole there, so a longer name would have left a hole).
- A file-scope object defined behind a function is written behind what reading that function made:
  the colour words of `GiGameOver` follow the bound callback's RTTI record, the fader pointer of
  `FadeTask` the guard byte of the inline function's static.



























































































## Source levers measured in wave 44 (RenderWare, third pass, agent w4)

Four units flipped (`RenderWare/RwString`, `Rt2dStroke`, `RwStreamChunk`, `RtIntersection`) and
six more functions closed in units that stay open. What closed them:

- **A callee that writes to its parameter keeps the argument in a variable when it is inlined, and
  then nothing of the expansion is folded.** `RwMemNative32` written `for (size >>= 2; size != 0;
  size--)` (no count of its own, the word read through the pointer each time) gives
  `RwStreamReadChunkHeaderInfo` retail's `li r4,12; srwi. r4,r4,2`, the generic unrolled ctr loop
  and the header reader's null tests of the caller's locals' addresses - the shape earlier waves
  read as "the inlined bodies were not optimised again". With `n = size >> 2` GC/2.7 substitutes
  the constant and folds everything.
- **Scalar float temporaries take their registers in declaration order; RwV3d/RwRGBAReal members
  do not.** With `#pragma opt_propagation off` the order is strict (`Rt2dStroke`: positions as
  `x, posX, y, posY` worked in place; one side's colour through a struct, the other's through
  scalars declared factor, sums, products). With propagation on it still moves the registers
  (`RtIntersection`'s edge tests; `RwCamera`'s frustum head), but less predictably: sample the
  orders and hill-climb (every single move and swap of one declaration, keep the best, repeat).
  Whether a product or difference is written in place (`y *= t; y = p - y`) or into a variable of
  its own decides whether it keeps the operand's register; mixed forms per component are worth
  sampling (`RtIntersection`'s first edge).
- **`(s32)` on a float stored to a byte** makes each converted byte's load precede the store of
  the one before (r4, r0, r4, r0); a plain store converts and stores one at a time.
- **Bytes read into locals ahead of the stores, the first stored straight from its source**
  (`g, b, a` locals, then `dst.red = src.red`) gives loads r4-r6 then r0.
- **An inline function's saved registers (`-inline auto` C files):** its parameters rank above its
  locals, the last parameter highest; locals follow in declaration order. A `const` parameter
  copied into a local declared after the others is merged with it and takes the local's rank
  (`RwString`'s unicode reader: `const u32 length` and `u32 remaining = length` declared last);
  with a non-const parameter the copy keeps a register of its own up to the first write.
- **A subexpression the optimizer would share, written as a variable,** changes the volatile
  registers: `chars = count / 2` declared after the loop index (`RwString`).
- **A list's terminator in a variable that the loop writes again** (`end = &list` before the loop
  and after each step) makes GC/2.7 form the address in r0 at every test, as retail; in the
  condition (`!= &list`) it is hoisted into a saved register (`RwFreeList`).
- **A loop in an inline helper** starts its second counter with an `mr` of the first one's zero
  (`RwFreeList`'s bitmap sum, `RtCharset`'s font loop); written in place GC/2.7 emits two `li`.
  Such helpers need `static inline`: a plain `static` one is also emitted on its own.
- **The first of two dead 64-bit halves is kept.** `s32 end = (length64 + 31) & ~31;` ahead of
  `s32 offset = position64 - misalign;` keeps the dead `adde` and drops the `subfe`
  (`RtFSystDVD`); the other order keeps the `subfe`.
- **`vertices[n + k]` through a block-local pointer each** gives one `mulli` per vertex where the
  indexed form shares one product (`RtCharset`'s quad builder).
- **Tools:** per-region scoring (rows of each retail offset range) lets the parts of a long
  function be searched separately; register-only differences (shapesearch's regb = 0) respond to
  declaration sampling plus hill climbing, structural ones do not.



























































































## RenderWare, fourth pass (wave 45, agent w2)

- **`li rD,0 -> symbol` is an address, not a dead zero.** A small-data address formed for a later
  compare (`addi rD,0,sym@sda21`, which the linker turns into an `r13`/`r2` base) disassembles as
  `li rD,0` with the symbol's relocation. `RwFreeList`'s memory close had been listed for two waves
  as "a dead `li r0,0` that no source produces"; it is the list's terminator, formed ahead of the
  loop's first test by the wave 44 terminator-variable shape (`end = &list` before the loop and
  after each step), and it matched at once. Read the relocation column before calling an
  instruction dead.
- **Function-scope declarations plus a hill climb** reach orders that block-scoped ones cannot:
  `RwFreeListAlloc` went from 39 rows to 7 with every local at the top and the bitmap scan's
  locals declared ahead of the block, end and count (retail colours them first, so they take the
  volatile registers and the long-lived values the saved ones). Climbing over the orders
  (every move and swap of one declaration, best kept) found it in about 1000 compiles, a minute.
- **Operand order of an index sum:** `(i << 3) + bit` gives retail's `add r0,i8,bit` where
  `i * 8 + bit` puts the bit first.
- Unsolved, for the next pass: GC/2.7 reassociates `(block + heapSize) + (alignment + 7)` (the
  free list's first entry, retail keeps `alignment + 7` as one value next to the hoisted
  `block + heapSize`) in every spelling, cast and helper tried; `RwImage`'s gamma loop is unrolled
  by two where retail unrolls it by four (no loop spelling or unroll pragma changes the factor);
  `RwMatrix`'s optimiser reloads the axes the inlined error measures loaded (helpers through
  vector pointers and an inline identity measure do not make them common subexpressions).



























































































## The C++ runtime library (Runtime.PPCEABI.H)

`NMWException.cp`, `MWRTTI.cp` and `Gecko_ExceptionPPC.cp` match under GC/2.7 with the runtime flags
plus `-Cpp_exceptions on -RTTI on -inline deferred -str nopool` (`cflags_runtime_cpp`): their
functions stand in reverse definition order, and every one with a frame has an `extab` entry.

- **Dead-stripped functions still shape the data.** `MWRTTI.cp` needs the unreferenced `__get_typeid`
  (and its `std::bad_typeid`) for `std::exception`'s type name to precede `std::bad_cast`'s in
  `.rodata`; the linker drops the function, its strings and its vtable.
- **A struct that stays in memory.** `ExPPC_FindExceptionRecord` reads its `FragmentInfo` local back
  from the stack after an inlined call filled it in. GC/2.7 keeps it there only when the caller
  reaches it through a pointer variable (`FragmentInfo *frag = &fragment;`); used by name, the
  fields are promoted to registers and the frame disappears.
- **Register order follows declaration order, loads follow assignment order.** The two array
  cases of `ExPPC_UnwindStack` match with `long size, n; char *ptr;` declared without initializers
  and assigned in the order retail loads them; initialized declarations in any order do not.
- **`#pragma exception_terminate`** in a function body gives the `0x8E` terminate action retail has
  in `ExPPC_UnwindStack` and in the inlined part of `ExPPC_ThrowHandler`; `#pragma exception_magic`
  gives `__unexpected` access to the current catch block (`__exception_magic`).
- **`extab_padding` and pooled data do not mix.** The catch-all action of `__unexpected` has two
  unused bytes that MWCC leaves uninitialized (they differ on every compile; retail has `0x0255`).
  `dtk extab clean` (the `extab_padding` option) fixes such bytes but rewrites the object, and the
  rewrite clears the flag byte (`0x10`) MWCC sets in `.comment` for a section's data-pool base
  symbol (`...rodata.0`). Without the flag mwldeppc no longer keeps that section whole, and strips
  the strings the code reaches through the base register (0x60 bytes of `.rodata` here).
  `tools/extabpad.py` sets the bytes in place instead, as a `post-compile` step in `configure.py`.
- **Assembly functions switch the peephole pass off for the rest of a file** (GC/1.2.5n): with
  `__init_hardware` and `__flush_cache` at the top of `dolphin/os/__ppc_eabi_init.cpp`, and
  `__start`/`__init_registers` ahead of `__init_data` in `dolphin/os/__start.c`, the C functions
  after them come out with retail's unscheduled prologues and redundant branches, with no pragma.



























































































## Levers measured in wave 46 (game long tail, agent g1)

Three units flipped (`Game/BkWorm`, `Game/SonicteamPadManager`, `Game/AudioDataBank`), all of them
read with the allocator trace of wave 44 (`tools/alloctrace.py`, in `tools/` since wave 47; it
names functions by their unmangled names, `-s CreateLockons`, and lists the names it saw when
one is not found). In each case the trace said exactly which node was out of
place and why, where several hundred shapes over earlier waves had not.

- **A variable assigned from an expression is merged into that expression's temporary when the
  last step is a conversion or a shared address, and takes the temporary's (higher) index.**
  `s32 key = (u16)id;` is a truncation and a widening: the key became the truncation's back-end
  temporary, ranked above every declared local. `s32 key = id & 0xFFFF;` computes the mask into
  the key itself, which then keeps its declaration's place (`Game/AudioDataBank`). Likewise
  `PadState *state = &states[i];` was merged into the address temporary of `states[i]`; under
  `#pragma opt_common_subs off` it stays a local of its own (`Game/SonicteamPadManager`).
- **K = 29 is the line, counted with every coalesced copy.** A value is set aside (and coloured
  first, r31) only with 29 or more neighbours, 12 of them physical for a value live across calls.
  `Game/BkWorm`'s counter had 29 and took r31; the inline `operator->` of a shared_ptr adds one
  coalesced result copy per use, and one use written through the pointer itself
  (`m_lockons[i].px->`) took it to 28. Removing or adding exactly one copy is the lever; check it
  with `--node N` (the list of neighbours) before writing variants.
- **Volatile registers follow the same order.** A temporary created later (a hoisted invariant, a
  CSE address) has a higher index, is coloured earlier and takes the lower register.
- **The optimizer and the code generator share loads differently.** With common subexpressions
  off, three `state->m_state` reads stay three loads for the optimizer, and the code generator's
  value numbering drops the two in single-predecessor blocks: retail's lone reload in a switch's
  default case.
- **An RTTI name ahead of the static tables is a string literal.** `Game/BkWorm`'s `.rodata` had
  "BkWormBase" between two file-scope tables; an unused `static const char *const` initialised
  with that literal puts it there, and the RTTI record shares the literal. The linker drops the
  pointer.
- Seen and not closed: `Game/StageTitleTask` and `Game/PjsEventActionManager` both have `this` at
  29 neighbours because the inline `FileExists` keeps two coalesced copies of the file system
  (call result and local); one fewer would very probably close both. `Game/EggShadowAndroid`'s
  `vfDisp_0x64` has `this` at 27 (28 with the handle in a local) and needs 29.



























































































## RenderWare, fifth pass (wave 46, agent r1)

- **Statement-order climbs.** Every single move and swap of one *line* of a function body (not
  only of the declarations), compiled and scored per round, best kept, repeated (the climber is a
  table writer around `tools/pprobe.py`, one pprobe process per round; about 2000 variants a
  minute). It finds orders no earlier sweep tried: `RpTriStrip`'s `fn_8045EF64` matched with the
  loop's counter and cursor set before the first mesh's index pointer is stored (two rows, the
  constant 1 of the mesh count in r6 for retail's r3, which three waves of header-store
  permutations had not moved), and `fn_8045E904` went from 13 rows to 6. Read every proposal
  before keeping it: most of what the climb offers in a long function moves a line across a
  brace or a condition, changes behaviour and is not retail's shape (a `values++` moved into one
  arm, a `case` label moved into the previous case's block, a flag set before the read that it
  reports).
- **`int` and `long` are different types to the scheduler.** RenderWare's `RwInt32` is `int`;
  this project's `s32` is `long`. A byte widened into an `s32` local (`s32 max = color->red`)
  loads after the next byte, into an `int` local before it (`RwImage`'s `fn_80487FA8`: with that
  change and the pixel pointer declared ahead of the row counter it matches). Toggling every
  other open function's `s32`/`u32` declarations to `int`/`unsigned int` one at a time changed
  nothing else, so it is not a general lever.
- **An indexed byte as an array index** (`palette[src[x]]`) gives retail's `slwi`; the same index
  read through a post-incremented pointer (`palette[*src++]`) masks the byte with `rlwinm`
  (`RwImage`'s `fn_80488088`, 27 rows to 10 with an exhaustive search over the declaration and
  assignment orders of the mask copy's locals under its `opt_propagation off`).
- **A strength-reduced pointer of GC 1.3.2 written as a declared pointer.** Where GC 1.3.2's own
  pointer for `font->texture[i]` took the counter's register, a declared pointer that walks from
  the font itself (`slot = (RwTexture **)font; ... slot[0x14 / 4] = ...; slot++;`, declared ahead
  of the counter) gives retail's `mr` of the font, its stores at 20 and both registers
  (`Rt2dFont`'s `fn_80472A60`); a pointer to the array itself (`font->texture`) gets the registers
  but adds the `addi`.
- **A `for` that breaks out and returns the counter** (`for (i = n; i-- > 0;) if (a[i] == x)
  break; return i;`) forms the strength-reduced pointer's offset before the array is loaded:
  every hand-walked pointer form left the two registers swapped (`RpMaterialList`'s
  `fn_8045B8EC`, which linked the unit).
- Unsolved, for the next pass: the reassociation of `(lists + listsSize) + 31` (GC 1.3.2 this
  time, `RpGeometryGameCubeInstance`'s `fn_8046C0D4`; casts, a pointer sum and an inline helper
  for the rounding do not stop it); `RwPowerPipe`'s two stack allocators (the aligned size in r5
  for retail's r4 under every spelling, type and flag set tried, GC 1.3 to 3.0a3); `RwImage`'s
  depth conversion `fn_8048915C`, whose palette case colours the image's width and palette
  ahead of the loop's temporaries where retail colours them behind.



























































































## SDK and runtime, wave 47 (agent s1)

- **`MSL_Common/Src/strtold` linked** with tools/alloctrace.py. Retail colours the parameters
  read, context and overflow after the eleven long-lived locals; this source had them first
  because, in the pass after the cost push of `negative`, each parameter still had exactly 29
  neighbours (K = 29). A replay of the dumped graph with one extra coalesced neighbour on every
  value except the NAN matcher's pointer and the hoisted ctype base gave retail's order exactly,
  which pointed at those two: the INFINITY and NAN matchers share one `char *expected` declared
  with the function's locals (two block-scoped pointers were one node too many). Then
  `radixMarker` declared last (its index sets it last among the locals, r21) and `if (result)`
  for `(double)result != 0.0` (operand order of the fcmpu; the extra 0.0 constant stays).
- **What-if replays.** Dump the graph once, then replay simplify + colour (the replay reproduces the
  compiler exactly) with an edge removed, a degree bumped, or a fake coalesced node added on a set
  of values, and compare against retail's registers. It tells which kind of change can work before
  any source is written (build/t/whatif.py, wi125*.py in the s1 worktree).
- **GC/1.2.5n has the same allocator.** Its mwcceppc.exe: simplifygraph(class, K, nused) at
  0x4CE400, assigncolors(class, stack) at 0x4CE2D0 (ret 0x4CE3F4), buildinterferencegraph at
  0x530A00 (0x530A04 after its first mov), node array `*(IGNode ***)0x587E3C`; IGNode +0 next, +8
  cost (filled lazily by 0x532790, only when a cost push is needed; read it at assigncolors),
  +0xC index, +0xE degree, +0x10 colour, +0x12 flags (2 pushed, 4 coalesced, 8 absorbed a copy),
  +0x14 count, +0x16 s16 adj[]. Class 0 is the GPRs here (virtual count at 0x58846E, 0x58846C for class 1), K = 29,
  costs are loop-weighted. PCode: blocks at 0x587C74, block+0x14 first instruction, op s16 at
  +0x14, argc +0x1A, args at +0x1C (12 bytes, byte 0 = register class, s16 at +2 = register); the
  procedure name is `*(proc + 0xA) + 0xA` as in 2.7, proc in ebx at simplifygraph. A tracer built
  on these (tools/alloctrace125.py, a subclass of tools/alloctrace.py's Tracer)
  replays correctly on OSFatal, reverb_std and reverb_hi. Findings: OSFatal's ScreenReport line
  pointer and reverb_std's work pointer (see the unit headers); reverb_hi's graph differs more.



























































































## SDK and runtime, wave 49 (agent s2)

- **tools/colsim.py reads GC/1.2.5n traces.** The unit's compiler in build.ninja picks the tracer
  (tools/alloctrace125.py for 1.2.5n); `--cls 4/3` keep their meaning (1.2.5n's classes are 0 =
  GPR, 1 = FPR, translated). 1.2.5n's nodes have 2.7's layout for what the simulation needs
  (degree = adjacency count, flag 4 = coalesced into the node or register in the colour field),
  so the replay is shared; selfcheck is clean on both reverbs and on a GC/2.7 unit
  (Game/VehicleArrow). New: `--greedy N --neighbours` lets each greedy step add 1-3 neighbours to a
  node, and a greedy run that stops short prints the values still wrong.
- **Building a per-node want.** Map each saved-register node to retail's register from
  tools/fndiff.py's rows plus the trace's `--ir` (the node's first instruction says which value it
  is: the same register in ours can be several values in disjoint ranges). To score variants whose
  node numbers move, key each node by its first IR appearance (block, position, operand); that
  transfers the want across shapes with the same code (build/t/h2.py in the s2 worktree), and
  colsim's replay of each variant then says how many values are still wrong, also with a
  hypothetical change applied on top. This separated ReverbSTDCreate into three independent
  changes (unit header): two more neighbours for the work pointer, i coloured after k/j (a
  declaration order does that), and each line's size numbered before its length.
- **Frame size limits inline locals.** In 1.2.5n a second local in the inlined DLcreate (`s32
  length = max_length;`) grew ReverbSTDCreate's frame by 16 bytes (two expansions), while an extra
  unused or used local of the outer function did not; retail's frame (168) therefore rules out
  extra DLcreate locals.
- **Inline numbering in 1.2.5n (from the reverb traces).** An expansion's parameters are numbered
  among the expansion's temporaries (in reverse, the later call first), and its declared local and
  result in a later group; no spelling of the local moved it into the first group.



























































































## RenderWare GameCube driver, sixth pass (wave 47, agent r2)

Read with `tools/alloctrace.py`; `RenderWare/RpInterpolatorGameCube` linked (30 rows to 0).

- **Only a variable's later live range takes a temporary by coalescing.** A copy `MR var, tmp`
  from a load or table lookup into a variable stayed a copy (one `mr` more, and the temporary
  coloured on its own) while the target was the variable's first web; the same copy into a
  second web of the variable (numbered with the split webs, between the declared locals and the
  back end's temporaries) was coalesced. `fn_80464814` matches with the GQR variable first
  holding the start morph target's index (`gqr = interpolator->startMorphTarget; start =
  &targets[gqr];`), so the positions' GQR value is a second web and its lookup lands in it.
- **A declared local coloured last avoids the registers of everything that interferes with
  it.** With the lookup coalesced, the lookup's index as a declared local (declared last) took
  retail's r8 behind the GQR value and the descriptor; a back-end CSE temporary is coloured
  first and takes the lowest register.
- **Function-scope declarations of one case's variables** (`RwGameCubeRaster`'s tiling copies,
  the 16-bit case's walking pointer, tile counter and row offset; the other cases' block
  variables shadow them) colour them ahead of every case's block locals: the row offset takes
  retail's r26 and leaves r23 unused, which no block-level declaration order could give.
- **Locals declared at the top in retail's colouring order** (`RpSkinGameCube`'s `fn_80451BCC`:
  the mesh and the remaining count ahead of the first loop's id and counter) take the registers
  that are handed out first.
- Three inline table lookups written as one inline function with three local arrays (types,
  sizes, scales) keep the pool and stack order and give retail's registers for the table words.
- Still open, with the trace's reading: `RwGameCubeDevice`'s `fn_80493C84` (the chosen format
  must be coloured before the structure copy's load temporaries, so it must be a back-end
  temporary made after them, yet with the format assigned before the test and 2 in the arm);
  `RwGameCubeRaster`'s 32-bit `li offset,0` (scheduled behind the row set-up; it is generated
  first, `#pragma scheduling off` shows); `RpMultiTextureGameCube`'s strip lookups (the second
  INDEX() temporary is coloured first in every spelling); `RpGameCubeVertex`'s `fn_80465ED4` (the
  inline switch's result is coloured before the strength-reduced weld offset).



























































































## RenderWare, sixth pass (wave 47, agent r1)

Five functions closed (`RwFreeList`'s `fn_804800DC`, `RwPowerPipe`'s `fn_8049B8BC` and
`fn_8049B92C`, `RwMatrix`'s `fn_8047E298`, `RwPaletteQuantize`'s `fn_8048F1E4`); no unit flipped
(`RwFreeList` is one register row from it). What closed them:

- **Copy propagation is what reassociates.** `(block + heapSize) + (alignment + 7)`, which every
  spelling turned into `(block + heapSize + alignment) + 7`, keeps its shape under `#pragma
  opt_propagation off` once both halves are variables (`RwFreeList`). Under propagation off a
  local copy inside one block is still folded; only copies whose target is used in another block
  reach the allocator.
- **A copy that the allocator coalesces away makes the block be scheduled again.** Retail's
  `mr r18,r3; lwz; lwz; mr r19,r4; mr r20,r5` (loads ahead of the parameter copies) came from
  `bytes = freeList->heapSize; heapSize = bytes;`: once the copy is gone the block is rescheduled
  with the loads reading `r3` directly. A block whose order is right before colouring but wrong
  after it, or the other way round, is worth one such copy.
- **Read the error call's arguments.** `E_RW_NOMEM` (0x80000013) takes the size: with
  `_rwerror(0x80000013, size)` the aligned size stays live in r4 as the variadic call's second
  argument, which is the whole register difference of the temporary-memory allocators (five rows
  each, open since wave 42).
- **An empty arm that survives as `bne`/`b`:** `if (x >= 0.0f) { x = x; } else { x = -x; }` under
  `#pragma opt_lifetimes off` (the self-copy keeps the arm; with lifetimes split it takes another
  float register). `opt_lifetimes off` also makes a variable one node over all its definitions,
  which put a restored value into the register of the value it restores (`fn_8049B8BC`'s
  `top = ...` in the error path) before the error-call lever was found.
- **Operand order numbers the temporaries.** `leaf->r * (1.0f / leaf->weight)` loads the channel
  before the constant and the weight, so they are numbered (and coloured) in retail's order, where
  a `recip` local computed first numbers them the other way. An expanded copy and the standalone
  function can need different declaration orders (an expansion colours its locals in reverse);
  `fn_8048F1E4` expands a static inline copy of `fn_8048DAC8` for that reason.
- Seen and not closed: `fn_8047FDB0` (the sum `base + (alignment + 7)` takes r6 as a value of its
  own and `add r7,r7,r9` in place, retail `add r7,r9,r7` in r7: the alignment load must still be
  live when the sum is coloured, which no spelling tried does); `RwImage`'s `fn_804886CC` gets
  retail's `length + (strlen + extra)` only with the second sum as an inline function's result,
  and then 34 rows of registers (the segment length must be coloured before the scratch size);
  `RwImageResample`'s `fn_8048A790` needs the row loop's locals pushed in an earlier pass than the
  parameters (each one neighbour fewer, or the parameters seven more).



























































































## SDK and runtime, wave 49 (agent s1)

- **The global allocation operators are `Runtime.PPCEABI.H/New.cp`** (0x803A0208-0x803A03BC, linked).
  Every section of the four operators (extab, extabindex, .text, the thrown type's name
  "!std::exception!!std::bad_alloc!!" in .rodata, the new handler in .sbss) sits between
  `CPlusLibPPC.cp` and `NMWException.cp`, so they are a runtime file, built like the other C++
  runtime files (`cflags_runtime_cpp`). Deferred inlining gives the layout: source order new, delete,
  new[], delete[] comes out reversed, and new[] and delete[] carry inlined copies (new[]'s copy
  compares the size before the frame is set up, the out-of-line new uses `mr.`). `throw()` on the
  delete operators is their SPECIFICATION action. `bad_alloc` is defined inline in the file: its
  destructor, vtable, RTTI and the strings of the weak `what()`s are emitted and dropped at link
  (the game's copies come first), and the DOL hash holds. new's retry loop must be
  `for (;;) { p = malloc(n); if (p) break; ... } return p;` (a `return` inside the loop adds a
  branch, a `while ((p = malloc(n)) == 0)` rotates the loop). malloc and free keep their
  placeholder names (fn_803A2DC4/fn_803A2D54, see msl_internal.h).
- **OSFatal's build settings checked**: only GC/1.2.5n with the Dolphin flags matches its three
  other functions; ScreenReport is register-only. A what-if replay with retail's registers for every
  clear-loop temporary (build/t/clrwant.py, wi*.py in the s1 worktree) shows retail's clear loop is
  this source's with its 24 * (i / 8) induction value coloured early (r5): the replay needs that
  value to be a node indexed above the unrolled temporaries (the late copy made at counter-loop
  conversion), which also fits retail initialising it after the counter. Not reached from source
  yet (unit header).
- **OSFatal, round 2 with tools/colsim.py (GC/1.2.5n traces)**: the greedy search with neighbours
  and costs stops at 4 of 69 registers wrong (induction value, an address temporary, the line
  pointer and one clear-loop temporary renumbered); xfb stays cost-pushed. Every source form that
  should leave 24 * (i / 8) to the back end (inside the address, macro, inline result, casts)
  compiles to identical code: GC/1.2.5n canonicalises these index expressions before the loop
  passes, so the induction value's creation time is not steered by the spelling. Loop forms of the
  line restart (for(;;), do, while) are identical or worse. Details in the unit header.



























































































## The instruction scheduler (wave 49)

`python tools/schedtrace.py -u Unit -s symbol` runs the unit's own GC/2.7 compiler under the
Windows debug API (as tools/alloctrace.py does) and prints, for every block the scheduler ran on,
the instructions in the order they reached it (latency, height, ALAP cycle, predecessors; `--dag`
every edge and what it carries), then each placement with the ready instructions it beat and the
rule that decided, those the pipeline model refused ("unit busy") and the empty slots. `-g REGEX`
picks blocks by an instruction (`-g "LBZ.*11"`), `--src` traces a variant, `--skip 0` suppresses
the pre-allocation pass for that function (an experiment). Its docstring has the addresses and
structures. The choices are replayed from the dumped data: `replay_ok` held in every block traced
(about 13,500 placements in Game/EffBelt, Game/CityLaser, CRI/mpv_coef, CRI/sfxa and
RenderWare/RwGameCubeRaster), and hand-made test functions came out as predicted.

What it shows:

- **Two passes, and when the second one runs.** At -O4 (`#pragma scheduling twice`, the default)
  every block of more than two instructions is scheduled before register allocation (entry and
  exit blocks excepted) and marked done. It is scheduled AGAIN after allocation only if an
  instruction was inserted into it or deleted from it in between: the allocator dropping a dead
  value (a clrlwi whose result the store no longer uses, an unused copy of r3) or a coalesced copy,
  loop-latch rewriting, spill code. That second pass starts from the first pass's order, sees the
  real registers and therefore anti and output edges between values that share a register, and
  has no opcode-class rule. Whether a block was rescheduled is the first thing to check: a dead
  instruction in the block changes the order of everything in it.
- **The DAG.** A definition gets an edge to every later use (its latency) and to every later
  definition; anti and output edges carry no latency except for LR/CTR/XER. Memory: a load gets an
  edge to every later store that may alias, a store to every later load and store; stores to one
  base pointer at different offsets still count as aliasing, so a block's stores are a chain and
  every load is pinned behind the stores above it. A load from a const object gets no edge.
  Calls and other barriers order everything around them.
- **The choice.** In each cycle (two picks on the 750) the scheduler walks the unplaced instructions
  in their input order, takes the first ready one the pipeline model accepts (one load or store per
  cycle), and replaces it only with a strictly better later one: (a) urgent (its ALAP cycle has
  come) over not urgent; (b) more successors whose last unplaced predecessor it is ("frees");
  (c) greater height; (d) in the pre-allocation pass only, the lower opcode class (0 mr/fmr,
  1 stores/compares/mtctr, 2 arithmetic, shifts and rotates, 3 loads, 4 li/lis). Otherwise the
  earlier instruction stays. So equal-height instructions keep the frontend's order (an inline
  call's arguments evaluated right to left, for example), a `lis` whose `addi` waits on nothing
  else goes first, and in the first pass `li` goes behind an equal `addi` or `rlwinm`.
- **`#pragma scheduling once|twice|off`** (`once` = after allocation only) sets the mode for the
  functions that follow; it moved every function tried, but not to retail (it changes the
  allocation of the whole function), so it is a tool for experiments rather than a lever found.

Findings on the known scheduling residues:

- **Game/CityLaser SetState: closed by `static const float s_beamRadius = DynamicFloat(10.0f);`**
  (probes/Game_CityLaser_W49t1.py, 0 rows; the object differs from the current one only inside
  SetState, s_beamRadius stays in .sbss). The firing collider's eleventh argument is stored to the
  stack (`stw r0,8(r1)`) and that store had a memory edge (latency 2) to the load of s_beamRadius;
  the critical path was 5, `fmr f1,f31` was not urgent in cycle 0 and `mr r4,r3` beat it by
  freeing `addi r3` (anti-dependent on r3). With the radius const, the load loses the edge, the
  critical path is 3 and `fmr` is urgent in cycle 0, as in retail. Not applied here: the unit is
  another agent's.
- **Game/EffBelt Draw: 23 -> 15 rows by passing the alpha float straight to the setter**
  (`RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b, point->m_alpha)`, and the
  same with `newest->m_alpha`; `(u8)point->m_alpha` is the same; probes/Game_EffBelt_W49t1b.py).
  With `(int)point->m_alpha` the conversion to the u8 parameter leaves a clrlwi that the store no
  longer uses; the allocator deletes it, so both loop bodies are scheduled a second time after
  allocation, where `fadds f1,f5,f4` must wait for `fadds f0,f1,f0` to read f1: the load of z frees
  its fadds and the load of y does not, so z's load moves ahead of y's. Without the int step the
  bodies are scheduled once and keep retail's x, y, z. What is left: green before blue (2 rows in
  the first loop: the three colour loads have equal height and free nothing, so they keep the
  order the inline call evaluated its arguments in, b, g, r; retail's g, b, r is a frontend
  order, and all 24 setter parameter orders with the float alpha give 15 or 16 rows,
  probes/Game_EffBelt_W49t1.py) and 13 rows of registers in the second loop (retail has r, g, b in
  r6, r7, r8 and the vertex in r9): an allocator question for tools/alloctrace.py.
- **CRI/sfxa fn_803D1568 (the pool lis): not closed.** In the first pass the pool's `lis` frees its
  `addi` and goes into cycle 0's second slot, ahead of every constant (each constant's store also
  waits on the store chain, so the `li`s free nothing and go by height down the chain). The block
  is rescheduled after allocation (the copy of the result into r3 is deleted), with our registers.
  Retail's order is what the second pass gives with retail's registers: 31 in r5 and the pool's
  address in r5 after it, so the `addi` waits on `stw r5,12(r3)` (anti) and `li r5,31` (output),
  `lis` frees nothing and drops behind by height (9 against 20). So the difference is the
  allocation (0 in r8, 31 in r5, 100 in r0), which follows from the first pass's order, and the
  first pass cannot put the `lis` late while its `addi` has no other predecessor. `#pragma
  scheduling once` gives 17 rows (it also changes the search loop's block).
- **RenderWare/RwGameCubeRaster `li offset,0`: not closed.** The row set-up block (srawi, mullw,
  rlwinm, add, three `li`s, mtctr) is scheduled in the first pass with the opcode-class rule on:
  every `li` (class 4) loses to the equal-height `rlwinm`/`add` (class 2), so `li offset,0`, first
  in the input, goes behind them; the block is rescheduled after allocation (a dead `y & 3` rlwinm
  is deleted), and that pass, without the class rule, keeps the first pass's order. Retail's order
  (srawi, li, mullw, add, rlwinm, li, li) fits a second-pass-only schedule of an input with the
  `li` first and the `add` before the `rlwinm`; no first-pass schedule puts a `li` second while an
  equal `addi`/`rlwinm` is ready. `#pragma scheduling once` on fn_8049572C gives 28 rows there
  (probes/RenderWare_RwGameCubeRaster_W49t1.py).
- **CRI/mpv_coef fn_803E0D08 (multiply before the reload): not closed.** That block is scheduled
  once (first pass). In cycle 15 both the multiply `(2 * level + 1) * qscale` and the reload of
  the position (`lwz r31,20(r4)`) are urgent (ALAP 14 and 15); the reload is the last unplaced
  predecessor of the `lbzx` (the matrix pointer was loaded in cycle 14) and the multiply's
  successor still waits on that `lbzx`, so the reload wins on "frees 1 vs 0". Retail needs the
  multiply to win there: the reload not urgent in that cycle (the block's critical path one cycle
  longer, or the multiply ready one cycle earlier) or the `lbzx` with another predecessor still
  open. The level and qscale loads wait on the stores of `pos`/`first` (same base, may alias), which
  is what sets the cycle.
  **Closed in wave 50 (agent L1): `(((blk->level & 0x7FFFFFFF) << 1) + 1)`.** The mask is a no-op
  (slwi 1 drops bit 31), but GC/2.7 folds the clrlwi into the shift and leaves the clrlwi dead; the
  allocator deletes it, so the block is scheduled again after allocation. That pass sees real
  registers: the sign load/compare and the `lbzx` all use r0, so the `lbzx` has an anti edge from
  the `cmpwi`, which is still unplaced in cycle 15; the reload frees nothing, and the multiply wins
  on height (13 vs 12), giving retail's order. Lever worth trying on any first-pass-only order
  residue: a no-op mask/shift that the peephole folds away (a dead rlwinm) forces the second pass
  on exactly that block (the variants are in probes/CRI_mpv_coef_w50L1.py; a copy into another
  variable, `s8 *s0`, was NOT coalesced and did not trigger it).



























































































## Pooled-base order and leftover branches (wave 50, agent C3)

- **Two pooled bases: the section the unit pooled first gets the higher register.** When a
  function uses two pooled bases (`.rodata` and `.bss`, both with many neighbours, coloured by
  index), the base of the section that the *unit* pooled first, in any earlier function
  (uncalled stand-ins included), comes out in the higher saved register. A function pools a
  section once it reaches three of its objects. Small test units: a stand-in that touches three
  `.bss` globals ahead of the first function that pools `.rodata` flips every later function to
  `.bss` r31; moving it behind that function gives `.rodata` r31. This closed `CRI/adxt`
  (adxt_GetTime): its `.bss` layout stand-in `adxt_order` now stands behind fn_803C0A90. The
  same order question is open in MPV_Init (`CRI/mpv_lib`).
- **GC/2.7 leaves redundant tests as branches.** `if (a < b) goto fail; if (a >= b) goto ok;
  fail: ...` compiles to `blt fail; bge ok; fail:` (closed `CRI/mwsfcre` fn_8040629C); a switch
  case whose only store is redundant (`case 4: ret = 1; break;` with `ret` already 1 on that
  path, or with `default: break;` and `return ret`) leaves a dead `b` behind the tree
  (fn_8040543C's mwsfcre_HasAudio: `case 4: ret = 1; break; case 2: case 3: ret = 0; return
  ret; default: break;`). The DOL has the `blt X; bge Y; X:` pattern on one compare only there.
- **A plain local initialised from an inline's result is a copy** that the allocator deletes;
  the block is then scheduled a second time after allocation. A `const` block-scope local is
  the result itself (fn_8040543C's SetFrmBufs frame size, schedule fixed).



























































































## GC 1.3.2 traced: alloctrace, colsim/autowant and schedtrace (wave 50, agent R2)

GC 1.3.2 (the RenderWare 2D toolkit and world/instancing files) is no longer a blind compiler. Its
mwcceppc.exe carries 2.7's Coloring.c and Scheduler.c almost byte for byte at other addresses:
colorinstructions 0x5077B0, assigncolors 0x507A30 (ret 0x507B49), buildinterferencegraph 0x579CF0,
scheduleinstructions 0x506E10 (the whole scheduler is 2.7's minus 0xD80), and the globals
(interference graph 0x5E87D0, block list 0x5E87B0, register counts 0x5E8778/0x5E8A7C, class
0x5E931F, reg_state 0x5E4BF0, opcode table 0x5BEE78, critical path 0x5DF8FC, model 0x5DF8F8).
They were found by matching 2.7's three routines with absolute addresses and call targets masked
(one hit each, about 90% of the bytes equal) and reading the globals at the same offsets.
`tools/alloctrace.py` keeps them in `ADDRS` and picks the table from the unit's compiler
(`use_version`); colsim, autowant and schedtrace follow it. The node and instruction layouts are
2.7's and the replays agree (`replay_ok=True` on every function tried).

What the traces showed in `RenderWare/Rt2dFont` (two functions closed in a few probes after three
waves of blind shapes):
- **Locals are numbered as in 2.7**: function locals in reverse declaration order, block locals
  below them. A declaration move that changes nothing is a move that leaves the numbering of the
  nodes that decide the colours unchanged; trace before concluding that order does not matter.
- **A block local that shares a register with a function local by accident of colouring order**
  (the new glyph-code list of the font readers): retail's colours needed the block locals at
  function level, in the slot the trace names (fn_804724AC: ahead of the glyph array; fn_8047149C:
  where the texture and the result were, those two moved to the end).
- **A plain `static` helper is emitted out of line by GC 1.3.2 even when every call is inlined**;
  `static inline` drops the copy.
- **A loop bound written out, not kept in a variable** (fn_80471300): `i < highest - lowest + 1`
  makes the unroller form `range - 7` from the expression while CSE still gives the count one
  register for the allocation and the stored width; with `num = range + 1` it forms `num - 8`.



























































































## Levers measured in wave 50 (CRI/mpv_pic, agent C2)

- **Long runs of stores are split into basic blocks, and a base pointer folds only inside the block
  that defines it.** `p[i] = 0.0` for 192 doubles off `p = h + 0x6A0` becomes blocks of about 80
  instructions (schedtrace lists them); inside the first block the stores fold into the handle
  (`stfd f0,0x6A0(r3)`...), after it they stay on `p` if `p` is still live (or keep `p`'s register
  when the base is defined in an earlier block). Where the split falls depends on the statement
  form: single statements split after 77 stores, `*p++ = 0.0` after 83 (CRI/mpv_pic fn_803D548C,
  retail's), chained assignments anywhere from 51 to 96. A pointer moved on by `++` leaves the
  later blocks on the value it has at the split (h + 0x740 there).
- **An inline function's result is not propagated into later blocks.** `o = MpvGetIdctOut(h, 1);
  out = o->blk;` before an `if` keeps `addi r5,h,0x158` as the base of the stores after the `if`
  (fn_803D590C, fn_803D594C); the same address written out, in a local, a loop or an inline
  helper's parameter folds into the handle.
- **A store through a pointer defined in the block gives its `addi` a height in the first pass.**
  fn_803D53D8's `mr r30,h` (a loop pointer) beat the block pointer's `addi` on the opcode class;
  writing the block argument's fields through `blk` instead of `h` (the code is the same, folded)
  put the `addi` first.
- **`opt_common_subs off` makes a shared subexpression a back-end temporary**, numbered after the
  table loads: fn_803D642C's code length moved from r30 to retail's r31 (alloctrace/colsim gave the
  renumbering; `autowant --greedy` found it).
- **Slice loops with calls: `opt_loop_invariants off`** keeps the motion vectors' addresses
  (`addi r5,h,0x308`) at each call, as retail has them, instead of hoisted into saved registers.



























































































## A loop in its own inline, and .bss kept whole (wave 51, agent C3)

- **Hoisted constants become copies of the counter only when the loop's counter belongs to an
  inline expansion.** CRI/mwsfsvr fn_8040780C: retail's preheader is `li i,0; li one,1; mr z1,i;
  mr z2,i` (the two zero stores of the second busy-flag expansion hoisted as copies of the counter's
  zero); with the loop written in the function body GC/2.7 gives `li i,0; li one,1; li zero,0`
  whatever the pragmas or store spellings. The same loop moved into a `static inline` with its own
  counter (`mwsfsvr_ServeLoop`, called inside the `if`) gives retail's code exactly; CRI/mwsfcre's
  FreeAll inline already showed the pattern (`li r30,0; mr r28,r30`). Worth trying wherever retail
  has `mr rX,<counter>` copies of a loop counter's initial value. It did not help CRI/sfxz's
  re-materialised fill zero (fn_803D22F4, its loops are already in an inline), and wrapping a whole
  function body in an inline moved registers the wrong way (CRI/sfxcnv, CRI/mwsffrm, CRI/mwsfcre).
- **A unit's .bss tail that nothing reads** (CRI/mwsfsvr: 0x14 bytes after the served handle, before
  CRI/cftcnv.c's 8-byte-aligned tables): a separate `#pragma force_active` array was still dropped
  by our link in this C unit; one 0x18-byte object (dtk's size for the symbol) holding the handle
  and the unused words links.


























































































## Inline parameters written to (wave 51, agent M4)

- **A pragma conflict resolved by an inline instead.** Game/NpcControlSonicType UpdateAttack needed
  `opt_propagation off` for the character table's registers (player r4, table r3, offset r0) and
  propagation on for the WatchJump temporary (off, its address is a copy to r5 that the first
  scheduling pass puts first). colsim on the propagation-on graph wanted the creation order
  player, table, kind (the table's lis numbered between the player load and the kind load). The
  inline accessor now writes to its pointer parameter (`player = static_cast<PlayerBase *>(player);`,
  which keeps the inlined argument a variable loaded first) and moves a table local on by the kind
  (`table += kind; return *table;`, an inline local numbered ahead of the back end's temporaries):
  0 rows with propagation on, unit Matching (probes/Game_NpcControlSonicType_W51M4.py). The same
  lever may fit Game/EggShadowAndroid vfDisp_0x64 (the same temporary-address residue).
- **What did not carry over:** a declared pointer local holding a constant address (Game/
  DevilDoomCtrlUnitPsychoObject's group table) is removed whatever is written to it, propagation
  off included; and a float local initialised from an inline's result is coalesced before
  scheduling (no extra fmr in the first pass, unlike the integer copies of wave 50).
- **autowant needs the mangled name for the objects** when the compiler's name differs (C++
  methods): wrap it so fnside reads the mangled symbol, else it aligns 0 nodes.

























































































## Levers measured in wave 51 (CRI MPV, agent C2)

- **A dead conversion before a store forces the second scheduling pass on the next block.**
  CRI/mpv_pic fn_803D548C (5 rows, wave 50) closed with the block routine's type returning `s32`
  instead of `u8`: `flag[i] = f(h, blk)` then converts to the byte flag with a clrlwi that the
  `stb` does not use; the allocator deletes it, so the block that starts with that `stb` (the
  next call's set-up) is scheduled again after allocation, and the sixth call gets retail's
  order (`addi r3,h,0x358` before `mr r4,blk`, `mr r3,h` after the store). The `(u8)`/`(s8)` casts
  or `& 0xFF` on that one call do the same. The wave 50 lever (a no-op mask, CRI/mpv_coef) and
  this one are the same mechanism: look for a value narrowed only for a store at the top of the
  block whose order is wrong (probes/CRI_mpv_pic_w51c2c.py).
- **Pooled-base order, again (CRI/mpv_lib MPV_Init linked).** The unit's `.bss` layout stand-in
  (MpvLibBssOrder) pooled `.bss` first; a second uncalled stand-in ahead of it that reads three
  `.rodata` objects makes the unit pool `.rodata` first, and MPV_Init's bases come out as retail's
  (`.rodata` r31, `.bss` r30). An uncalled stand-in costs nothing in the link.
- **Inline locals are coloured between the back-end temporaries and the named locals, and an
  expansion's locals can sit apart from its temporaries.** CRI/mpv_dec fn_803D9580: the loop-top
  start-code search (an expanded static function) has its `p` as a back-end temporary (v93, opens
  r26) and its `type` as an inline local (v60, opens r25); retail's bits/ptr of the user-data case
  (r29/r26) need both coloured between those two, ptr first. Writing that search out in the loop
  (no expansion) gives the case retail's registers but costs a copy of the type through r4.
  Not closed.
























































































## Levers measured in wave 51 (CRI ADX, agent C5)

- **A conversion copy into a call's parameter forces the second scheduling pass.** CRI/gcci's
  overflow block (`over = pos * sct_len - fsize; p = buf + tr_size - over; memset(p, 0, over)`)
  was scheduled in retail's order in the first pass, but `over` was a `long` passed to memset's
  `size_t` parameter: the conversion is a copy the allocator deletes, so the block was scheduled
  again after allocation, where the subtraction (it frees the `lwz r0` that overwrites its operand)
  moved ahead of the `hn->buf` load. Declared `size_t`, the copy is gone and the first pass's
  order stays; declared ahead of the length (`size_t over; long len; char *p;`) it is numbered
  below the length and the length takes retail's r28 (autowant). That linked CRI/gcci after about
  25 earlier spellings. Look for `(deleted later)` copies in schedtrace output of a block whose
  first-pass order is already retail's.
- **A wait loop that must reload its flag** (CRI/axrna fn_803CDEC0, `while (hn->dma_data[i] != 0)`)
  branches back to the `lwz` in retail and to the compare in GC/2.7: read it through
  `*(volatile int *)&...`. pprobe does not score branch offsets inside a function; fndiff shows it.
- **A missing block of instructions can be a missing clamp**: CRI/adx_adpcm fn_803C4D3C was 20
  instructions short because the mixed sample is clipped to 16 bits too.
- **Open, traced:** CRI/adxsjd fn_803B6C6C needs `n` (an expanded getter's call result, a back-end
  temporary with 19 neighbours) coloured after the hoisted 0x7FFFFFFF; a second definition of `n`
  on another path makes it a declared local and gives retail's registers (probe `twopath`, with
  extra code), but no code-free spelling does. CRI/axrna fn_803CE78C's kept entry test `k < 100000`
  appears with `#pragma opt_propagation off` (the wait loops then match), which costs the `i = 0`
  folding of three induction pointers (13 rows).
























































































## The copied zero and inline loops (wave 51, agent R5)

- **`li i,0; mr off,i; mr val,i` means the loop was expanded from an inline function.** GC/2.7
  and GC 1.3.2 both start a loop's strength-reduced offsets (and an explicit offset stepped beside
  the counter) as copies of the counter's zero only when the loop is the body of an expanded inline
  function, with the counter the inline's own local or its by-value parameter (the caller passing
  0 or a zeroed local). Written in place, or with the counter reached through a pointer
  (`for (*pk = 0; ...)`), every induction variable gets its own `li`. Small test units, then
  confirmed in `RpDMorphGameCube`'s instance callback (the two quantised streams' target loops as
  inline functions: autowant's conflicts gone, 97.8% -> 98.7%) and in the instance builders of
  `RpGeometryGameCubeInstance`/`RpWorldSectorGameCubeInstance` (every instruction retail's; three
  registers left, which colsim ties to the counter's index relative to the caller's size copy).
- A caller variable updated by the inline through a pointer (`*&lists`) stays the caller's node;
  the same value passed by value and stepped in the inline is a copy with a register of its own.






















































































## Address folding and switch trees (wave 51, CRI SFD remainder, agent C4)

- **Two kinds of base folding.** A pointer moved in place (`buf -= 6`) has its uses rewritten
  onto the incoming register before allocation (`lbz r4,-5(r5)`...) and its `addi` sunk to the
  end of the block (schedtrace shows the input). Retail's "only the first use folded" is the
  other kind: the uses reach the allocator on the moved pointer and a post-allocation pass folds
  the `addi` into each following use until the old register is overwritten, which the first load
  does (`subi r28,r5,6; lbz r5,-6(r5); lbz r4,1(r28)`). `p = buf -= 6;` with the loads through
  `p` gives the second kind while `buf` keeps its parameter's register; `p = buf; buf -= 6`,
  `buf = p - 6`, casts and `buf = &buf[-6]` all give the first. Closed CRI/sfd_sfh fn_803F11A4.
- **Switch trees.** GC/2.7 tested case 2 first for `case 1/case 2/default`; retail's `cmpwi 1;
  beq; bge; b default; cmpwi 3; bge default` is the tree for cases 0, 1 and 2 with case 0 on the
  default label (`case 0: default:` written last puts the default block last as retail has it;
  CRI/sfd_mps fn_803F2528).
- **Frame order of two expanded inlines' locals.** fn_803F1CB0 (CRI/sfd_mps) needed both of its
  same-sized records as inline locals (the earlier expansion higher in the frame); one inline and
  one named local put them the other way round.
- **Unsolved here:** a `clrlwi r0,r0,24` retail keeps on a loaded byte before `subfic 0xB8`
  (fn_803F2528), the converters of CRI/sfd_time (retail adds the terms as written,
  `m*K1 + (((h*K2 + s*K3) + f*1000) + half*500)`; a flat sum of the five terms gives that
  association under GC/2.7 too, but not retail's registers), sfd_pts fn_803FBE08 (its hn + 0x3554
  is folded into hn whatever the spelling, including the double assignment above).





















































































## RenderWare image files (wave 51, agent R3)

- **Unroll factors come from `#pragma ppc_unroll_instructions_limit`.** GC/2.7 has two loop
  unrollers: the IR one (`opt_unroll_count`, `opt_unroll_instr_count`, `opt_unroll_loops`) and the
  back end's counter-loop unroller (the `srwi. rN,count,k; mtctr; ... andi. count,count,2^k-1;
  mtctr` pair), which the opt_unroll_* pragmas never touch. Its instruction limit defaults to 70:
  `RwImage`'s gamma loop (13 instructions a copy) gets two copies at 70 and below, four from 72 to
  about 128 (retail), eight at 200; `ppc_unroll_factor_limit N` caps the factor. That closed
  RwImageGammaCorrect (fn_804894B8, 54 rows and .text -176 to 0). Worth one probe on any loop whose
  copy count differs from retail's; it changed nothing in RpWorldGameCubeDisplayList (GC 1.3.2).
- **Inline expansions are numbered latest-first, and so are their stack slots**: in
  RwImageReadMaskedImage (fn_80488B94) the mask read's expansion (the second call) had the lower
  node numbers and the lower stack slot. Retail colours the mask first but keeps the image's read
  struct higher on the stack. The image read one inline level deeper (a wrapper that returns the
  read) fixes the numbering; owning the two read structs in the caller (passed to the read by
  pointer, declared image first) fixes the stack order independently. Matched with the read's
  locals declared start, found, format, extension (probes/RenderWare_RwImage_W51R3b..d.py).
- **Expansion locals are numbered in declaration order** (a function's own in reverse): writing
  RwImageResample's body as a static inline function that the real function returns puts its row
  locals in the first colouring pass and its parameters with the outer locals, as retail has them
  (fn_8048A790 29 rows to 19). Not kept: fn_8048A96C, which inlines it twice, gets worse.
- **Out-of-line copies are link blockers that objdiff hides**: a plain `static` helper that every
  caller inlines is still emitted by GC/2.7 (`static inline` drops it), and a recursive static
  inline function's leftover copy goes to the end of `.text`; compare `nm -S` of both objects when
  a unit's `.text` size differs while its functions match (RwPaletteQuantize, +524 to +228).




















































































## @N names count temporaries; stuck graphs (wave 51, agent M1)

- **A unit's `@N` constant names are a budget of compiler temporaries.** Measured in
  `Game/MotionPlayWork` (probes/Game_MotionPlayWork_W51num.py): every expanded inline call
  (`TopMatrix()`, `StackTop()`, a NULL-defaulting wrapper costs three) and every split web of a reused
  local (`i`, `index` used by several loops) takes one number; a declared local, block-scope ones
  included, takes none, and writing an inline's body out gives one back. Functions are numbered in
  compile order (address order in a unit compiled last-defined first), so a shape that adds one
  temporary renames every later constant and objdiff drops each function that loads one to 99%
  (the DOL is unaffected). Where retail's names equal ours, retail's function has exactly our count:
  a search can be restricted to number-neutral shapes (fn_804175C8: a loop's own counter and index,
  -2, paid back by two `StackTop()` copies, +2; 27 -> 18 rows), and an `nm` of each variant's
  object shows the count at once.
- **Stuck graphs.** A function whose retail colours put a long-lived value that is used once in the
  lowest saved register (fn_8041DBD4's target, r17) had a colouring that got stuck: the value was
  spilled first on cost/degree. alloctrace prints `cost 0` for every node when the graph never gets
  stuck (costs are computed only then); colsim with those costs cannot reproduce such a function.
  Adding coalesced neighbours near the values live at the stuck point (colsim's add-neighbours,
  or a copy of another temporary's neighbour set) is the model; in the source, an expanded inline's
  result used as an argument (`StackTop()`) and a declared block local holding `TopMatrix()` both
  made the graph stick (80 -> 35 rows), while inline wrappers whose parameters are passed straight
  through change nothing.




















































































## GC 1.2.5n IR (wave 52)

`tools/alloctrace125.py --ir` now prints the allocator's IR for GC/1.2.5n units, and
`tools/autowant.py` runs on them (it picks tools/alloctrace125.py by the unit's compiler; GC/2.7 and
GC/1.3.2 go through tools/alloctrace.py unchanged, checked byte for byte on Game/RangeCylinder
HitRim). The wave 49 dump printed garbage (`stbux`, `rfi`, ...) because it named opcodes from
0x569578, which is inside the inline ASSEMBLER's table (22-byte entries, 'abs' .. 'ps_madds1.' from
0x568028, 1055 names). The structures of 1.2.5n's mwcceppc.exe:
- **opcode table** 0x5654B0, 16-byte entries {char *name; char *format; ...}, 468 opcodes 'B', 'BL',
  'BC', 'BCLR' ... 'PENTRY', 'PEXIT' (found from the strings "BCLR"/"BCCTR" and their one
  reference each);
- **block list** `*(PCodeBlock **)0x587C74`: +0 next, +0x14 first instruction, +0x1C the compiler's
  block number (with gaps);
- **instruction**: +0 next, +4 prev, +8 block, +0x14 s16 opcode, +0x16 u16 flags, +0x1A s16 argc,
  +0x1C args, 12 bytes each;
- **argument**: +0 kind, +1 flags or sub-kind, +2 payload. Kinds 0-3 are registers of class GPR,
  FPR, SPR, CR field (+1: 1 use, 2 def, 4 added later by liveness; +2 s16 register, virtual from 32
  = the interference graph's node index); 4 immediate (+2 s32); 5 memory (+1 relocation: 1 plain,
  2 small data, 4 call target, 6 lo, 8 ha; +2 s32 offset; +6 Object *, named like a procedure);
  6 label (+2 PCodeLabel *, label +4 its block); 9 and 10 operands without a register (10 trails
  MR and ADDI).
The IR is read at buildinterferencegraph's entry for class 0 (0x530A04), so it is before
coalescing, as 2.7's. dump_ir returns alloctrace.py's tuple form (registers as kind 0 with 2.7's
class numbers 4/3/1/0), so tools written for 2.7 read it as is.

What autowant does differently on 1.2.5n (all of it inside `ver == "1.2.5n"` branches):
- **Mnemonic families.** 1.2.5n writes MR as `addi rD,rS,0`, and objdump gives clrlwi/slwi for
  RLWINM, cmpw for CMP, blt for BT: both sides go through one alias table before aligning.
- **Pairing on registers.** 1.2.5n's post-allocation scheduler moves much more than 2.7's (the
  unrolled clear loops of OSFatal), and a mnemonic-only alignment paired the wrong copies (54
  colour mismatches on ScreenReport). The IR's colours are our object's registers, so IR and object
  are paired on (family, registers): a sequence alignment of those signatures, then the leftovers
  signature by signature. ScreenReport: 0 mismatches, 121 nodes.
- **Coalesced nodes** vote for the node they were merged into (+0x10 holds a node or a register);
  colsim colours only uncoalesced nodes, so without this every coalesced want counted as wrong.

First runs (current sources; the wrong count includes volatile registers):
- OSFatal ScreenReport: 35 of 119 wrong, no single change; closest v73 (the value retail keeps in
  r5) renumbered above v143 (14 wrong).
- reverb_std fn_80387898 (ReverbSTDCreate): 14 of 76; `--greedy 4` reaches 2 (v35 -> 94.3,
  v48 -> 64.31, v36 -> 49.32; v32/v35 still swapped r23/r31).
- reverb_hi fn_80386990 (ReverbHICreate): 20 of 100; closest v56 renumbered to 33.5 (17).
Commands: `python tools/alloctrace125.py <unit> <fn> - --ir` (fn = the name after the unit's
#defines), `python tools/autowant.py -u <unit> -s <fn> --colsim [--greedy N] [--cls 3]`, and colsim
with the printed want (`build/autowant_<fn>.txt`) for `--neighbours`/`--costs`.



















































































## One value per name: reused scratch variables under opt_lifetimes off (wave 52, agent G2)

- **`#pragma opt_lifetimes off` makes every named local ONE virtual register for the whole
  function, so a variable written twice is one allocator node and one scheduler register.** With the
  pass on, GC/2.7 splits a reused name into separate values (a reuse alone changes nothing).
  `Game/RangeCylinder.cpp`'s HitRim (18 rows through waves 43-51, the store back to p.z scheduled
  ahead of py's fnmsubs in the first pass by height 31 against 30) links: the cylinder's radius is
  loaded into `pz` again (`pz = m_cylinder.m_radius; float r2 = pz * pz;`), so in the first pass the
  load has anti edges from both readers of pz (the fnmsubs and the store); the store no longer
  frees it, py's fnmsubs wins on "frees 1 vs 0", and the order is retail's. The float registers then
  came from the same lever plus declaration order, each step read off tools/autowant.py --colsim:
  `r4` first holds k2 squared (retail has both in f10), `inv` first holds the sphere's radius
  (both f6; the square through a named `s2` keeps fmuls + fsubs, `inv * inv` inside the sum fuses
  into fnmsubs), `inv` declared first, `py` declared next to pz and `r4` after k2. Scope the pragma
  to the function (`reset` after it). Signs that a function wants this: two values that share a
  register in retail where the second is loaded or computed just after the first's last use, or a
  first-pass order that no height/frees change explains.
- Tried without result on the two other one-function-short units of this range: BulletUtil
  fn_8005A9D0 (12 rows; the lifetime pass off alone changes nothing, kind and the contact list,
  both r20 in retail, as one name give 32 rows; colsim finds no single change, so greedy has nothing
  to chain) and PlayerCharaColliImpl fn_80098224 (13 rows; lifetimes off alone 13, the outer object
  and touched as one name 16, touched hoisted out of the loop 17; colsim --greedy --neighbours
  --costs leaves the counter, the outer object and the inner AcceptHit address wrong).


















































































## Inline locals as a renumbering tool (wave 52, CRI SFD, agent C4)

colsim's "renumber node X to N.5" answers were reached in four units by giving the value a kind
whose index lies where colsim asked, without changing the code:

- **A pointer that must be numbered above an inline's counter** (CRI/sfd_pts fn_803FB4C0,
  hn + idx * 0x74 against PtsFind's i): a getter inline whose *local* holds the pointer
  (`SfdHn *q = ...; return q;`), assigned to a declared local after the first store. The getter
  without its local, or the assignment ahead of the store, leave 6-22 rows.
- **A reread that must be numbered above an earlier getter's result** (CRI/sfd_mps fn_803F1CB0,
  the work pointer against the frame-info getter): the tail block moved into an inline function
  of its own (`SfdMpsSetInfo`), with the reread written `w = hn->work` there; through the
  one-expression getter it stays below.
- **A parameter that must be numbered above the locals** (CRI/sfd_adx fn_803EDED0, the length
  that retail decrements in its own register): the loop moved into an inline whose counter is the
  caller's variable reached through a pointer parameter (`for (*pi = 0; *pi < len; *pi += 18)`);
  the length becomes the inline's by-value parameter and the counter stays the caller's node.
  With the inline's own counter the function got worse (23 rows).
- **A local's two declarations swapped** (CRI/sfd_time fn_803FD660, 38 -> 2 rows) when colsim
  names two adjacent locals.
- **Load after a store.** Retail's `lwz work,0x2004(hn)` after `stw r0,0(out)` in the SFD ADX
  readers is `*out = 0;` written before `work = hn->work;`: the load waits on the store.
- **A written inline parameter keeps a base address.** CRI/sfd_pts fn_803FBE08: passing hn->stm
  to TimeInfoUpdate as a parameter that the inline assigns (`stm = (SfdStm *)stm;`) stops GC/2.7
  folding hn + 0x1F30 into the indexed load (53 -> 28 rows); the same write on `&hn->f_3554`
  does not keep that pointer, so the function stays open.

















































































## Block-local counters and deeper inlines (wave 52, CRI MPV, agent C1)

- **A variable reused by several loops is one set of webs; block-local copies are not.**
  CRI/mpv_vlctbl fn_803DD014 (eight short loops over a value, each fully unrolled) was 8
  instructions short for three waves: retail loads each unrolled value twice (`li` for the entry
  `len << 8 | (i & 0xFF)`, `li` again for its negation), GC/2.7 once with one `i`, `j` and `c`
  declared for the whole function.  `#pragma opt_lifetimes off` gave retail's instruction count
  (not its registers), which pointed at the variables' webs; each group written as a block with
  its own `s32 i; s32 j; s16 c;` (what a macro with block locals gives) matches every instruction
  and register.  Worth one probe wherever retail materialises a constant more often than GC/2.7
  does, or where one counter serves many loops.
- **An inline one level deeper is expanded later and numbered lower.**  CRI/mpv_dec fn_803D9580
  needed the user-data case's `bits`/`ptr` coloured after the loop-top start-code search's `p`
  and before its `type` (wave 51 trace).  The case as an inline function plus the loop-top search
  called through a one-line wrapper inline (so it is expanded after the case) gives retail's
  registers; the wrapper also moves that search's stack slots, fixed by passing its two chunks
  from the caller (declared last).  Then define the functions in retail's order (fn_803D94D0 ahead
  of fn_803D9580: definition order decides `.text` order even for a caller) and make the static
  helpers `static inline` so no out-of-line copy is emitted.
- **Not closed:** CRI/mps fn_803D4F90 (the dead `b; b` after the unrolled loop reads as a
  post-loop check folded after layout; no source check reproduces it), CRI/mpv_vlc fn_803DE34C
  (work + 0x300 base, every spelling folded), CRI/mpv_idct fn_803DF3A0 (75 rows, schedule).
















































































## RenderWare text and palette (wave 52, agent R4)

- **The copied zero, again, under GC 1.3.2.** `Rt2dFont`'s default reader (fn_804737E4) starts its
  font-path search with `li r4,0; lwz p; mr r28,r4` (the file's zero a copy of the counter's); the
  search as a `static inline` function with its own counter gives it, and the function now has
  retail's instructions (53 -> 39 rows, registers only). Its colouring is stuck (nodes pushed on
  cost) and no declaration order, parameter split or pragma moves it.
- **Walking copies between declared variables stay copies.** `RtCharset`'s quad builder copies the
  string, the indices and the base into new registers at the loop (`mr`, `mr`, `clrlwi`): written
  as locals assigned from the parameters and walked (`str = string; idx = indices; b = base;`),
  GC/2.7 keeps the `mr`s and converts the u16 base there; the same body as a static inline
  function gives the counters copied zeroes retail does not have. Register-blind rows 32 -> 17.
- **A load ahead of another by operand position**: `if (lbl == (c = *str))` loads the global
  first, as retail does; `c = *str; if (lbl == c)` loads the string first.
- **Reading the simplify passes** (RwImageResample fn_8048A790): retail's register order is what
  GC/2.7 gives when the row locals are pushed in the first pass, in index order. Only the lowest
  of them has to be under K: each one pushed takes one neighbour off the next. So a node one
  neighbour short in the first pass can be the whole difference; count which of its neighbours
  are the row's own temporaries before trying to move the parameters (they would need seven more).















































































## Two locals for one value, and an uncoalesced constant (wave 52, agent G1)

- **Game/TVehicleCarMove UpdateModel (linked):** retail's `lwz r26,4(r3); mr r3,r26` ahead of a
  three-way branch (the copy in r3 serving two arms, r26 serving the arm with calls) is two
  locals: a const local holding the load (`void *const partFrame = ...;`) copied into the named
  local the two call-free arms pass (`frame = partFrame;`), the arm with calls passing the const
  local. An LTM in a local of its own then gives `mr r0,r3; mr r3,r26; mr r4,r0`. The wave 50/51
  diagnosis (the strength-reduced spin offset numbered with the front end's values) was not
  needed: with these and every register local declared at the top (the third loop on its own
  counter, declared first, ahead of the reference to the state) the graph colours as retail's.
  autowant/colsim were rerun after each shape change: the wanted change moved each time.
- **colsim pair searches:** renumbering two nodes to the same fractional index makes one of them
  vanish in `simulate` (the relabel map collides); offset the second one.
- **Game/VehicleColliMove Settle (open):** colsim wants the counter one neighbour heavier and the
  inner loop's AcceptHit address as a local declared between the world and the counter. That local
  gives every register retail's, but GC/2.7 never coalesces the `lis/addi` address into it
  (`addi r0; mr r25,r0`), in every spelling tried (see the unit's comment).














































































## RenderWare lowest-matched files (wave 52, agent R5)

- **A pointer moved through the loop costs a copy that takes a scheduling slot.** `fn_8046D8C8`
  (RpWorldGameCubeDisplayList, GC 1.3.2) read `indices[0..2]` through `indices++`: the parameter's
  copy (deleted after allocation) took cycle 1's second slot in the entry block, so the loop
  counter's `li` landed before the second result store and needed a register of its own. Read by
  position (`indices[i + k]`), the function matches (three waves, 15 orders before). The same
  spelling gave `fn_8046E3E0` retail's register kinds; autowant then asked for the counter numbered
  between the vertex and strip counts (declared `numStrips, i, numVertices, run`), and the header
  address summed left to right (`out + numStrips * 3 + numVertices * vertexSize`): 58 -> 6 rows,
  left is the order of `numStrips++` against the vertex count's sunk `+ 2`.
- **A value narrowed at every use keeps its masks.** Retail's `clrlslwi r0,r12,16,2` on a freshly
  loaded u16 index, and a subtraction from the unnarrowed register, are a 32-bit variable with
  `(u16)` casts at the uses; a u16 variable copy-propagates the `lhz` result and drops the mask
  (RpGameCubeVertex `fn_80465CDC`).
- **A second web of a dead declared local numbers a value between the locals and the back end's
  temporaries.** The same function's index had to be coloured after the strength-reduced row
  pointers and before the row counter (autowant: renumber between them); stored through a pointer
  into the caller's dead `offset`, it is a later web of that local and takes retail's r12. With the
  index as the inline's own local or the caller's fresh local it stays above or below them.
- **A no-op mask in the entry block reorders the parameter copies.** `(numIndices & 0x7FFFFFFF) *
  sizeof(u16)` leaves a dead clrlwi (the wave 50 lever): the entry block is scheduled again after
  allocation, where the `slwi` reads r6 directly and the copy of numIndices drops behind the
  allocation size, as retail has it. `fn_80465CDC` linked with it.
- **Plain `static` helpers again.** RpMultiTextureGameCube's two triangle-list lookups were
  expanded at every call and still emitted out of line (`.text` +640); `static inline` fixes it.
- **GC/2.7 refuses to expand a large inline**: an inline holding a loop and two levels of inline
  calls stays out of line under `#pragma inline_depth` and `inline_bottom_up`, wherever placed;
  `#pragma inline_max_size(4096)` ahead of the file expands it.













































































## A reused variable's webs (wave 52, agent G4)

- **One variable, two values: the later value is a split web numbered just above the declared
  locals.** GC/2.7 splits a variable that is assigned twice with unrelated values into webs; the
  first web keeps the variable's number, every later web takes a new low number above the
  function's declared locals (below inline locals and the back end's temporaries). This closed
  `Game/MemoryCardCrypt` (CardDes::Crypt, nine waves at 21-25 rows): the S-box inline's column
  variable first holds the row's high bit (`col = x[0] << 1; row = col | x[5]; col = ...`), which
  puts the row's `or` ahead of the column's in the first scheduling pass (a variable redefined is an
  output/anti dependence before allocation, so the column's new value has to wait for the bit's
  last use) and lets the bit and the column share retail's register; the row is a variable of
  Crypt's that its first loop also uses as counter, passed to the inline by reference, so its S-box
  value is a split web numbered above the column's, as colsim asked (probes/Game_MemoryCardCrypt_W52G4.py,
  `rt_L1`; declared only in the inline or only as a plain Crypt local: 21 rows).
- **In-place updates are recognised by operand position.** With `col` a copy of `row`,
  `row = col | b` is propagated to `row = row | b` and kept as one web (an in-place update), while
  `row = b | col` becomes a new web with the operands in that order. Retail's
  `or rD, bit, b` with rD a new register is therefore not reachable through a copy; it needs the
  destination to be another variable.
- Not carried over: `first`/`first2`/`first3` of Game/DevilDoomCtrlUnitPsychoObject Tick as webs
  of one variable (10 to 143 rows), the float temporaries of Game/csdMotionPalette InitTextCast as
  webs of reused floats (8 rows, unchanged), the outer counter of Game/PlayerShadowMotionHand Load
  reused by the second loop nest (11 to 19 rows).












































































## Where an expansion's locals are numbered (wave 52, agent R2)

- **An inline's own locals are numbered upwards in declaration order, above the caller's locals and
  the back end's temporaries, and every node of one expansion is numbered together.** A value that
  colsim wants *between* two nodes of an expanded loop (RenderWare instancing: the size copy kept for
  DCFlushRange, wanted between the loop counter and the mesh offset) cannot be a caller local, a
  block local (numbered below the function's locals) or a local of another small inline (its block is
  numbered apart, cp2 in probes/RenderWare_RpGeometryGameCubeInstance_W52r2.py got 20 -> 7 rows):
  it has to be a local of the same expansion. fn_8046C0D4 and its twin fn_8046D4C8 matched with the
  whole tail (size copy, memset, header, mesh loop, flush) in one inline whose locals are declared
  counter, size copy, mesh offset, mesh index pointer; the caller's other values go in by pointer
  (`*&x` folds back, the caller's numbering is untouched). The counter being the inline's own local
  also gives the copied zero (wave 51).
- **The same lever under GC/2.7** (RpSkinGameCube fn_80450938, retail steps the list cursor after the
  mesh offset): the mesh loop alone as an inline with the counter a by-value parameter (the caller
  sets `i = 0` and passes `i`), the mesh offset explicit and stepped before the list cursor, and the
  mesh's index pointer a local declared after the offset (variant om). Explicit statements are
  stepped in source order; strength-reduced induction variables come after them.
- **GC 1.3.2 and GC/2.7 refuse to inline a large static inline** (fn_8046B79C's tail, fn_80450938's
  whole tail) and emit it out of line; `#pragma inline_max_size(4096)` inlines it. The size limit is a
  hint that retail's inline was smaller than the shape tried.











































































## Constant reuse and the loop-latch pass (wave 52, CRI SFX, agent C5)

Two back-end passes of GC/2.7's mwcceppc.exe that decide code without being visible in the C
(found with build/t-style tracers on top of tools/schedtrace.py's debugger: breakpoints on
insertpcodeafter 0x4DCDB0, insertpcodebefore 0x4DCDF0, deletepcode 0x4DCE30 and on the calls below):

- **pcode CSE (0x509260..0x509300; eligibility 0x509B00, lookup 0x509D90).** After loop-invariant
  hoisting, a hoisted `li rX,K` is replaced by `mr rX,rY` (then coalesced away) when an equal
  earlier `li rY,K` is available AND rY is a compiler temporary: 0x509B00 rejects an `li` whose
  register number lies outside the temporaries' range (globals 0x5EF218..0x5EA650). A function's own
  declared locals are below that range; an expanded inline's locals (at least a loop counter whose
  first web is split off) can be above it. So retail's `li r0,0; cmpwi r0,9; bge; li r0,0; stw r0`
  (the stored zero loaded again after the entry test) means the counter was the function's OWN
  local, and our single `li` (stores of the counter's register) meant it came from an inline.
  Closed CRI/sfxz fn_803D22F4 and the same spot of fn_803D1C04 by writing the Z table out in both
  functions instead of expanding an inline. Conversely, retail's `li r9,0x80; mr r10,r9` (CRI/cft
  fn_8040A630) needs the first `li` to define a temporary; the obvious inline/parameter shapes did
  not give it there (probes/CRI_cft_W52c5d..f.py).
- **Loop-latch pass (0x502500, called per block between the two scheduling passes).** It sinks a
  loop's `addi iv,iv,K` towards the bdnz, folding K into following `lwz/stw d(iv)` and
  `addi rN,iv,d`, and deletes/re-inserts it, which marks the block for the second scheduling pass.
  It stops (and leaves the block alone) at the first STORE whose first operand has the increment's
  register NUMBER - it compares the number, not the register class, so a float stored by stfd with
  the same virtual number blocks it. CRI/sfxz fn_803D1C04's unrolled luminance loop (75 rows) was
  scheduled once in retail: giving the loops outside the Z table their own counter (k) moved the
  virtual numbers so a stored value met the increment's number. When a loop body's order equals
  `schedtrace --skip 1` output but ours is rescheduled, renumber (a counter of its own, another
  variable) until the pass stops early; probes/CRI_sfxz_W52c5b/c/l.py.

Open, measured: CRI/sfxcnv fn_803CFF44 (handle/destination r29/r31 swap). With the three parameters
cast into locals declared hn, frm, dst (indices dst < frm < hn), colsim gives retail's three
registers with exactly one change: the destination with 2 coalesced (never-pushed) neighbours fewer.
Its extra neighbours are the five `hn->cnv_func` loads coalesced into r12 that the destination is
live across; inline getters for call arguments added none (probes/CRI_sfxcnv_W52c5a.py).
CRI/cvfs cvFsAddDev: a `switch ((s32)found) { case 0: ... }` gives retail's `beq +8; b far` branch
pair (the if form is inverted into one bne) but compares with cmpwi where retail has cmplwi; unsigned
selectors still give cmpwi (probes/CRI_cvfs_W52c5a.py).










































































## The event scene range split in six; FileExists takes the path alone (wave 52, agent G3)

- **`Game/PjsEventActionManager` links: the file system's check takes one argument.** FindScenes
  had `this` one interference neighbour too many for nine waves. `Game/TBGRead.h` declares the
  check as `bool (*m_exists)(const char *path)`; the unit's local copy passed the file system as a
  second argument, and that argument's copy into r4 was the extra neighbour. With the path alone
  the allocator still puts the file system in r4 (r3 holds the path, r0 cannot be a base) and
  retail's registers follow. `Game/StageTitleTask` has the same inline FileExists with two
  arguments and the same one-too-many `this` (not tried; another agent's range).
- **Six translation units in 0x8016F67C..0x80172F48** (`Game/PjsEventActionScene.h` lists them).
  Evidence: `.sdata2` holds equal constants once per unit (0.0f six times) and every data section
  breaks at 8-aligned addresses between them; the `.SNB` string is addressed small-data relative
  by the camera's Load and lis/addi by the scene's IsSnbFile, as `.CEN` and `.SNN` are from their
  own units: a `const char[]` defined in the camera unit. The accessors' cached pointers at
  0x805EF290..0x805EF29C sit with the event state in the last unit's `.sbss`, ahead of
  0x805EF2A0, so they are that unit's globals; the scene's extensions and "ASOBI" are file-scope
  `const char[]` (they precede the RTTI name "Task" in `.sdata2`); seven unreferenced status
  strings follow the constant block in `.rodata` (a static table of their names, which the link
  drops). The scene class's bases are TPjsEventActionData then Task (the RTTI base list and the
  order of the RTTI records in `.sdata` show it), as for the manager.
- **Function-local statics: retail's `.bss` is not GC/2.7's order.** Retail has the name table's
  destructor record, the motion heap's record, then the name table (16 bytes); GC/2.7 emits a
  function-local static object right after its record. The name table is written out like the
  motion heap (guard, record, storage defined after fn_80170234, the constructor and destructor
  named by their symbols, the destructor defined out of line where the implicit one was emitted).
  Every `.bss`/`.sbss` run of function-local statics seen in this range is in ascending size
  order, as if the original compiler sorted them; the frame effects' cache comes out last when
  it is a global defined after the accessor.
- **A strength-reduced inner offset numbered too high** (`UnkEventCharaList::LinkParts`): colsim
  wanted the inner loop's offset numbered below the m_chara load; walking the inner loop with a
  named byte offset (`u32 offset; ... offset += sizeof(...)`) makes it a declared local and
  matches.
- **Open, each the last function of its unit:** `fn_80170C58` (registers; retail's entry block
  copies the parameters in the order r3, r6, r4, r5), the camera's Update (stack slots: the Vec2f
  temporary above the pointer temporaries) and the character list's Find (two scheduling rows
  left, both "second argument set first"). Flipped together, the DOL differed only inside these
  three functions.










































































## RenderWare text and palette, measured (wave 53, agent R4)

No unit of this range linked; what the traces showed, for the next attempt:

- **CSE temporaries are numbered from the LAST use backwards.** RwPaletteQuantize `fn_8048E300`
  loads pos[0..3] once and reuses them in both box tests; GC/2.7 numbers the four load temps in
  reverse order of the *second* test's statements (writing that test a1, a2, a3, a0 makes pos[1]
  the highest), and every one of them below the cell size `1 << level`, which is reused only in
  the first test. Retail colours pos[0] after the size (colsim), which therefore needs pos[0]'s
  reuse found after the size's: no statement order, fresh variables for the second test
  (`b0..b3`), a declared or block-local size, the size held in a reused `a0`/`a3`, or pos[0]
  through a one-line inline getter gives it (probes/RenderWare_RwPaletteQuantize_W53R4.py; a
  declared size moves it into a saved register). `pos[k] + (1 << level)` gives retail's operand
  order (8 rows), `(1 << level) + pos[k]` the current 7. The other open row is the second test's
  `subf.` into r0: retail's compare is folded before the fourth col1 load is live, ours after.
- **RpDMorph `fn_80444088` (copy callback):** colsim on every shape wants the destination atomic
  numbered ABOVE the count (the call result, always the highest saved node) and the destination's
  data between CreateValues' byte size and the count; i.e. retail pushes dst last of all. A
  parameter keeps its low index in every form tried: tail inlines taking dst by value (copies
  coalesce back into v32), a written inline parameter (`dst = (R1Atomic *)dst;`: kept as a second
  node with an extra `mr`, 19-25 rows), the whole body as an inline behind a one-line wrapper
  (13 rows, srcData/dstData/count become expansion locals but dst stays v32). Reusing the source
  parameter for the source's data (`src = (const u8 *)src + offset;`, retail's `add r27,r27,r0`)
  makes them one node as retail has, but takes a neighbour off dst (27). Named copies of the
  memcpy/memset operands and of the allocation and error results are propagated away and add no
  neighbour (probes/RenderWare_RpDMorph_W53R4.py, 40 variants).
- **RwImageResample `fn_8048A790`:** srcX's 29 neighbours are 12 physical, the other 11 locals,
  the row address's two temps and the four converted bytes (v67..v70, one node each); a named
  byte variable (`c = 255.0f * color.red + 0.5f; pixel[0] = c;` x4) under `#pragma opt_lifetimes
  off` merges two of them but is numbered as a declared local (v34), which renumbers every row
  local (28-29 rows; probes/RenderWare_RwImageResample_W53R4.py).
- **RtCharset `fn_80478C14`:** the body as a static inline behind a wrapper (needs
  `#pragma inline_max_size(4096)` or GC/2.7 calls it) keeps the three parameters at v32..v34
  (propagated; writing them is folded) and gives 37-38 rows against 24
  (probes/RenderWare_RtCharset_W53R4.py).










































































## An inline's argument as a renumbering tool: both reverbs linked (wave 53, agent S1)

GC/1.2.5n numbers an expansion's parameters among the expansion's temporaries, the LATER call
first, its declared locals and result in a later group, and back-end temporaries in creation
order. ReverbSTDCreate's last three rows (the all-pass line's length r21 for r20) and
ReverbHICreate's 111 rows were all a question of where DLcreate's `length + 2` is numbered:
- as a back-end temporary inside DLcreate (`(length + 2)` at each use) the comb's and the all-pass's
  +2 come in creation order, which is the wrong one for the all-pass line;
- as the inline's argument by value (`DLcreate(dl, lens[k] + 2)`) the +2 is the parameter, numbered
  below the size (length and size swapped, 18 rows);
- as the result of an inline taking the table entry by value (`Lpad(lens[k])`) every register is
  right but each expansion's parameter takes a frame slot (frame +8, 24 rows);
- as the result of an inline taking it through a CONST POINTER, `LineLength(&lens[k])` with
  `return *len + 2;`, every register is right and the frame is retail's: 0 rows. DLcreate then
  uses its length as is, with the size written at each use (a size local swaps length and size).
ReverbHICreate needs the same form plus `u8 k; u8 i;` (6 rows with i first, 160 with a size local).
Both units are Matching (probes/dolphin_axfx_reverb_std_W53S1.py, dolphin_axfx_reverb_hi_W53S1.py).
The form does not help OSFatal's ScreenReport (see its unit header): there xfb is cost-pushed
(cost 17, degree 136 against xfbH - 24's 17/135) and no renumbering undoes that.








































































## Two one-function files closed (wave 53, CRI SFD stream, agent C4)

- **Loads kept where they are assigned (CRI/mwsfsfx fn_80403A68, linked).** An inline's
  arguments are bound right to left, and a load bound to a parameter is forwarded down to its
  store when no store lies between, so the second plane loaded its pitch before its address
  whatever the parameter order. Under `#pragma opt_propagation off` (scoped to the function) the
  two values as block locals, declared and assigned address first (`a2 = pl[1]; p2 = pl[4];`),
  stay where they are assigned: retail's order and registers. The same pragma with only the
  parameter order reversed gave the order with the registers swapped (4 rows).
- **Two kept call results lift a node into the second simplify pass (CRI/mwsffrm fn_804026E8,
  linked).** Retail pushes the SFH handle after the player, so the handle must have 29 neighbours
  when the first pass reaches it. Declared last (lowest local index, visited first) it had 27;
  each reader result passed through an identity inline (`static inline Sint32 R(Sint32 r)
  { return r; }` round `fn(...) != 1`) is a kept copy and one more neighbour, but only for
  calls made while the handle is live and the GOP flag is not yet (the first two readers);
  the flag, now pushed in the first pass after type and tmpRef, keeps r29. Wrapping a
  non-call expression adds nothing (it is propagated away), and in CRI/sfd_adx fn_803EE000 wrapped
  `!= 0` tests added no neighbour to the buffer either.
- **An indexed read through a written base (CRI/sfd_pts fn_803FBE08, open).** Retail's
  `addi r6,hn,0x1F30 ... mulli 68; addi 0x20; lwzx r3,r6,r3` is a nested inline that writes its
  base parameter and reads `((s32 (*)[17])stm)[i][8]`; `stm[i].f_20`, byte arithmetic or an
  offset variable fold the 0x20 into the displacement. hn + 0x3554 (one use, `cfg[1]`) is still
  folded whatever its type, write, index variable or increment.
- **Not closed:** CRI/sfd_adx fn_803EDD18 (retail's `mr. r4,r3` copy of the SJ: the call result
  is propagated as r3 into the test and the store in every shape tried: pragmas, casts, inline
  creators, a NULL-returning inline that leaves two definitions), fn_803EE000 (the buffer
  parameter needs one more neighbour to be pushed in the second pass; no added temporary
  reached it), CRI/mwsfcre and CRI/sfd_adx fn_803EE504 untouched this wave.







































































## Value folding, merges and dead return jumps (wave 53, CRI MPV, agent C1)

- **GC/2.7 folds `p + k` onto p's base by value, before allocation.** CRI/mpv_vlc fn_803DE34C:
  with p = work + 0x300, every use p - 0x100 ... comes out as work + 0x200 ... (alloctrace --ir
  shows the uses already on work), whatever the spelling: work reassigned after p's definition
  (`work += 0x300`, `work = p`, `work = 0`, with or without opt_lifetimes off), an inline writing
  its parameter, a `static const` offset, optimization_level 2 or 3, all optimizer pragmas off.
  Only a merge stops it: `p = work + 0x300; if (work == NULL) p = NULL;` keeps retail's
  `addi r18,r29,768` and the r18-based uses, at the cost of the test.  Retail has no such test,
  so the function stays open.
- **`b L; b epilogue` after a block is a final `else { return; }` whose test branch was threaded.**
  CRI/sfd_pts fn_803FBB88 has the pair from `... else if (on3) {...} else { return; }`; in
  CRI/mps fn_803D4F90 `if (c) { loop } else { return; }` reproduces the whole tail (and the
  separate `li r3,0` block before the epilogue) for any real test c, but every c that is always
  true is folded before the blocks exist.  What removes the test in retail is still unknown.
- **CRI/mpv_idct fn_803DF3A0:** retail adds `(cx >> 1) + (cy >> 1) * sC` before adding pos->offC;
  GC/2.7 reassociates the single expression, a separate statement for the inner sum keeps
  retail's order.  Its late `lis r6,lbl_805CA940@ha` is an anti-dependence on the ref parameter's
  r6 in the post-allocation pass over the prologue block (schedtrace pass 1), so the schedule
  follows the volatile-register allocation there.






































































## A "struct" global that was several globals (wave 53, CRI/sfd_mpv, agent C2)

- **Retail keeping `&g->a`, `g->b` and `g->c` in registers of their own, with only the first use
  folded into the base, can mean they are separate globals off one pooled base.** CRI/sfd_mpv
  fn_803F87EC (56 rows for six waves; every local-pointer, inline, written-parameter and pragma
  shape was folded into `off(base)`) matched at once when lbl_805CB5E8 (dtk: one 0x7C object) was
  written as seven globals; GC/2.7 lays a unit's .bss out in REVERSE order of definition, so they are
  defined highest address first (prm, wk, bufs, buf, count, size, x00). symbols.txt gets one entry
  per global. Signs: a block the code only ever reaches through `addi rN,base,K` registers, and
  copies/memsets that never cross member boundaries.
- **A copy's source address numbered between the copied value and the copy temporaries**
  (fn_803F3564, `rec.data = info->data` after `hn->tm.tc3c = info->tc`): the copy in an inline whose
  local reads the address before the copy (`u8 *p = info->data; *d = info->tc; rec->data = p;`)
  under opt_propagation off, and the caller's `info` a plain local (the getter inline written out:
  an inline's return variable is numbered above every inline local, the plain local below them).
- **A loop's zero shared with earlier stores** (`li r30,0; stw r30,...; ... cmpwi r30,16`): the loop
  in an inline function of its own (fn_803F3CF4's frame loop, SfdMpvInitFrms(w->frm, w->buf)).
- **One variable for an early value and the search counter** (fn_803F7368: `k` written as `i`)
  moved the counter's webs as colsim asked (31 -> 26 rows). Declaration order of the C locals there
  changes nothing (60 permutations, probes/CRI_sfd_mpv_w53c2o.py).
- Open: fn_803F3B80 (no empty/redundant if, ternary, switch, loop or goto form keeps the compare and
  drops the branch), fn_803F3BA0 (the handle must be numbered above the pooled base), fn_803F4084
  (the work pointer above the pooled base), the split cursor `p` above n1/n2 (fn_803F7368,
  fn_803F42F4), fn_803F3CF4's tail (retail's sixteen pair addresses in eight volatile registers).





































































## A load scaled in place is one node; statement order numbers the temporaries (wave 53, agent G3)

- **`float v = load; v *= expr;` makes the load and the product one allocator node** (an in-place
  update is one web, wave 52), where `float v = load * expr;` gives the load a back-end temporary of
  its own. Retail sharing a register between a freshly loaded value and the product made from it
  (`lfs f8,4(r3) ... fmuls f8,f8,f0`) is the sign. Game/csdMotionPalette InitTextCast (8 rows through
  waves 44-52, linked): the texture size read into pw and sy and scaled in place.
- **Statement order decides the creation order of the back end's temporaries, not their schedule.**
  colsim then asked for the dy subtraction numbered above the uv0.x load: computing pw (the x
  difference) before sy creates the x loads first; the scheduler still puts dy's fsubs where retail
  has it. Locals holding the loads (`float x0 = ...;`) are forwarded and change nothing.
- Declaration order among in-place locals works as for any local (pw declared first: higher index).
- Not carried over: Game/PlayerShadowMotionHand Load (2 rows with the last store's index cast, see
  the unit), Game/DevilDoomCtrlUnitPsychoObject Tick (an inline's local is numbered with the
  inline locals, still below the table address), Game/SonicteamMatrix fn_8040BCD4,
  Game/AdvStaffRollFont ParseEscape.




































































## RenderWare device, raster and image (wave 53, agent R3)

- **`RenderWare/RwImage` links**, both open functions closed with `tools/autowant.py --colsim
  --greedy` read as declaration instructions. A loop-invariant field written in the loop
  (`maskRow += mask->stride`, `srcPixels += sourceImage->stride`) instead of a declared stride local
  is hoisted into a late back-end temporary, numbered above everything and coloured first (retail's
  r3 / r9); a cursor walked by hand (`src[0]`, `src++`) is a declared local where `src[x]` gave the
  loop optimizer's temporary (and keeps the `slwi`); colsim's "renumber counter between A and B"
  was met by declaring the counter between A and B at a wider scope; the order of the entry loads
  and the order of the saved registers were separated by declaring without initialisers and
  assigning in load order (fn_8048915C: 74 rows, then 27, 26, 0). Rerun autowant after every step:
  the wanted change moves.
- **A dead instruction's uses do not count in our graph** (`RtFSystDVD`, 1 row): the refill
  block's dead 64-bit high AND reads the dead adde after the -32 is defined, yet both take r3;
  retail's r4 is what counting that use gives. Probably a builder difference, not a source shape.
- Not closed, measured: `RwGameCubeRaster`'s `li offset,0` (no copy or inline zero survives
  propagation; `#pragma scheduling once` is 28 rows, retail's loops are first-pass orders),
  `RwGameCubeDevice` (if/else and inline forms keep the constant arm first; colsim wants `used`
  numbered above the copy's temporaries), `Rt2dPath` fn_80476510 (the function's own count and the
  expansions' counts want opposite declaration orders), `RwCamera` and `Rt2dPath` fn_804754F4
  (autowant reports order conflicts as well as colours).



































































## Inline argument lists and result temporaries (wave 53, agent G4)

- **A float expression moved into an inline with the values as parameters changes the scheduler's
  input.** `Game/csdLoader`'s InterpolateHermite (29 rows through waves 39-52, 62 instructions
  against retail's 63) gets retail's 63, the conversion constant's unfolded `addi` included, once
  the polynomial is an inline taking `(t, v0, in, d, out, v1)` as floats and the ratio an inline of
  its own (9 rows, registers and one load order; probes/Game_csdLoader_W53G4b..h.py, m.py). The
  parameter order matters (v0 first, `in` before `d` before `out`: 9 rows; other orders 13-34);
  `t*t` and `t*t*t` written as expressions beat locals (18) and arguments (19-39); the operand order
  of the products did not follow any spelling (four spellings, same object).
- **GC/2.7 gives a call's result temporary a slot below every named local; retail interleaves
  them.** With the interpolators returning a class with a constructor by value (hidden result
  pointer), Interpolate matches, but EvaluateTrack and EvaluateCast keep 4 frame-offset rows each
  (details at the top of src/Game/csdLoader.cpp, probes/Game_csdLoader_W53G4i..l.py). A named local
  initialised from the call (`CValueR tmp = f();`) is placed like a temporary. Looks like the
  compiler-version difference of the 'Open question' section; recorded, not kept.
- `Game/gcaxSndVoice` fn_8043CA7C: the sample address in three statements (`sample = table;
  sample += offset; sample += index * 0x50;`) gives retail's `table + offset` first (every
  one-expression spelling is reassociated to `offset + index` first), but the colours move with it
  (31 -> 32 rows); byte 6 of the region in a block local gives retail's r7 for it and shifts the
  temporaries around it (35). colsim --greedy asks for case 0's doubled offset numbered just above
  `start` and case 25's loop start after the offset: a local `off2` is propagated away (32) and the
  operand swap in case 25 costs 11 rows (probes/Game_gcaxSndVoice_W53G4*.py).


































































## Named constants and kept copies: opt_lifetimes with opt_propagation off (wave 53, CRI ADX, agent C3)

- **`#pragma opt_propagation off` keeps a named local that holds a constant or a load, and
  `#pragma opt_lifetimes off` then makes it one value per name.** Alone, opt_lifetimes off changes
  nothing where the frontend propagates the value away (constants are folded into fresh `li`
  temporaries, a call result or `n = ofs1` is copy-propagated); the pair makes the named local
  survive as one allocator node and one scheduler register. Scope both to the function (`reset`
  after it).
- **CRI/sfxa fn_803D1568 links** (waves 45-52, thousands of store orders): retail has 100 and 255
  in r0 because they are one variable (`v = 100; hn->param2 = v; ... v = 0xFF; hn->alpha2 = v;`):
  in the first scheduling pass the 0xFF load then has an anti edge behind the 100's store, which
  no height/frees change could give. With v alone the node is a low-numbered declared local and
  colours late; colsim asked for it coloured before the 127 (`v32 renumbered to 47.5..56.5`). Naming
  the other constants too (`t = 0x1F`, `w = 0x7F`, `o = 1`, `z = 0`, all declared after v) moves
  them below it: 8 of 261 subset/order combinations match, all with every constant named, v first
  and w before o and z (probes/CRI_sfxa_w53C3b.py).
- **CRI/adxt_exec fn_803C3694 links**: the re-read ofs1 took r0 (lowest free; colsim: one
  neighbour more). Written as a second value of the length variable passed to the first parse in
  r4 (`n = ck1.len - ofs; r1 = parse(p, n, &ofs1); ... n = ofs1; ofs += n;`), with both pragmas, it
  joins r4's web. The data pointer has to be its own variable too (`p = ck1.data + ofs;` ahead of
  n), or the argument block computes the length first (probes/CRI_adxt_exec_w53C3.py, p_lo_po).
- **opt_propagation off keeps an expression where it is assigned.** CRI/adxb_aiff fn_803B90A4
  (91 -> 23 rows): GC/2.7 sank the single-use `tag = RD32(p)` gather into its compare, so the size
  was gathered first in the header and the loop block; with propagation off the tag stays ahead.
  `end = p + size - 4` then gives retail's addi/add. Left: retail's AIFF_RD16B shifts the high
  byte with `rlwinm 8,8,23` and inserts the low byte (`rlwimi 0,24,31`); every |-spelling tried
  inserts the high byte into the low one (a `+` keeps the rlwinm but adds).
- Measured without a link: CRI/adxsjd fn_803B67C0 55 -> 42 rows with opt_lifetimes off and the four
  loop counters as i, j, i, k (probes/CRI_adxsjd_w53C3c.py; not kept, about ten nodes still
  wrong, among them the inlined count's values); fn_803B6C6C, CRI/adxb fn_803BA638 and
  CRI/adx_adpcm fn_803C4ADC do not move with either pragma; fn_803C4D3C 200 -> 138 rows with
  opt_lifetimes off (colsim still lists every node wrong, not kept).

































































## The event scene units link; three last-function levers (wave 53, agent G2)

- **A const parameter reorders the entry copies** (`Game/PjsEventActionScene` fn_80170C58, open since
  wave 41): retail copies the parameters r3, r6, r4, r5 and colours start, name and scene first.
  Declaring the last parameter `const int id` (or `u32 id`) gives exactly that, 24 rows to 0; no
  other type or const change of the four does. Worth one probe on any function whose entry block
  copies its parameters out of order (tools: a scan of the asm for entry `mr rS,rN` runs found
  about twenty such functions in the game).
- **A named object built by an out-of-line constructor** (`Game/UnkEventCamera_80171F80` Update:
  stack slots only). Retail calls Vec2f's component constructor out of line *and* keeps the object
  above the expression temporaries, i.e. a named local whose constructor is never expanded. A
  constructor that calls an inline (`Vec2f(float, float) { Set(x, y); }`, as Vector3's copy
  constructor) is never expanded under `-inline level=1`; every other unit expands Vec2f's, so
  `Game/MathTypes.h` has it behind the opt-in macro `MATHTYPES_VEC2F_SET`. `#pragma dont_inline`
  at the call or at the definition does not stop the expansion. Expression temporaries take their
  slots in creation order (statement order): moving the statement first moved the Vec2f up.
- **Inline with the copy as its own local** (`Game/UnkEventCharaList_80172D4C` Find): the copy of
  CopyBaseName's result into Find's local stayed in the first tag-cut block (strcmp's use was not
  propagated) and reordered it. Writing the copy and the three tag cuts as one inline
  (CopyCharaName, CopyBaseName's body written out, since an inline calling an inline is never
  expanded) removed the copy and gave retail's registers (5 rows to 2).
- **"Second argument first" at a member call** (same function, the last 2 rows): the only
  `mr r4,rS; mr r3,rThis; bl member` in the game. Storing the previous call's result through
  `m_models[free].m_chara` instead of `model->m_chara` gives retail's order (0 rows); this->,
  casts, local list pointers, const members, inline wrappers (written-to parameters included) and
  the optimizer pragmas did not (probes/Game_UnkEventCharaList_80172D4C_W53G2*.py).
































































## Narrow locals kept by opt_propagation off (wave 53, agent R5)

- **A narrow value's colour can need it to be a named local, and only `opt_propagation off` keeps
  the copy.** RpMultiTextureGameCube's strip lookups (`fn_804A6CDC`/`fn_804A6E34`, ten waves of a
  v1/v2 register swap): retail loads each strip index straight into its variable (a 32-bit one: a
  u8 variable gets a load temporary and an `mr`, and GC/2.7 does not coalesce virtual copies, it
  only colours them alike by chance), copies them with plain `mr` (no narrowing, so v1, v2, `next`
  and the swap temporary are one 32-bit type) and narrows only at the final address uses. Written
  `(u8)v1` there, the narrowing is a back-end temporary coloured after v0, which then takes r0.
  Retail's narrowings are coloured before v0: they are named u8 locals (`n1 = v1; n2 = v2;` after
  the strip logic, declared ahead of everything), which only survive under
  `#pragma opt_propagation off` around the function (opt_dead_assignments and opt_common_subs off
  do the same here; opt_lifetimes, opt_loop_invariants and opt_strength_reduction off do not).
  Also: the odd-triangle swap saves v2 (`swap = v2; v2 = v1; v1 = swap`), which is retail's
  `mr r0,r12; mr r12,r11; mr r11,r0`. probes/RenderWare_RpMultiTextureGameCube_W53R5c..e.py.
- **Statement order inside a macro body still matters under GC 1.3.2.** RpWorldGameCubeDisplayList
  `fn_8046E3E0` (one scheduling row pair left since wave 43, "every statement order gives ours"):
  `numVertices += run + 2; numStrips++; run = 0;` (the strip count stepped before the run's reset)
  gives retail's `addi +2` ahead of the count's `addi` (W53R5c, n_rb).
- **Read retail's argument set-up before the registers.** `fn_8046E594` saves from r18 in retail
  (r19 in ours): the normal's index count (`count = 1`) is set before the index-copy call, so it
  lives across it. Its TEX4..TEX7 scales are `(1 << (vat >> n)) & 0x1F`, like TEX1..TEX3 (retail
  `srwi; slw; clrlwi`). Both were plain source misreadings worth checking on any `savegpr` mismatch.
- Not carried over: fn_80465ED4's size as a later web of the dead `bytes`/`headerBytes` (16 -> 50
  rows), the copy loop (whole or inner) as an inline (49-50 rows); fn_80466194 with a per-vertex
  copy of the descriptor (propagated away; under opt_propagation off the rest of the function
  changes); fn_804A6F8C's list lookups in the new form (1101 -> 520 rows, parameters still coloured
  last); fn_8046DA24's unrolled-copy pointer chain (pragmas, index/pointer spellings, the copy as an
  inline: 614 -> 420 rows, kept, still one stepped pointer).































































## Frame rounding, const parameters and split statics (wave 53, CRI CFT, agent C6)

- **A struct one word too long grows the frame by 0x10.** GC/2.7 rounds the locals area to 8
  before the saved GPRs: CRI/cft fn_8040A044 and CRI/cftcnv fn_80409C84 (a 24-byte and a 44-byte
  struct plus a saved r31) got 0x60 where retail has 0x50. The callee's argument block is 40 bytes
  (`f18[4]`); every word the code stores was unchanged. When a frame is 0x10 too big and only one
  GPR is saved, try the struct sizes before anything else.
- **Const pointer parameters put loads ahead of the prologue's saves** (confirmed again): the same
  two functions and fn_8040A30C (retail's first load before `stwu`) matched with `const T *`
  parameters (`Uint8 *const *` for the pointer to the table); the prototypes in other units follow.
  `#pragma opt_propagation off` was what kept fn_8040A044's first field a local: with it on, the load
  of the value stored first sank below the other nine loads and took r0.
- **Separate statics, not one struct, when retail walks each array with its own pointer.**
  fn_80409E1C indexed three byte ramps of one struct (one shared induction register with 596/340/84
  displacements); retail has three walked pointers and reloads the table pointers after every
  store, which is what separate `static` arrays give. GC/2.7 lays them out in the order of first
  use, so an uncalled stand-in ahead of the function fixes the `.bss` order; a stand-in's float
  constant lands in `.rodata` too (use none, or use it on purpose: retail's 0.0f after the matrix
  inversion's 1.0f is such a constant).
- **fnmsubs means a negated difference.** CW fuses the LEFT product of `x*y - z*w` (fmsubs); retail's
  fnmsubs of the right product came from `-(z*w - x*y)` (fn_8040A4A8's three cofactors). Declaring
  det ahead of the matrix elements gave retail's float registers (colsim: det numbered above a..i).
- Not closed: CRI/axrna fn_803CDC54 with the voice pointer walked as a declared local gets retail's
  r31 for it but swaps vol and i (8 rows, worse than the kept 6): the clamped volume always merges
  into the expansion's parameter node, numbered below the loop counter (probes/CRI_axrna_W53c6a..c.py).
  CRI/sfxcnv fn_803CFF44: colsim on the cast-into-locals form says the destination needs two
  coalesced neighbours fewer and still leaves three wrong; with --neighbours/--greedy 3 four stay.































































## OSFatal: the data links, ScreenReport needs another pass grouping (wave 54, agent S1)

- **A unit's trailing-padding gaps can be checked before its last function matches.** Flipping
  dolphin/os/OSFatal to Matching with ScreenReport still open and diffing main.dol word by word
  (build/t/dd.py in the S1 worktree: every differing word outside one address range) shows the link
  differs only inside ScreenReport: the .bss -16 and .sdata -4 that tools/unitstatus.py lists are
  alignment the next units (OSRtc's 32-aligned Scb, OSFont's .sdata) take up. Three callees had been
  renamed in symbols.txt (AISetStreamVolLeft/Right, GXAbortFrame) while the source still called the
  old fn_ names: a NonMatching unit does not link, so only a flip shows such stale names.
- **A spill-cost tie is not always the lever.** ScreenReport's first stall is a real tie (xfb and
  xfbH - 24: cost 17, 49 neighbours left; the higher index goes, as in retail). What retail needs is
  a different pass grouping: reading retail's saved registers back as a push order, the line pointer
  goes in the pass of the glyph row counter, xfbW, xfbW - 48, image and the magic numbers, and
  only then the parameters with xpos. The pointer and xpos have the same neighbours but one, so the
  pointer must be at least one neighbour below the parameters and xpos one above them in that pass;
  with both live from line start to line end and the parameters live everywhere, no change to this
  instruction stream gives that. Replays of every single and paired degree change (-2..+2), cost
  change (-3..+100), single edge removal, with and without the induction value renumbered: 5 saved
  registers wrong at best. 20 more source forms (const parameters, identity inlines, a parity-store
  pointer, opt_dead_assignments at the closing brace, opt_lifetimes with opt_propagation) are 86
  rows or worse (probes/dolphin_os_OSFatal_W54S1.py; unit header).






























































## Reassociated sums and store forwarding (wave 54, CRI MPV, agent C1)

- **GC/2.7 reassociates `p + (a + b)` into `(p + b) + a`**, for pointers and integers alike, at every
  optimization level and with every optimizer pragma off (CRI/mpv_idct fn_803DF3A0, alloctrace --ir:
  `src + (sC + hc)` comes out as hc + src, then + sC; `sY + (hy + src)` as src + (hy + sY)).
  A local holding the inner sum is propagated and reassociated the same way; under
  `#pragma opt_dead_assignments off` a block-local `d = sC + hc; ... src + d` keeps retail's
  `add r0,sC,hc; add r0,src,r0`.  The same sum written twice is then merged into one saved value
  (one register fewer than retail); `d = sC; d += hc;` for the second keeps the two apart.  For a
  pointer plus two ints in retail's literal order, an integer local `t = hy + (s32)src` then
  `(u8 *)(sY + t)`.  The function went 75 -> 65 rows (register-blind 31); still open.
- **GC/2.7 forwards a store to a later load of the same global inside one block** (the call
  argument after `lbl = work + k;` is the stored register), but not across a call.  CRI/mpv_vlc
  fn_803DE34C: `p = (u8 *)lbl_805CA8E0;` read after the 0x300 copy's call is retail's code except
  that one row (a load where retail has `addi r18,r29,768`); read before the call it is forwarded
  and folded like `work + 0x300`.  `p = work + 0x300; lbl_805CA8E0 = p;` keeps p unfolded as a
  common value of that block (5 rows, defined one block early).  A second `if (work != NULL)`
  around the last copies is not threaded away.
- CRI/mps fn_803D4F90 (the dead `b; b` pair): a local constant test (also const, also with
  opt_propagation/dead_assignments/dead_code off), `switch` on a constant with a returning default,
  and early returns inside the loop's inline are folded before the blocks exist or leave a test.





























































## A loop body as an expanded inline; declaration numbers, assignment places (wave 54, agent G2)

- **Game/PlayerShadowMotionHand links** (Load, 2 rows through waves 40-53). The first loop's body
  moved into an inline (`LoadModel(this, i, loader, bones)`) turns the slot address into a local of
  the expansion. GC/2.7 refuses to expand an inline whose body calls another inline: reading the
  player through `shared_ptr`'s `operator->` kept it out of line (43 rows) until the body read the
  public `px` (BOOST_NO_MEMBER_TEMPLATE_FRIENDS is defined for Metrowerks, so `px` is public).
- **An expansion's locals are numbered after the caller's locals and the optimizer's common
  subexpressions, below every back-end temporary, upwards in declaration order** (alloctrace: the
  caller's locals v33-v37, the common subexpressions v38-v48, the inline's local v49, the first
  back-end temporary of the loop body v56). So an inline local can be pushed above another local
  of the same expansion but never above a back-end temporary (the reason it does not help
  DevilDoomCtrlUnitPsychoObject's table address or SonicteamMatrix's row-0 loads).
- **Declare without an initialiser to number a node without moving its code.** colsim asked for
  the slot address numbered above one other surviving node of the expansion; `s32 bone;` declared
  ahead of `s` and assigned where retail reads it (`bone = s_handModels[i].m_bone;`) gave 0 rows.
  The same local declared with its initialiser, or the player read into a local, moves the load to
  the top of the loop (5 to 22 rows); a hand-model pointer declared the same way also gives 0.
  See probes/Game_PlayerShadowMotionHand_W54G2.py (variants bone_decl, hm_decl).




























































## A written inline parameter as a neighbour; the status block as an inline (wave 54, CRI SFD stream, agent C4)

- **An inline that writes a parameter whose argument stays live in the caller adds a node.** CRI/sfd_adx
  fn_803EE000: `hn = (SfdAdxHn *)hn;` in the header-search inline (the caller still uses hn after
  it) gives the inline its own copy of the handle, live with the buffer, so the buffer reaches 29
  neighbours and is pushed in the second pass (r29 as retail). Where the caller's value dies at the
  call (CRI/mwsfcre fn_80404038 with its whole body moved into an inline) the copy coalesces back
  into the parameter and nothing changes.
- **A cursor the inline steps through a pointer stays the caller's node.** The same function's walking
  pointer had to be numbered below the expansion's locals (colsim "33.5..38.5"): declared in the
  caller and passed as `u8 **pp`, every `p` in the inline written `*pp`, it matched.
- **A call result kept through an identity inline also keeps the later store on the variable.**
  fn_803EE504: `if ((st2 = SfdAdxR(fn_803C132C(adxt))) != 0) lbl = st2;` gives the handle its 29th
  neighbour and stores st2's saved register (`stw r26`) where the plain form stored r3.
- **A block of a function as an inline of its own puts its locals above the other expansions'.**
  fn_803EE504's status block (work, adxt, st2, tst, st) was coloured after the SJ/count inlines'
  locals as plain caller locals; as an inline taking (hn, len) the five are numbered above them and
  six of 120 declaration orders give retail exactly (probes/CRI_sfd_adx_W54C4g.py).
- **Loads written ahead of an error test are scheduled ahead of the branch.** The SJ reader's chunk
  (`data = info.c1.data; l = info.c1.len;` before `if (err != 0) return err;`) gives retail's two
  loads between the compare and the beq (107 -> 94 rows before the register work).
- **A trailing .bss gap below 8 bytes is the next object's alignment.** CRI/sfd_adx's .bss is 0x24
  in the object and 0x28 in the split; lbl_805CA968 is 0x1C (seven words, cleared by count 7), set
  so in symbols.txt; the 4 bytes are padding before CRI/sfd_sj's 8-aligned .bss.
- **Not closed.** CRI/sfd_adx fn_803EDD18 (11 rows): retail's `mr. r4,r3` needs the SJ as a value
  that interferes with r3; store order, declaration order (24), identity/cast/conversion inlines and
  scoped propagation/lifetime pragmas all propagate r3 (probes/CRI_sfd_adx_W54C4k..s.py).
  CRI/sfd_pts fn_803FBE08: the fold of hn + 0x3554 into `0x3558(hn)` happens even at
  `optimization_level 1`, under every optimizer pragma pair, through u32 arithmetic, volatile,
  moved parameters (`(b += 0x3554)`) and getter inlines; only a merge keeps the `addi`, and every
  merge tried (`if (x) cfg = ...`, a redundant re-test of tinfo, `cfg == NULL`) costs a test
  (probes/CRI_sfd_pts_W54C4..f.py). CRI/mwsfcre fn_80404038: colsim wants the handle numbered above
  the pool base; the whole body in an inline with a written handle parameter coalesces back (68 rows).



























































## RenderWare matrices and the device's last rows (wave 54, agent R3)

- **Natural vector code first.** RwMatrix's RwMatrixRotateOneMinusCosineSine (`fn_8047ECD4`,
  80 rows since wave 42, z in f31 in retail) matched at once when written the way the RenderWare
  vector macros expand: every axis component read through the `const RwV3d *` in each expression
  (no x/y/z locals), `leading = 1 - a*a` then scaled whole, `crossed` formed then scaled whole,
  `sine` = axis * sin, and the rotation stored in matrix order (right, up, at) with the position
  and flags last (probes/RenderWare_RwMatrix_W54R3c.py: of 12 combinations only the pointer-read
  forms with the RW statement order give 0; x/y/z locals give 68-81 rows whatever the order).
  When a float function's statement-order and declaration-order sweeps stall, rewrite it as the
  SDK's macro expansions before tracing registers.
- **fnmsubs cofactors and mask order.** RwMatrixInvert (`fn_8047F0B0`, 60 retail rows, frame 64
  for 32): the four cofactors retail computes with fnmsubs are `-(a*b - c*d)` (the research-notes
  rule from CRI CFT, wave 53), which also took the frame and two saved floats away; the identity
  test is `src->flags & (optimizations & 0x20000)` (retail masks the global first: rlwinm, then
  `and.`). 0 rows.
- **Loads are shared across a branch only through an inline.** RwMatrixOptimize (`fn_8047E990`,
  still open): with the identity error written in place, GC/2.7 reloads every axis after the
  `isNormal && isOrthogonal` test; as an inline function (or inside the `&&` condition) it shares
  every load AND every square with the inlined error measures (132 instructions, six saved floats).
  Retail shares the up/at loads but reloads the right axis, recomputes all squares and fuses
  exactly the three `axis - 1` squares into fmadds while the position's squares stay fmuls/fadds.
  Difference vectors through R5Dot (all fused) or R5LengthSq (none fused), named squares, plain
  sums, `- 0.0f` terms, and the test as `if`, `if (check)` or one `&&` (about 45 shapes,
  probes/RenderWare_RwMatrix_W54R3d..h.py) do not give that mix.
- Not closed, measured: RwGameCubeDevice `fn_80493C84` - ternary arms that fold only after the
  frontend (`(format - format) + 2`, `format * 0 + 2`, `(format & 0) | 2`, `format + 0`) are
  still constant-first (3 rows); the parameter itself overwritten with the switch on a saved copy
  puts the copy (not the chosen value) in the new register (41 rows); the copy and the choice in
  one inline expansion (four shapes) leave `used` at v35 (39 rows; autowant still wants it above
  the copy's temporaries). RwGameCubeRaster `fn_8049572C`: the offset as a strength-reduced
  counter of a second basic counter (`k << 2`, `k * 4`, `(RwInt32)(k * 4u)`, `offset >> 1` stepped
  by 8) gives a plain `li` appended last (3 rows) or a walking pointer (24); the loop optimizer's
  li + mr pair (block 4's shared zero) needs two derived counters of one basic counter with the
  zero shared, not reproduced here (probes/RenderWare_RwGameCubeRaster_W54R3.py).
- RwCamera `fn_804842C8`: autowant (--cls 3) reports conflicts, not a renumbering: retail keeps
  upX/upY/upZ and their doubles in different registers (f13/f6, f31/f7, f30/f5) where our `up *= 2`
  reuses one node; the doubles as named variables (116 rows) or in the expression (92) are worse
  than the kept 35 (probes/RenderWare_RwCamera_W54R3b.py); whole-vector statements read through
  ltm, as for RwMatrix, give 94-193 (probes/RenderWare_RwCamera_W54R3.py).


























































## Branch shapes from conditional expressions; inline parameters that keep a copy (wave 54, CRI, agent C6)

- **`beq +8; b far` around a constant-false test is a conditional expression.** CRI/cvfs
  cvFsAddDev (wave 50: "a branch-shape question"): retail keeps `li r0,0; cmplwi r0,0; beq +8;
  b far` where every `if` spelling (empty else, goto, do/while(0), `!found`, int casts) becomes one
  `bne far`. `vtbl = (found != NULL) ? vtbl : PutDev(name, vtbl);` gives retail's branches; GC/2.7
  does not invert the ternary's jump round its empty arm. A one-case `switch` gives the same shape but
  always compares signed (cmpwi for (u32), (unsigned int), (u16), `case 0U`), so a `cmplwi` there
  says ternary. The function is then register-only (vtbl/search counter r27/r28; colsim:
  vtbl's group above the counter); not kept (9 rows against the 2 of the if form).
- **`li rA,K; mr rB,rA` is an inline's written by-value parameter.** CRI/cft fn_8040A630: `i = 0x80;
  v = i;` is folded into two `li` whatever the pragmas (opt_lifetimes + opt_propagation off
  included) and identity inlines round the constant keep nothing; an inline that takes the index
  by value, writes it in its loop and copies it (`static inline void ramp(.., Sint32 li) { lv = li;
  for (; li > 0x68; li -= 3) ...}` called with 0x80) gives retail's li/mr. The copy and the
  strength-reduced product of its second loop then take each other's volatile registers (colsim
  wants the product numbered above the copy); the inline's own declaration order changes nothing
  (identical objects), so the expansion's nodes are not numbered by declaration there.
- **Kept call results add no neighbours when they are already kept.** CRI/sfxcnv fn_803CFF44: the
  identity-inline lever of wave 53 (mwsffrm) left every degree as it was; the parameters' coalesced
  r3 neighbours are those copies already. hn and frm have identical neighbour sets there, so no
  degree change can colour hn above frm while the parameters keep their own indices.
- Measured, not kept: CRI/axrna fn_803CDC54 with the counter as the caller's variable through a
  pointer gets the counter's r29 but swaps the volume and the walked pointer (8 rows);
  CRI/cftcnv's entry-block schedule (fn_80408740) does not move with a label or a jump at the top.

























































## RenderWare text and palette, wave 54 (agent R4)

Two functions matched (RwImageResample `fn_8048A790`, RpDMorph `fn_80444088`), RtCharset's .text
size gap closed; no file of the range links yet.

- **A short-lived declared local kept by `#pragma opt_propagation off` takes a neighbour off a
  node visited after it.** `fn_8048A790` (open since wave 42): retail pushes the four row locals in
  the first pass but xStep/yStep (30 neighbours) after the parameters. Declaring the row locals
  FIRST numbers them above the outer locals (visited after xStep/yStep), and `base =
  destImage->cpPixels; pixel = base + stride * y;` with `base` declared last (lowest index) is
  pushed first and takes srcX from 29 to 28; without the pragma `base` is propagated away. The
  prologue's volatile registers then came from the source height as a declared local: a
  declared local is numbered below every temporary, so its load is coloured after the width's.
- **A load through the function's own const-pointer PARAMETER gets no memory edge; through any
  local it does.** In `fn_8048A96C` (RwImageResample inlined twice) the copy for the converted
  image read the source through `tmpImage` and its width/height loads were pinned behind the flag
  store; a const local, a cast, a global, another callee, the parameter reassigned and
  pointer-analysis pragmas all stay pinned, only the parameter itself is free. Reading width and
  height into declared locals ahead of the flag update gives both copies retail's schedule.
- **A dead store kept by `opt_dead_assignments off` reschedules its block after allocation.**
  `fn_80444088`'s last two rows were the entry block's order (retail: `mr r31,r3; lwz r3,24(r4);
  mr r27,r4`). `u32 count = 0;` (overwritten before use) under `#pragma opt_dead_assignments off`
  is deleted by the allocator, the entry block is scheduled a second time with real registers, and
  the load (already rewritten to read r4) goes ahead of the copy. `dstData = NULL` and `size = 0`
  do the same; `srcData = NULL` and `bytes = 0` move other things.
- **A kept size local and a sized inline**: the memcpy size as a local under opt_propagation off is
  a node coalesced into r5 that still counts as the destination's 29th neighbour (wave 47's
  missing one); colsim then wanted CreateValues' byte size between srcData and dstData, which a
  source-only `R1DMorphAtomicCreateValuesSized(atomic, data, bytes)` with `bytes` a caller local
  gives (any declaration order with count first; probes/RenderWare_RpDMorph_W54R4c.py).
- **RtCharset**: `RtCharsetDestroy` as an external function was emitted out of line (88 bytes
  retail does not have); `static` alone still emits it, `static inline` does not.
- Open: `fn_8048A96C` (30 rows, the depth-32 copy's saved registers; colsim wants the converted
  copy's pixel and srcYEnd numbered with the caller's locals), `fn_804443A0` (14 rows, the
  weights' `lwz r0; mr r31,r0`), `fn_80471300` (dead stores reschedule but give 21 rows).
























































## A destructor called out of line by one caller only; template order by tail_code (wave 54, agent X1)

- **A call inside an inline call's arguments is never expanded, and that includes an explicit
  destructor call.** Game/TPjsCsd's `allocator<Motion>::destroy` calls Motion's destructor out of
  line while `Play` expands the same destructor for its local (waves 45-53: GC/2.7 decides a
  destructor's expansion once for every caller; inline `~basic_string`, an inline class operator
  delete, declarations and definitions at five places all moved both callers together). An explicit
  specialization of `destroy` whose body is `MotionDone_((p->~Motion(), 0));`, with
  `inline void MotionDone_(int) {}`, gives retail's `mr r3,r4; li r4,-1; bl ~Motion` and leaves
  `Play` as it was. An identity inline around the pointer (`Self_(p)->~Motion()`) does the opposite:
  the destructor is expanded and the identity function is called out of line.
- **Template members GC/2.7 emits elsewhere than retail can be moved with tail_code when they are
  the unit's tail.** TPjsCsd's three groups out of order (the scene-tour vector's destroy_all,
  destructor and data; RCPtr<unsigned char>'s operator= and Assign; the string's replace) all lie in
  retail's last 64 functions, so the tail_code map lists those 64 in retail's order. The unit has no
  exception records, so only the code moves.
- **An RTTI name ahead of its derived class's: a literal in a dropped function.** A file-scope
  `static const char *const` literal (Game/BkWorm's lever) comes ahead of every other literal of the
  unit; Chao::CSD::CBase's name needed to follow three literals of inline bodies, which the
  literal of a function the linker drops (`const char *DroppedBaseName() { return "..."; }`, defined
  first so that deferred code generation compiles it last) does; the RTTI record shares it.
- TPjsCsd's last function, fn_8003CEF8, stays open: besides the three registers colsim explains
  (the new expression's result against its constructed-flag), GC/2.7 binds the call's temporary to
  the constructor's reference parameter through a virtual register (`ADDI v; MR r4,v`), which the
  first scheduling pass puts ahead of `mr r3`; retail passes the address straight in r4, as GC/2.7
  does for a by-value argument made by a copy constructor (Game/AdvOption's AdvCsdEffect). Fifty
  shapes are listed in the unit's header and probes/Game_TPjsCsd_W54X1.py. A test flip with that
  function's retail bytes put into the object showed it is the unit's only difference from retail.























































## Frame slots: named locals above temporaries; product operands from named weights (wave 54, agent G3)

- **GC/2.7 gives every named local of a function a frame slot above all temporaries; an expanded
  inline's locals and a temporary bound to a reference are placed with the temporaries, in source
  order.** Retail interleaves (call result 12 between named words at 16 and 8). Two ways to put a
  word below a call's result temporary: `const float &r = f(...); return *(const CValue *)&r;`
  (the bound temporary is the word; Game/csdLoader EvaluateTrack case 6) and an inline helper
  whose local receives the value (`inline void GetAttributeTo(CValue *dst, ...) { s32 v;
  GetAttribute((CValue *)&v, ...); dst->m_int = v; }`, EvaluateCast). With the local typed as a
  class with a constructor the copy into dst was folded away (the callee wrote dst directly); as a
  plain word it stays. Named locals in nested blocks, declaration orders and an inline returning
  the class by value (not expanded, or an extra copy) did not move the slot.
- **A class-with-constructor return type for one unit only**: `union CValue { #ifdef
  CSD_CVALUE_CTOR CValue() {} #endif ... }` in the shared header gives csdLoader's interpolators
  the hidden result pointer (wave 39's by-value shape) without renumbering any other unit's @N.
- **The operand order of float products follows named locals, not spellings.** InterpolateHermite
  (9 rows through waves 45-53): no spelling of `(weight) * t^3` moved GC/2.7's operand order, but
  the weights as named locals (`float a = ...; float b = ...; float di = d * in;`) gave retail's
  (weight, power) order at once (probes/Game_csdLoader_W54G3c.py: 9 -> 2 rows). Then the loads of
  two parameters followed their locals' declaration order (an inline's arguments are evaluated
  right to left and numbered in evaluation order, so no parameter order gave both the load order
  and the colours), and `float t2 = t * t;` declared right after t gave retail's registers
  (_W54G3h..k.py; as a common subexpression its operands turned round).
- **Linking a unit can expose an earlier unit's weak copy.** Game/AdvSynopsis (linked) instantiated
  `RCPtr<CTexList>::operator=(CTexList *)` in a never-called helper; while csdLoader was the retail
  object its global copy won, and once csdLoader came from source both were weak and the linker
  kept AdvSynopsis's (main.dol shifted by 0x248 there). The helper now calls Set directly, as it
  already did for the node (csdmScene).






















































## Kept locals for masks, an index for a walked pointer, a post-increment split off (wave 54, CRI ADX, agent C3)

- **A byte read into a kept s32 local changes which side of an OR is inserted.** CRI/adxb_aiff
  fn_803B90A4 (23 -> 17 rows): retail forms its 16-bit counts as `rlwinm x,8,8,23` (a 16-bit value
  shifted) and inserts the low byte (`rlwimi 0,24,31`). GC/2.7 only does that when the high byte's
  width is unknown and the low byte is masked: `hi = p[1]; *nch = (p[0] & 0xFF) | ((u16)hi << 8);`
  with `hi` an s32 local kept by `#pragma opt_propagation off` (a u16 local is narrowed to 16..23 and
  ORed; an s16 one is extended and inserted into the low byte). Left there: the SSND chunk size,
  which colsim wants numbered as a back-end temporary; the gathered word is used four times by the
  byte swap, so it is always the optimizer's own variable (numbered with the split webs), whatever
  holds it (bare expression, inline local or parameter, any named local, any single pragma).
- **An index instead of a walked pointer keeps an offset of its own.** CRI/adx_encd fn_803BEF54 (~36
  rows -> 0): `out = enc->f2a8[ch] - 1; *++out = 0;` folds 680 - 1 into one addi; retail's
  separate `addi +680` and `addi -1` are the strength-reduced pointer of an index starting at -1
  (`k = -1; ... out[++k] = 0; out[k] |= ...`). Then colsim placed the counter (`nib` between `per` and
  `i` in declaration order) and the address temporaries (out's formed before pred's), and the last
  rows were `per - nib++` inside the store: written `(per - nib)` with `nib++;` as the next
  statement, the increment is scheduled right after its use as in retail.
- **A pointer local for a store target, kept by opt_propagation off, orders the loads.** CRI/adx_encd
  fn_803BE848 (2 rows -> 0): put16's `s16 *d = (s16 *)ck.data; *d = *(s16 *)v;` with
  `#pragma opt_propagation off` around the caller puts the lwz of ck.data ahead of the lha of the value
  (they tie in the scheduler, source order decides); without the pragma the local is propagated away.
- Not closed: CRI/adx_encd fn_803BF188 (7 rows): in the first scheduling pass the loop pointer's copy
  lands between the int-to-double constant's addi and lfd (the load unit is busy that cycle), so the
  copy takes the lis's register and the addi cannot be folded into the lfd; removing the pred->next
  reload gives the fold but loses retail's load. fn_803BEA78: `SJ *sji = enc->sji;` (retail's hoisted
  addi r24) plus pred/next read once into locals give retail's 167 instructions, but colsim still
  leaves four nodes wrong after three renumberings. CRI/adxsjd fn_803B6C6C: a call result stored in a
  variable is always a back-end copy of r3 numbered late (n, len, k or a fresh local, with
  opt_lifetimes and opt_propagation off). fn_803B67C0: memset declared with an s32 length (or
  opt_lifetimes off) drops the length's second node; four renumberings remain.





















































## CSE temporaries sit between declared and inline locals (wave 54, agent G4)

`Game/UnkSphereTriangle_8002483C`'s fn_80024AC8 (958 instructions) went from 214 rows to a match;
the unit is one function (fn_80025E2C) from linking. Probes: probes/Game_UnkSphereTriangle_8002483C_W54G4*.py.

- **A wrong `opt_common_subs off` shows as volatile registers.** Loads shared between statements
  are common-subexpression temporaries when CSE is on; their node indices come right after the
  declared locals and below the locals of expanded inline functions (back-end temporaries are
  higher still). With CSE off the same loads are back-end temporaries, coloured first, and every
  short-lived value around them took other volatile registers (alloctrace --ir: the loads were
  v73-v79 with CSE on, numbered by block in reverse order). An earlier wave had turned CSE off to
  reproduce one recomputed `0.001f + radius`; the original form was
  `if (0.001f + (radius *= radius) < projection)`: an expression that contains an assignment is
  not made available, so the later cases recompute it with CSE on.
- **Moving a value between kinds.** Values retail colours after the CSE temporaries were named
  locals (declared n.y, n.x, n.z, p.y, p.x, p.z, assigned inside the first test so the loads keep
  their place in the schedule; separate assignment statements moved the loads up); values retail
  colours before them were an expanded inline function's locals (two mirrored edge tests as one
  inline, its w declared before f in z, y, x order). Inside an inline, locals declared without an
  initialiser in z, y, x order give x the lowest register.
- **Frame order.** A temporary made by a function that returns a struct (`ResultIter
  fn_8001EDFC(CollisionResult *)`, the hidden pointer in r3 like a constructor's `this`) sits below
  the other call temporaries in creation order; an inline constructor or an inline returning the
  struct is not expanded under `-inline ...,level=1` (its body calls a function) and is emitted
  weak. Locals declared late (s, t just before the call that fills them) move below locals
  declared in earlier blocks.
- fn_80025E2C (13 rows, three float saved registers) is not reachable on its traced graph: no
  renumbering of v36-v69, alone or with the three degree-32+ nodes lowered, gives retail's
  registers in a simulated search with colsim's model (about 12000 variants), so retail's
  interference graph differs, not just the push order.




















































## RenderWare instancing: argument scheduling and the format lookups (wave 54, agent R2)

- **A call result kept in a block local adds a scheduling candidate.** fn_8046E594's nine-argument
  calls (RpGeometryGameCubeInstance fn_8046B79C, RpWorldSectorGameCubeInstance fn_8046CB94,
  RpSkinGameCube fn_8044F9E4) load the mesh into r5 in retail, which needs the indices' `addi r5`
  after the mesh `add` in the first scheduling pass. With `fn_8046ACBC(desc)` written among the
  arguments, schedtrace shows four class-0 copies before cycle 4, so the `addi` (class 2) takes
  cycle 4 and r5 interferes with the mesh; `{ u32 vertexSize = fn_8046ACBC(desc); fn_8046E594(...,
  vertexSize, ...); }` adds one more copy and gives retail's order in GC/1.3.2 and GC/2.7 alike.
- **Load order of an inline's leading locals decides the volatile registers of a lookup.** The
  index/array fill inlines read `numTexCoordSets` first and test the format pointer without keeping
  it (`if (FORMAT(g) == NULL) fn_80462E1C();`); retail's r0/r4/r0 then come out.
- **A pointer local used by one statement only makes the load indexed.** `SkinVtxArray *a =
  vertexData; memcpy(dst, a[n].data, w * a[n].num);` gives retail's `lwzx` for the data beside an
  `add` for the count; with `vertexData` cast in place both share the sum.
- **A loop counter that is the caller's local, reached through a pointer, moves its colour.**
  SkinNumGeometryArrays(geometry, &j): the counter takes r6/r7 as retail's.
- The instancing functions' saved registers (fn_8046B79C, 23 nodes) are not reachable by any
  declaration order of the caller and its inlines (annealed renumbering, build/t-style): a
  colouring order giving retail's registers exists for the graph, but it needs owner/ownerRef
  pushed in the second simplify pass, which their post-first-pass degree (35) prevents. (Solved in
  wave 56 with other shapes: see 'Later webs as a numbering tool' below.)



















































## @N names as a source-shape oracle; switch values as named locals (wave 54, agent R5)

- **Retail's @N names count the helper definitions.** In RenderWare/RpGameCubeVertex the jump
  tables' names in symbols.txt (@165-167 for fn_80465ED4, @349-353 for fn_80466194, @426) ran 17
  and then 9 behind ours. Every `static inline` definition costs @N numbers even when unused (an
  empty one 3; measured by adding an unused copy before the first function: rwElementSize 14,
  rwElementEqual 14, rwAlloc 3, RenumberIndices 17, rwLinksEqual 9), so the gaps name the helpers
  retail did not have: with rwLinksEqual written in place and the unused rwElementEqual/rwAlloc
  dropped, fn_80465ED4's tables are @165-167 exactly and fn_80466194's one short. A shape that
  also hits retail's count is the one to trace first (fn_80466194 with one shared compare
  variable reaches @349 exactly, but its registers trace worse: not kept). Inlines spend fewer
  numbers than macros (RpWorldGameCubeDisplayList's INDEXED_ATTR as an inline: -47), so a count
  above retail's is not always a missing helper (that unit runs 12 behind retail at
  fn_8046E594's table, @554 against @566). probes/RenderWare_RpGameCubeVertex_W54R5k/m/n.py.
- **A named per-iteration copy of a strength-reduced address survives** (strength reduction runs
  after copy propagation): fn_80466194 reaches its stream as `descriptors + i * 0x18` and
  assigns `d = (u8 *)descriptors + i * 0x18` once per vertex, which is retail's `mr r4,r7`;
  the type and first link read through the indexed form (r7), the data pointer and the link
  walk through `d`. 473 -> 160 rows with the walk still an inline.
- **The link walk in place needs its compared addresses named ahead of the compare**, or the
  multiplications sink into every case of the switch (+21 instructions); with them named and
  `#pragma opt_dead_assignments off`, both link-size copies out of the switch result
  (`mr r27,r21`) survive and the function has retail's 490 instructions in retail's order.
- **A switch value coloured as a named local is a statement, not an inline's result.** Retail
  colours fn_80466194's element size and compare results after the loop's strength-reduced
  pointers (r12, then saved registers for the compare, the loop values in r0, r3-r11); as inline
  results they were numbered above everything and took the volatile registers first. Written as
  statement macros that assign a named local in each case (`switch (type) { case 1: out = 1;
  break; ... }`, the multi-word compares as `out = 0; if (...) out = 1;`, which keeps retail's
  `li 0 ... li 1` without a copy) they are numbered as block locals: 443 -> 187 rows. The same
  macro for fn_80465ED4's copy-loop size is worse (16 -> 47): there the inline result is right.
- **The allocation as the RwMalloc macro, not through an inline**, gives the result one more
  neighbour (colsim: v90 +1) and retail's r31 for it ahead of the parameters (alone it moved
  every saved register into place; later changes moved it again).
- Left: fn_80466194 at 169 rows (colsim greedy: the result and the total want numbers below every
  block local, the link walk's addresses and compare temporaries other colours, 16 nodes after
  five steps); fn_80465ED4's v50/v57 (the inner loop as an inline with an explicit offset, in any
  parameter order, numbers the offset the same as strength reduction does).
- RpMultiTextureGameCube fn_804A6F8C: retail's names run 8 ahead of ours (@95-97 vs @87-89). A `static inline` setter of the seven triangle pointer stores, used by all four triangle lookups, gives exactly @95-97 (definition +3, +1 or +2 per use), but GC/2.7 emits it out of line (a call in fn_804A6CDC/E34, 68 rows each; @576/@578 fall to @492/@494), so the count fits and the shape does not (probes/RenderWare_RpMultiTextureGameCube_W54R5.py).



















































## A callee's real parameter list; a table filled through a local pointer (wave 55, CRI SFD stream, agent C4)

- **Check the callee's definition before tracing a register-only diff.** CRI/sfd_adx fn_803EDD18
  resisted five waves at 11 rows: retail's `mr. r4,r3` copies the SJ out of the creation call,
  and every shape propagated r3 into the test and the store (the IR showed no node for the SJ at
  all). The unit declared fn_803C20F0 locally as `(void *adxt)`; CRI/adxt.c defines it as
  `(ADXT adxt, SJ sj)` (ADXT_StartSj), and retail's r4 stays live until that call. Passing the SJ
  as the second argument gives `mr. r4,r3` and leaves 5 rows. A quick check for a unit: list its
  local prototypes and compare their parameter counts with the definitions elsewhere in src/
  (build/t/protochk.py in the C4 worktree did this). Most of the mismatches it reports in other
  CRI files are pass-through stubs or tables, but each is worth one look where a call's argument
  registers differ from retail's.
- **A table filled through a local pointer keeps its address in a register of its own.** The
  last 5 rows: retail forms `&hn->cbtab` in r10, live across the callback addresses, and still
  folds every store onto hn (`stw r9,0x34fc(r31)`). `cb = &hn->cbtab; hn->cb = cb; cb->x00 = ...;
  cb->fn[i] = ...` matches (a block local or an inline taking hn and the player also does); the
  stores written as `hn->cbtab.x` give r0, `hn->cb->x` adds loads. CRI/sfd_adx is linked.
- **The displacement fold of `hn + const` is unconditional when the pointer is only
  dereferenced.** Small test files (CRI/sfd_pts fn_803FBE08's hn + 0x3554, one use `cfg[1]`): a
  local or inline copy, an address-taken local, a struct or array holding it, volatile or const
  pointees, `register`, constant indices, a copied struct, dead value uses (`if (0) use(cfg)`,
  `(s32)cfg & 0`) and every optimizer pragma (global_optimizer off too) all fold; only
  `optimization_level 0` keeps the addi. It is kept only where the pointer is used as a value: cast
  to an integer and passed, compared (`cfg != 0`), a loop induction, a merge of two definitions
  (`x ? hn->cfg : hn->cfg`, or a NULL-returning getter, which places the addi exactly where retail
  has it but adds `li 0; cmplwi; beq`), or a volatile pointer variable (kept on the stack). Still open.
- **CRI/mwsfcre fn_80404038, replayed pass by pass.** The handle is a parameter (index 32) and is
  scanned first in pass 2 with 25 neighbours (11 physical, 11 coalesced copies, 3 live), so it is
  pushed before the pool base and coloured after it. It needs 29 at that scan. Only the allocator's
  `void *q = w->malloc(...); p = q;` (a call result into a merged variable) adds coalesced copies
  (+1 per expansion: 27). These add none: the bump pointer or a NULL through block variables into p,
  longer copy chains, identity inlines, fn_804039A0's or fn_80403E44's result in a block variable or
  in reused `size`, and the work getters kept in block variables. The pool base cannot go in pass 1
  (49 at its scan, 20 of them physical or coalesced). A conditional handle makes it a declared
  local, still below the pool base (probes/CRI_mwsfcre_W55C4*.py).



















































## OSFatal's ScreenReport: the graph retail needs, found by removing nodes (wave 55, agent S1)

- **Replay with a node removed, not only renumbered.** colsim's single changes renumber nodes, add
  neighbours or take a coalesced neighbour away from ONE node; removing a coalesced (dead) node from
  the whole graph is a different change, because a dead copy is a neighbour of every value that was
  live with it. On ScreenReport (build/t/an2.py .. an5.py in the S1 worktree: pickle the traced
  graph once, then simulate in one process) dropping the clear loop's dead induction copy v191,
  with the surviving induction value at a late index and the line pointer declared before the clear
  counter i, gives retail's 121 colours exactly; each half alone leaves 12 or 35 wrong.
- **Why the copy exists.** GC/1.2.5n strength-reduces the unrolled clear loop's 24 * (i / 8) through
  i / 8: the derived induction's start is `LI v73,0` in the preheader and counter-loop conversion
  adds `MR v191,v73`; the coalescer merges the higher index into the lower (also v84 into v54,
  string's v39 into r10), so v73 survives with a low index and v191 stays a dead neighbour. That one
  neighbour keeps ten clear-loop temporaries at exactly K = 29, and xfb, the cheapest node left, is
  cost-pushed (r17 for r26). Retail's `li r4,0; li r5,0` (counter, then induction, no copy) is the
  single-node form.
- **Not reached from source.** A micro harness (build/t/mh.py, mh2.py: the clear loop alone, traced
  for the preheader and disassembled against a baseline) tried 40 loop spellings and 12 optimizer
  pragmas: every form with retail's code has the LI + MR pair; the forms without it reduce i / 8
  itself and add a mulli. ScreenReport stays NonMatching (86 rows); the unit's data, re-checked by a
  flip, differs from retail only inside ScreenReport, so it links the moment that function matches.

















































## Loads shared across a branch, and a copied flag zero (wave 55, agent R3)

- **GC/2.7 shares a memory load across a branch only between inline expansions that read through
  the same pointer parameter.** RwMatrixOptimize (`fn_8047E990`, 95 -> 25 rows): the two measures
  are auto-inlined (`fn_8047E7A8(matrix)`, `fn_8047E750(matrix)`); an identity-error inline that
  also takes the matrix reuses their axis loads after the `check` test, while the caller's own
  reads (`matrix->up.x` in place, even in the same block, or locals assigned there) and reads
  through per-axis `const RwV3d *` inlines are all reloaded (probes/RenderWare_RwMatrix_W55R3b..e.py).
  Reading one axis through `const RwV3d *right = &matrix->right;` inside the inline reloads just
  that axis, which is retail's mix. Squares shared with the measures disappear when the inline
  reads the components into locals first (`x = matrix->up.x; ... x * x`): the loads stay shared,
  the products are recomputed (W55R3f).
- **Fused and unfused squares in one sum:** `sqx + (y - 1.0f) * (y - 1.0f) + sqz` with named
  squares gives one `fmadds` for the subtracted term and plain `fmuls`/`fadds` for the others; a
  term read through the pointer (`right->x`) in the expression is not fused, the same term read
  into a local first is (W55R3g/h).
- **`li rA,0; ... mr rB,rA` for an `&&` value is the copied zero of an inline's locals.** The flag
  (`RwBool isIdentity = 0;`) and `check = isNormal && isOrthogonal;` as locals of an inline returning
  the flag give retail's copy; `check = isIdentity`, `?:` forms and `opt_propagation`/
  `opt_dead_assignments off` in the caller keep `li r0,0` (W55R3i, _l, _m).
- **A comparison's left operand is lowered first** (the tolerance load was numbered below the
  error's temporaries in `tol >= Error(m)`); reversing it (`Error(m) <= tol`) renumbers the load but
  emits `fcmpo err,tol; cror eq,lt,eq` instead of retail's `fcmpo tol,err; cror eq,gt,eq`; a named
  local for the error or the tolerance is propagated back (W55R3n/o). The statement order of the
  inline's axis blocks moved the load instead (up, at, right: W55R3q).
- Left in fn_8047E990 (colsim): the head wants the up axis's squared length (an inline result
  local) numbered above the right axis's partial sum; no declaration or statement order of the
  measure, a private copy of it, or another R5LengthSq shape that keeps fn_8047E7A8 matched does it
  (W55R3r, _t, _v), and the identity block's colours need an order no block, square or load order
  gives (W55R3s, _u). RwGameCubeRaster fn_8049572C: the 32-bit row as an inline function (its
  offset an expansion local or a parameter passed 0) is 26-28 rows, not 2
  (probes/RenderWare_RwGameCubeRaster_W55R3.py).
















































## srawi chains, one-expression table rows, dead jumps (wave 55, CRI MPV, agent C1)

- **Every `srawi` is chained to the next in source order.** srawi writes XER (CA); the scheduler's
  register DAG gives class-0 (XER/LR/CTR) output edges the instruction's latency, so all srawi of a
  block keep their input order in both passes (schedtrace: `preds` of an srawi include the previous
  srawi).  A signed `/ 2` (srwi, add, srawi) and every `>> k` of a signed value count.  So retail's
  srawi order is the source order of those expressions: CRI/mpv_idct fn_803DF3A0 has x >> 1, y >> 1,
  x / 2, cx >> 1, y / 2, cy >> 1, i.e. the luma offset before the chroma one and cx's shift before
  cy is formed.  Worth reading off whenever a block with several signed shifts or divisions is
  scheduled differently.
- **A 2-D table read through a row pointer local is summed the other way.** `tY = tbl[set]; f =
  tY[y & 1][x & 1]` gives tY + ((y & 1) * 8 + (x & 1) * 4) then lwzx; `tbl[set][y & 1][x & 1]` in
  one expression gives (base + set * 16) + (y & 1) * 8, then lwzx with (x & 1) * 4, as retail does
  (fn_803DF3A0: every instruction ahead of the motion-vector loads matches register-blind with it;
  67 -> 56 rows together with the srawi order).
- **Second-pass load order follows the successors' anti-dependences.** With two loads ready in one
  cycle, pass 1 takes the one that frees more successors ("frees N vs M"); a successor whose
  destination register is still read by an unplaced instruction is not freed.  fn_803DF3A0 loads
  mv->y first because mv->x's shifts write r7 while the mv->y load still reads r7; retail's
  registers free x's successors, so x first.  Fix the registers before chasing such an order.
- **`b X; b Y` pairs are dead jump statements left behind.** Matched examples: Game/gcaxSndUtil.c
  fn_8043B4B0 (`return;` closing an if-block followed by `goto label;`: the conditional branch is
  threaded to the label and the goto stays as a dead `b`) and CRI/sfh_info.c's switch on -1/0/1
  (an emptied case block's `break`).  For CRI/mps fn_803D4F90 these did not give it after the
  unrolled loop: `goto L; return; L:`, do/while(0) and for(;;) with break (and a dead `return;`
  after the break), switch(n) with only a default, switch(0), and a duplicated tail
  `if (n > 0) { loop; calls; return 0; } calls; return 0;` (GC/2.7 does not cross-jump the
  duplicate tails; the loop's own guard stays as a second ble) (probes/CRI_mps_w55c1a..c.py).
- **CRI/mpv_vlc fn_803DE34C's base: a real loop keeps it, nothing loop-free does.** The uses
  p - 0x100 ... stay on p (addi r18,r29,768 in the preheader) inside a loop that is really a loop
  (`do { ... } while (p == NULL);`, which adds the test and hoists every p - k); do/while(0),
  for(;;)+break, labels before or after p's definition, and the casts/index forms
  `(u8 *)((u32)work + 0x300) - k`, `&work[0x300] - k`, `&(work + 0x300)[-k]`,
  `(work + 0x300) + -k` are all folded to work + k (probes/CRI_mpv_vlc_w55c1a..c.py).
















































## A comparison kept by an if-return operator; Game/TPjsCsd links (wave 55, agent X1)

- **`opt_dead_assignments off` and `opt_propagation off` also keep a reference-binding copy.** With
  either pragma, a call's class temporary bound to a constructor's `const &` parameter is passed
  as `ADDI v; MR r4,v` (alloctrace --ir); the MR gives the ADDI a height of 2, so the first
  scheduling pass puts `addi r4` ahead of `mr r3,this` (opcode class decides only between equal
  heights). With every optimizer pass on the address goes straight to r4. When a pragma was only
  there to keep a value, look for a source form that keeps it instead.
- **A bool value that must be made before a temporary's destructor and tested after it.** GC/2.7
  propagates `t = pa != pb` (one use) into the branch after the destructor call, so pa and pb stay
  live across the call (one more saved register). A second use of the value, or `c ? true : false`
  anywhere around the comparison, keeps the subfe before the call, but in a front-end variable
  numbered below the earlier new expression's result (colsim: the two swap registers). Writing the
  inline `operator!=` as `if (pa != pb) return true; return false;` (Game/csdmProject.cpp's form)
  keeps the comparison and numbers the operator's return variable just above the new result:
  retail's registers, and fn_8003CEF8 matched with no pragma (probes/Game_TPjsCsd_W55X1.py, variant
  ifret_nv; the other ~150 variants there are the measured dead ends).
- **Colouring order reminder**: low-degree nodes are pushed in ascending index and coloured in
  reverse, so of two values that live across the same calls the higher-numbered one takes the
  higher saved register; a constructed-flag (numbered 32 and up, below the parameters, in reverse
  order of appearance) is always coloured after them and takes the lowest free register.
- Game/TPjsCsd is Matching and linked (main.dol OK).














































## Conversion slots as a declaration-order oracle; a residue that is the allocation's (wave 55, agent G4)

`Game/EffectShimmerRW3`'s Draw (914 instructions) went from 560 rows to 363 and from 135-148
register-blind rows to 10; the unit's .text is now retail's size (probes/Game_EffectShimmerRW3_W55G4*.py).

- **The int-to-float conversion slots number the conversions in source order.** Each `(float)i`
  gets its own 8-byte frame slot (0x4330 high word, 0x40, 0x48, ...), handed out in the order the
  front end creates the conversions, even when the scheduler interleaves them. Retail's first two
  slots held rect.w/rect.h, ours the u[] terms: `float screenWidth = rect.w; float screenHeight =
  rect.h;` moved ahead of the u/v set-up gave 560 -> 424 rows and the right instruction count. Read
  the slot offsets of every `stw rX,0xNN+4(r1)` before reordering a block of conversions.
- **A max as a conditional expression stays in the load's register.** `int size = rect.h; if
  (rect.w > size) size = rect.w;` leaves `mr rN,r19` (a copy, one instruction too many); `int size
  = rect.w > rect.h ? rect.w : rect.h;` gives retail's `cmpw; ble; mr r19,r4` with size in rect.h's
  register.
- **One variable for two values sharing a register.** Retail keeps 1/z and the final scale in f26
  (`fdivs f26 ...; fmuls f26,f26,f1`): `float scale = 1.0f / position.z; ... scale *= (float)size;`
  reproduces it (with the size form above: 410 -> 395 rows, blind 52 -> 29).
- **A quotient used once, as a named local, moves its division in the schedule.** With
  `zScale = (zfar - znear) / (far - near)` as a local, schedtrace showed the far/z division losing
  every FPU slot on "frees 1 vs 0" until the end of the block; written inside the depth expression
  the whole set-up block is retail's order (395 -> 385, blind 29 -> 20).
- **A pass-1 order that no source order explains can be the allocation's.** The last blind rows
  (case 0: fdivs fy before fmadds px; case 1 the same) come from pass 1, where retail's registers
  add anti edges (px written into pt.x's register, fnmsubs fx into screen[0]'s) that make px free
  two successors. Pass 0 gives both orders the same way. Fix the registers first; do not chase
  such rows with statement orders (a 240-variant permutation of case 0's statements found only the
  vertex index first and px after the falloff).
- **Simulated renumbering for many saved registers.** colsim's exhaustive search is too slow for
  a graph of 481 nodes (hours). A small annealer over the declared locals' indices (relabel only
  the candidate nodes, score with colsim.simulate against autowant's map) answers in a minute:
  for the floats every saved register comes out as retail's when the call-result copy of
  `distance` keeps the local's number, uRange is numbered above the hoisted loads and near/far
  below case 1's uEnd/vEnd. Declaring the floats C-style ahead of nearPlane got the middle six
  right; nothing found yet numbers near/far below locals declared after them.
- **Tracing one of two functions with the same name.** alloctrace/autowant/colsim key their result
  by the name the compiler sees, so for a unit with two `Draw`s the last compiled one wins: trace a
  copy of the source (`--src`) with the other renamed (EffectShimmerRW3's screen shimmer Draw).
- A probe table may compute its REPL from the unit's source (read the file, slice the function,
  apply any number of `str.replace` edits, return `[(old_function, new_function)]`): pprobe's
  replacements are first-occurrence only, and the source is read with universal newlines.













































## Ternary locals, counters and induction variables (wave 55, CRI/sfd_mpv, agent C2)

- **A local assigned by a ternary is numbered above the CSE temporaries, in reverse textual
  order.** In fn_803F42F4 and fn_803F7368, n1 and n2 (each `x = (a > b) ? a : b`) get the
  highest numbers, and the later one in the text gets the lower number. Retail wants n2 above n1. Reordering
  the two with a goto gives retail's colours (probes/CRI_sfd_mpv_w55c2s.py, variant g1) but
  changes the block layout, so the swap remains. Plain locals keep first-reference order.
- **A separate counter for a second loop takes the low number the first one had.** In fn_803F42F4,
  the closing three-byte check on its own `k` (index addressing, no walking pointer) made the
  address a back-end temporary that is coloured first (33 -> 17 rows, w55c2o).
- **A written induction variable does not survive as itself.** GC/2.7's loop optimizer turns
  `buf += size` in a loop into a new variable initialised to buf + size before the loop.
  So retail's in-place `add r4,r4,r7` after the last store of buf (fn_803F4084) does not
  come back from any spelling of the add. Loading the size through the struct fixes the colours but adds an lwz
  (w55c2a-e/k/n).
- **`t = call(); if (t & mask)` with t unsigned gives retail's `and.` operand order**, where
  `if (call() & mask)` puts the mask first (w55c2t, variant tl).
- **`a + b - 3` reassociates by operand order**: `lim = n2 + n1 - 3` gives retail's add in both
  split searches (w55c2q); a sum and a subtraction as two statements keep retail's
  `add`/`addi` pair where one expression folds them (fn_803F42F4).
- **Passing a value an inline would load into the inline as a parameter moves its load into the
  caller's order.** fn_803F6DB8 went 22 -> 10 with mpv loaded by the caller and passed to
  SfdMpvSkipDec (w55c2m).












































## Inline locals after the optimizer's temporaries; a second web for a length (wave 55, CRI ADX, agent C3)

- **Numbering order seen in the traces: parameters, declared locals (reverse declaration order),
  the optimizer's own temporaries (CSE values, strength-reduced offsets, split webs of a
  variable), then the locals of expanded inlines in declaration order (a nested inline's locals
  before its caller-inline's), then the back end's temporaries.** So when colsim wants a declared
  local numbered "after" an optimizer temporary or among an inline's locals, move the code that
  uses it into a `static inline` (one call site) and declare it there in the order colsim wants.
  CRI/adxsjd fn_803B67C0 (55 -> 0 rows): the server is three inlines (pad, decode step,
  take-back); the decode step's ADXB handle is that inline's local, and adxsjd_decode_end declares
  its adxb after n. CRI/adxb fn_803BA2C8 (59 -> 2): the decode end as an inline with the callback
  loop inside it, locals i, t, blk, pd, ... in that order.
- **A value written back into an existing variable is a split web, numbered with the optimizer's
  temporaries (low).** adxsjd pad/take-back: `m = n / 2; n = m * 2;` instead of a fresh `len`
  local put the length where colsim wanted it (a separate local stays a frontend local).
- **A hoisted constant as a named local.** adxsjd fn_803B6C6C (6 -> 0): retail's hoisted
  `lis r31,0x8000` (the 0x7FFFFFFF a loop asks for, as lis + subi) is a local `big = 0x80000000`
  set before the loop and passed as `big - 1`, with '#pragma opt_propagation off' around the
  function; the hoisted constant is otherwise a back-end temporary coloured after the locals.
- **`t = x; t = a + t;` with a copy of the old t (mr into a volatile) is opt_lifetimes off**:
  with live-range splitting the two webs of t take two registers and the copy is coalesced away;
  under '#pragma opt_lifetimes off' t keeps one register and the CSE value of x is copied
  (adxb fn_803BA2C8). Side effect seen there: a loop counter's `i = 0` in the loop's preheader then
  makes the strength-reduced offset's initial 0 a copy of i (`mr`), whatever the loop spelling.
- **Commutative operand order from a named quotient.** `q = t / blk;` after a call, then
  `q * adxb->f50` gives retail's `mullw r0,r0,r5` where `t / blk * adxb->f50` (either spelling)
  put the field first.
- GC/2.7 moves a constant term last: `(total - pos) - 1 + blk`, `blk + (total - pos - 1)`,
  `(total - pos) + (blk - 1)` and a local `d = total - pos - 1` (with opt_dead_assignments,
  opt_propagation off) all give `add; addi -1` where retail has `subi; add` (adxb fn_803BA638).











































## Struct fields and stale neighbours as numbering tools (wave 55, agent R1)

- **A local struct's fields are numbered in the optimizer's band.** A field that survives as a
  variable of its own (assigned in more than one place, or across blocks) is scalar-replaced and
  numbered with the optimizer's values (RwPowerPipe fn_8049C1E0: v137-v139), above every declared
  local and parameter but below the expansions' locals (v157) and every back-end temporary (v161
  and up). Field order does not decide the numbers. A field assigned once and read once is
  propagated back into the expression and keeps the temporary's number, as does a field copied
  from a parameter (RpTriStrip's strip). Use it when colsim wants a named variable numbered above
  the locals but below the products of a statement; it cannot put a variable above a back-end
  temporary (fn_8049C1E0 still needs its block size at 183.3, probes/RenderWare_RwPowerPipe_W55R1*.py).
- **A sum written back into one of its operands removes the sum's node.** colsim on fn_8049C1E0
  always left the final `tempSize + blockSize` node wrong (r3 for retail's r7); with
  `tempSize += blockSize; size = lockSize; if (tempSize > lockSize) size = tempSize;` and the
  struct-field form the graph is solvable (0 wrong after two renumberings).
- **Never-pushed coalesced copies are the "two more neighbours".** RpTriStrip fn_8045D3A8: with
  `if (edge == NULL) edge = NULL;` at the top of the edge tests, the dead-end tests' parameters
  become variables copied from the edge and coalesced back (alloctrace --node: `coalesced (never
  pushed)` gains two entries), and the strip gets r31 and every other retail register; the test
  only costs the 22 instructions it adds (38 rows). A copy survives to the allocator only when a
  merge needs it: self-assignments with casts, `+= 0`, dead writes (also under
  opt_dead_assignments off), a write of a value the code computes anyway, cast arguments and other
  parameter types all fold or propagate it away (probes/RenderWare_RpTriStrip_W55R1b..e.py).










































## A prototype's parameter type as a hoisted conversion; flat declarations steer the numbering (wave 55, agent R5)

- **An implicitly declared library call hides the int/long lever.** RpGameCubeVertex called memcpy
  with no prototype (C's implicit declaration passes the argument as it is). Declared as MSL's
  `void *memcpy(void *, const void *, unsigned long)` with the copy loop's element size a signed
  local (`s32 size`), the argument is converted at the call and the inner loop hoists that
  conversion as a temporary of its own, numbered with the loop's values: fn_80465ED4's last swap
  (the size against the weld offset, open since wave 42) went to 0 rows. Every pair that differs
  in signedness or in int/long gives 0; the same types on both sides give the old 16. Where a
  library call's prototype is missing or guessed, try its argument types before declaration orders.
- **Declaring every local at the top (RenderWare's style) makes the numbering a free choice.**
  colsim on fn_80466194 asked for the result below the loop counters and the first compare's
  pointers, and the total among the link walk's locals: impossible with block-scoped locals,
  natural with one flat list. Moving the result and total (77-variant sweep) gave retail's r31 for
  the result, the parameters r28-r30 and the total r24.
- **A named per-iteration copy can be the back end's.** The `d = descriptors + i * 0x18` copy that
  wave 54 named for retail's `mr r4,r7` is produced without it once the stream is spelt in place:
  colsim wanted it numbered above every strength-reduced value, i.e. a back-end temporary, and the
  unnamed form gives the copy in r4 as retail.
- **A later web against a fresh local.** The candidate vertex as a later web of the dead `offset`
  (wave 54) was right only for the block-scoped shape; in the flat one colsim wanted it between `v`
  and `size`, which is its own local `j` declared after `v` (counters r9/r10/r11 as retail).
- **The kept byte is the load.** Retail keeps the link byte as loaded (`lbz r25`) and sign-extends
  at each use; reading it through an `s8 *` gives that, a u8 read assigned to an s8 keeps the
  extended value instead.
- **Operand order of a product is source order.** `data + linkSize * j` before `data + linkSize * v`
  gives retail's two mullw (multiplier first, the j product first); the a/b order alone is
  scheduled away.
- Left in fn_80466194 (76 rows, registers only; colsim greedy stalls at 14 nodes): the link walk's
  stream address is a CSE temporary in ours and coloured like a back-end temporary in retail (no
  spelling of the type and data reads changes the CSE; opt_common_subs off splits it into lwzx
  forms retail does not have), its data/a2 pair (one register in retail), `equal`, and the
  first compare's result against its pointer. probes/RenderWare_RpGameCubeVertex_W55R5*.py
  (W55R5k sweeps the flat declaration order; W55R5files compiles whole-function variants kept in
  build/t).









































## A declared local for a byte that must be coloured late; load creation order (wave 55, agent G3)

Game/gcaxSndVoice fn_8043CA7C went from 31 to 21 rows (set-up block matched; probes/Game_gcaxSndVoice_W55G3*.py).

- **A declared local is coloured after the back end's temporaries, so it takes what is left.**
  Retail loads the region's byte 6 into r7 (the region parameter's own register, dead by then) and
  byte 5 through the saved copy (r27). As a bare `r[6]` the load was a back-end temporary coloured
  before byte 5's and took r0; `int lo = r[6];` (declared at the top, used for the compare and the
  copy) made it a declared local, coloured after everything in the block, which leaves it r7.
- **A load's node number follows the statement that first reads it.** colsim then wanted byte 5's
  load numbered after the sample index's multiply: the statements in the order player, sample,
  curve, channel (curve after the sample address) give it, and the block matches.
- **`p = a + b; p += c;` keeps an association that one expression loses.** `table + offset +
  index * 80` was re-associated into table + (offset + index * 80); split into two statements it
  is retail's (table + offset) + index * 80, and the group pointer is loaded through the saved
  voice as in retail.
- **autowant's votes can name the wrong registers when an add's operands are the other way round**:
  check the rows that define each value (the slwi rows in case 0) before trusting the --want map.
- Left in fn_8043CA7C (greedy: 0 wrong after two renumberings, no source found): case 0's end wants
  a number among that case's back-end temporaries, case 25's loop-start load a number after the
  offset's load; every order and association of the three terms and casts either keep the creation
  order or change the sums.
- fn_8043C89C: its 17 saved values form a complete interference graph; retail's push order needs
  regions to have one neighbour fewer than list/bank/key/data and the loop locals (and node one
  more), which no declaration order, coalesced copy at any program point or cost change gives in
  colsim's model: retail's graph differs in a way not found.









































## Optimization level 1 keeps a pointer across blocks; level 3 keeps a cut in its array (wave 56, CRI SFD SJ, agent C5)

- **The cross-block displacement fold is the optimization level.** From level 2 up GC/2.7 folds a
  pointer `base + constant` into the displacement of every later use, in every block, whatever
  the opt_* pragmas (wave 55's note above found only level 0 keeping the addi). At
  `#pragma optimization_level 1` before one function (`#pragma optimization_level reset` after it;
  it acts per function under deferred codegen) only the uses in the defining block fold: retail's
  pattern where `io = h + 0x1320` stays in a saved register while the SJ is read on h in the same
  block. CRI/sfd_sj fn_803EFD90 and fn_803EFBD8 match this way. Level 1 has no common
  subexpressions (read a field once by hand; a chained assignment shares one zero) and no copy
  propagation in the IR or the back end: every call argument read from a variable keeps an `mr`
  in the pre-RA schedule, even one that coalesces away, and it takes a dispatch slot (fn_803EF790:
  `li r4,0` drops below the function-table load, which gets r4 where retail has r7). So level 1
  suits functions whose call arguments are constants, addresses or values made at the call. No
  opt_* pragma at level 1 restores level 2's behaviour. Worth a try on the other open fold
  functions (CRI/sfd_pts fn_803FBE08).
- **Level 3 keeps a running pointer's values in the array.** fn_803EFE5C cuts one block into eight
  pointers; retail stores each as it adds and reloads it in every entry setup. `p = cprm->buf;
  for (i = 0; i < 7; i++) { buf[i] = p; p += cprm->size[i]; } buf[7] = p;` matches at level 3
  (level 4: 158 rows, the values kept in registers). An inline that takes `&buf[k]` reads the
  pointer inside the branch that uses it (taken by value, the load is hoisted into the head
  block); one that takes `&cprm->size[k]` reads the size again after the entry head's stores.
- **Other compilers for whole units.** CRI/sfh_info's stwbrx readers: GC/1.0 to 1.2.5n keep 5/28
  and still emit stwbrx, 1.3 to 2.0p1 give 2.7's object, 3.0a3 and 3.0a5 drop the stwbrx rule (the
  word in r6) but match none of the 28. CRI/sfd_sj: 1.x 7/27, 3.0a* 13/27, 1.3 to 2.6 = 2.7.








































## A parity that is not a local; one variable for two indices in one register (wave 56, agent G4)

`Game/EffectShimmerRW3`'s Draw went from 363 rows to 327 (10 register-blind, as before); it stays
NonMatching on its saved registers (probes/Game_EffectShimmerRW3_W56G4*.py; W56G4a-i were written
against the wave-start source, W56G4j against the kept one).

- **Read the association of an index sum from the add chain.** Retail's `add` order was
  row * (count * 2) + col * 2, then i, then - row; the source had i before col * 2 (363 -> 360).
  Reassociation does not reorder such int sums: write them in retail's order.
- **The push order tells a declared local from a hoisted temporary.** Retail coloured the row's
  parity right after case 1's locals, where the optimizer's loop-invariant temporaries go, not
  where `int odd = row % 2;` (a declared local) is numbered. Writing `row % 2` in the column
  loop's if/else (or a conditional expression) lets the compiler hoist it: 360 -> 327 rows. The
  form matters: `int column = col; if (row % 2 != 0) column = ...;` gives 364.
- **Two values retail keeps in one register can be one variable.** The quad loop's point index
  and case 0's grid offset are both r30 in retail; one function-scope `int index` for both gives
  the same rows and one node instead of two (the case-1 column through it too).
- **A declaration-order search that leaves nodes wrong rules declaration order out.** For the GPRs
  (`this` r31 here, r28 in retail) a seeded permutation search over the declared locals' numbers
  with colsim (extra nodes for alpha and the parity) needed about twenty locals reordered and still
  left two nodes wrong, so the remaining difference is not a declaration order alone; stop there
  instead of running the compiler over reorders.
- A call result assigned to a local (`float distance = fn_8000FEE4(...)`) stays merged into the
  call-result copy as const, register, split from its call, cast, through an inline, and with
  lifetimes and propagation off; retail keeps the local's node (between freq and limit).







































## A constant arm that only code generation folds; the device links (wave 56, agent R3)

- **GC/2.7 computes a conditional's leaf arm ahead of the branch, and chooses it after the
  optimizer's folding.** For `x = c ? A : B`: one leaf arm (a constant or a variable) and one
  complex arm put the leaf first, in the conditional's own temporary, and the other arm behind
  the test; two leaves put the constant first; two variables give an if/else with a jump. The
  choice comes after constant propagation: `(two | two)` with a local `two = 2`, `(t = 2, t)`,
  `two` set in an earlier block, a narrow local, store forwarding (`lbl_805F15EC - 40` right after
  storing 0x2A), comma arms and inline functions returning 2 all stay constant-first
  (probes/RenderWare_RwGameCubeDevice_W56R3b..f.py).
- **An arm that only code generation reduces to a constant is not a leaf at that point.**
  `c ? (s32)((s64)format << 32) + 2 : format` (also `(u64)(u32)format << 32` and
  `(s32)(((s64)format << 32) | 2)`): code generation knows that the low word of a shift by 32 is
  zero and emits a single `li r5,2` behind the test, while the format is the arm computed first.
  That is retail's `mr r5,r4; ...; beq; li r5,2` with the temporary's colours, so
  RwGameCubeDevice fn_80493C84 matches (3 rows from wave 42 to 55) and the file links (15/15; its
  .bss -4 and .sdata -6 are the padding before the next file, main.dol OK). `2 + ((u32)format >>
  32)` shows the mechanism with the shift kept (`rotlwi; addi`, 2 rows); `(s32)((u64)2 << 32 >>
  32)` and `(s32)(s64)2` are folded first (3 rows) (W56R3g/h). Worth trying wherever retail has
  a variable arm first and a constant behind the test.
- **The same zero does not make a copy.** RwGameCubeRaster's row zero written as
  `(RwInt32)((s64)y << 32)` lands in the offset directly (no `li; mr` pair whose copy the li could
  free in the first scheduling pass) and the signed form keeps a `srawi y,31` (srawi writes XER,
  so it is never dead): 4 to 14 rows; from a 64-bit local, copy propagation removes the local
  (probes/RenderWare_RwGameCubeRaster_W56R3b/c.py). The row values written inside the inner loop
  (hoisted back by the loop optimizer): 17 to 26 rows (W56R3).
- RtFSystDVD fn_8047AC10 (1 row): colsim now names the change: the 31's high word (`li 0`, v131)
  numbered above the bound's sum (v142), or the sum's low word (v132) above the -32 mask (v134).
  No type of the mask or the sum (high mask 0 or -1, unsigned sums, an s64 constant) moves them
  (probes/RenderWare_RtFSystDVD_W56R3/b.py).
- Rt2dPath fn_80476510 (36 rows, colsim on the three expansions of the recursion): retail's
  registers come exactly when the three expansions' counts are numbered below every expansion's
  range and above the caller's list, i.e. in the frontend-temporary slot. A count getter inline is
  not expanded inside the third level (GC/2.7 stops at three levels whatever inline_depth,
  inline_max_size or inline_max_total_size say: 196-202 instructions); a ternary in place is a
  back-end temporary (155 rows); `register`, a nested block, the count declared first or no result
  variable give 36-48 rows (probes/RenderWare_Rt2dPath_W56R3..e.py).
- Compiler sweep of the six files: GC/2.6 gives GC/2.7's code; the GC/3.0a builds are far worse.






































## Sum normal form and load creation order; spill choices by reference count (wave 56, agent G3)

Game/gcaxSndVoice fn_8043CA7C matches (21 rows to 0; probes/Game_gcaxSndVoice_W56G3.py to
W56G3f.py); the unit is 23/24 and waits on fn_8043C89C alone.

- **How the front end writes a sum decides the order its loads are created in.** In a sum a leaf
  (a load or a variable) is put left of a compound operand, loads are then created left to right,
  `(X + Y) + Z` becomes `X + (Y + Z)`, and `X + (Y + Z)` with X a leaf becomes `Y + (Z + X)`.
  Casts such as (int) or (s32) on the terms change nothing. `o * 2 + a * 2` is factored into
  `(o + a) * 2`; `(o << 1) + a * 2` keeps both products.
- **A split statement fixes creation order, but only with propagation and lifetimes off.** Retail
  creates case 0's loop-start load after the doubled address: `start = (o << 1) + a * 2; start =
  ls + start;` gives it under opt_propagation off (otherwise the single-use first value is
  substituted back into one sum) and opt_lifetimes off (otherwise the reused variable is two webs
  and the code generator's value numbering shares the first value).
- **Declared locals as a colouring order for a block's last values.** Case 25 needed the address
  load created before the offset and three values in r6, r7, r8: `addr`, `globals` and `format`
  declared at the top of the case in that order (address read in a statement of its own, the
  zero address read through `globals`) are coloured after the back end's temporaries, in
  declaration order, and take exactly those registers; the other five orders, or the zero
  address read through the global itself, do not (W56G3f).
- **Flip early to read a .rodata gap.** With the unit flipped to Matching in the worktree, main.dol
  differed from retail only inside fn_8043C89C (17 word ranges, all registers): the 4 bytes the
  unit's .rodata lacks are the link's padding before the next unit's 8-aligned .rodata.
- **Spill choice by cost is by plain reference count.** colsim's costs for fn_8043C89C are reference
  counts with no loop weighting (a value defined once and used once costs 2), so when every value
  has 29 or more neighbours the spill choice takes the highest-numbered cost-2 value, and the next
  pass restarts at the lowest number. Retail's order (layers, regions, node, layer, the two offsets,
  then list, bank, key, data, j, the region count, i, the layer count, first, table, region) then
  needs the inner-loop locals one neighbour above layer and the region offset, whose live ranges
  are the same; no source shape found gives that. Left as NonMatching after: the table-reference
  macros as inline functions at each of their seven uses (128 combinations), eight list-step
  spellings (node set only when next is non-null gives node the two coalesced neighbours it lacks
  but moves `mr r17,r3` after the branch), the pointers through a u8 * copy (the add is targeted
  into the copy, so no coalesced neighbour appears) and &layers[i] / &regions[j] at each use.





































## GC/1.2.5n: the first strength-reduced register reuses a zero (wave 56, OSFatal, agent S1)

- **Global optimizer order (driver 0x4C4400):** value numbering 1 (0x51E590) -> copy propagation
  (0x5200E0) -> add propagation (0x520BF0) -> code motion (0x522990, builds the loop tree) ->
  strength reduction (0x5270C0) -> copy propagation -> loop transformations (0x5289B0: counter
  loops, dead `ADDI vX,vX,imm` removal) -> copy/add propagation -> constant propagation (0x52B530)
  -> value numbering 2 -> copy propagation (deletes dead copies) -> code motion -> value numbering 3.
  Pass names are strings at 0x561FF0..0x562188. No pass before strength reduction creates a
  virtual register (the GPR counter is the word at 0x58846E; only strength reduction at 0x527853 bumps it).
- **Value numbering reuses a constant only for destinations in [lo, hi]**: lo = the counter after
  the named locals got registers (0x4C1980; the front end's @/$ temporaries are numbered after it),
  hi = the counter after code generation (0x4C17C0). Below lo (named locals) an LI is never even
  recorded as available. Value numbering works per extended basic block (a block continues its
  single predecessor's table).
- **Consequence:** strength reduction's first new register equals hi, so it is reusable. When the
  reduced induction's base is a front-end @-temporary that starts with `LI T,0`, the product's start
  `LI new,0` is inserted right after it and becomes `MR new,T`; the coalescer then keeps T's low
  index. Later products (index > hi) keep their LI. Strength reduction walks the loop tree
  children-first, children sorted by header block, so the first loop in the function gets hi.
- **What it reduces:** a basic induction is `ADDI vX,vX,imm` whose outside start is LI, ADDI or
  MULLI; derived values are MULLI (and ADDI, which are skipped when one base has more than four of
  them, e.g. an unrolled loop's i+1..i+7). Same-multiplier products share a register.
- OSFatal's ScreenReport is exactly this case (24 * (i / 8) in the unrolled clear loop). With the
  line pointer declared first, a debugger patch that only stops that one reuse gives retail's code
  and a full link with the unit flipped gives main.dol: OK, so the unit links the moment the
  product is not the first register. A dead second product of i / 8 processed first (`d = 3 *
  (i / 8);` before the row) does it in a micro harness, but only with opt_dead_assignments off,
  which the compiler reads once per function and which renumbers everything else (113-197 rows).
  Tools (S1 worktree, build/t): x86.py (capstone over mwcceppc), passes.py / watchir.py
  (breakpoints after each pass, IR dumps), watch2.py (hardware write-watch on the counter),
  tp.py (trace with the value-numbering patch), mh3.py (micro harness), pre2.py (preheaders at RA).




































## Full-want push orders; an accumulator from zero; the turn test's copied zero (wave 56, agent R1)

RenderWare/RwPowerPipe and RenderWare/RpTriStrip link (probes/RenderWare_RwPowerPipe_W56R1*.py,
probes/RenderWare_RpTriStrip_W56R1*.py).

- **Score colsim against autowant's whole want map, then brute-force relative orders.** A --want
  of a few nodes hides the saved registers a change moves elsewhere. With the traced graph pickled
  once (colsim.simulate takes about 2 ms), every permutation of six or seven nodes' relative
  indices can be scored; the orders that give 0 wrong read as rules ("a always below b"), which
  map onto declaration orders and statement shapes. In fn_8049C1E0 they said the block size's
  first term had to be numbered with the chase products, i.e. as a back-end temporary.
- **`x = 0; x += first; x += second;` leaves the first term a back-end temporary.** Started from
  zero, the accumulator's own web begins at the first add and the first product is a temporary
  numbered where the statement creates it (alloctrace v184 in fn_8049C1E0, the slot colsim asked
  for). Written as one expression, GC/2.7 re-associates the sum (the lowest-ranked term, there
  numClusters * 8, goes to the last add) and the order cannot be had.
- **A caller's declared local was not taken as a copied constant's source; a helper's local was.**
  RpTriStrip's turn test: retail `li r9,0; mr r8,r9; ...; mr r6,r9` copies usable's zero into the
  open flag and an && value's zero; with `usable` a caller local set before
  `if (TriStripEdgeOpenTest(alternate))` the open flag got its own li and the && value copied it.
  As a local of the helper (the result and the open flag two locals of one helper, set FALSE in
  that order) the copies are retail's.
- **Nested helpers are numbered breadth-first, the inner ones below.** With the result in an outer
  helper and the open flag in an inner one (the dead-end test's shape), every saved register was
  right but r8/r9 swapped: the inline expansions' locals are created level by level and numbered
  in reverse creation order, so an inner helper's local sits below the outer helper's and is
  coloured after it. One helper with both locals (either declaration order) gives retail's.
- **The strip's "two more neighbours" (waves 47-55) were coalesced results.** `usable = trial < 4 ?
  TriStripEdgeOpenTest(alternate) : TriStripEdgeOpen(alternate);` coalesces the two helpers'
  results and the ternary's temporary into one node (v74 and v76 into v72, never pushed); the
  strip's degree goes from 119 to 121 and it is coloured first (r31). Assigning the helpers in an
  if/else instead keeps two copies (318 instructions).
- **A zero word after a file's last .sdata2 constant can be the linker's.** RpTriStrip's .sdata2 is
  8 bytes in retail (the sort key and a zero word) and 4 in ours; the next file's .sdata2 is
  8-byte aligned, so the linker pads it and the unit links (main.dol OK), as RpWorld does.
- Left in RpDMorphGameCube fn_80444E7C (123 rows; 27 wrong nodes against the full want): the 14
  saved values need retail's push order 48, 106, 107, 94-96, 64, 49, 61, 62, 58, 59, 32, 119 at the
  very end (renumbered there in that order, colsim gives all 14). No single renumbering, one to
  six neighbours on any of them or on all long-lived values, a shared neighbour, the atomic copy
  merged into the parameter, or any subset of up to five renumbered reaches it (greedy stalls at
  18 after v47 -> 71.5 and v113 -> 63.5); retail's graph differs more widely.



































## Sums kept apart by writing them flat; the unscheduled entry block; optimization_level on CRI MPV (wave 56, agent C1)

- **`(p + a) + b` comes out as `a + b`, then `p +` it.**  GC/2.7 turns `p + (a + b)` into
  `(p + b) + a` (wave 54) and the flat `p + a + b` into `p + (a + b)`.  So retail's
  `add r0,sC,hc; add r0,src,r0` in CRI/mpv_idct fn_803DF3A0's chroma calls is simply
  `mc->src2 = src + sC + hc;` (recomputed after the first call even with opt_common_subs on); the
  wave 54 block-local `d = sC + hc` under opt_dead_assignments off was a stand-in.  Read an
  `add rX,a,b; add rX,p,rX` pair as the flat sum in source order, and `add rX,b,p; add rX,a,rX` as
  `p + (a + b)`.  The function went 56 -> 39 rows and is register-blind exact.
- **The entry block is allocated in source order.**  The first scheduling pass skips the entry and
  exit blocks (schedtrace docstring), so in a branch-free function the interference graph is
  built on the code generator's order: statement order and the place of every subexpression decide
  the live ranges directly, and only the second pass (with real registers) reorders.  A dead
  instruction (the unscaled `y & 1` the array index leaves next to its fused `clrlslwi`) sits where
  it was generated, not at the end of the block.
- **A table indexed by a variable that is then masked.**  `hy = x & 1; f = tbl[set][y & 1][hy];
  hy &= set;` keeps x & 1 in hy's register and still fuses the index from x (measured with
  opt_propagation and opt_lifetimes off, 40 rows); `hy = x & 1` next to `tbl[..][x & 1]` under opt_common_subs makes x & 1 one
  common value with its own register instead.
- **`#pragma optimization_level` (agent C5's lever) on CRI MPV.**  CRI/mpv_vlc fn_803DE34C: level 1
  keeps `p = work + 0x300` unfolded in a saved register with `p - 0x100 ...`, as retail does, but
  level 1 has no global common subexpressions (retail reuses five table addresses inside the if)
  and does not forward a store to a later load of the same global (write `fn(g = work + k, ...)`);
  emulating the common values with locals leaves four saved registers in another order (20 rows
  against 9).  Levels 2 and 3 fold p like level 4.  CRI/mps fn_803D4F90: levels 1 and 2 lose the
  eightfold unrolling, 3 equals 4.  fn_803DF3A0: 89/55/101 rows at levels 1/2/3.
  Under `#pragma optimization_level N` the opt_* pragmas (before or after it) changed nothing in these
  probes.  probes/CRI_mpv_idct_w56c1d.py, probes/CRI_mpv_vlc_w56c1a.py.


































## Common subexpressions are numbered by the statement that first reuses them; a parameter's pointee survives calls (wave 56, agent G2)

Game/SonicteamMatrix fn_8040BCD4 went from 87 to 62 rows (the determinant block now has retail's
registers; probes/Game_SonicteamMatrix_W56G2.py). Game/AdvStaffRollFont and
Game/DevilDoomCtrlUnitPsychoObject stay where they were, with new evidence.

- **The optimizer numbers a common subexpression by the statement that first REUSES it.** Traced
  over 20 statement orders (tools/alloctrace.py --cls 3): a later statement gives a lower number,
  and the values first reused in one statement are numbered left to right. To get three loads
  numbered m00 > m01 > m02, m00 must be first reused alone, so the statement that does so reads
  the other entry through a second alias (`const Mtx34f *d = m;`, read once); the alias is not
  united with c by the optimizer, and the code generator's value numbering still removes the
  duplicate load. Respelling the statement so the other entry comes first also orders them but
  turns retail's fnmsubs into an fmsubs.
- **Statement order is a cheap lever for register-only residues in straight-line float code**:
  over 1500 random orders of the twelve results the rows ranged 62-90, and the best orders keep
  retail's 137 instructions in retail's order (checked by comparing the opcodes). A search over
  statement and declaration orders in one process (about 0.06 s per variant) finds the floor
  quickly.
- **Which named results stay declared locals depends on the statement order**: some are
  forwarded into the stores and become back-end temporaries (numbered in store order), others
  stay in the declared band; the split moved with every order tried.
- **GC/2.7's loop-invariant motion keeps a load through a parameter pointer alive across calls.**
  In AdvStaffRollFont's ParseHex, text[1] is hoisted with a call in the loop; the same byte from a
  global array stays in the loop after a call and is hoisted without one; through a global pointer
  both loads are hoisted. Only a store through text itself kills it (140 rows: it also stops the
  sharing of the {0, 0} initialiser between the three expansions). Retail keeps the load in the
  loop with only the digits[i] store there: treated as a compiler-version blocker.
- **A pointer to a constant table is always propagated away**: in the Psycho Tick a named const
  pointer, a u32 base or a struct field holding lbl_8050D710 leaves the code unchanged; only
  opt_propagation off keeps it (43 rows), and with more optimizer pragmas off the code changes
  (152-155). Retail needs the table's addi numbered between two declared locals, which no shape
  gives.

































## Later webs as a numbering tool; a stuck graph's extra node (wave 56, RenderWare instancing, agent R2)

RenderWare/RpGeometryGameCubeInstance and RpWorldSectorGameCubeInstance link (fn_8046B79C and
fn_8046CB94 were their last functions; probes/RenderWare_Rp*GameCubeInstance_W56r2*.py).

- **Later webs are numbered in groups, the variable first defined latest first.** The webs a
  variable gets after its first one are numbered above all declared locals, grouped by variable;
  the group of the variable whose first definition comes last in the function comes first, and a
  variable's own webs follow code order. Seen in both files (i, size, headerSize: the mesh loop's
  counter and two offsets reached through pointers) and in fn_8046B79C's kept source (end, then i
  twice, size, headerSize: v51..v55). So which dead variable a value reuses places it among the
  other reused values: retail wanted the mesh counter below the size copy and both below the
  offsets, which `i = size;` (flushed as i) with the counter in `end` gives.
- **A loop's second induction variable starts as `mr` of the counter's zero only when the
  counter's variable had an earlier web.** A fresh counter (`u32 k`, only used by the mesh loop,
  at any declaration position, also with `*offset = *k`) gives `li` for the first offset and a copy
  of that for the second, its own `li` scheduled last in the block; a reused variable (i, end) gives
  retail's `li r22,0; mr r25,r22; mr r24,r22`.
- **Insertion moves on colsim's replay find what annealing misses.** For fn_8046B79C an anneal
  over the caller's numbering stopped at 2 to 5 wrong; all single and double insertion moves from
  its best order (about 2 ms per replay, one process) reached 0, and the single moves that keep 0
  show which constraints are tight (here only counter < size copy < block offset). Translate the
  order into declarations and reuses, then probe.
- **A stuck graph can need one more real node.** fn_8046CB94's retail graph gets stuck and pushes
  the size copy by cost (GC 1.3.2's loop-weighted costs: 3 against hundreds for the mesh loop's
  values), which then takes r15. A copy of the descriptor for the mesh inline (`void *vdesc;`
  declared between end and instSize, `vdesc = desc;`) supplies the degree; with flags declared
  before the texture-set count in the index inline and the declarations ending headerSize, i,
  size, listsSize, instData, end, vdesc, instSize it is retail's.
- **`(flags & 1) != 0` as an argument** schedules fn_8046E594's strip-flag clrlwi as retail's
  (the bare `flags & 1` moved it past the indices' addi).
- **One stack pair for two loops' out-parameters** means the inline takes the caller's
  numLists/numVertices by pointer (fn_8046B79C); fn_8046CB94's inline declares its own, as retail.
































## Loops as expanded inlines; when a strength-reduced offset is copy-propagated (wave 56, agent X1)

Game/MotionPlayWork fn_804175C8 went from 18 to 3 rows (probes/Game_MotionPlayWork_W56X1a-h.py).

Integration note: this shape was NOT merged into src/. It has 12 fewer compiler temporaries than retail's
@N numbers show, so it renumbers 11 retail-numbered symbols; main keeps the 18-row source. The shape is in
probes/Game_MotionPlayWork_W56X1h.py (and Shadow-Decomp-work/wt56/held/X1 locally); use its levers only in a
form that keeps retail's @N count.

- **A loop moved into an expanded inline gives its counter and index the inline's numbers.** The
  clearing loop and the do loop's root loop as inlines with counters of their own (ClearRootFlags,
  BlendRootMoves) renumber those values after the function's own locals and drop the split webs
  of the shared `i`/`index`. An inline whose body calls another inline is not expanded (a Vec3f
  local counts, through its inline constructor), and neither was the whole do loop as one inline:
  pass the Vec3f by reference, and the index and weight the caller keeps by reference too.
- **`s32 *done = s_done;` as the inline's local** gives the hoisted address a number of its own
  (it was a CSE temporary); an inline accessor's int result (`idx = OrderAt(work, n)`) is a value
  of its own as LayerAt's pointer result is.
- **The count costs @N names.** This shape has 12 temporaries fewer before fn_804175C8's first
  constant, so every later `@N` of the unit moved down by 12 (`tools/pair_symbols.py --apply`);
  by wave 51's oracle retail's function has those 12, so the shape is closer in code, not the
  source itself.
- **When a loop's strength-reduced offset starts as `mr` from its counter.** The clearing loop's
  hoisted zeros are copies of the counter's `li 0` in retail and its offset a plain `li 0`: the
  offset was made after the last copy propagation of that block. With the first layer loop's
  offset written out (`for (i = 0, off = 0; ...; off += 4)`, a declared local, which colsim needs
  for retail's r29), the clearing loop's offset becomes `mr r3,r9`; an extra `m_order[i]` read in
  the first loop (an offset to strength-reduce there) brings `li` back. So the first loop having
  an offset of its own to reduce decides whether the later one is copy-propagated, not anything in
  the later loop. A counter first defined in the clearing loop (j, n, idx: its first web) keeps
  `li` but puts the offset's `li` first, so the zeros copy the offset and the two registers swap.
- **colsim on a stuck graph: beam search over coalesced neighbours.** fn_8041DBD4 (35 rows) has no
  single renumbering, cost or neighbour fix; a beam over +1..+3 neighbours per node reaches 0 with
  z +1, x +3, y +3, index +1. Realised as copies of the existing coalesced temporaries (the ROT
  blocks' matrix pointers: 1 more on every neighbour of a coalesced node),
  the m-loop values all come right but list, m and again (live everywhere) also get +1 and swap
  among r27-r29. In the source, an identity inline or a block copy of `TopMatrix()` in ROT, an
  inline `Angle()` for the conversion and `&s_done` in a declared local change no register.
































## A reused variable's later web: a copied zero and the frontend slot (wave 57, agent R3)

RenderWare/RwGameCubeRaster links (17/17, main.dol OK; its .data -3 and .sbss -4 are padding) and
Rt2dPath fn_80476510 matches (36 rows to 0), both through a variable's second web
(probes/RenderWare_RwGameCubeRaster_W57R3*.py, probes/RenderWare_Rt2dPath_W57R3.py).

- **Later webs sit between the declared locals and the inline expansions' locals.** In
  fn_80476510 (inlined into itself three times) the nodes test now reads the segment count into
  `count` (`count = path->numSegment; if (count == -1) nodes = ...;`) before the copy's
  `count = path->numSegment;`. The copy's count is the second web in the function and in every
  expansion; alloctrace numbers the four second webs v38-v41, right above the declared locals
  (v32-v37) and below the expansions' locals (v42 up): the "frontend-temporary slot" colsim asked
  for in wave 56. A first web that is a single-use value in a compare (wave 53's entry-test
  assignment) is folded back and makes no web.
- **A derived counter starts as `mr` of a reused counter's zero, and the li then frees it.** The
  32-bit tiling rows wanted `li offset,0` second in a block where the first scheduling pass puts
  every li behind equal-height arithmetic (opcode class). Writing the offset as a counter derived
  from the function-scope `tile` (already used by the 16-bit case): `tile = 0;` in the row,
  `line + (RwUInt32)tile * 4` in the loop, `tile++`. Strength reduction makes the product a
  counter of its own and deletes tile's increments; tile's second web is a temporary, so the code
  generator's value numbering records its `li 0` and starts the derived counter as `mr` of it
  (wave 56 R2's rule; a case-local `k`, `x * 4` or a fresh counter give a plain li, 13-15 rows).
  In pass 0 the li frees the mr and takes cycle 0; the allocator coalesces the two (tile is dead)
  and deletes the mr, which also schedules the block again; pass 1 keeps the li second. The
  unsigned product matters: signed or `tile << 2` becomes a walking pointer (24 rows).
- **Measuring @N per construct.** A marker function with a 10-case switch between two functions
  makes a jump table whose @N reads the counter there (the label is numbered after all of a
  function's temporaries). Measured on GC/2.7 C (counts include the labels the front end makes):
  a `for` loop costs 5, `while` 4, `if` 2, `if`/`else` 3, `do { } while (0)` 4, `&&` or `?:` 3, a
  variable's second web 1. tile's second web moved fn_8049572C's table from retail's @136 to
  @137; its 16-bit loop written as `while` (same code) gives it back. fn_804959C0 has 7 more
  numbers in retail than in our source (table @204 against @197, now @198), so its source differs
  somewhere that leaves no code.
- **A dead carry writer keeps its inputs live in the graph; a flagged-dead AND does not.**
  RtFSystDVD fn_8047AC10 (1 row): the graph builder skips the high AND and the high mask's li
  (no neighbours at all) but not the offset's dead subfe, which keeps the shared zero live past
  the -32. A carry-writing consumer of the rounded end's high word (`s64` end subtracted in 64
  bits) keeps the AND alive, but the deletion after allocation is one top-down pass, so the AND
  then survives and the low half is a subfc (140 rows): retail's dead adde needs a use counted
  that this compiler drops. Left NonMatching.
- **Rt2dPath fn_804754F4 (43 rows) needs a second scheduling pass with retail's registers.**
  Retail's halving block is a pass-1 order: the r1y product waits for the l1y store (both f2) and
  the l2y product for the r1y sum's read of f4. Inline wrappers round the recursive call (also
  writing their parameters) leave no copy to delete; an added byte store (experiment) forces pass
  1 but on our registers (57-65 rows).































## A compare without its branch; in-place adds are for integers only (wave 57, CRI/sfd_mpv, agent C2)

CRI/sfd_mpv fn_803F3B80 (2 rows since wave 47) and fn_803F4084 (6 rows since wave 54) match;
probes/CRI_sfd_mpv_w57c2*.py.

- **A compare whose branch is gone is an emptied block, and where the zero sits is a scheduling
  question.** Retail's `lwz r0,0x1fc0(r3); li r3,0; cmplwi r0,0; blr` (the only compare before a
  blr in the game) is an `if` whose body the allocator deleted (a dead store): the branch to the
  next block is dropped after the second scheduling pass, the compare stays. At level 2 and up the
  returned zero is propagated into the return block, after the compare. At
  `#pragma optimization_level 1` the zero stays a variable in the compare's block, but the first
  scheduling pass puts its `li` in the free slot next to the parameter copy (`mr v32,r3`), before
  the load, so it interferes with hn and lands in r4 with an `mr r3,r4`. A second dead zero earlier
  in the source takes that slot (equal opcode class, earlier in input order), the returned zero
  follows the load and shares r3 with hn, and the pass-1 schedule gives retail's order:
  `s32 missing = 0; SfdMpvWork *w = hn->work; s32 r = 0; if (w == NULL) { missing = 1; } return r;`.
- **`x += y` stays one value only when x is an integer.** GC/2.7 keeps `count--` or `buf += size`
  on an integer variable in the variable's own register in the IR, so the first scheduling pass
  must keep the add after the variable's last old use (an anti-dependence), and the new web can
  share the old one's register (retail's `stw r4,12(r8); add r4,r4,r7`). On a pointer,
  `buf += size` (also `buf = buf + size`, `&buf[size]`, `buf++`, with or without a loop, any
  opt_* pragma at function level) is a new value that the scheduler hoists above the stores.
  `opt_propagation off` keeps the pointer in place too, but changes the whole function.
- **An inline's parameter stayed numbered below the inline's loop counter** whatever the counter's
  declaration (first or last, `register`, `= 0`, a block of its own, the parameter list reordered).
  When the in-place variable must be numbered above the counter, make it a local: fn_803F4084 got its own copy of the
  inline (SfdMpvSetLibBuf) that loads the library's globals into locals in retail's load order,
  the address as a u32, and the declaration order then decides the rest (5 of the 120 orders
  match: size before count, both before i, the address last).
- Not moved this wave: fn_803F5134's unrolled loop (eight more loop shapes all step the counter
  in each copy; retail keeps n + 1 and adjusts it at each exit); fn_803F770C's saved registers
  (colsim: `code` needs three more neighbours to be coloured before len and sj); 120 declaration
  orders of SfdMpvTcNext's locals move fn_803F5858 + fn_803F6A70 only 196 -> 191.






























## A weak copy the linker drops; the address a loop hoists keeps the first index (wave 57, agent G2)

Game/SonicteamMatrix, Game/DevilDoomCtrlUnitPsychoObject and Game/AdvStaffRollFont stay one
function each from linking (probes/Game_*_W57G2.py; details in each unit's header).

- **A weak inline copy another linked unit already defines costs nothing.** SonicteamMatrix's
  .text +48, extab +8 and extabindex +12 are its weak copy of UnkMatrix_80325384's operator=
  (defined first by the linked Game/DevilDoomCtrlUnitBit); flipped to Matching, main.dol differs
  only inside fn_8040BCD4, so the linker drops the copy with its exception records, and the
  .sdata2 -4 is a zero word of padding. Check by flipping before trying to move such a function.
- **The address a loop's body forms is hoisted by the back end and merged into the first one.**
  In the Psycho Tick the group-1 loop's `lis/addi` of the type table (v98/v99, created while the
  loop body is generated) is hoisted to the preheader, value numbering finds it equal to the one
  `first = table[0]` made (v90/v91), and the coalescer keeps the lower index; group 2, whose
  preheader reads the table through the earlier register, keeps its hoisted pair (v113/v114). So
  the surviving address node is always the first back-end temporary that forms it, above every
  declared, web, CSE and inline-local index. colsim over every index pair: retail needs the
  address below `first` and above `first2`, which no front-end form gives (a named pointer is
  removed even under opt_propagation off: its node is left without neighbours).
- **Per-function optimization_level on straight-line float code.** fn_8040BCD4: level 3 or 2 with
  the declaration and statement orders searched again (hill climb, about 0.1 s per variant in one
  process) reaches 57 rows against level 4's floor of 62, but the instruction order then leaves
  retail's (autowant reports conflicts); level 1 adds 107 instructions.
- **Compiler sweep of a whole unit before calling a blocker a version issue.** AdvStaffRollFont
  under every GC compiler: only 2.5 to 2.7 match its eight other functions (1.3 gives ParseEscape
  67 rows but four other functions wrong), so ParseHex's hoisted load is a source question, not
  the compiler's.





























## Two-node colsim moves; an inline's argument as a declared local; what @N counts (wave 57, agent R6)

RenderWare/RpSkinGameCube links (38/38; fn_8044DE74 was its last function, 6 rows at wave 56;
probes/RenderWare_RpSkinGameCube_W57R6a.py).

- **When colsim's only single renumbering points inside another expansion's band, score pairs.**
  The used-bone loop's id had to be "renumbered to 152.5", between two locals of a later inline
  expansion, which no source form gives. A search over two nodes' positions at once (about 2 ms
  per colsim replay, one process) found a family the single search cannot: the id numbered above
  the loop counter AND the inlined fn_8044DC4C's matrix pointer (its `matrix` parameter) numbered
  below the id. Removing any one neighbour of the id also gave 0 wrong (the id is then pushed in
  the first pass, ahead of the flag), which pointed at the push order rather than at the expansion.
- **An inline's argument computed into a declared block local takes the local's number.** With
  `matrix = cache + usedBones[i]; fn_8044DC4C(matrix, id, normals);` the inline's parameter merges
  into the local and the matrix pointer moves from the inline band (v160) to the declared band.
  Computing the flag into a local too, in a statement before the matrix's, keeps its load created
  ahead of the matrix's loads (written the other way round, three volatile registers move).
  Declared normals, id, i, matrix (also i, normals, id, matrix or normals, id, matrix, i): 0 rows.
  The matrix assigned inside the argument list (`fn(matrix = ..., ...)`) is a dead local and drops.
- **What a unit's @N count measures (C unit, GC/2.7).** Besides front-end temporaries it counts
  labels and optimizer temporaries: measured as the shift of a later constant's name, an `if`
  costs 2, if/else 3, `&&` or `||` 3, `while` 4, `for` 5; one fn_8044DC4C expansion costs 4 in
  straight code, 17 one loop deep and 40 three loops deep (loop-invariant motion:
  `opt_loop_invariants off` from fn_8044DE74 to the constant drops about 90 numbers). Pragmas written around
  a static inline's definition do not act on its expansions (the caller's settings apply: no change
  in code or count). RpSkinGameCube's 128.0f constant is @562 in retail and @592 in ours (594
  before this wave): the twin inlines of fn_8044DD1C, or another function between fn_8044D6E8's
  tables and fn_8044E408, still differ from retail's source by about 30 such numbers.




























## Number-neutral levers; StackTop everywhere; three register plateaus (wave 57, agent X1)

Game/MotionPlayWork fn_804175C8 now matches with retail's @N count (probes/Game_MotionPlayWork_W57X1.py);
the unit is at 97/100 and symbols.txt is unchanged.

- **Temporaries per lever, measured on this unit.** Each expanded inline call costs one temporary
  (its result or its void body): TopMatrix, StackTop, LayerCount, OrderAt, WeightScaleAt, ParentAt,
  a void PushMatrix/PopMatrix. An inline taking the stack pointer as a parameter (TopOf) costs two.
  Writing an inline's body out instead gives one back. A loop moved into an expanded inline takes
  its webs with it (ClearRootFlags -3, BlendRootMoves -10). An accessor replacing the assignment of
  a split web costs nothing (LayerAt, Header), and neither do declared locals.
- **Wave 56's shape with the count restored.** Every `fn_80411700(lbl_805F13A8)` read through
  `StackTop()` (+6, and the first layer loop's i * 4 offset then takes retail's r29: 3 -> 0 rows),
  every loop bound through `LayerCount(work)` (+5, 0 rows) and case 1's scale through
  `WeightScaleAt(work, index)` (+1, 0 rows) give back exactly the 12 the inline loops removed.
  The inline loops themselves still read `work->m_layerCount`: an inline whose body calls another
  inline is not expanded (LayerCount inside ClearRootFlags: 339 rows).
- **Row-neutral adjusters exist.** In fn_8041DBD4 a final `dir` written out (-1) and a
  push/pop pair through void inlines (+2) change the count without changing a row, so the count
  can be balanced after a register fix, if one is found.
- **fn_8041DBD4 (35 rows) is a stuck graph.** Differ: src, z, x, dst, y, &s_done, &s_rootSet, k.
  Simulated coalesced copies at the ROT/unit points fix everything except list, again and m (live
  everywhere; retail m r29, again r28, list r27: with the copies, again is cost-pushed before
  list). Removing the StackTop copy leaves 2 wrong. No realisable combination reached 0. An inline
  ToAngle, TopOf, accessor inlines, the loops as inlines and push/pop wrappers changed nothing or
  were worse.
- **fn_8041ED8C (61 rows) is not stuck; its order is.** 14 nodes differ (retail: the bss base r30,
  &lbl_805E12E0[4] r29, entries r28, n r27, target r26, the n loop's offsets r25/r24). Retail
  pushes target, n and the two addresses in a later pass than the n loop's induction offsets.
  colsim greedy renumbering stops at 11 wrong, and the copy model too. StackTop on any subset of
  the calls, the loops as inlines and declared root/slot locals did not help.
- **fn_804165D8 (285 rows) is register-blind identical to retail.** There are no calls. Ours pushes
  the group v105, v93, v85, v78, v71, v64, v60, v51, v50, v49, v47, v42, v41 in a later pass;
  retail keeps `type` in r30 with a loop web of `type` in r28. Its two search loops as inlines
  (FindReusable, FindPos) take 10 to 30 temporaries and are worse, so retail has those webs in the
  function. A local search over declaration orders goes from 102 to 92 wrong nodes of 239; a
  greedy relabelling (colsim, synthetic positions) needs 8 moves to reach 32 wrong, the first
  being doIt (v51) numbered after the loops (81). No source form of those moves was found.



























## Copied zeros are a pcode CSE of compiler temporaries only; the pan clamp; sfxcnv's stuck parameters (wave 57, agent C4)

CRI/axrna fn_803CE78C matched (22/23); fn_803CEA60 and CRI/sfxcnv fn_803CFF44 stay open
(probes/CRI_axrna_W57c4a..e.py, probes/CRI_sfxcnv_W57c4a..e.py).

- **Why a hoisted `li 0` becomes `mr rX,rY`.** The copy is made after register-level code
  generation by GC/2.7's pcode common-subexpression pass (mwcceppc.exe 0x509260..0x509300,
  eligibility test at 0x509B00): a repeated `li rN,K` is replaced by `mr rN,rM` only when the
  earlier `li`'s virtual register lies in the compiler-temporary range [*(0x5EF218),
  *(0x5EA650)]. The range starts (0x4D00B0, called at 0x435E11) at the virtual register count
  after the normally named locals have been given registers and before the ones whose names
  start with '@' or '$' (tested at 0x4E9190). So the first web of a declared local is never a
  copy source; an expanded inline's locals and the later webs of a reused variable are. This is
  the mechanism behind wave 56's "a reused variable brings back copied zeros; a separate one
  gives li" and X1's clearing-loop observation: to get two `li`, make the first zero a declared
  local of the function being compiled (it may be reached through a pointer from an inline); to
  get `li; mr`, make it an inline's local or a later web.
- **fn_803CE78C, the last row.** Retail zeroes the first DMA retry's counter and its busy wait's
  counter with two `li`, the second retry's with `li; mr`. The off branch is an inline that takes
  the caller's declared `j` and `k` by pointer (first retry and both waits) and has a local `m` of
  its own for the second retry. Declared in the caller `int i; int j; int k;`, j is numbered above
  k and coloured first (r8, k r9), and m (an inline local) is numbered above k's later web.
  Flat forms (no inline, the counters as caller locals or later webs in any order) give 15-55 rows.
- **fn_803CEA60's pan clamp is a folding-order question, not allocation.** Retail's three
  expanded pan setters are COND(t > -15, K, -15) with t the pan in a saved register and K the
  already-folded MIN(pan, 15); in isolation `x > -15 ? 0 : -15` gives retail's subfc/subfe/andc
  select, and `a ? 5 : 5` survives the optimizer and is turned into a constant only by code
  generation. In every form tried GC/2.7 folds both halves or neither once the pan is a constant
  argument (in place, locals, nesting, if forms, s8/s16/unsigned, helper and wrapper inlines,
  setter after the caller, opt_ pragmas alone and in pairs, optimization_level 0-3, -inline
  auto/deferred/smart, inline_bottom_up); deleting the rest of the function changes nothing.
- **fn_803CFF44 needs neighbours the source cannot add.** colsim on the traced graph: the three
  parameters come out as retail's only when hn and frm (or all three) get about five more
  never-pushed (coalesced) neighbours; three temporaries are then still one register off, one of
  them fixed by a higher number. Copies of dst and of the seven call results are propagated or
  forward-substituted (no new nodes), extra locals add plain neighbours, and opt_propagation /
  dead_assignments / lifetimes / common_subs off keep the swap (157, 151, 265, 458 rows).
- **Flip check (axrna).** Flipped to Matching, the only text difference is fn_803CEA60 (0x40
  shorter); .bss -4 is retail's hidden tail gap before the next unit's 8-byte alignment, .rodata
  -5 the last string's padding, and .text +1024 the static helpers the linker drops.


























## Add propagation is all or nothing; a coalescing second definition keeps a pointer (wave 57, CRI SFD SJ, agent C5)

- **The fold, traced.** GC/2.7's back end (0x5004C0 at levels 3/4; level 2 runs value numbering,
  copy and add propagation only) folds `p = base + k` (ADDI/ADD with a virtual rD) into its uses
  in "add propagation" (propagateinstructions 0x56B9B0 with the ADD config 0x5D191C, run once
  after the first copy propagation in a function without loops). A candidate is all or nothing:
  if ANY use fails, no use is rewritten and the addi stays. Foldable uses are non-update loads and
  stores whose base is p with an immediate that still fits, and addi-immediates; a store OF p, an
  update form, a compare, an add, any `mr` (call arguments included), or a use reached by another
  definition of p (availability is killed by any non-branch def of p or of its base) keeps p.
  Uses in p's own block are folded again after allocation, which is retail's `addi r28,r3,0x1320;
  lwz r29,0x1324(r3)`.
- **Copies do not survive to that pass.** The front end's propagation substitutes plain copies
  (`q = p`, chains, inline parameters and results), dead copies are deleted before the global
  optimizer even with opt_dead_* off, and the alias pass (config 0x5BE0E0, run before copy
  propagation) collapses `mr` chains. What does survive: under `#pragma opt_propagation off` on
  the outer function, `save = io; ... io = save;` (the restore on a path that reaches the later
  uses) gives io a second definition; neither copy can be propagated (its use is a move, or the
  use is reached by two definitions), add propagation sees the `mr` use and keeps io, and the two
  copies coalesce into io's register at no cost. CRI/sfd_sj fn_803EF790/fn_803EF558 match this way
  at level 4 (comment in the source). alloctrace's Tracer with breakpoints on the pass entries
  (0x5004C0, value numbering 0x508C50, propagateinstructions 0x56B9B0 whose config argument names
  the pass, colouring 0x508530; all start with `push ebx`) and its dump_ir shows the IR before
  each pass.
- **Side effects of opt_propagation off.** A `return err` whose value is a known zero becomes its
  own `li` (write `return 0`); stack locals are laid out in declaration order (c1/c2 before
  ck1/ck2 to keep retail's frame).
- **Coalesced copies take the lower index.** An inline parameter coalesced with the caller's value
  keeps the lower of the two node indices, and a nested inline's parameters number below the
  enclosing inline's locals: fn_803EF558's reloaded SJ, passed to SfdSjGetAll, was coloured r25
  where retail has r26 (colsim: index above `rest`); with the inline written out and the reload in
  a local of its own it takes r26.

























## A walker's extra copy lets an addi fold into a load; one-block locals become temps (wave 57, CRI ADX, agent C3)

- **CRI/adx_encd linked (fn_803BF188).** The last 7 rows were preheader order: retail folds the
  table's `addi` into `lfd lo(rX)`, ours put the walker's `mr` on cycle 2 and the addi stayed. Giving
  the second pass its own pointer (`p = src;` before the loop, `s = *p; ... p++;`) adds one more
  MR ahead of the walker's in the first scheduling pass's input order: the copy takes cycle 2, the
  lfd (height 2) wins cycle 3 from the walker's MR, the allocator then gives the addi its base's
  register (so it folds) and coalesces p with src (the copy is deleted), and the changed block is
  rescheduled after allocation into retail's order. When the first pass schedules an MR where
  retail has a load, a copy that coalesces away can move the MR class's tie-break without leaving
  an instruction behind (probes/CRI_adx_encd_w57C3.py).
- **Locals inside one block are temporaries.** A declared local whose live range stays inside one
  basic block does not keep its declaration index (`hL = dL >> 4;` before its one use changes
  nothing in fn_803C4ADC); one that crosses a block (a table value read after the next clamp) keeps
  it. In fn_803C4ADC the stack parameter add and the block count nblk = nsmpl / 2 have the same
  neighbours (degree 32 in the second simplify pass), so no declaration order defers one and
  pushes the other as retail does, and the statement order in the entry block does not change the
  graph. Writing the new samples into the history variables in place gives retail's instruction
  count (152) for fn_803C4ADC (probes/CRI_adx_adpcm_w57C3*.py).
























## The unit's @N gaps place a function's extra temporaries; three changes that give retail's GPRs (wave 57, agent G4)

`Game/EffectShimmerRW3`'s Draw stays at 327 rows, NonMatching (probes/Game_EffectShimmerRW3_W57G4a-d.py).
The shapes below reach 189 rows, but each changes the unit's @N count, so none is applied.

- **Split the @N count at the names a function creates.** The unit's .rodata names fall into
  gaps. Draw's `dynamic_cast<EffectManagerRW3 *>` creates two class-name strings (@512/@514 here,
  @540/@542 in retail). The class's own RTTI names come at the end of the file (@632-@635 here,
  @659-@662 in retail). Then come the float constants that Draw's code generation names (@860 here,
  @871 in retail). Compared gap by gap with retail, this source has:
  - 134 names from the constant before it (@378 here, @406 in retail) to the cast, as retail;
  - 118 up to the RTTI names, against retail's 117;
  - 225 from there to Draw's first float constant (the optimizer's temporaries and the conversion
    slots), against 209;
  - 4 between the two conversion doubles, against 2;
  - 55 after them, against 60.

  A variant changes only the gaps it touches, so one compile per shape says where it adds names:
  - a `static inline` helper defined before the function: +3 before the cast (as wave 54, agent
    R5 measured);
  - a conditional expression for the column: -6 in the parse gap;
  - later webs: +3 to +5 in the optimizer gap.
- **Draw's saved GPRs all come out retail's (327 -> 189 rows, 10 blind; G4c `ai_rinl2`) only with
  three changes at once:**
  - the loop counters of both cases (row, col, i, count, vertex) declared once at the top, so
    that each later loop is a later web (207 rows);
  - alpha as `int`: `u8 alpha = load` loses its node to the load in copy propagation, while an
    int keeps it;
  - the raster read through a one-line static inline, whose result is numbered above case 1's
    hoisted parity. An inline that calls another inline or contains the dynamic_cast is not
    expanded (226 rows, 909 instructions).

  The later webs add 5 optimizer names and the helper adds 3, both away from retail's count. So
  retail reaches these registers some other way.
- **Floats.** On top of that shape, declare the floats C-style at the top in this order:
  screenWidth, screenHeight, nearZ, scale, z, twoPi, limit, distance, freq, phase, uEnd, vEnd,
  farPlane, nearPlane. Every saved float except distance then gets retail's register (202 rows,
  G4d `ct1`). A colsim replay with distance at its declared local's number leaves no saved float
  wrong, but the call result still absorbs that local. About 87 volatile float colours stay wrong.
  The largest single fix in a renumbering scan (87 -> 73) is to number the quad loop's v[1] above
  case 1's temporaries, where an inline's result would be numbered.























## GC/1.2.5n: a dead product of the counter takes strength reduction's first register (wave 57, OSFatal, agent S1)

dolphin/os/OSFatal links (the last Dolphin SDK file; probes/dolphin_os_OSFatal_W57S1.py, unit header).

- **Which product strength reduction reaches first.** Loops are taken children first, siblings in
  block-list order (0x523410 collects headers in list order with head insertion, the tree
  reverses it again). Inside a loop (0x527290) the inductions are taken in list order (in
  ScreenReport's clear loop the counter i before the front end's i / 8 induction) and each
  induction's products in use order; the first product gets the first new register, which value
  numbering 2 may rewrite as a copy of an equal `li` (wave 56). A use counts as a product
  (0x528240) if it is a `mulli`, an `rlwinm` that is a pure left shift (mb 0, me 31 - sh, sh 15 or
  less) or an indexed load/store with an invariant base (multiplier 1; skipped when one induction
  has more than four), and its destination has a single definition in the loop. `addi` of the
  counter (i + 1 .. i + 7 in an unrolled body) and masks (i % 8) are not products.
- **The front end keeps an expression statement.** `i * 3;` (or `i << 1;`, or the left operand of a
  comma) reaches the back end as a `mulli` whose result nobody reads; dead assignments are deleted
  (also whole chains: `d = ...; e = d;`), `(void)(i * 3)` became an induction of its own (step 24),
  and `if (3 * (i / 8)) {}` was deleted. At strength reduction the dead product takes the first
  register, its copy is deleted by the copy propagation right after, the loop transformations drop
  its increment and the start goes too, so the code is unchanged except that the next product
  (OSFatal's 24 * (i / 8)) gets the second register, out of value numbering's range, and keeps its
  `li`. A product of the counter is needed where the counter comes first; a product of the i / 8
  induction works too in a micro harness but adds a dead temporary to each unrolled copy, which
  renumbers the function (152 rows in ScreenReport).
- **Use:** when a strength-reduced value starts as `mr` from a temporary's `li` and retail has
  `li`, put a dead product of the loop's first induction (an expression statement) before the
  first real product, with a comment that it is kept for the register allocation.
- Optimizer passes by their dump names (strings at 0x561FF0, driver 0x4C4400): copy propagation
  0x5200E0, add propagation 0x520BF0, value numbering 0x51E590, code motion 0x522990, strength
  reduction 0x5270C0, loop transformations 0x5289B0, constant propagation 0x52B530, load deletion
  0x52C780, array => register transform 0x528BB0, constant propagation 2, value numbering 2.
  Tools (S1 worktree, build/t): sr2.py / srv.py (each loop's inductions and products at strength
  reduction for probe-table variants, and the copies left at register allocation), vnfl.py
  (instruction flags at a value-numbering call), mh.py with mhv2-5.py (micro harness tables).






















## A hoisted address as a neighbour of every value; which copies coalesce (wave 57, agent G3)

Game/gcaxSndVoice fn_8043C89C stays NonMatching at 38 rows (the unit is 23/24; probes/
Game_gcaxSndVoice_W57G3.py to W57G3e.py, each variant's interference graph read with
colsim.get_graph and its registers mapped to retail's).

- **A loop-invariant address matched with an outer loop's is a coalesced copy live everywhere.**
  Without the layer local (`regionRef = layers[i].m_regions;`, `&layers[i]` in the inner loop's
  call) the call's address is hoisted out of the region loop and matched with the outer loop's
  `layers + offset`; the copy is coalesced and is a neighbour of all 34 values around it, so the
  17 saved values go from node 28 / others 30 to node 29, layer 30, others 31 at the same 77
  instructions.
- **What retail needs, checked exactly.** That graph plus one more coalesced node next to all 17
  (or to all but one value other than node, regions and layers), with the declarations region,
  table, node, layers, regions, first, layerCount, i, regionCount, j (first declared numbered
  highest), gives retail's colours with 0 wrong in colsim.simulate.
- **Which copies coalesce here.** The flagged (coalesced) nodes are compiler temporaries: the list
  call's result copy, the common-subexpression copy of `next->m_item` and the hoisted address. A
  parameter copied into a local (`d = data;`, under opt_propagation off) coalesces with the
  parameter flagged, so only the values live before the copy gain a neighbour (at the top: list,
  bank, key, table; before the loops also node). A parameter kept live beside its copy gets a
  register of its own (18 saved); a copy between two locals keeps its `mr` (78 instructions);
  a copy whose destination is used only in its block (`voice = item;`) is folded by the code
  generator and adds nothing.
- **Tried and left on the no-layer shape:** the table as a `u8 *` base for the offsets (folded, or a
  second register when the load goes into the base), inline wrappers for the voice start taking the
  voice or the list node, the layer array written out in the outer loop's read (matched with the
  local, it loses the hoisted copy: node 28) or the region array at one use, item spellings and
  inline item accessors, `u32`/`s32` counts, counts as loop conditions, and opt_lifetimes,
  opt_common_subs, opt_loop_invariants, opt_strength_reduction, opt_dead_assignments or
  opt_dead_code off (the second and third lose the hoisted copy, the rest change nothing).





















## A value copied once from an inline's local takes the inline's number; one flag variable's later webs (wave 57, agent R1)

RenderWare/RpDMorphGameCube fn_80444E7C went from 123 to 56 rows (probes/RenderWare_RpDMorphGameCube_W57R1.py;
the @N count is unchanged).

- **A plugin offset read into a declared local first** (`s32 offset = lbl_805F1430;` above
  `R1Atomic *atomic = object;`, the atomic data written `atomic + offset` at each use) gave all 14
  saved values retail's registers at once, which wave 56's full-want push order asked for: the
  offset is used only after calls, so it survives as a declared-local node instead of being
  copy-propagated into a reloaded global.
- **A value assigned once from an expanded inline's local takes the inline's number.** With the
  missing-descriptor case moved into the format helper (`componentSize = Format(desc, &gqr)`, the
  helper returning its local `size` from both arms), the caller's variable is copy-propagated away
  and the node is the helper's local, numbered above the caller's locals and optimizer temporaries;
  two assignments in the caller (`if (desc) ... else componentSize = 4;`) keep the caller's number.
  An out-parameter works the same way (`*scale = extra;` once, after the branch).
- **`*gqr |= *gqr << 16` through a pointer costs an instruction** (slwi + or instead of rlwimi in
  place); `u32 value = ...; *gqr = value | (value << 16);` keeps rlwimi.
- **Volatile table addresses follow the lookup order.** In the normals' helper
  `(fracs[t] << 8) | types[t]` instead of `types[t] | (fracs[t] << 8)` gave the three table bases
  retail's r4-r6 (4 rows).
- **One flag variable for several blocks numbers the later ones among the later webs.** A
  function-scope `first` shared by the positions, normals and colours fixed the colours' flag (wave
  56's v47, which wanted 71.5); sharing it with the fourth block too moves most of the function
  (146 rows), so that block keeps a block-local `first`. A function-scope `source` for the
  positions and normals is 7 rows better than block locals.
- **Left, from colsim:** the target-flags loop's counter needs one more neighbour or a number above
  the unrolled loop's back-end temporaries (134.5; 31-133 all fail); the object parameter used
  after that loop adds the neighbour but keeps the parameter in r3 (685 instructions). The
  positions' source must be pushed first and its component size last; the normals' streams[index]
  offset is the allocator's spill choice where retail pushes it after the counter.




















## What costs an @N number: loop and if forms, reused variables, inlines (wave 57, CRI/cft, agent C6)

CRI/cft went from @26 @27 @29 @113 @176 to retail's @26 @27 @29 @108 @171 with the same code, and
fn_8040A630 matched inside that count (probes/CRI_cft_W57c6l..s.py; small cases in build/t/atn*.py).
Within a unit the counter runs through every function in source order; a function's constants and
strings are numbered at code generation, after its optimizer temporaries, so a change anywhere
before a retail-numbered constant shows in its number. Measured with GC/2.7 (-O4,p):

- **A function costs 4 before its first constant** (an empty one 4; nothing smaller).
- **`for` costs one more than the same loop written `while`** (`i = 0; while (i < n) { ...; i++; }`),
  with identical code. `for (; c; )` costs the same as `for`. An if/else statement costs one more
  than an `if` with an early `return` or a conditional-expression statement (identical code).
- **A variable used again after its first lifetime costs one per reused variable** (opt_lifetimes
  names the new lifetime; with opt_lifetimes off, none). The new lifetimes are numbered above every
  declared local, ordered by the variable (later-declared first) and then by lifetime, so they colour
  first. This is the wave 56 "reused variable brings back copied zeros" lever: `i = 0x80; v = i;`
  keeps `li; mr` only when both i and v are reused; one alone is constant-folded.
- **An expanded inline costs its definition (3 for a one-line clamp, about 8 with a loop) and one
  or two per expansion.** Inline forms that match can therefore still be ruled out by the count.
- **The loop body matters too**: a body small enough to be unrolled costs many more, and the
  numbers before a function's constants include its loop-invariant hoisting (`opt_loop_invariants
  off` gave 8 fewer).

Use: when a unit's @N run ahead of or behind retail's, count the loops, if/else statements,
reused variables and inlines between the two constants; the difference says which spelling the
original had (cft: four `while` loops and one early return made up exactly the 5). A stand-in for an
unlinked function (a constant retail keeps for a dropped function) can sit anywhere after the
constant before it, which moves 4 numbers per function it passes.




















## A dead clear of the base keeps `p = base + k`; dead assignments reach the allocator (wave 58, CRI MPV, agent C1)

CRI/mpv_vlc fn_803DE34C (9-16 rows since wave 45) matches; probes/CRI_mpv_vlc_w58c1a..j.py.

- **Kill the base, not p.** Wave 57 C5's rule (add propagation folds `p = base + k` into its uses
  only while neither p nor its base is redefined in between) works from the base's side too: with
  `p = work + 0x300; work = NULL;` under `#pragma opt_dead_assignments off` the dead clear is a
  definition of work between p and every use, so p stays a register of its own (retail's
  `addi r18,r29,768` and `p - 0x100 ...`). The clear survives the optimizer as `li vWork,0`, reaches
  the allocator (alloctrace --ir shows it on work's node) and is deleted there as a dead definition,
  so no code is left. opt_dead_assignments alone is enough (opt_lifetimes, opt_dead_code not
  needed). `work = p` and `work += 0x300; p = work;` are folded through (9 rows), as are copies,
  dead expression statements, local arrays, `if (1)`, offsets held in variables, equal-arm
  conditional expressions (the branch stays) and the back-end pragmas. Read retail's
  `addi rP,rBase,k` followed by `rP - k'` addressing in later blocks as such a p; when the base is
  a parameter or local that is not used again, a dead clear (or any real later assignment of it)
  is the likely original.
- **A dead assignment is an instruction until allocation.** Kept by opt_dead_assignments off, it
  takes a slot in the first scheduling pass and gives its variable interference where it lands;
  since the allocator deletes it, the block is scheduled again after allocation. On
  CRI/mpv_idct fn_803DF3A0 (register rows only) `V = 0;` after V's last use, before the first call
  or at the top moved nothing closer (39 -> 39..56 rows; probes/CRI_mpv_idct_w58c1a.py).
- **The block before a function's first call is not always the entry block.** fn_803DF3A0's code up
  to the first `bctrl` is block 1 and IS scheduled before allocation (schedtrace: pass 0, flags 0x4),
  so the wave 56 rule "the entry block is allocated in source order" does not apply there; check
  schedtrace's block list before reading an interference graph as source order.
- **Late branch removal keeps the compare.** CRI/mps fn_803D4F90: `if (n ? 1 : 1) {...} else
  { return; }` gives retail's `b; b` tail (equal arms survive the optimizer), but code generation
  evaluates the arm into a register and tests it (`li r0,1; cmpwi r0,0; beq`), which GC/2.7's back
  end never folds; `n || 1`, `(n, 1)`, `n && 0` and `if (1)` (also under opt_dead_code off) are
  folded before the blocks exist (probes/CRI_mps_w58c1a..c.py).



















## The stwbrx rule escaped by a dead carry writer; reused variables give cftcnv retail's @N (wave 58, CRI, agent C5)

CRI/sfh_info links (28/28; probes/CRI_sfh_info_W58C5.py to W58C5d.py). CRI/cftcnv's pool names
are now retail's @55/@62 with the same code (probes/CRI_cftcnv_W58C5e.py).

- **Where GC/2.7's stwbrx rule acts.** It is a peephole before register allocation: a store whose
  value is the merged rlwinm/rlwimi swap chain of ONE register that still holds the same value at
  the store becomes stwbrx. A copy is collapsed before it, so a second name or a copy of the word
  does not escape it; a chain over two registers, a store in another block, or a redefinition of
  the source register between the swap and the store does (the chain and a plain stw stay).
- **A dead carry writer is that redefinition, and it emits nothing.** `w = (s32)w >> 1;` after the
  swap and before the store (w dead afterwards) redefines the source register; srawi writes the
  carry, so dead-code removal keeps it until allocation under `#pragma opt_lifetimes off` (one web
  per variable) and `opt_dead_assignments off`; the post-allocation peephole then deletes it. It
  still counts in the interference graph: a second dead shift into a local declared first (`d =
  (s32)w >> 2;`, a different amount so CSE does not turn it into a copy) is coloured beside the
  chain's r0 and leaves the word in retail's r6. Dead srwi, add, load or copy are removed before
  the peephole; dead statements inside an inline are removed early too. The two pragmas changed no
  other function of the file. Written high byte first, `(v << 24) | ((v << 8) & 0xFF0000) |
  ((v >> 8) & 0xFF00) | (v >> 24)` merges into retail's rlwinm 8,8,15 and rlwimi order (low byte
  first gives the same four instructions in another order). This is a workaround for a
  compiler-version difference, not the original's code, and the source says so.
- **Each reused variable's later lifetime costs one @N; per-loop variables give them back.**
  fn_80408740 reused i in four loops and v in two ramps: four new lifetimes under opt_lifetimes.
  With while loops (4 back, wave 57), a counter per loop and a value per ramp, the pool is @55 and
  the 255.0f @62 as in retail and the unit's code is byte-identical; one shared ramp value gives @56,
  the ramp value as a chained assignment @55 but other code. Use: count loops AND reused variables
  between two retail-numbered constants.
- **fn_80409D20: the pool's address is numbered before the table's in every form.** The y product
  as a declared local stored at once, with opt_propagation off for the function, gives retail's float
  registers (18 rows to 11, applied). Retail colours the table's lis after the pool's lis and addi
  (it gets r5); colsim only fixes that with the table's lis numbered among the declared locals, and
  the table as a local, as globals indexed in the loop, or opt_pointer_analysis on all number the
  pool's address first. Storing y third (retail's memory order) moves the y product off f8.


















## A pointer stepped through a cast unrolls into a chain of adds; the @N count moves a function out of its file (wave 58, RenderWare display lists, agent R2)

`RenderWare/RpWorldGameCubeDisplayList` links (fn_8046DA24 420 rows -> 0), and its first function
became a unit of its own (`RenderWare/RpWorldGameCubeStripCount`, probes/RenderWare_RpWorldGameCubeDisplayList_W58R2a..o.py).

- **Retail's "one register per unrolled copy" is a pointer stepped through a cast.** GC 1.3.2
  unrolls a copy loop by 8. Stepped as `u8 *dst; ... dst += vertexSize;` the unrolled copies all
  add into one register. Stepped as `void *dst; ... dst = (u8 *)dst + vertexSize;` each copy's step
  is a lifetime of its own: opt_lifetimes names it, the copies get a register each and the
  scheduler hoists the adds into a chain (retail's r20-r29). The pointer must be a local or an
  inline's parameter; the function's own parameter keeps its first copy in place.
- **Then the registers:** one counter per loop (a counter shared by two loops makes the second a
  later lifetime, coloured first); an inline's arguments are evaluated right to left, so the
  parameter order decides which temporary is numbered first; `out + a * 3 + b * vs` gives retail's
  (a*3 + b*vs) + out where `&out[a * 3 + b * vs]` gives (b*vs + out) + a; an inline's `k = 0`
  next to a counter's zero is CSE'd into one copied zero and changes the colouring, so the path
  that needs it writes its loops itself.
- **Each such unrolled loop costs 7 @N numbers** (one per lifetime of the copies 2..8). Ten of
  them put the jump table 70 above retail's number. The file's first function, a strip counter with
  no constants of its own, costs 53; no spelling with retail's code saves 70, so it was compiled in
  another file. The rest of the gap was spelling with identical code (wave 57 C6's costs): every
  loop a `while` (-7), the inline's `else if` as an early return (-5 over its four expansions), an
  inline returning its conversion without a local (-1); a trailing `return;` costs nothing.

















## Where GC/2.7 numbers a value; RwV3d locals and common subexpressions (wave 58, RenderWare, agent R5)

RenderWare/RwMatrix (fn_8047E990, RwMatrixOptimize) and RenderWare/RwCamera (fn_804842C8, the
perspective frustum) matched on float registers alone and both files link (probes/
RenderWare_RwMatrix_W58R5.py, probes/RenderWare_RwCamera_W58R5.py; each REPL undoes one lever).

- **Retail's colouring order from the want map.** For a node retail colours c, every lower volatile
  colour (for a saved register: every volatile and every saved register handed out before it) must
  be held by a neighbour coloured earlier; list, per colour, the neighbours retail gives it (one of
  them must colour first). Single-member lists are hard edges. Low-degree nodes colour in
  descending index; a node with 32+ neighbours stays out of the first pass unless enough
  lower-numbered neighbours are pushed before it, and such deferred nodes colour first. So a busy
  value numbered low colours first, the same value numbered high can colour last.
- **The numbering bands, lowest first** (RwCamera's trace): declared locals (the first declared
  highest); later webs of reused variables; common subexpressions the optimizer finds (one number
  each, at the second occurrence, the first found highest; a store between two loads through a
  pointer stops it, so `ltm->right.x` read before and after stores to a stack struct is a back-end
  temporary, read twice before any store it is a common subexpression); fields of RwV3d locals the
  optimizer keeps in registers (the struct assigned first highest, x above y above z); back-end
  temporaries in creation order. Expanded inlines' locals are numbered in declaration order
  (RwMatrix).
- **RwCamera's levers:** the view offset computed first (the right axis' loads become common
  subexpressions numbered just below the view offset's y), the offset and the scaled axes as RwV3d
  locals (above the subexpressions), the axes doubled in place (`right.x = 2.0f * right.x`, a web
  each) and `-camera->viewOffset.x` in a declared local (written at each use it is the first
  subexpression found, numbered too high, and colours after the head).
- **@N costs measured:** an RwV3d local kept in registers 3 (one per field), a later web 1, a common
  subexpression 1, a declared local 0. RwCamera's 2.0f went from @95 to @112 (retail @110).
- **RwMatrix's levers** (R5IdentityError's comment): a single-definition variable is substituted
  into its one use, so a sum returned as one expression lands in the caller's compare after the
  tolerance load; `error = error + a + b + c` keeps retail's order where `error += a + b + c` adds
  the others first; reusing x, y, z for three axes orders the position's webs by first assignment.
















## Which parameters get a node of their own; phantom neighbours in colsim (wave 58, CRI ADX, agent C3)

CRI/adx_adpcm's two stereo decoders (fn_803C4ADC, fn_803C4D3C) stay NonMatching; the unit header and
probes/CRI_adx_adpcm_w58C3*.py have the details. Three things measured with GC/2.7 (-O4,p):

- **A parameter that is only dereferenced has no node; one that is stepped or returned does.**
  GC/2.7 reads histL/histR (loaded at the entry, stored at the exit) and the s16 k0/k1 (one hoisted
  extsh each) straight from their argument registers; src, dstL and dstR (stepped) and nsmpl
  (returned: `MR r3` is not propagated into) get `MR vN = rN` and a node coalesced into the argument
  register, which, like every coalesced node, still counts as a neighbour of all it was live with.
  Returning `nblk * 2` instead drops nsmpl's node. Local copies of a parameter, pointers walked over
  the history, `register`/const/array parameter declarations, an old-style definition and
  opt_propagation off all leave the dereferenced ones without a node.
- **Phantom neighbours test a "missing node" theory before any source is written.** Add k nodes with
  flags 4 (coalesced: never pushed, never decremented) adjacent to a chosen set and replay
  colsim.simulate (a few lines; colsim.add_neighbours does one node): two nodes with nsmpl's
  neighbours took fn_803C4ADC's wrong registers from 52 to 24, and to 7 with the locals renumbered,
  so retail's graph has about two more live-everywhere coalesced nodes than ours; inner-loop-only
  phantoms made it worse. Higher degrees would also explain the copy fn_803C4D3C loses (GC/2.7
  coalesces v1R with s2R; retail keeps `mr r31,r21`).
- **A declaration-order hill climb over real compiles beats hand orders on large graphs.** All
  pairwise swaps plus single moves of the locals, best per round, a few rounds (pprobe's
  compile_variant in one process, 8 compiles at a time): fn_803C4ADC 109 -> 94 rows, fn_803C4D3C 136
  -> 106, where wave 56/57's hand orders and shapesearch's +-3 moves had stopped. Separately, the
  CRI ADX unit builds identically with GC/1.3.2 to 2.7 (3.0 breaks its matched functions), so its
  compiler version is not a lever.















## GC/2.7 does not fold comparisons of long values; CRI's Sint32 is long; CRI/axrna links (wave 58, agent C4)

- **The rule.** GC/2.7's optimizer propagates a `long` constant into uses but does not fold a
  comparison whose operands are `long` (CRI's `Sint32`/`Uint32` are `signed long`/`unsigned long`):
  `long a = 0x80; if (a != 0x80) ...` keeps `li r0,0x80; cmpwi r0,0x80` (the branch is then
  resolved at pcode level, the compare stays), where the same code with `int` folds to nothing.
  Arithmetic on longs and conditionals with literal conditions still fold, and the constant still
  reaches a conditional's arms, so `t = 15L; p = t > -15 ? t : -15` gives
  `li t,15; li p,-15; cmpwi t,-15; ble; mr p,t` (the arm's li becomes mr by the pcode CSE), and
  with 0 the branch-free `c ? 0 : -15` select (subfc/subfe/andc). sfd_mpv's fn_803F82D4 and sftmr's
  fn_804021BC (size checks written with `s32`/`Sint32`) and sfxcnv's `long` table counters are the
  same effect. Wherever retail compares a value that is plainly a constant, try the CRI/Dolphin
  `long` types before anything else.
- **CRI/axrna fn_803CEA60.** The three expanded pan setters (fn_803CDBA0 with -15/15/0) fold the
  MIN but keep the MAX test with literal arms. fn_803CDBA0 written with `long ch, long pan`, the
  parameter left unmodified and the clamp in a `long p` (`p = MIN(pan, 15); p = MAX(p, -15);`)
  matches: the inliner puts the literal in place of the unmodified parameter, the MIN of two
  literals folds, and the MAX compares the long local (probes/CRI_axrna_W58c4d.py: four long
  spellings give 0 rows; the same with `pan` itself reassigned gives 39, every int form 34+).
  The out-of-line copy is unchanged. The file also needed CRI's spelling "Illigal parameter" in
  five strings; flipped to Matching, main.dol OK (the .bss -4, .rodata -5 and .text gaps are the
  padding and the dropped static helpers wave 57 measured).

















## Expanded inline locals are numbered by inlining depth; surviving copies coalesce (wave 58, agent C4)

- **Numbering.** The locals of expanded inline functions (and their result temporaries) are numbered
  depth by depth: all locals of the first inlining depth (inlines called from the function itself)
  sit above all locals of the second depth, and so on; inside one depth they are created in source
  order and numbered descending (the earlier expansion's local gets the higher index), and the
  function's own declared locals are below every inline local. So a value can be moved up or down
  the push order without touching declaration order: write it in the caller (one depth up) or move
  it into an inline of its own (one depth down). CRI/sfxcnv fn_803CFF44 151 -> 122 rows: the
  up-down decision written in ExecCnvByCbFunc itself (depth 1, above everything of the table check)
  and the 0x41 case's table mode as the result of an inline (depth 1, after the 0x31 case's
  up-down result, before the table checks' results at depth 2) give retail's r28/r27/r26.
- **Copies.** GC/2.7 coalesces a register copy into its source whenever the two do not interfere,
  between two virtual registers too, not only into r3/r12 (`MR v100>94 = v94`); the merged copy is
  never pushed and keeps counting as a neighbour of everything live where it is defined. A copy
  survives when its target has more than one definition reaching a use, e.g.
  `if (f() == 1) ret = 0; else ret = inl(...);` (the copy from the inline's result stays, and the
  inline's result becomes the surviving node, numbered at the deeper depth). Single-definition
  locals of call results, `(void)r`, `r = r`, `s = r`, casts, and locals for arguments are forward
  substituted by the front end or propagated by the back end and add nothing. An explicit local
  copy of a parameter inside an inline (`CftBuf *dst = dst_;`) is a separate node with its own
  register (an extra `mr`).
- **Spill costs.** The traced costs are 0 while every node is pushed by degree; once nodes are stuck
  (sfxcnv's three parameters with five or more extra never-pushed neighbours) the compiler computes
  them (hn 155, frm 71, dst 87 there) and the lowest cost/degree goes first, so a simulation that
  adds neighbours must use the costs of a traced stuck graph, not the zeros.














## An inline's returned call result as a coalesced copy; where @N moves in a C unit (wave 58, agent G3)

Game/gcaxSndVoice fn_8043C89C goes from 38 to 5 rows (77 instructions in retail's order, node and
regions in each other's registers; the unit stays 23/24; probes/Game_gcaxSndVoice_W58G3.py, graphs
read with colsim as in wave 57, scratch batches in build/t).

- **A static inline that returns a call's result keeps the result as one more coalesced copy.**
  `next = NextNode(list, node);` with `static inline GcaxListNode *NextNode(GcaxListNode **list,
  GcaxListNode *node) { return fn_8043B3DC(list, node); }` (fn_8043C10C's body) gives the same
  instructions as the direct call, but under the caller's `opt_propagation off` the inline's
  return value stays a flagged node beside the call's own result copy: a neighbour of every value
  live in the region loop's body except node (node is dead between the call's argument and
  `node = next`). That is the "one more copy" wave 57 asked for, on its no-layer shape and
  declaration order (49 pprobe rows without it).
- **What is left, read with colsim: node needs one more neighbour.** With it, 60 declaration orders
  give retail's colours exactly (for example node, layers, regions, region, table, first,
  layerCount, i, regionCount, j). Values defined between the list call and `node = next` are
  neighbours of everything but node, so the copy has to be live across node's own definition.
  Not found: a local or a written parameter in the inline (`list = (GcaxListNode **)list;`, the
  wave 54 lever) adds copies that are not node's neighbours (42-43 rows), a returned local of the
  inline 43, a null test in the inline 81 instructions, fn_8043C10C itself declared `inline` the
  same graph (but it is then not emitted, and retail has it), and the earlier list-step,
  continue/nesting, type and second-definition spellings.
- **Where the change moved the unit's @N numbers.** Measured on the whole object (objdump -t): the
  inline plus two while loops moved the first constant from @688 to retail's @689 (the inline +3,
  each `while` one less than `for`: with for loops @691) and the gap before retail's @945 from 99
  to 100 (retail 116), and nothing in between: the numbers before the first constant took the
  front-end part of the change, the later gap the kept copy. fn_8043CA7C sits in that later gap
  too (wave 57: dropping its `opt_common_subs off` gives 114), which is where most of the 16
  missing numbers are.













## Count first, then registers: returning the parameter; a conditional expression around an inline call (wave 58, RenderWare/RpDMorphGameCube, agent R1)

fn_80444E7C (the delta-morph instance callback, 686 instructions) went from 56 rows to 0 and the unit
links. probes/RenderWare_RpDMorphGameCube_W58R1.py undoes each lever below one at a time and gives its
rows and @N numbers.

- **The @N count chose the spelling before any register work.** Retail's .sdata2 numbers are @154
  @155 (positions' tables), @159-@161 (normals' tables), @394 @396 (two constants); the wave 57 source
  had @159 @160 @167-@169 @413 @415. An initialised array in an inline function is numbered when the
  definition is read, so the tables' numbers place the helpers' first statements: the tables became
  each helper's first declarations, with no if/else around them (the NULL descriptor check moved to
  the caller). Then all 17 `for` loops became `while` loops (`flags_for`: one loop back costs one) and
  SetGQR6 became a macro (as an inline function: 3 for the definition and 2 per expansion, @157/@401).
  With the count exact, only forms the count allows were left for the register search.
- **Return the parameter, not its cast copy.** With `R1Atomic *atomic = object;` at the top,
  `return object;` at the end keeps the parameter live through the whole function, and the first
  loop's counter (OR of the targets' flags) gets the one more neighbour that colsim asked for in
  wave 57; `return atomic;` there is 28 rows. The early exit can return either (0 rows both).
- **A conditional expression around an inline call numbers the result late.**
  `size = desc != NULL ? Format(desc, &gqr) : 4;` gives the positions' size a node number above the
  loop's strength-reduction temporaries, so it is pushed last and gets r17 as in retail (colsim's
  wave 57 request (b)); the same in an if/else is 21 rows. Here the two forms cost the same @N
  numbers (with an inline call in one arm, the conditional expression is no cheaper than the if/else).
- **Which value an inline returns.** The normals' helper returns the scale and writes the size through
  a pointer; returning the size and writing the scale costs an `mr` (687 instructions).
- **Declaration and statement order still decide the last rows**: `first` declared before `source`,
  and `first = 1;` before `source = ...;` in the positions' block (7 rows each the other way); the
  normals' `scale` local to its block (26 rows at function scope).
- **A local for a repeated expression costs numbers**: `const R1VertexDesc *desc = VERTEX_DESC(g);`
  gives the same code but @391/@393, 3 short of retail's count: retail spelled the macro out twice.
- **A variable an inline asm statement reads is not split into webs**: gqr, set in both quantised
  blocks and read by the macro's asm, stays one web; with a call in place of the asm it splits (one
  more number).














## GC/2.7's global optimizer in order; why unrolled pointer steps fold (wave 58, RenderWare/RpUVAnim, agent R1)

- **The driver (0x5004C0) in order**, named by the debug strings it passes to its dump routine
  (0x5BD848..): peephole forward; value numbering (0x508C50); copy propagation (0x56B690) and add
  propagation (0x56C480); when the function has loops: code motion (0x570020), strength reduction
  (0x572240; copy propagation again if it changed anything), loop transformations (0x573AB0; copy
  AND add propagation again when any loop was transformed: flag 0x5EAA48, set for every loop it
  processes); constant propagation (0x576720/0x577BE0, followed by add propagation when enabled);
  then peephole forward 2 and value numbering 2. All of them start with `push ebx`, so alloctrace's
  Tracer can break on each entry (the IR is in pcbasicblocks at 0x5EA748 throughout, and the
  colouring entry gives the function's name). Tracing every pass entry of one compile shows where
  an instruction appears or disappears.
- **The ppc counter-loop unroller runs inside the loop transformations**, so its copies always see
  one more copy and add propagation. An unrolled walker's steps (`ADDI p,p,4` in each copy) are
  folded there into the next copies' offsets and one final step, unless every step has a use that
  add propagation cannot fold (wave 57, agent C5): a copy (`MR`, kept under opt_propagation off) or
  a second reaching definition (the step on both paths of an if). Both keep the steps but cost
  instructions here: GC/2.7 did not coalesce the walker's per-copy `MR` (two declared locals, or an
  inline step function's parameter and result), and the two steps are not merged into the join.
  RpUVAnim fn_80453E24 keeps its retail steps unexplained by any source form (6 rows, every GC
  version from 1.3 to 2.7; probes/RenderWare_RpUVAnim_W58R1.py). Wave 59 matched it with a dead
  use that add propagation cannot fold (the next section).














## A dead use keeps unrolled pointer steps; the peephole that sinks steps (wave 59, RenderWare/RpUVAnim, agent R1)

`RenderWare/RpUVAnim` links (fn_80453E24 6 rows -> 0, main.dol OK). probes/RenderWare_RpUVAnim_W59R1.py
undoes each part of the committed form and gives its rows and @N labels.

- **Add propagation's rule** (0x56C480 calls the propagation framework 0x56B9B0 with the callbacks
  at 0x5D191C: candidate 0x56CC00, use test 0x56C7D0, rewrite 0x56C4C0). A candidate is an ADD or
  ADDI whose destination is a virtual register (skipped when its pcode flags hold 0x100, side effect,
  or 0x20000000, record form). It is rewritten only when EVERY use passes: a d-form load or store
  with the register as base and an immediate offset (not an update form, opcode flag 0x2000000;
  not a store of the register itself), or an ADDI of it; the summed offset fits 16 bits; and the
  source is not redefined in between (same block: a scan; another block: an availability bit). So
  one use that is a copy, an indexed access or any arithmetic or compare keeps the step.
- **A dead use that costs nothing.** `last = p;` does not work: copy propagation deletes a dead
  copy first, also under opt_dead_assignments off. A dead AND, shift, difference or compare of the
  walked address (`unused = (u32)(slots + i) & 1;`) under `#pragma opt_dead_assignments off`
  survives every optimizer pass (with the pragma on it is gone before add propagation), keeps every
  unrolled step, and the register allocator deletes it. It is coloured like any value (here r0) and
  its block is scheduled again after allocation, so check registers and order.
- **Where it goes decides the order of the steps.** The peephole run between scheduling pass 0
  and allocation (0x500DA0 -> 0x501850, ADDI case at 0x502500) sinks every `ADDI rX,rX,imm`: past
  loads off rX (adding imm to their offset) and instructions that do not touch rX, to just before
  the first one that does, the branch or the block end, and only once it has passed something
  other than an ADDI; after each move it rescans from the moved add's old predecessor. A step block
  scheduled (step p, step i, load, cmp, branch) comes out (load, cmp, step i, step p), which pass 1
  turns into retail's `lwz 12(p); addi i; addi p`; scheduled (dead use, step p, load, step i, ...),
  the dead use being urgent, it comes out (load, cmp, step p, step i): 6 rows. In the if-body the
  dead use is still a use of the previous copy's step and leaves the step block alone.
- **@N:** the statement costs no number in the indexed loop (@140 @228 @229 as retail); the same
  use on a walked pointer (`entry++`) is one short, the difference form one over.
- **Not a compiler version:** the file's other functions compile identically with GC 1.3.2 to 2.7
  (1.0-1.2.5n and 3.0a miss most of them), and every version folds the plain loop's steps.
- fn_80454294 and fn_804549DC (eight copies at `optimization_level 1`) as plain loops with the
  same dead use come to 2 rows each, but fn_80454294's loop costs nine @N numbers fewer than the
  copies (fn_8045462C's .rodata @332 -> @323, retail @334), so the copies stay
  (probes/RenderWare_RpUVAnim_W59R1b.py). The unit's two missing numbers (@332 @339 @340 against
  retail's @334 @341 @342) lie between fn_80453FB0 and fn_8045462C.
- **Reading the IR at every pass:** break at the return addresses of the optimizer driver's calls
  (0x5004C0: e.g. 0x500640 after the post-loop add propagation) and of code generation's
  (0x433E0C scheduling pass 0, 0x433E78 the peephole, 0x433EAB colouring, 0x434063 pass 1);
  restore the byte, single-step, re-arm; the IR is in pcbasicblocks (0x5EA748) as alloctrace
  reads it (immediates: s32 at operand +2). The driver's argument names the function.
  version from 1.3 to 2.7; probes/RenderWare_RpUVAnim_W58R1.py).














## A value return behind a long compare leaves a dead block with no compare; CRI/mps links (wave 59, agent C1)

CRI/mps fn_803D4F90 (4 rows since wave 47: retail's `b calls; b epilogue` after the unrolled handle
loop, the only unreachable `b` to an otherwise unreferenced label in the whole binary) matches and
the unit links (probes/CRI_mps_w59c1a..d.py, probes/CRI_sfd_mpv_w59c1x.py).

- **Where the shape was found.** A scan of the asm for code after an unconditional branch with no
  label found sfd_mpv's fn_803F82D4 (matched): `s32 a = 0x80; if (a != 0x80) return
  fn_803F1478(...);` compiles to `li r0,0x80; cmpwi r0,0x80; li r0,4; b next; bl; b epilogue` - the
  compare of a long value is not folded by the optimizer (wave 58 C4), code generation then resolves
  the branch and the then-block stays, unreachable, without its argument setup. With `return 0;` as
  the then-block the dead block is a bare `b epilogue` (its li r3 is gone).
- **In fn_803D4F90** `{ long size = sizeof(MpsHn); if (size != 0x100) { return -1; } }` between the
  loop and the calls gives retail's code exactly, and here the li and the cmpwi are dropped too
  (0 rows; `long err = 0; if (err != 0) return err;` is the same). What does not: a value-less
  `return;` in the block keeps `li; cmpwi; bne` (27-36 rows), `>` keeps the compare (4), an
  unsigned long or a literal `sizeof` folds before the blocks exist (4), and the long local declared
  at the top of the function is kept in a saved register and tested (14-17). So for a dead
  `b`/`b epilogue` pair: an always-false test of a block-local long (CRI's Sint32) holding a
  constant, with `!=`/`==`, whose block returns a value.

- **CRI/mpv_idct fn_803DF3A0 (still 39 rows): its first-pass graph can be rebuilt outside the
  compiler.** Retail's 95 instructions map onto the allocator IR by dataflow (registers replaced by
  the values they hold, operands of add/mullw/and unordered, the two tables' lis told apart by their
  symbol objects' order), which gives a complete want map whatever the instruction order (21 of 68
  values wrong now). Backward liveness over the IR (alloctrace's pre_ir) reproduces the traced
  interference graph edge for edge once BCTRL is given its r3 and r12 uses, every value used as a
  base register (addi, loads, stores, lwzx rA) an edge to r0, and instructions whose results are dead
  are dropped (their uses do not extend a live range). With that, block 1's order annealed freely
  within its dependences (colsim.simulate as the score, B2-B4 in retail's order) gets to 10 wrong at
  best, never 0: the stuck group becomes y >> 1, x >> 1 and set as retail's colours suggest, but
  ref->u/src0, x >> 1 and the table temporaries stay off. The scripts are build-local (build/t of
  wt59/C1: ig.py, rmatch.py, hyp.py, anneal.py, score.py).











## One body for a function and its expansions: an int aggregate numbers alike (wave 59, RenderWare/RwPaletteQuantize, agent R4)

RenderWare/RwPaletteQuantize links (21/21, main.dol OK; its .sdata -4 is padding). Its last blocker
was fn_8048DAC8 (a leaf's colour): fn_8048F1E4 expands it twice and calls it from its depth-limited
copy, fn_8048F5D0 expands it once, so one body has to give retail's registers in the function and
in every expansion (probes/RenderWare_RwPaletteQuantize_W59R4.py; alloctrace --ir on the three
functions, the channel nodes read off each one's lwz/stb rows).

- **Declared locals are numbered in mirror order in a function and in an expansion.** In the
  function, last-declared lowest (wave 44); in an expansion, first-declared lowest. So any value
  order fixed by declarations comes out reversed in the other context, at every nesting and scope,
  with initialisers, `register`, int or long.
- **A local aggregate of int members is split into scalars numbered by first assignment, in any
  context.** `int channel[4]` (or a struct of four ints) assigned in channel order gives the first
  assigned element the highest number in the function and in each expansion, whatever the index or
  field order; that is retail's colouring in all three functions (0 rows). An aggregate of long
  (CRI/Dolphin s32) is not split: it stays in memory (stw/lwz through the frame). Cost: one @N per
  element before the next constant.
- **What else numbers alike but fails here.** A helper inlined into the body (its locals are
  expanded-inline locals in both contexts) and a one-expression conversion inline (its results are
  numbered by creation) give the right numbers, but they sit one inlining pass deeper than the body's
  sibling call fn_8048D85C, which retail inlines in the shallow copies only: inline_depth counts
  passes, siblings are inlined at the same pass, `always_inline` does not lift the depth, and
  inline_max_size/inline_max_total_size stop a whole pass (they never let a later, smaller sibling
  through). Dead clears of the variables under opt_dead_assignments off scoped to the function
  (making the conversions second webs, numbered by the later-web rule; the expansions drop the
  clears under their caller's state) fix the integers but keep the scalarised struct's dead copies
  and reschedule the floats.










## Dead definitions never reach the interference graph; a kept get() copy (wave 59, Game/DevilDoomCtrlUnitPsychoObject, agent G2)

DevilDoomCtrlUnit_PsychoObjectControl::Tick stays at 6 rows; probes/Game_DevilDoomCtrlUnitPsychoObject_W59G2.py.

- **A dead definition adds no interference.** Kept by `opt_dead_assignments off`, a dead `li`,
  `lwz`, `lbz` or `addi` is in the first scheduling pass (it takes a slot and changes frees and
  heights, and the block is scheduled again after allocation), but alloctrace's graph gives its node
  no neighbours, and the values it reads are not kept live by it: two dead byte loads through a
  table address after that address's last use left the address's neighbours unchanged. This
  narrows wave 58 C1's "gives its variable interference where it lands": what a dead definition
  can change is the schedule and its variable's webs (a dead definition that is the variable's
  first web takes the declared node, and the real one becomes a later web, which moved other
  registers in Tick). Wave 58 C5's dead carry writer (srawi) is the exception: it survives until
  the post-allocation peephole and does count. To lengthen a live range, use a real use.
- **The copy-keeping pragmas also keep a smart pointer's get() result.** Under `opt_dead_assignments
  off` or `opt_propagation off`, `element.get()` (an inline returning the member) leaves its
  result as a copy, one more neighbour of the long-lived `this` (6 rows to 43; `&*element` and
  `operator->()` the same). Reading the member directly avoids the copy but removed one @N from
  the unit (@1514 became @1513, later numbers -1). Like wave 55 X1's reference-binding copy: check
  whether a scoped pragma's effect comes from an inline's result copy before reading its rows.









## An identity inline forks a value's definition; dead definitions add no neighbour (wave 59, Game/gcaxSndVoice, agent G3)

Game/gcaxSndVoice links (24/24, main.dol OK): fn_8043C89C goes from 5 rows to 0
(probes/Game_gcaxSndVoice_W59G3*.py; degrees, costs and registers read with tools/alloctrace.py,
the search scripts in build/t).

- **A dead definition adds no interference neighbour here.** Under `opt_dead_assignments off`
  (with and without `opt_lifetimes off`), dead `next = NULL;` / `node = NULL;` assignments in
  the region loop left every degree in alloctrace unchanged. The dead
  definitions are deleted before the interference graph is built; they only move the schedule and
  the numbering (G2 measured the same this wave). Trace one variant before spending attempts on it.
- **When every saved value is a neighbour of every other, the push order can be worked out by
  hand.** No value is under K = 29, so each pass pushes the lowest cost/degree (ties: the highest
  index), and colours go in reverse push order. With fn_8043C89C's costs (2 for the counts, the
  arrays, list, data and first; 3 for node, bank and layer; 4 for key, j, i, region and the two
  offsets; 9 for table) retail's colours need node at exactly 30, layer at 31 or less, the region
  offset at 32 or less and the table and region at 32 or more. Wave 58's shape had node at 29.
- **The fork: `next = fn_8043B3DC(list, node); node = SameNode(next);`** with
  `static inline GcaxListNode *SameNode(GcaxListNode *n) { return n; }`. Under `opt_propagation
  off` the inline's result stays a copy (`MR v55 = v39; MR node = v55`). Node is then defined from
  that copy while next stays live for the item test, so next becomes node's neighbour (node 30)
  and no other degree changes. Wave 58's NextNode inline (one more kept copy of the call's result,
  a neighbour of all but node) together with SameNode gives node 30 but every other value 33 (34
  rows). The direct call plus SameNode gives 0. The same fork spelt
  `node = (next = ..., next);` stores next on the stack (78 instructions, r1 then a neighbour of
  everything), and `next != NULL ? next : NULL` (or `next ? next : NULL`) adds a branch (81-82). A
  value that needs exactly one more neighbour, which is a variable live across its definition,
  can get it this way: define it through an identity inline of that variable. This is a steering
  form, not the original's code; the source comment says so.
- **@N:** the fork costs no number. The unit is the same as in wave 58: @689-692 and @730-734 as in
  retail, then @814-827/@830 for retail's @813-826/@829 (+1), and @930-936, @990, @1022-1023 and
  the .rodata @1072 for retail's @945-951, @1005, @1037-1038 and @1087 (-15). These are local
  labels, so main.dol is OK as it is.








## A parameter stored back into itself gets a node; a copy that dies as a move to itself (wave 59, CRI ADX, agent C3)

CRI/adx_adpcm's stereo decoders stay NonMatching (fn_803C4ADC 94 -> 28 rows, fn_803C4D3C 106 -> 60);
the unit header and probes/CRI_adx_adpcm_w59C3*.py have the details. Measured with GC/2.7 (-O4,p):

- **Wave 58's "two missing live-everywhere nodes" were the two history pointers.** A pointer
  parameter that is only dereferenced is read straight from its argument register (wave 58). Copy it
  at the entry and store the copy back once per loop round (`s16 *hL = histL; ... histL = hL;`): the
  later uses of histL are then reached by two definitions, so the parameter gets `MR vN = r6`, the
  copy and the store coalesce into r6 at no code cost, and the coalesced nodes count as neighbours of
  everything live in the function, as src, nsmpl, dstL and dstR already did. In fn_803C4ADC that
  alone took the s16 k0/k1 back to retail's r9/r10 (they had been pushed into saved registers).
  Where the store-back stands moves the rows (before the block's source step: 28; after it: 30; in
  the inner loop: worse). The source is not plausible, so it is marked as not the original's.
  Dead assignments to the pointers (`histL = 0;` after the last use, under opt_dead_assignments off)
  did not do this: 107+ rows from the same base.
- **A table read through a declared pointer moves its address only partly.** `const s32 *tbl =
  lbl_80515A00;` (single definition) is substituted, and the hoisted address stays a back-end
  temporary, numbered above every local: pushed last in its pass, it is coloured first (r31, or a
  volatile when one is free), where retail colours it after the block-loop locals in both decoders.
  It did stop the address taking k0's r9. A second identical definition (entry and block top) is
  folded into the same address temporary; an inline's result, opt_propagation off and a coalescing
  save/restore of the pointer itself are all worse. A third live-everywhere phantom in colsim makes
  fn_803C4ADC worse, so the remaining question is order, not degree.
- **A copy whose two values get one colour is deleted after allocation.** fn_803C4D3C's
  `s2R = v1R` survives coalescing (`MR v58 = v45` is in the IR) but the colourer gives v1R the
  register s2R already has (lowest free: every other saved register was a neighbour's), so the move
  to itself goes and the function is one instruction short. The same source keeps the copy under
  other declaration orders: a hill climb restricted to retail's instruction count (score + 5000
  when the count differs) reached 60 rows, the free climb 47 with the copy gone; the unit keeps the
  188-instruction order, which autowant can align (4 wrong locals, all from the table address's
  order, as in fn_803C4ADC). Written where retail has it (after the first mix, s1R's prediction
  reading s2R), every declaration order gives 187.







## Copy propagation keeps a named GPR local but not a float one; where a helper's @N names go (wave 59, Game/EffectShimmerRW3, agent G4)

EffectShimmerRW3::Draw 170 -> 152 rows, every saved GPR now retail's
(probes/Game_EffectShimmerRW3_W59G4.py).

- **The back end's copy propagation, read in mwcceppc.exe (GC/2.7).** 0x56B690 runs
  propagateinstructions (0x56B9B0) with the copy config 0x5D18D0 (collect 0x56B970, check 0x56B7B0,
  apply 0x56B6C0) for ONE round per call; the driver (0x5004C0) calls it from 15 places, most behind
  the "changed" flag of the pass before, and once more when the previous call propagated nothing.
  So a copy whose only use is another copy waits for the next call. Candidates are moves (pcode
  flag 0x10) into a virtual register; moves flagged 0x100 (set, with 0x10 cleared, by the inline
  assembler) or 0x20000000 (record form) are skipped. The apply step never propagates a GPR copy
  (class 4) into the named locals' registers (32..[0x5EF1EC]), so `int x = call();` keeps x's node;
  it has no such guard for floats. `f = call();` is emitted as `FMR t=f1; FMR f=t`, and f is
  replaced by t (a back-end temporary, numbered after everything else and so coloured first among
  the saved floats) unless one of f's uses refuses: a use that is itself a move (f passed as an
  argument as is, or returned), or a use reached by another definition of f or by a path without
  the copy. Consistent with it: MotionQuat fn_80420724 keeps `omega = std::acos(cosom)`, passed as
  is to std::sin, in f20, its lowest saved float. Draw's `distance = fn_8000FEE4(...)` is read
  only by fmadds, fmuls, fcmpo and fdivs, yet retail keeps it in its declared slot (f22, between
  limit and freq); no form found does that without an instruction (dead operations on distance
  under opt_dead_assignments off: 915 instructions; an inline returning the call, with or without
  a local, under opt_propagation off: still merged).
- **A static inline's names are numbered where it is defined.** The one-line raster helper defined
  at the top of the file moved every @N group of the unit 3 toward retail (ours minus retail:
  @195 -28 -> -25, @879 -26 -> -23, @939 -31 -> -28; Draw's own gaps unchanged); defined just above
  Draw (the last definition) it gave the same instructions but moved only the numbers from @540 on.
  When a unit is short of names ahead of its first constant, a needed helper belongs at the top.
- **opt_dead_assignments off on Draw** gives 141 rows but 3 more names in Draw's own parse gap,
  whose count is already retail's: not applied.






## Named registers in asm statements; a void * parameter's typed copy; separate statics for alias analysis (wave 59, CRI/cftcnv, agent C5)

CRI/cftcnv goes from 2/8 to 6/8 (fn_80408740, fn_80408BB8, fn_80408F2C, fn_80409D20 match; the
unit's @N count is unchanged; probes/CRI_cftcnv_W59C5*.py).

- **A parameter passed as void * and copied into a typed local reorders the first block.** The three
  alpha-table builders take the table as `void *p` (SFX's callback type) and start with
  `CftEnt *tbl = p;`. Pass 0 schedules the copy (an MR, class 0) late and the allocator coalesces it
  away, so the addi that set up the Cb/Cr pointers from it become ready after the hoisted float
  loads, as retail has them; a typed parameter puts the addi first. The first code block (after the
  empty entry block) IS scheduled in pass 0, with the opcode-class rule, and merged into the entry
  block for pass 1 (the wave 50 claim in cftcnv's header that it is scheduled once, after
  allocation, was wrong).
- **Separate statics are separate objects to alias analysis; members of one struct are not.**
  fn_80409D20 stores y third although it computes it first: with the GQR word and the five tables as
  separate statics the scheduler sinks the y store behind the two Cb stores (0 rows); as members of
  one struct the five stores stay in source order (11 rows, also through a pointer to the struct and
  under opt_pointer_analysis). GC/2.7 pools the statics into one .bss block in the order of their
  first use in the code (unreferenced ones follow in reverse declaration order), and
  `__attribute__((aligned(32)))` is accepted in C and gives the padding before an aligned table.
- **Every register an asm statement names is taken out of the allocator for the whole function.**
  alloctrace shows K = 29 minus the named GPRs (K = 16 in fn_8040977C, whose GQR save named r0, r3,
  r5 and r6 besides the nine of the block body); the variables that no longer fit were spilled
  (ystr and ystr2 in stack slots). The save as C around asm mfspr/mtspr on register variables
  (`asm { mfspr g, GQR4 }  *c = g;  asm { li q, 4; oris q, q, 4; mtspr GQR4, q }`, and
  `g2 = *c; asm { mtspr GQR4, g2 }`) gives retail's sequence, c spilled to 0x10 and reloaded before
  each use, and retail's frame (fn_8040977C 68 to 72%, fn_804091B4 68 to 78%).
- **Asm-statement instructions are ordinary IR.** They are scheduled together with the C code
  around them and coloured, spilled and rematerialised like it: an asm `li zero, 0` is
  rematerialised at each use exactly as C's `zero = 0;`, and an asm `lis` on a register variable is
  rematerialised and the lis is lost (invalid code: check the relocations of any such variant).
  The opt_ pragmas change nothing in a function with asm statements.
- **Retail's registers in these two functions read as one colouring.** With the block body's
  registers written as variables too (K = 29), retail's assignment is the allocator's: volatile
  registers from r0 and r3 upward, then r31 downward, in declaration order, and one order of the 27
  variables reproduces r15..r28 (W59C5s). Two things keep it from matching: zero = 0 is a single li
  (rematerialisable, spill cost 15) and is spilled first where retail spills the cpw * 4 and
  skip * 64 steps (no form of zero's definition changed that), and retail derives the table
  pointers from the reloaded c (one object), which fn_80409D20's store order rules out. That form
  scores lower than the named-register body, so it is recorded, not applied.







## Locals that place common subexpressions; dead assignments reach the numbering; an inline the unit never defined (wave 60, Game/SonicteamMatrix, agent G1)

Game/SonicteamMatrix links (fn_8040BCD4 35 rows -> 0, main.dol OK; probes/Game_SonicteamMatrix_W60G1.py,
the header's wave 60 note). Wave 59 had named the three numbering changes retail's float registers
need (colsim over the traced graph labelled by value); each candidate spelling was then compiled and
traced in one process (about 0.1 s per variant) and scored by the values whose register differs.

- **A float local copied from a reused load places that load's common subexpression.** The optimizer
  finds a common subexpression at its second occurrence; `float a00 = M(c, 0, 0);` after the
  determinant (which read the same entry through c) is that occurrence, so the temporary is created
  there even though a00 itself is then copy-propagated away. Declaring a00, a01, a02 in that order
  created the three row-0 temporaries before any product the results share, which numbered them
  m02 < m01 < m00 above the products as retail needs; any other order of the three declarations
  gives 17-28 rows. This part needs no pragma.
- **Dead assignments kept by `opt_dead_assignments off` do reach the optimizer's numbering** (they
  still never reach the interference graph, as G2 and G3 measured in wave 59): dead reads
  `u = M(c, 0, 0); u = M(c, 0, 1); u = M(c, 0, 2);` number row 0 exactly like the locals (0 rows, but
  69 @N numbers against retail's 68). Without the pragma they are deleted first (no change).
- **An assignment inside an argument gives the value a declared local's node.** `(r03 = inv * ...)`
  passed to the inline setter, r03 declared last and never read again: under `opt_dead_assignments
  off` the dead definition of r03 is kept, the parameter becomes a copy of it and the value is
  coloured as the lowest-numbered local; without the pragma the definition goes and the value stays in
  the inline's parameter. `(r03 = ..., r03)` changed the code; r03 computed before the call changed
  which other arguments were forwarded.
- **The same pragma kept three arguments in variables of their own** (r00, r01, r20, numbered next to
  the declared locals; r00 had been forwarded to its store), which wave 59's model also needed.
- **The @N count can show that a unit did not define an inline it calls out of line.** The unit's
  inline `UnkMatrix_80325384::operator=` came out as a weak copy (dropped at link, the copy that
  survives is Game/DevilDoomCtrlUnitBit's) and took five numbers after fn_8040B6F8; declared only,
  every later exception-record name moved to one below retail's (the -1 comes from before
  fn_8040B6F8) and .text, extab and extabindex took retail's sizes. When a unit's names run ahead
  of retail's by a weak function's cost, try declaring the function instead of defining it.





## A float local kept at its declared node by a copy in both arms; a common subexpression numbers a local's value high (wave 60, Game/EffectShimmerRW3, agent G4)

EffectShimmerRW3::Draw 152 -> 115 rows (probes/Game_EffectShimmerRW3_W60G4a-d.py; 109 with a form
not applied for its @N cost), then 115 -> 98 rows and back to retail's 914 instructions in a second
round (W60G4e; the unit's data 196 -> 436 of 924 bytes, Draw's jump table no longer shifted).

- **Keeping a float local's node without code.** `distance = call(...)` loses distance to the
  call-result copy (wave 59, agent G4). Writing the call into a local of its own and copying it
  into distance in BOTH arms of the following if/else (`root = call(...); if (c) { ...; distance =
  root; } else { distance = root; ... }`) keeps distance's declared node (retail's f22, between
  limit and freq): the copy is reached by two definitions, so it is not propagated, and root
  gets the same colour, so both copies are deleted as moves to themselves (914 instructions). A
  self-copy `distance = distance;` in both arms keeps a node too, but a later web of it (153 rows);
  the copy in one arm only, after the if, an identity inline or the root passed to std::sin as is
  change nothing (152).
- **A second occurrence makes a local's value a front-end common subexpression.** With `uRange =
  u[1] - u[0];` and one more `(u[1] - u[0])` written in place (the quad loop), the value is a
  common-subexpression temporary defined at uRange's statement and numbered with the front end's
  CSE temporaries (above the declared locals and their later webs): retail's f31 instead of f29.
  Each in-place occurrence costs @N names (2 for one occurrence, inside the function's own gaps),
  so in a function whose count is already retail's it is a lead, not a fix.
- **Declaration order inside a loop body.** C-style declarations at the head of the innermost
  loop body (`float py; float fx; ...` before the first statement) order the case's float locals
  like function-scope ones (earlier declared, higher index); the order a colsim hill-climb asked
  for gave 24 rows at once. A changed colour can leave a move that is otherwise deleted: here
  `amplitude = 0.0f` after `t < 0.0f` (the constant is shared) keeps `fmr f2,f0` when the
  constant and amplitude get different registers (915 instructions); it is not code, it goes when
  the colours agree.
- **Operand order of a product.** `w = m_waveX[i] * scale;` and `w = scale * m_waveX[i];` both give
  `fmuls f0,f26,f0`; `w = m_waveX[i]; w *= scale;` gives retail's `fmuls f0,f0,f26`.
- **An inline's result as a numbering lever costs copies here.** uEnd/vEnd through one- and
  two-level identity-arithmetic inlines land above the loads' band as the wave-58 depth rule says,
  but the results stay copies (916 instructions, 200 rows).
- **Section gaps proved with a flip.** With the unit flipped to Matching and a 914-instruction Draw,
  main.dol has retail's section layout and differs in 124 words, all inside Draw: the unit's .data
  -4 is the next object's alignment padding and .rodata +4 the weak head the linker drops.
- **A constant shared by a compare and an assignment lands in the variable when the assignment
  comes first.** `else if (t < 0.0f) { amplitude = 0.0f; ... }` loads 0.0f for the compare into a
  register of its own and the assignment is a copy into a variable with several definitions (not
  coalesced: an `fmr` whenever the two are coloured apart). `else { amplitude = 0.0f; if (t < 0.0f)
  { ... } else { amplitude = ...; } }` loads the constant straight into amplitude and the compare
  reads it there (retail's `lfs f2; fcmpo f0,f2`), with the same instructions otherwise. An
  initialiser, a named const zero and amplitude declared at the case head or the top did not.
- **A one-case variable cannot be numbered above a shared variable's later web.** Declared at
  function scope, a variable only case 1 uses is numbered among the declared locals by declaration
  order (offset v47 between count's and i's first webs), while the case-1 webs of the variables
  both cases share (row, col, i, count, vertex) are numbered above every declared local (v51-v55).
- **A single-definition local is materialised at its first use.** `int offset = column + count *
  (row + i);` written before `vertex = ...` has its arithmetic created (and numbered) at the first
  `m_points[offset]`, after the vertex index's temporaries; a dead initialiser (`int offset = 0;`
  at the top) does not stop that. Two statements (`offset = count * (row + i); offset += column;`)
  keep it at its statement, but the front end then puts the destination's operand first (`add
  rD,offset,column`, also for `offset = column + offset`), where the single expression adds the
  column first.
- **Address temporaries are numbered in creation order.** The set-up's `lis` for lbl_805F15B4 (the
  near plane) and for the 1.0f constant (1/z) swap registers with the two statements swapped
  (`scale = 1.0f / position.z;` first), the instructions staying in retail's order.
- **A one-line inline's names in the caller depend on its arguments.** Defined at the top, each
  helper puts 3 names before the first constant (where this file is short of retail's); expanded
  in Draw, Span(u[0], u[1]) added 4 more inside Draw, RangeOf(u) and GridOffset(column, count, row
  + i) 1 each, ManagerRaster none. uRange as Span's copied result gives every saved float retail's
  register (92 rows), so the right number for uRange is a result numbered above the front end's
  common subexpressions; the cost in Draw's names keeps it out.
- **Forwarding goes by definition, not by variable.** Case 1's grid offset written into the
  function-scope `index` (which the quad loop and case 0 also assign) gives the same code and
  numbering as a one-definition block local: the assignment is forwarded to its first use and no
  later web is made. So X2's later-web lever (wave 60) applies only to assignments that are kept;
  in Draw those are the loop counters, count and vertex in case 1 and px, and colsim finds no
  order of them that changes the open rows.



## optimizewithasm off; the peephole forwards only inside one block, asm statements included (wave 60, CRI/cftcnv, agent C5)

CRI/cftcnv stays at 6/8 (fn_804091B4 211 to 133 rows, fn_8040977C 212 to 166; .text gap -56 to
-32; @N unchanged; probes/CRI_cftcnv_W60C5*.py).

- **`#pragma optimizewithasm off` keeps asm statements as written.** They are no longer scheduled
  with the C code around them and their dead instructions stay; the C code is still scheduled,
  and the peephole still applies. Both GQR converters gain 79 and 46 rows with it round each
  function: the original compiled its hand-scheduled block this way. The opt_ pragmas, scheduling
  and optimisation-level pragmas change nothing more on top of it (W60C5b; `optimization_level 0`
  runs out of registers).
- **The peephole's srwi/extrwi/clrlwi + slwi forwarding (and the lis + addi fold into a load or
  store displacement) is one switch, `#pragma peephole`, sampled at the function's end.** It
  forwards pairs inside asm statements too, on named registers and register variables alike,
  under optimizewithasm on or off, in every GC compiler from 1.3.2 to 3.0a5.2; neither an asm
  label nor a second asm statement between the two stops it. It does NOT forward across a basic
  block boundary: a loop between the shift and its use keeps both. Loop-invariant code motion
  puts a hoisted expression in the loop's preheader, a block of its own at that point, so a step
  computed inside a loop from a value computed before it keeps its two shifts (retail's
  `srwi r8, r16, 2` ... `slwi r26, r8, 2`), while the same assignment before the loop becomes
  clrrwi. Where retail keeps such a pair outside any loop body, look for the assignment inside the
  loop before switching the peephole off for the function (which also unfolds every global
  access to lis, addi, op 0).
- **`opword` hides an instruction from the peephole** (and from the allocator: only on named
  registers). fn_8040977C keeps two forwardable pairs in its asm body while it needs the peephole
  on for `lis r5, @62@ha; lfs f21, @62@l(r5)` (CW's inline assembler cannot name a pooled
  literal: `@62` is an asm label, `255.0f@ha` a syntax error, `lfs f1, 255.0f` one ADDR16
  instruction); opword for the two slwi gives 2 rows. Not applied.
- **fn_804091B4 reads as r0 named in the asm statements.** Retail uses r0 only for the GQR word,
  zero and the GQR reload; naming r0 there (K = 28) and the block's other registers as variables,
  with arg->f00 loaded into a local that out0 and out1 are taken from (that gives retail's
  `mr r3, r17`: the local stays live after out0's copy and interferes with it), reproduces the
  prologue except y, which retail spills and GC/2.7 keeps in a callee-saved register (a volatile
  y gives retail's loads and stores of y). With ystr/ystr2 in the row loop the cpw * 2 step is
  reloaded once for both row pointers as in retail; retail still adds it as the first operand,
  which no spelling tried gives (v + cpw, cpw + v, &v[cpw], integer and byte-pointer forms all
  compile alike). The form scores 194 to 216 rows against the named-register source's 133:
  recorded in W60C5g, not applied.




## Later lifetimes are numbered by variable, initialised variables on top, and a dead initialiser counts (wave 60, Game/MotionPlayWork, agent X2)

Game/MotionPlayWork fn_804165D8 matched (202 rows to 0, register-blind identical before; the unit
links, main.dol OK) by numbering its locals as retail did: declaration order plus six dead
initialisers (probes/Game_MotionPlayWork_W60X2a.py). That form was the first match and is the proof
of the rule below. The integration branch keeps agent X1's form instead (871e0cd7): the same
instructions and all 177 @ names, no dead initialisers; it gets the same numbering from the blend
and count reads in place, doIt as the do pass's flag, kind/next in the second pass, swapped
first-search counters, and count reloaded for n2 alone while the loop reads work->m_layerCount
(that reload is count's second lifetime and gives back the number kind removed). Both apply the
same rule. tools/lifenum.py models it for any GC/2.7 function.

- **How GC/2.7 numbers a function's named locals.** Above the parameters come two bands, then the
  ones known before (common subexpressions, expanded inline locals, back-end temporaries), which
  none of this moves:
  1. *First lifetimes.* The first web of every declared local that is used, in reverse declaration
     order (the last declared gets the lowest index). An unused local gets no node. A first web
     that is dead or has no instruction left still takes its index (count's first web, v46, has no
     instruction and no neighbour). The first web is the first LIVE assignment: a dead initialiser
     does not create one.
  2. *Later lifetimes, grouped by variable.* All later webs of one variable are numbered together,
     in source order inside the group. The groups of variables declared WITHOUT an initialiser come
     first, ordered by the variable's first assignment in source order: the variable assigned last
     is lowest. Traced (the E_O1 variant), lowest first: next, prev, found, pos, layer, index, j,
     i, n2, count, whose first definitions are in blocks 149, 148, 46, 38, 21, 20, 8 and 7 (i, n2
     and count all in block 7, in reverse source order). Above every one of them come the groups
     of variables declared WITH an initialiser, in reverse declaration order (the last declared
     lowest), wherever their assignments are.
  3. *A dead initialiser counts.* `int found = 0;` with found assigned again before any read gives
     the same instructions (the store is deleted before allocation) and the same @N count, but it
     moves found's group from third lowest to the very top. Its first web stays the first live
     assignment, in the declared band. So a dead initialiser is a free switch that moves one
     variable's later lifetimes above all the uninitialised ones, and declaration order then
     orders the initialised groups. In the match, flags, count, found, blend, n2 and j get one;
     with type's live `= 3` the top groups, lowest first, are type, j, n2, blend, found, count,
     flags (reverse declaration order), below them next, prev, pos, layer, index, i.
- **What the model had to capture to reproduce the traced graphs exactly.**
  - The bands are slots, not the nodes the IR shows. The 17 used locals hold v36..v52 even where a
    first web has no instruction, and the later band v53..v85 includes webs with no neighbours
    (four of j's loop webs, v70, v74, v75, v78). A new declaration or a new initialiser permutes
    the numbers within each band; band sizes and everything above them stay fixed.
  - The order of the groups without an initialiser is read from the trace (it comes from the
    first assignments, which no declaration changes); only the initialised groups are re-sorted.
  - Scoring: colsim.simulate on the one traced graph with the permutation applied, against
    retail's register for each node (the allocator's IR aligned with our object on mnemonic plus
    coloured registers, retail read at the same rows: 201 nodes here).
- **How it was verified.** The model's predictions equalled fresh compiles each time: 44 values in
  other registers for the E_O1 declaration, 35 with `found = 0`, and 6 for the configuration the
  search proposed (C3: declarations reused, pos, flags, blend, prev, layer, count, found, n2, next,
  i, doIt, j, free, index, type; initialisers count, found, j, n2), each measured as predicted.
  tools/lifenum.py repeats the check on every trace it compiles: 37 of 37 on the matched source,
  38 of 38 on a copy with the declarations scrambled and the six initialisers removed.
- **How the order was found.** Simulated annealing over the declaration order and the set of dead
  initialisers (a small penalty per initialiser), scored by the model: 44 -> 6 values. The last six
  were out of reach of any renumbering of the existing variables, which per-node range sweeps
  (every node moved alone to every fractional index, reading where it gets retail's register) and
  two-node sweeps showed: found's do-pass web and its second-pass web need positions on opposite
  sides of other groups, so the second pass's flag became a local of its own (seen, a first
  lifetime in the declared band); flags needed an index of at least 59.5 and the second pass's
  blend 80.5..81.5, which dead initialisers on flags and blend give; the first pass's blend and
  flags stay variables. Then 0 values off. lifenum's search, started from the scrambled copy, finds
  the same six initialisers (0 values off, --verify 0 rows) in about two minutes.
- **Copied zeros, refined.** The wave 57 note above (agent C4) puts the condition on the earlier
  li's register. Here `for (j = 0, other = 0; ...)` with other a first web kept two li although j's
  zero is a later web (a compiler temporary); with found's later web in other's place
  (`for (j = 0, found = 0; ...)`) found's zero became `mr` of j's li. So the repeated li's own
  register must be a compiler temporary as well (a later web or an inline local); a declared
  local's first web always keeps its own li.
- **Pass 0's tie between two li.** When neither is more urgent, the li whose value an mr copies
  goes first (it frees the mr). This is why the match clears reused by a statement after the
  declarations (doIt's li first) and zeroes found in the loops' init (`for (j = 0, found = 0;`),
  and why the second pass needs seen: with found there, found's zero became the copy's source and
  was scheduled first.
- **Where @N moves, by phase.** An if/else costs one name at parse time and shifts every number
  from @3130 on, before this function's own; a later web, a common subexpression or a hoisted
  invariant costs one at optimisation time and shifts from @3559 on, after it; a first web, a dead
  definition, a dead initialiser and the declaration order cost none. seen (a first web in place of
  found's later web) dropped one name; reading the first reusable search's bound as
  work->m_layerCount instead of count added it back with the same code.
- **tools/lifenum.py.** `python tools/lifenum.py -u Game/Unit -s NAME [--sym SYMBOL] [--anchor
  TEXT] [--at TEXT] [--src FILE] [--order a,b,..] [--init x,y,..] [--search ITERS] [--verify]`.
  It traces the function, finds each declared local's lifetimes by compiling it declared first
  (with a dead `= 0` when that leaves the code as it is) and declared last, checks that the model
  reproduces every one of those traces, then predicts a given declaration (--order, --init) or
  anneals declaration orders and dead initialisers for retail's registers, and prints the
  declaration block; --verify compiles it. --at picks an inner block's declarations.
- **DevilDoomCtrlUnit_PsychoObjectControl::Tick (report only).** lifenum on Tick's block (`-s Tick
  --sym Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf --anchor
  "int DevilDoomCtrlUnit_PsychoObjectControl::Tick(" --at "int first;"`): 15 of 15 traces
  predicted; first, first2, first3, count, left, row and total each have one lifetime (no later
  band; list's address is taken), and the only two values off retail are first (v47: r28, retail
  r29) and the group-1 table address (v91, a back-end temporary: r29, retail r28). Every
  declaration order and dead initialiser leaves those two (search best: 2). By the rule a declared
  local's lifetimes always sit below the back-end temporaries, so this lever cannot put first
  above v91; the fix has to come from the address side, as wave 56-59's notes say.




## The scheduler's gekko model, an exact pass-0 simulator, and the numbering bands (wave 60, CRI/mpv_idct, agent C1)

fn_803DF3A0 matches (39 rows to 0) and CRI/mpv_idct links (11/11). The scheduler work is now
tools/schedsim.py; tools/schedtrace.py's docstring is corrected. Probes:
probes/CRI_mpv_idct_W60C1c.py.

- **GC/2.7 schedules -proc gekko with MachineInfo 0x5D5B68, not the 750 table.**
  scheduleinstructions 0x507B90 switches on the -proc byte at 0x5EF096: 4 (gekko, as this project
  compiles) selects 0x5D5B68; 0x5D3988 (the 750 model that schedtrace's docstring named) is
  selected by 2 and the default case (others: 0xA 0x5D1C60, 7 or a set byte at 0x5EF0A4 0x5D2C88,
  5 0x5D44B0, 3/6 0x5D5040, 1 0x5D6690, 9 0x5D71B8). Read at run time through
  *(MachineInfo **)0x5E1858, every block of every function traced uses 0x5D5B68. The 750's
  opcode table (0x5D39B0, same layout, other units and latencies) put into the simulator below
  changes the DAG and the order in four of fn_803DF3A0's five blocks; gekko's reproduces all.
  schedtrace itself was never wrong in its output: it replays the compiler's own can_issue answers,
  it does not model the machine.
- **The gekko model.** Issue width 2; +4 = 1 (anti and output edges of classes 1-4 carry no
  latency); +8 = 0 (no extra latency into the branch). Opcode table at 0x5D5B90, 6 bytes per
  opcode: unit, latency, first-stage cycles, second- and third-stage cycles, serialise (mtctr, mtlr,
  sync). Latency is the table byte, +2 for a pcode with flag 0x20000000 (without 1 or 8), and
  lmw/stmw add operand count - 2. can_issue 0x57B180: refused while the six-entry completion ring is
  full; a simple integer op (unit 2) goes to IU1 or IU2, refused when both are busy, and with one
  busy refused if it names a GPR that is the busy instruction's first operand (when a GPR def) or
  that of the instruction an IU completed in the last clock advance; mullw/divw (unit 1) need IU1
  itself; one load or store per cycle (unit 3, then stage 4), and no store while stage 4 holds a
  store; FPU ops go 5 -> 6 -> 7. advance_clock 0x57AD60 counts busy cycles down, retires up to two
  finished instructions from the ring in order and completes slots in the order 1, 4, 7, 8, 0, 2.
- **The simulator (tools/schedsim.py).** It compiles the unit once under schedtrace's tracer and
  reads, per block and pass, the pcode list in the order it reached the scheduler (opcode, flags,
  operands with register class and use/def bits), the compiler's DAG and picks, the flag at
  0x5EA638, the model pointer, the model's opcode table and the opcode-class bytes (0x5C0FA8
  + 18 * opcode + 9) from the compiler's memory, and the final order at the end of pass 1. From the
  pcodes alone it rebuilds the DAG (def -> use at the def's latency; anti/output at 0 for
  GPR/FPR/CR; r2, r13 and operands neither used nor defined ignored; an operand both used and
  defined, a call's r3, counts as a def only; load/store edges where the compiler found an alias,
  which is the one thing taken from the traced edges; side effects chained; barriers both ways;
  every successor-less node -> the branch), then heights, critical path and ALAP, and list-schedules
  cycle by cycle with the model above: per issue slot it walks the ready nodes in input order and
  lets a later one replace the best only when strictly better by the first rule that differs:
  urgent (ALAP <= cycle), frees more successors, greater height, smaller opcode class (pass 0 only:
  0 mr, 1 stores/compares/mtctr, 2 arithmetic/shifts/rotates, 3 loads, 4 li/lis); else the earlier
  input stays. For each placement it prints the rule it won by against every other ready node and
  the nodes the model refused with the reason, then the block's final rows next to retail's (from
  build/GUPE8P/asm, aligned by mnemonic). What-ifs: --move "A<B", --order, and --all-orders
  (every input order that keeps the compiler's edges forward, i.e. every statement order with the
  same meaning, and the distinct schedules they give).
- **Verification.** DAG (every edge, latency, height, ALAP, predecessor count) and order are equal
  to the compiler's in every block of both passes for fn_803DF3A0 (the matched source and ten probe
  variants), CRI/sfd_mpv fn_803F770C (92 blocks, two sources) and CRI/sfd_time fn_803FC728
  (21 blocks, with lfs/fsubs/fmuls/fdivs). With it fn_803DF3A0's n1 shape of wave 59 (tables
  indexed by hy and hc before the & set) was seen to schedule block 1 in retail's order already,
  so only the numbering of the values was left.
- **Five source changes renumber the values, by moving them between bands.** GC/2.7 numbers the
  virtual registers in bands: the parameters; the declared locals' first lifetimes in REVERSE
  declaration order (an inner-block local counts as the last declared); later lifetimes; the
  common subexpressions, in the order found (set << 4, the [set] row of both tables, first); and
  the back-end temporaries in the order code generation creates them. The numbers decide the
  allocator's order among equals, so a value's band and place decide its register.
  1. `c8 = col << 3;` (named as in fn_803DF8FC): the shift was a back-end temporary of the
     pos->offC statement; as a declared local it is numbered in the declared band at c8's place.
  2. `pY = pos->offY;`: the reload of pos->offY inside offY = pos->offY + offY was a temporary;
     as a local it moves to the declared band.
  3. `cx >> 1` inline in offC (no local t): the reverse; t was a declared local, inline the shift
     is a temporary created when offC is generated, which is after the luma table index.
  4. `y / 2` written twice (in offC and in the chroma table row) instead of a local cy: two
     equal expressions make a common subexpression, numbered in the CSE band right after
     set << 4. (Writing funcC's index as `cx & 1` next to `hc = cx & 1` makes cx & 1 a CSE too,
     2 rows; indexing by hc does not.)
  5. The luma table read (funcY) before `cx = x / 2`: its index temporaries are created, so
     numbered, before x / 2's.
  Plus the declaration order shown in src/CRI/mpv_idct.c, which orders the declared band.
- **sfd_mpv's head block: why `li code` lands after `mr r4` (C2's question; sfd_mpv not
  changed).** Run on int's sfd_mpv.c and on a copy with `code = 0;` after the `si.c1.len == 0`
  check (both in build/t/sfd). With code = 0 ahead of the check, its li is in the check block
  (lwz c1.len is urgent at cycle 0, the li is the only other ready node): retail has no li there,
  the 2 rows. With code = 0 after the check, the head block reaches pass 0 as #0 li code, #1 lwz r3
  (c1.data), #2 mr r4 (the check's c1.len load, r102), #3 li r5 0xCE, #4 bl fn_803D7038. Only the
  lwz has latency 2 into the call, so it alone has height 2 and ALAP 0: it is urgent at cycle 0.
  For the second slot of cycle 0 li code, mr r4 and li r5 tie on urgency (ALAP 1), on successors
  freed (none: the bl waits for all four, since every successor-less node gets an edge to the
  branch) and on height (1); the pass-0 opcode-class rule then takes mr (class 0) over li
  (class 4). Cycle 1 places the two li's in input order. The model refuses nothing (the lwz is in
  the load/store unit, both IUs are free). --all-orders: the 24 statement orders give two
  schedules, lwz r3, mr r4, then the two li's in either order; none puts li code before mr r4.
  So r102 always dies at mr r4 before code is defined, and this block gives code no c1.len
  neighbour in any statement order. It would need mr r4 not ready at cycle 0 (its source computed
  in the block) or li code urgent or higher (a use of code inside the block), neither of which
  retail's block has. After allocation the mr is coalesced away and our rows are retail's order
  (lwz r3, li code, li r5, bl) with code and len in swapped registers (r29/r30).

Usage: `python tools/schedsim.py -u CRI/mpv_idct -s fn_803DF3A0 [--src FILE] [-b N -p 0]
[--move "A<B" | --order "#.." | --all-orders]`.





## The back end's passes in order; a copied zero needs two temporaries; CRI/sfd_mpv links (wave 61, agent C2)

fn_803F770C matches (2 rows to 0) and CRI/sfd_mpv links (55/55, main.dol OK). Probes:
probes/CRI_sfd_mpv_W61C2a.py, probes/CRI_sfd_mpv_W61C2b.py.

- **The code generator's passes after code generation** (CodeGen 0x433D80..0x43405E, each named
  by the dump label it prints): the global optimizer 0x500420 (driver 0x5004C0: peephole, value
  numbering 0x508C50(proc, 0), copy/add propagation, peephole, value numbering twice more),
  "BEFORE SCHEDULING", scheduleinstructions(0) 0x507B90, "AFTER PEEPHOLE FORWARD" 0x500DA0,
  colorinstructions 0x508530, then at levels above 1 **value numbering again after colouring**
  (0x508C50(proc, 1) at 0x433EED, "AFTER VALUE NUMBERING (POST COLORING)"), 0x4F9800/0x4F9110,
  and scheduleinstructions(1). All entries start with `push ebx`, so a debug-API tracer can stop on
  each and dump the pcode (build/t/ptrace.py in C2's worktree did it with alloctrace's Tracer).
- **A second read of a stack struct's field through a const alias is not removed by any of the
  value numberings**: `if (si.c1.len == 0) ...; fn(si.c1.data, ci->c1.len, ...)` keeps both
  `lwz 0x34(r1)` (traced through every pass; the post-colouring one does not turn `lwz r4` into a
  copy of the check's r0 either). The const-alias removal seen in Game/SonicteamMatrix is for loads
  through a pointer register.
- **The copied zero (wave 57 C4) needs BOTH li's to write compiler temporaries.** The eligibility
  test 0x509B00 is applied to the CURRENT li (its register must lie in [*(0x5EF218),
  *(0x5EA650)]); an ineligible li is never recorded (0x509BF0) nor replaced (0x52A090 builds the
  `mr`, inserted before the li, which is deleted). A declared local's first lifetime is outside the
  range, its later lifetimes and an expanded inline's locals inside. Dead stores kept by
  `opt_dead_assignments off` reach the pcode and both passes of value numbering, so they can be
  the earlier li, and they make the next store to the same variable a later lifetime; the allocator
  deletes them when it builds the graph (they still never reach the interference graph).
- **fn_803F770C's head block** (wave 60: code needed the check's c1.len value as a 27th
  neighbour, but pass 0 always put `mr r4,v102` before `li code`): with the pragma, a dead
  `code = 0;` before the check and a dead `err = 0;` before the head's `code = 0;`, code's li
  becomes `mr code,err`; in pass 0 err's li frees the copy (cycle 0), the two copies of cycle 1 tie
  on class 0 and go in source order (mr code first), so v102 is live at code's definition. The
  allocator coalesces err into code and v102 into r4 and deletes both copies; the block is
  scheduled again in pass 1 (no class rule), which puts lwz r3 (urgent) before `li r30,0`: retail's
  rows and registers. Other variables' dead zeros (i, t, n1, c, lim, p, pos, end) are first
  lifetimes and change nothing; an inline's local zero (`u32 z = 0; *c = z;`) also matches.



## A hoisted address is coloured first unless it leaves a pass early; where a declared pointer's address is generated (wave 61, CRI ADX, agent C3)

CRI/adx_adpcm fn_803C4ADC 28 -> 25 rows (still NonMatching); fn_803C4D3C unchanged at 39. Probes:
probes/CRI_adx_adpcm_W61C3*.py.

- **A substituted pointer's address is generated at its assignment.** `const s32 *tbl = lbl;` puts
  the lis/addi at the declaration; `tbl = lbl;` after `nblk = nsmpl / 2;` puts them after nblk's
  srawi. schedsim showed retail's entry rows (srawi, lha, addi, li) come out of pass 1 only from a
  pass-0 order with the srawi first (pass 1 breaks the addi/srawi tie by input order), and the
  address then no longer interferes with nsmpl's sign-sum temporary. The declaration's position
  changes nothing (the pointer is substituted). The direct-index form hoists the address to the end
  of the entry block instead, after the loop's other invariants (k0/k1's extsh, a /10 constant).
- **Why a back-end temporary is coloured first.** It is numbered above every declared local, so in
  the pass that pushes the loop locals it comes last and is coloured first (r31, or a free volatile).
  To be coloured after them it must be pushed one pass EARLIER, which takes its degree below 29 at
  its turn in that pass. A loop-invariant address is live wherever the loop's locals are, so it has
  all their neighbours plus its own (r0 as lwzx's rA, the entry block's values); only by losing
  neighbours of its own does it leave earlier. In fn_803C4ADC's direct-index form it misses that
  pass by exactly one (29), and colsim with one of its neighbours removed (r0, r3-r8, a coalesced
  parameter, add or a history node), s2L declared first, scaleL before scaleR and the fourth
  prediction's products swapped gives every retail register. fn_803C4D3C's direct-index form
  already pushes the address (and the /10 constant) a pass early: both get retail's r23/r22.
- **Commutative operands are ordered by the front end.** Every spelling of `k0 * v1R + k1 * s1R`
  (operands swapped inside and across the products) builds identically; the creation order of the
  two products is not a source-order lever. One more neighbour on the k0 product would give
  retail's two registers (it is then pushed a pass later).
- **Copy pairs are symmetric.** `hL = histL; ... histL = hL;` and `hL = histL; ... hL = histL;`
  with the final stores through hL build the same graph with the two names' roles swapped; with the
  restore left dead (also under opt_dead_assignments off) copy propagation removes both nodes.



## Array elements are numbered by first use; a hoisted invariant as a declared local; CRI/cft links (wave 62, agent C6)

fn_8040A0E0 matches (wave 61's lead c3_w2_wh, 11 rows, to 0) and CRI/cft links (8/8, main.dol OK).
Probes: probes/CRI_cft_W62c6a.py (rounds 1-6; build/t/cs*.py ran colsim relabel what-ifs on one
traced graph, so most questions were answered without a compile).

- **A local array's elements are numbered by first use, not by index.** Under opt_lifetimes off a
  local `Sint32 w[5]` is split into one scalar per element, each one node and one @N number,
  numbered above the declared locals and any hoisted invariants; the element first used in the
  source gets the highest number. So the place of an element's first assignment is a numbering
  lever: row 4's step (pitch - 4, retail's s4) set before row 4's words is numbered above them,
  which is the r26/r27 swap wave 61 could not reach (colsim: the step needed 54.5..74.5).
- **Two values in one element are one node.** With lifetimes off an element is one web, so a step
  sharing rows 2-3's element gets both live ranges and all their neighbours (197 rows; colsim
  wanted that node numbered below the parameters).
- **An unsigned element set from a signed difference is hoisted.** `w[k] = pitch - 4` into an
  `unsigned int` or `Uint32` element is a conversion of a loop invariant and moves to the
  preheader (one more number); a `Sint32`/`long` element keeps the subi in the loop.
- **A hoisted loop invariant written as a declared local.** `pitch4 = pitch * 4;` (used in the
  loop for `- pitch * 4`) gave back two numbers, and `skip = ... / 4 * 64;` with
  `out = (Uint32 *)((Uint8 *)out + skip);` for `out += skip * 16` one: the values become first
  lifetimes in the declared band (declared first, they keep the hoisted values' place on top of
  it, but in declaration order: pitch4 had to be above skip, which colsim confirmed), and the
  instruction is placed by its statement in the entry block instead of being appended after it,
  which put `slwi pitch * 4` before next's add as retail has it (wave 61's rows 18-19).
- **A code-identical giveback in fn_8040A30C (measured, not applied).** Its row words w and b,
  reused per row under opt_lifetimes, as separate variables per row (declared first, in the
  order of their former later lifetimes) leave its code unchanged and give back four numbers: w
  alone three, b alone one. Under opt_lifetimes off the same function gives back six but its code
  changes (55 rows).


## A zero only the back end folds makes a local's value a back-end temporary; which copies coalesce (wave 62, Game/DevilDoomCtrlUnitPsychoObject, agent G2)

Game/DevilDoomCtrlUnitPsychoObject links (Tick 6 rows -> 0, main.dol OK);
probes/Game_DevilDoomCtrlUnitPsychoObject_W62G2.py.

- **`x = load + zero` under `opt_propagation off` numbers x's value as a back-end temporary.** With
  `int zero = 0;` declared in the function and `#pragma opt_propagation off` around it, the front
  end leaves the zero (it is not substituted), codegen makes the load into a temporary of its own
  and adds the zero, the back end's constant propagation folds the add (no instruction is left) and
  copy propagation removes the copy into x. x's value then has the load temporary's number, in code
  order right after the address it is loaded through, i.e. above every declared local and above
  that address. Identities the front end folds itself (`>> 0`, `/ 1`, `& -1`, `| 0`, `+ 0`) change
  nothing. Tick's group-1 first type needed exactly that (colsim: first numbered after the table's
  addi, below the next statement's temporaries).
- **Which copies the coalescer merges (mwcceppc 0x57C4B0).** Two virtual registers are merged only
  when they do not interfere and both lie in the compiler-temporary range, from the first later
  lifetime to the last temporary (`*(short *)(0x5EF210 + 2 * class)` .. `*(int *)(0x5EA640 + 4 *
  class)`: 48..195 for Tick's GPRs); the higher index goes into the lower. A declared local's first
  lifetime is outside it, so `MR var, tmp` into a first lifetime always stays an `mr` (wave 47's
  "only a variable's later live range takes a temporary" is this rule).
- **A coalesced copy in a block reorders it with the final registers.** A types/p copy cycle as
  later lifetimes (dead initialisers, opt_propagation and opt_dead_assignments off) put Tick's table
  address below first (39 rows), but deleting the coalesced copy sends block 17 to the second
  scheduling pass, where the count table's `addi r3,r4` now also waits for `lwz r0,432(r3)` (an
  anti-dependence that exists only after allocation): `lis r5` frees its addi alone and goes first.
  When retail's order equals the first pass's and a register reuse like this exists, retail's block
  had no allocator change (no coalesced copy, no deleted dead definition): look for a numbering
  change instead of a copy there.
- **A discarded inline call keeps the @N count.** `element.px` instead of `element.get()` (needed
  under opt_propagation off, which keeps get()'s result as one more neighbour of `this`) takes one
  @N from the unit; adding `(void)element.get();` beside it (no code) gives the number back.


## Every GC compiler and the plausible flags over cftcnv and adx_adpcm: no version or flag gives retail's frame (wave 63, agent X3)

tools/versweep.py (new): one process compiles a unit's current source, and any probe table's REPL
variants, with every compiler in build/compilers/GC (1.0 ... 3.0a5.2) and flag sets built as edits
of the unit's own cflags (axes -O, -inline, -fp_contract, -proc, -use_lmw_stmw, -schedule, -opt
sub-options, -str, -pool, -sdata and single extras; one axis at a time, `--grid` products or
explicit `-s` sets), and scores every function against retail: rows (pprobe's metric),
instruction count, first saved GPR (stmw, stw before a write, or `_savegpr_N`) and stack slots
below the save area. Identical objects are grouped by version and set; HIT = no matched function
lost and an open one improved. About 100 compiles a second on this machine (the 11,520-compile
grid takes two minutes). Tables: probes/CRI_cftcnv_W63X3.py, probes/CRI_adx_adpcm_W63X3.py.

- **CRI/cftcnv is GC/2.0-2.7 and cflags_cri_sf.** The configured flags give 6/8 with 2.0, 2.5, 2.6
  and 2.7 (one object); 1.3.2 loses fn_80409C84 to the old prologue order (saves before the const
  parameter's load); 1.3, 1.3.2r and 2.0p1 lose four or five functions (2.0p1 and 1.3.2r do not build
  2.0's and 1.3.2's code); 3.0 saves the GPRs through a `_savegpr_14` call where retail has stmw
  (also with -use_lmw_stmw on); 1.0-1.2.5n compile the two asm converters to 300-345 instructions. `-proc 750`,
  `603e` and `generic` reject the paired-single asm (1.0-2.7), so gekko is fixed by the code.
- **The frame of the two open converters never moves.** From GC/1.3 to 3.0a5.2, every compile of
  the current source, in the grid (576 sets per version) and in the one-axis sweep (61 sets), saves
  fn_804091B4 from r14 with 6 slots and fn_8040977C from r14 with 5 (4 with -sdata 8, or 3.0 at
  -O2); retail has r15 with 7 and 6. 1.0-1.2.5n spill one or two more but still save r14. The sets that lower one converter's rows
  are not retail's code: `-schedule off` / `#pragma scheduling off` (fn_804091B4 133 -> 131: its
  entry block unscheduled, retail's is scheduled), `-O4,s` / `optimize_for_size` (fn_8040977C 165
  -> 161 on src, 36 -> 245 on wave 62's lead), `-O2,p -opt nopeephole` (fn_804091B4 125 rows with
  373 instructions and every other function lost). The per-function opt_ pragmas change nothing.
- **Only a reserved r14 gives retail's frame.** Of all sources and sets, only wave 62's
  `extern Sint32 cft_r14 asm("r14");` (W62C8a g14e, g14e_only) gives r15 with 7 and 6 slots, in
  every version that accepts the declaration (1.3 on; 1.0-1.2.5n reject it) and nearly every set.
  So retail's extra spill is one unit of register pressure in the source (wave 62's K = 28 in round
  0), not a compiler version, an option or a -proc model. W62C5a sh_mid_s (fn_8040977C 36) is best
  under the configured flags in every version (next: 39 with deferred inlining, 41 with
  -opt nopeephole).
- **CRI/adx_adpcm: GC/1.3 to 2.7 build it identically under every set** (1.3, 1.3.2, 1.3.2r, 2.0,
  2.0p1, 2.5, 2.6, 2.7: one object in each of the 576 grid sets); 1.0-1.2.5n (466 rows) and 3.0
  (329) are far. No set lowers fn_803C4ADC's 25 or fn_803C4D3C's 39 rows, nor the W62C3b/W62C3
  direct-index leads' (45, 31). `-inline`, `-str`, `-pool`, `-fp_contract`, `-proc 750` and the
  debug and data options change nothing; the decoders' colours are a source question.
- **Options per version.** Every version accepts every `-opt` sub-option tried (nopeephole, nocse,
  nodeadcode, nodeadstore, nolifetimes, noloop, noprop, nostrength, nodead, space, speed);
  `-opt nodeadcode` changed neither unit, `-opt noloop` only adx_adpcm (181 rows). `-volatileasm`, `-ipa` and `-lang c99`
  exist only in 3.0; `-model other` only before 3.0. Nothing was applied to configure.py.


## spillsim: GC/2.7's allocation rounds modelled exactly, and what the four open allocator functions need (wave 63, agent X4)

tools/spillsim.py runs GC/2.7's whole colouring loop (colorinstructions 0x508530) from round 0's
IR alone: build with coalescing, simplify, assign, insertspillcode with rematerialisation and
stack homes, rebuild, until nothing is spilled. It is checked round by round against the
compiler itself (mwcceppc.exe under the debug API, as alloctrace does): node set, edges, push
order, colours, spill set, slots and the final r1 homes. Usage and what-if kinds: the tool's
docstring; `--selfcheck` re-runs the validation. No src was edited.

**Read from the binary this wave** (the round loop, simplify, assign and the spill code are as
wave 44/62 describe; these are the parts that were missing):

- **Coalescing** (build 0x57BFB0): a virtual-virtual copy coalesces only when both registers are
  in [clo, chi], the compiler-temporary band (declared locals never coalesce with each other or
  with temporaries); hi goes into lo, lo takes hi's edges, and the coalesced node stays a
  neighbour of everything it touched in that round (a degree contributor that is never pushed).
- **Simplify**: ascending passes push every node with degree < K; when a pass pushes nothing the
  node with the least cost / current degree is pushed, ties to the highest number; nodes made by
  spill code (>= first_new) are never chosen. Costs are computed once, at the first stall.
- **Spill homes** (slot pass 0x57D0C0, local allocator 0x4F9CE0): the round's spilled,
  uncoalesced nodes get objects in ASCENDING NODE ORDER (a temporary gets a new 4- or 8-byte
  object); a variable whose object already has a home (flag 0x80: a parameter's home, an address
  taken) keeps it; rematerialised spills are never referenced and get no home. Area 1 (cursor
  0x5E0CE4, limit 0x5E0CE0), area 2 at +0x8000, area 3 at +0x10000. The final layout 0x4F70C0
  (called by the frame layout 0x4F9960) concatenates the three area lists, keeps the objects a
  memory operand still references, and re-lays them from 0 at their alignment; r1 displacement =
  8 + the outgoing-argument area + offset. So a spill's home is decided by the ORDER in which the
  spilled values were numbered, and a value spilled in a later round lands after every earlier
  round's homes.

**Validation: 0 problems** (spill set per round, slots, r1 homes, colours, push order):

| Functions | Rounds (spills per round) |
|---|---|
| CRI/cft, all 13 function x class pairs; CRI/cftcnv, all 13 (incl. the open fn_804091B4 3 rounds 6/1/0, fn_8040977C 5/1/0, homes 8-28); CRI/adx_adpcm, all 4 | 1-3 |
| CRI/mwsfcre fn_8040543C (home 148); CRI/mwsffrm fn_80402AF8 (20); CRI/sfd_hn fn_803F9808 (580, 584) | 2 (1, 1, 2) |
| Game/PlayerCharaColliImpl fn_800986F0 (both remat, no home); Game/PlayerShadowMotion __sinit (27 homes 20-124) | 2 (2); 3 (25/2/0) |
| Game/TVehicleCarMove fn_801B9CA8 (16 = `slide`'s STB home, 528); Game/UnkCollisionQuery fn_8001EE0C (24, 996-1004); Game/VehicleColliMove fn_80333B1C | 2 (3, 15, 1) |
| MSL __strtold (8, 12, 88, 92, 96); RpCollision fn_80441188 (3 remat), fn_80441BF8, fn_80442210; RpTriStrip fn_8045D898 (8, 40, 44); RwPaletteQuantize fn_8048EEFC, fn_804900D4 (8-44, 8-48) | 2 |

**What-ifs** (scored on retail's spill set, homes, lowest saved register and colours; scripts
build/t/x9-x26.py in the X4 worktree; nothing compiled):

- **fn_8040977C** (wave 62's sh_mid_s, probes/CRI_cftcnv_W62C5a.py). Retail's homes fix the
  rounds: bh 8, bw 12, the table address 16, ypw*12 20, cpw*4 24, skip*4 28, so cpw*4 is spilled
  in the SAME round as skip*4 (round 0), not in round 1 as now. One register fewer in round 0
  gives exactly those six spills, six homes and stmw r15; so does one value live at the inner
  loop's entry point (block 7, all 34 values live there) that holds a register in round 0 and is
  gone in round 1 - but no single LOW-cost value at any live set does it (0 of 186): a value that
  is itself spilled in round 0 (a rematerialised constant or address) never holds a register, so
  it adds no pressure at assign. The extra node must be COLOURED in round 0. After that the
  later rounds do not stall and the loop colours scramble (36-37 wrong); the best second change
  is a value in round 1 that is pushed by cost and coloured last, with v91's neighbours less one
  loop invariant held in a volatile register (ytab, crr, cbb, crg, cbg, ystr, ystr2 or v88), which
  takes that invariant's register: spills, homes and r15 exact, 6 wrong (prologue only: cpw
  r12/10, skip r10/12, q r0/6, v84, v85 r4/0, v87 r0/4). A real second name for a loop invariant
  (IR copy of every value, every suffix or single use renamed, with and without the round-0
  change) does not give it (best 27).
- **fn_804091B4.** Retail's prologue holds C values in r15, r16 and r17 (cpw = r15, dst->f0C =
  r16, arg->f00 = r17 then `mr r3, r17`), which the current src cannot do: its asm statements name
  r9 and r15-r25, which GC/2.7 takes out of the allocator for the whole function (K 16). So retail
  is the all-variable shape (wave 61's or_zgq, K 29), where those are the asm block's register
  variables. Retail's homes are bh 8, bw 12, y 16, cpw*2 20, ypw*12 24, cpw*4 28, skip*4 32:
  homes go in node order, so **y must be numbered above bh and bw** (declared before them:
  `Sint32 y, bw, bh, ...`; locals are numbered in reverse declaration order). With that and one
  register fewer in round 0, the model gives retail's 7 spills, all 7 homes and stmw r15 in
  or_zgq; no single extra value at one live set does (0 of 268 cheap, 0 of 134 coloured): the
  extra round-0 pressure spans more than one program point. Colours stay off (25; best second
  change a copy coalesced into a value live in the inner loop: 16). In the current src form the
  same two changes spill zero (rematerialised) instead of y and keep r14.
- **fn_803C4ADC / fn_803C4D3C** (current src). Single changes, chained greedily: 4ADC 7 -> 4
  wrong (dR live across the fourth prediction's k0 product v121; an edge scaleL - @67), 4D3C
  10 -> 3 (dR - v128; the table address losing its edges to three loop temporaries; scaleL -
  @147). What is left is one rotation of three registers: retail colours s2L, then scaleL, then
  the table address (lis/addi of the coefficient table); the model colours address, s2L, scaleL,
  because all three are pushed in the same pass and coloured in reverse number order. No single
  edge, cost, phantom, copy or declared-local exchange, and no removal of up to three of the
  address's 80 neighbours, gives the rotation; forcing the address into an earlier pass with s2L
  numbered on top did not either (another node then takes r31). This is wave 61's finding (the
  address must leave a pass earlier) measured on the current src.

**Rules found:** a spill home is fixed by numbering and round (ascending node order per round),
so retail's homes say which values were spilled together; extra round-0 pressure that leaves no
home must come from a node that is coloured in round 0, not from a rematerialised one; retail_want
misreads nodes when our object has a different instruction count (read the prologue by hand).

## spillsim follow-up: retail targets by value, values in round 0 only, block weights, combination search (wave 64, agent X5)

Four additions to tools/spillsim.py (usage in its docstring); `--selfcheck` now checks the target
reader and two compiled what-ifs as well as the model. No src was edited.

**Retail targets by value matching** (retail_alloc, ObjCode, match_code). The wave-63 target
(retail_want) read retail's registers by instruction POSITION, so a different instruction count
shifted every node after the first difference (X4 corrected fn_804091B4's u, v, cpw, ypw and skip
by hand). Now each instruction of both objects gets a data-flow label - mnemonic family,
immediates, relocation target; registers and r1 displacements ignored; operands resolved to their
producers through mr/fmr and through r1 slot store -> load (reaching definitions per block) -
refined Weisfeiler-Lehman style to depth 8. Instructions pair up by unique labels (deepest first),
then by equal-sized label groups in order. Our final IR is tied to our object by (family,
registers, spill-slot displacement), then by sequence, then by data flow; every occurrence of a
round-0 node votes for retail's register (commutative operands swapped when retail's producers
say so). A value retail only loads from / stores to an r1 slot is a spill with that home - trusted
only where the same operand in our object reads the same way under our own allocation (this
filters peephole artefacts: `mr.`, merged reloads); a rematerialised node is a spill when its uses
read different local copies. Validation: 0 problems on all 88 byte-identical function/class pairs
of the selfcheck units (CRI/cft, cftcnv, adx_adpcm, mwsfcre, mwsffrm, sfd_hn, RpCollision,
RwPaletteQuantize, ...: every register, spill and home) and 0 of X4's 17 hand-read values.

**`dead`: a value in round 0 only.** X = (a value live there) * 3 at the head of block a, read
only by a dead D = X * 3 at the head of a block b reached from a. GC/2.7 computes round 0's
liveness (0x57BA60) with D, then its dead-code pass (0x57C110) deletes D before the interference
graph (0x57C900) is built: X is live from a to b in round 0 (through every loop on the way, and
from the entry if b is reached from there), its def survives round 0 and is coloured or spilled;
in round 1 X has no live use and is deleted (no instruction, and no home if it was coloured).
Also `dead use of V at b` (an existing value stretched to b in round 0). Checked against the
compile: W62C5a's sh_mid_s + this chain numbered as `Sint32 kk, kd;` IS W63C5a's x_ys_end
(spills, homes, every named colour). In source the dead D survives the front end only where the
global optimizer is off: under `#pragma optimizewithasm off` (cftcnv) a dead MULTIPLY reaches
the allocator (dead copies and adds do not, W63C5a); in adx_adpcm (no asm) the front end deletes
it, and `#pragma opt_dead_assignments off` keeps it but also splits four variables into separate
front-end temporaries in fn_803C4D3C (the two mixes' v1R and both table values; 152 -> 156 nodes).

**`weight`**: one block's or loop's weight x8 or /8 (spill cost = weight x (defs + 2 x uses),
0x57DB30). Checked: fn_804091B4 W63C8a v_or_zgq with the block-loop body at 64 instead of 8 IS v_cl (an
inner loop whose body starts with an asm statement gets 8; C before the asm gives 64).

**`--beam W --greedy N`**: combinations of up to N changes, keeping the W best states per step.

**Results** (scored on spills, homes, lowest saved register and colours; probes
CRI_cftcnv_W64X5.py and CRI_adx_adpcm_W64X5.py; details in the wave's WHATIF.md):

- **fn_804091B4: the round-0 register is the dead chain - compiled.** From v_cl_yf (v_cl with
  `Sint32 y, bw, bh, x, skip;`, y numbered above bw/bh), `dead` finds X at the head of the
  block-loop body with D at any later block; compiled as W63C5a's chain (`kk = (Uint32)ys * 3;`
  before `t16 = *ys;`, `kd = kk * 3;` after the row loop or at the end of the row body:
  yf_x_end / yf_x_tail), it gives retail's seven round-0 spills (bh, bw, y, cpw*2, ypw*12,
  cpw*4, skip*4), all seven homes 8-32 and stmw r15. 31 colours stay wrong (the asm register
  variables t15..t25 in r19..r29 for r15..r25). Best colour combinations need a node in the
  FINAL round only (a coalesced copy in the block-loop body: 31 -> 20; + v/out0 declaration
  order 14; + a second name for p 12).
- **fn_8040977C.** What x_ys_end's chain adds: one node, kk, coloured (r15) in round 0 where the
  inner loop's 34 values are live, gone from round 1. X anywhere in the inner loop nest with D at
  any later block gives the same (129 of 887 positions): one extra coloured value at the peak is
  what matters. Colours from x_ys_end (37): a cheap value in round 1 only after the inner body's
  opening loads (16), + a second name for ystr2 (7), + a second cheap round-1 value in the entry
  (5: cpw, skip, q and two prologue temporaries left). The same values in both rounds spill a
  seventh value (43). sh_mid_s alone: 28 -> 16 (second names for pv1, cpw, ypw; r14 kept).
- **fn_803C4D3C from addr_pa: two graph changes give the full allocation** (0 wrong): (1) nblk's
  sum (v74) must not meet s2L's history load (s2L's load after nblk's srawi in pass 0; the only
  fix for v74), and (2) the third prediction's shift ((k0 * s2L + k1 * s1L) >> 12) one neighbour
  more than its product dL * scaleL - 44 single changes do it, among them a dead use of the shift
  or its sum after s1L's sum (round 0 only). In source neither has a clean form: the dead use
  needs opt_dead_assignments off (34 wrong, see above), and loading s2L last changes nothing (the
  pass-0 scheduler orders the entry). From the current src: 12 -> 7 (the
  same pair, then the table address's edges; X4's scaleL / s2L / table-address rotation stays).
- **Rules.** (1) A value that exists in round 0 only = one register fewer in round 0 where it is
  live; its source form is a dead multiply chain (X costly enough to be coloured, D deleted by
  the allocator), available where the global optimizer is off. (2) A value in the final round
  only has no source form found. (3) Read retail's registers by value, not by position.
