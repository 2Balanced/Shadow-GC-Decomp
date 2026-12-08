#!/usr/bin/env python3

###
# Generates build files for the project.
# This file also includes the project configuration,
# such as compiler flags and the object matching status.
#
# Usage:
#   python3 configure.py
#   ninja
#
# Append --help to see available options.
###

import argparse
import sys
from pathlib import Path
from typing import Any, Dict, List

from tools.project import (
    Object,
    ProgressCategory,
    ProjectConfig,
    calculate_progress,
    generate_build,
    is_windows,
)

# Game versions
DEFAULT_VERSION = 0
VERSIONS = [
    "GUPE8P",  # 0
]

parser = argparse.ArgumentParser()
parser.add_argument(
    "mode",
    choices=["configure", "progress"],
    default="configure",
    help="script mode (default: configure)",
    nargs="?",
)
parser.add_argument(
    "-v",
    "--version",
    choices=VERSIONS,
    type=str.upper,
    default=VERSIONS[DEFAULT_VERSION],
    help="version to build",
)
parser.add_argument(
    "--build-dir",
    metavar="DIR",
    type=Path,
    default=Path("build"),
    help="base build directory (default: build)",
)
parser.add_argument(
    "--binutils",
    metavar="BINARY",
    type=Path,
    help="path to binutils (optional)",
)
parser.add_argument(
    "--compilers",
    metavar="DIR",
    type=Path,
    help="path to compilers (optional)",
)
parser.add_argument(
    "--map",
    action="store_true",
    help="generate map file(s)",
)
parser.add_argument(
    "--debug",
    action="store_true",
    help="build with debug info (non-matching)",
)
if not is_windows():
    parser.add_argument(
        "--wrapper",
        metavar="BINARY",
        type=Path,
        help="path to wibo or wine (optional)",
    )
parser.add_argument(
    "--dtk",
    metavar="BINARY | DIR",
    type=Path,
    help="path to decomp-toolkit binary or source (optional)",
)
parser.add_argument(
    "--objdiff",
    metavar="BINARY | DIR",
    type=Path,
    help="path to objdiff-cli binary or source (optional)",
)
parser.add_argument(
    "--sjiswrap",
    metavar="EXE",
    type=Path,
    help="path to sjiswrap.exe (optional)",
)
parser.add_argument(
    "--ninja",
    metavar="BINARY",
    type=Path,
    help="path to ninja binary (optional)",
)
parser.add_argument(
    "--verbose",
    action="store_true",
    help="print verbose output",
)
parser.add_argument(
    "--non-matching",
    dest="non_matching",
    action="store_true",
    help="builds equivalent (but non-matching) or modded objects",
)
parser.add_argument(
    "--warn",
    dest="warn",
    type=str,
    choices=["all", "off", "error"],
    help="how to handle warnings",
)
parser.add_argument(
    "--no-progress",
    dest="progress",
    action="store_false",
    help="disable progress calculation",
)
args = parser.parse_args()

config = ProjectConfig()
config.version = str(args.version)
version_num = VERSIONS.index(config.version)

# Apply arguments
config.build_dir = args.build_dir
config.dtk_path = args.dtk
config.objdiff_path = args.objdiff
config.binutils_path = args.binutils
config.compilers_path = args.compilers
config.generate_map = args.map
config.non_matching = args.non_matching
config.sjiswrap_path = args.sjiswrap
config.ninja_path = args.ninja
config.progress = args.progress
if not is_windows():
    config.wrapper = args.wrapper
# Don't build asm unless we're --non-matching
if not config.non_matching:
    config.asm_dir = None

# Tool versions
config.binutils_tag = "2.42-2"
config.compilers_tag = "20251118"
config.dtk_tag = "v1.8.3"
config.objdiff_tag = "v3.6.1"
config.sjiswrap_tag = "v1.2.2"
config.wibo_tag = "1.0.3"

# Project
config.config_path = Path("config") / config.version / "config.yml"
config.check_sha_path = Path("config") / config.version / "build.sha1"
config.asflags = [
    "-mgekko",
    "--strip-local-absolute",
    "-I include",
    f"-I build/{config.version}/include",
    f"--defsym BUILD_VERSION={version_num}",
]
config.ldflags = [
    "-fp hardware",
    "-nodefaults",
]
if args.debug:
    config.ldflags.append("-g")  # Or -gdwarf-2 for Wii linkers
if args.map:
    config.ldflags.append("-mapunused")
    # config.ldflags.append("-listclosure") # For Wii linkers

# Use for any additional files that should cause a re-configure when modified
config.reconfig_deps = []

# Optional numeric ID for decomp.me preset
# Can be overridden in libraries or objects
config.scratch_preset_id = None

# Base flags, common to most GC/Wii games.
# Generally leave untouched, with overrides added below.
cflags_base = [
    "-nodefaults",
    "-proc gekko",
    "-align powerpc",
    "-enum int",
    "-fp hardware",
    "-Cpp_exceptions off",
    "-O4,p",
    "-inline auto",
    '-pragma "cats off"',
    '-pragma "warn_notinlined off"',
    "-maxerrors 1",
    "-nosyspath",
    "-RTTI off",
    "-fp_contract on",
    "-str reuse",
    "-multibyte",  # For Wii compilers, replace with `-enc SJIS`
    "-i include",
    f"-i build/{config.version}/include",
    f"-DBUILD_VERSION={version_num}",
    f"-DVERSION_{config.version}",
]

# Debug flags
if args.debug:
    # Or -sym dwarf-2 for Wii compilers
    cflags_base.extend(["-sym on", "-DDEBUG=1"])
else:
    cflags_base.append("-DNDEBUG=1")

# Warning flags
if args.warn == "all":
    cflags_base.append("-W all")
elif args.warn == "off":
    cflags_base.append("-W off")
elif args.warn == "error":
    cflags_base.append("-W error")

# Metrowerks library flags
cflags_runtime = [
    *cflags_base,
    "-use_lmw_stmw on",
    "-str reuse,pool,readonly",
    "-gccinc",
    "-common off",
    "-inline auto",
]

# The Metrowerks Standard Library (MSL C): the runtime flags with deferred inlining (its functions
# come out in reverse definition order, and helpers defined after their callers are inlined).
cflags_msl = [
    *cflags_runtime,
    "-inline deferred",
]

# The C++ part of the Metrowerks runtime (NMWException.cp, MWRTTI.cp, Gecko_ExceptionPPC.cp):
# the runtime flags with exception tables and RTTI (their functions have extab entries, and
# std::bad_cast and std::bad_exception have type records), deferred inlining (the functions of
# each file come out in reverse definition order, e.g. __destroy_new_array first and
# __construct_new_array last) and unpooled strings (MWRTTI.cp's "bad_cast" is addressed on its
# own, after the type names, not at an offset from the file's first string).
cflags_runtime_cpp = [
    *cflags_runtime,
    "-Cpp_exceptions on",
    "-RTTI on",
    "-inline deferred",
    "-str nopool",
]

# Game C++ flags (see docs/research-notes.md). main() at 0x80050FD4 matches only with -O4,s and
# stmw/lmw. The gadget code needs RTTI (its classes have RTTI records), read-only pooled strings, and
# deferred inlining one level deep: functions come out in reverse definition order, and an inline
# function whose body calls another inline function is called out of line.
cflags_game_cpp = [
    *cflags_base,
    "-O4,s",
    "-use_lmw_stmw on",
    "-str reuse,readonly",
    "-RTTI on",
    "-inline noauto,level=1,deferred",
    # Stand-in MSL headers (<cmath>, <memory>, <typeinfo>, ...) for the game code and boost.
    "-i src/PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Include",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include",
]

# RenderWare's GameCube driver (RenderWare/RwGameCube*.c, RwPowerPipe.c; old Game/RwCpp54..RwCpp62).
# The RenderWare files add "-lang=c" (and RwPowerPipe.c "-inline noauto,deferred"). The library was built on its own,
# as C, for speed and without stmw/lmw (prologues save with stw or _savegpr_N), with writable pooled
# strings (its messages sit in .data and are addressed from the file's data base register) and
# without deferred inlining (functions come out in definition order). That is cflags_base, with
# automatic inlining off: only functions declared inline are inlined (retail calls fn_80495428 from
# fn_80495558, which -inline auto would inline; the palette quantiser's recursive node free is
# inlined eight levels deep because it is declared inline).
cflags_rw_driver = [
    *cflags_base,
    "-inline noauto",
    "-use_lmw_stmw off",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Include",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include",
]

cflags_rw_no_lmw = [
    *cflags_game_cpp,
    "-use_lmw_stmw off",
]

# RenderWare as the C library it is (wave 40, RwCpp10-RwCpp13; since wave 41 the files
# RenderWare/RpPTankGameCube.c to RenderWare/RpClump.c): the base flags (-O4,p) compiled as C without
# lmw/stmw, with read-only reused strings. In C++ a struct assignment is a member-wise copy
# (lfs/stfs for a vector) where retail copies words. Retail inlined static helpers defined earlier
# in a file, two levels deep, so inlining is neither deferred nor limited to one level as in the
# game code; it is not automatic (the helpers are marked `inline`, or wrapped in
# `#pragma auto_inline on` where retail also emits the helper out of line, as RpSkinGameCube.c's
# matrix loads). GC/2.0-2.7 give the same code for these files; 1.3.2 and 1.2.5n are worse.
cflags_rw_c = [
    *cflags_base,
    "-use_lmw_stmw off",
    "-str reuse,readonly",
    "-lang=c",
    "-inline noauto",
]

# RenderWare 0x80466B58..0x80473E9C (src/RenderWare/RpWorldGameCube*.c, RpGeometryGameCubeInstance.c,
# RpWorldSectorGameCubeInstance.c, Rt2dBrush.c, Rt2dFont.c; wave 41, agent q4): C built with
# CodeWarrior GC 1.3.2 at -O4,p without lmw/stmw, automatic inlining (the files call each other's
# small functions out of line). Measured per file against GC 1.3, 1.3.2, 2.0 and 2.7 (every other
# RenderWare flag set is a GC 2.7 one): the vertex-array converters (2.7 misses fn_80466B58 by 1342
# rows) and the brush (2.x misses fn_80470694 by 176) only match under 1.3.2; the size, instancing,
# display-list and font files give the same code under 1.3.2 and 2.x (1.3 differs in some of them)
# and stay on 1.3.2 with the rest of the library. Used with mw_version="GC/1.3.2". Deferred inlining is left out:
# GC 1.3.2 emits a unit's functions in reverse order with it.
cflags_rw_132 = [
    *cflags_base,
    "-use_lmw_stmw off",
    "-str reuse,readonly",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Include",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include",
]
# The font file (RenderWare/Rt2dFont.c) keeps its string literals in .data and .sdata, as retail does.
cflags_rw_132_sdata = [*cflags_rw_132, "-str reuse,noreadonly"]


# RenderWare built as a C library (agent r6, wave 40, the old size-cut Game/RwCpp48..50): the base
# flags (-O4,p, auto inlining) without stmw/lmw, with the game's read-only pooled strings, and
# inlining five passes deep without deferral. Functions come out in definition order and only
# helpers defined before a caller are inlined (RwFrameClone calls RwFrameUpdateObjects, defined
# after it, out of line, while RwFrameAddChild and RwFrameRemoveChild have it inline). Wave 41 cut
# those units into src/RenderWare files built with cflags_rw_core below (the same code generation;
# writable strings, as the modules' .sdata/.data has them); this set is kept for other units.
cflags_rw_r6 = [
    *cflags_base,
    "-use_lmw_stmw off",
    "-str reuse,readonly",
    "-inline auto,level=5",
]

# The RenderWare core modules of src/RenderWare (wave 41, range r6, 0x80480C6C-0x8049043C): C, built
# for speed (-O4,p) without stmw/lmw, with automatic inlining in definition order: a function
# defined before its caller in the same file is inlined, so the file boundaries decide which calls
# stay calls (compiled together, the plugin chunk readers would inline RwStreamSkip, which retail
# calls). Five levels deep unless a function sets its own depth (#pragma inline_depth: retail
# inlines its recursive walks into themselves three to eight levels deep). String literals stay
# writable, as cflags_base has them: the modules' messages and fopen modes sit in .data/.sdata.
cflags_rw_core = [
    *cflags_base,
    "-use_lmw_stmw off",
    "-inline auto,level=5",
]

# RenderWare's world plugin, 0x80458CF8-0x80466B58 (RenderWare/RpGeometry.c .. RpGameCubeVertex.c,
# re-cut in wave 41 from RwCpp20-RwCpp28): a C library built without lmw/stmw, for speed, with
# automatic inlining and no deferred inlining (functions come out in definition order;
# RpGeometryDestroy is expanded in every failure path of RpGeometryStreamRead, RpMaterialDestroy in
# RpMaterialStreamRead). The sources are C (-lang c): structure assignments copy words, where C++
# copies float members as floats. GC 2.0-2.7 give the same code, -O3/-O4,s/1.x do not.
# RenderWare/RpWorldSector.c needs cflags_rw_c instead (no automatic inlining: retail calls
# RpWorldSectorRender and its recursive sector destroy out of line). The clump file before them
# (RenderWare/RpClump.c) ends at 0x80458CF8.
cflags_rw_r3 = [
    *cflags_base,
    "-use_lmw_stmw off",
    "-str reuse,readonly",
    "-inline auto",
    "-lang c",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Include",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include",
]

# RenderWare files of range r5 (src/RenderWare/Rt2dDevice.c .. RwResources.c, 0x80473E9C..0x80480C6C,
# wave 41; before that the size-cut units RwCpp37..RwCpp44): a C library built for speed (-O4,p)
# without stmw/lmw and with automatic inlining in definition order (no deferred inlining), compiled
# as C (-lang=c: a test's result kept in a variable is used as it stands, where C++ copies the
# bool). Retail inlines less than GC/2.7 here (no switch functions, nothing above roughly 90
# instructions): the files mark those functions `#pragma auto_inline off`; recursion depth is set
# with `#pragma inline_depth`. Measured per file in wave 41: GC 2.0-2.7 give the same code for all
# seventeen files, GC 1.3.2 loses functions in Rt2dDevice, RtAnim and RwMatrix, and -O4,s,
# stmw/lmw or -inline noauto match fewer; strings stay writable (-str reuse) because retail keeps
# the DVD file system's and the matrix module's messages in .data and the fopen's modes in .sdata.
cflags_rw_r5 = [
    *cflags_base,
    "-use_lmw_stmw off",
    "-lang=c",
]

# CRI MPV, Sofdec's MPEG-1 video decoder ("CRI MPV/GC Ver.1.958 Build:Feb 28 2005 19:36:10";
# range c4 of wave 45, src/CRI/mpv_*.c, 0x803D6FC0..0x803E0CB4): C (-lang=c) built for speed
# (-O4,p) with automatic inlining in definition order (the handle check fn_803D9E30 and the error
# setter fn_803D7940 are expanded into the functions after them in their files and called out of
# line everywhere else), stmw/lmw on (used only for five saved registers or more under -O4,p),
# read-only strings, and no small data (4-byte globals sit in .bss, a 6-byte literal and doubles in
# .rodata).  Measured on fn_803D6FC0, fn_803D7038 and fn_803D7224: GC 2.0-2.7 give the same code,
# 1.2.5n/1.3.2 use the old prologue order, 3.0a3 differs.
cflags_cri_mpv = [
    *cflags_base,
    "-lang=c",
    "-use_lmw_stmw on",
    "-str reuse,readonly",
    "-sdata 0",
    "-sdata2 0",
]

# CRI ADX/Sofdec middleware, 0x803CBD04-0x803D6FC0 (wave 45, agent c3; src/CRI/mfci.c .. mps.c). C built
# for speed (-O4,p) with stmw/lmw allowed (GC/2.7 at -O4,p only uses stmw for five or more saved
# registers, as every CRI prologue does), automatic inlining, read-only reused strings (the modules'
# banners and messages sit in .rodata) and no small data (the files address every variable with
# lis/addi). Functions come out in definition order, with no deferred inlining (in mfci.c an
# unreferenced function the linker dropped, mfCiOpenEntry, left its messages between its
# neighbours'). The Sofdec modules (SUD, SFX, DCT, MPS; banners built 19:36) use the same set:
# sud.c matches with it, its .rodata running the other way from its .text (see the file).
cflags_cri_adx = [
    *cflags_base,
    "-lang=c",
    "-use_lmw_stmw on",
    "-str reuse,readonly",
    "-sdata 0",
    "-sdata2 0",
]

# The end of CRI SFH, Sofdec's timer/arithmetic file and the MWSFD player library with CFT
# (src/CRI/sfh.c .. cft.c, 0x80401744-0x8040ABC8, wave 45 share c8): C built with GC/2.7 at -O4,p
# without automatic inlining (retail calls even one-line functions defined earlier in the file out
# of line; what it expands are macros, written here as static inline functions), with stmw/lmw
# (five or more saved registers), without small data (every global, constant and string is
# addressed with lis/addi: the library has no .sdata/.sbss/.sdata2) and with read-only pooled
# strings (one .rodata pool per file, which keeps the strings of dead-stripped functions in source
# order; a string inside an inline function is placed where it is first expanded). .bss objects
# come out in order of first use in the file, not of declaration. Measured on sftmr.c: GC/1.3.2-2.7
# and -O4,s give the same code, 1.2.5n and 3.0a3 do not; the MWSFD files need -inline noauto.
cflags_cri_sf = [
    *cflags_base,
    "-lang=c",
    "-inline noauto",
    "-use_lmw_stmw on",
    "-str reuse,readonly",
    "-sdata 0",
    "-sdata2 0",
]

# CRI Sofdec (SFD/SFH) files 0x803F90A8..0x80401744 (wave 45, agent c7; src/CRI/sfd_*.c, sfh_info.c):
# C built for speed (-O4,p) with stmw/lmw, no small data (every global, float constant and string
# sits in .bss/.rodata and is reached through lis/addi), read-only strings, and deferred inlining
# without automatic inlining: each file's functions come out in reverse definition order (the
# stream-type handler tables list their functions in descending addresses; a file's named rodata
# objects precede its literals, which follow the code order), and tiny functions of the same file
# stay calls (fn_803F9CE0 calls the four-instruction fn_803F9118). GC/1.3.2 to GC/2.7 give the same
# code for the probed functions; 1.2.5n, 3.0a3, -O4,s and -O3 do not.
cflags_cri_sfd = [
    *cflags_base,
    "-lang=c",
    "-inline noauto,deferred",
    "-str reuse,readonly",
    "-sdata 0",
    "-sdata2 0",
    "-use_lmw_stmw on",
]

# CRI Sofdec's SFD library (src/CRI/sfd_*.c, 0x803ED5D8-0x803F90A8, wave 45 agent c6): C built
# with CodeWarrior GC 2.7 (the library banner says "MW2407"), -O4,p, stmw/lmw, deferred inlining
# without automatic inlining (functions and .bss objects come out in reverse definition order: a
# module's entry table lists its init first and the init sits at the end of its file; CRI/sfd_lib.c's
# init addresses its .bss from one pooled base in that order; retail calls small functions of the
# same file, e.g. CRI/sfd_sfh.c's fn_803F1060, where -inline auto would expand them; the few that
# are expanded are wrapped in #pragma auto_inline on), no small data (globals and constants are
# addressed with lis/addi from .bss and .rodata).
cflags_cri_sfdlib = [
    *cflags_base,
    "-lang=c",
    "-use_lmw_stmw on",
    "-inline noauto,deferred",
    "-sdata 0",
    "-sdata2 0",
]

# The Chao CSD 2D library (src/Game/csd*.cpp; see Game/csdAccess.cpp): game flags without RTTI and
# small data, with automatic inlining one level deep and no deferred inlining, so functions come out
# in definition order.
cflags_csd = [
    *cflags_base,
    "-O4,s",
    "-use_lmw_stmw on",
    "-str reuse,readonly",
    "-inline auto,level=1",
    "-sdata 0",
    "-sdata2 0",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Include",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include",
]

# The Chao CSD library's RenderWare layer ("libcsd_rw" in its assert messages; Game/csdTexListRW.cpp
# and the units around it): the library's flags with deferred inlining, so functions come out in
# reverse definition order and are inlined into functions defined before them.
cflags_csd_rw = [
    *cflags_csd,
    "-inline deferred",
]

# Sonic Team's engine libraries between the MSL/CRI libraries and RenderWare (0x8040ABC8-0x8043AA7C):
# the game flags with C++ exceptions on (their functions have exception tables).
cflags_sonicteam_eh = [
    *cflags_game_cpp,
    "-Cpp_exceptions on",
]

# Sonic Team's effect library (Effect::System, between the MSL/CRI libraries and RenderWare; see
# Game/EffectManager.cpp): the game flags without small data and with C++ exceptions (its units
# have exception tables, and boost's shared_count catches allocation failures).
cflags_effect = [
    *cflags_base,
    "-O4,s",
    "-use_lmw_stmw on",
    "-str reuse,readonly",
    "-RTTI on",
    "-inline noauto,level=1,deferred",
    "-sdata 0",
    "-sdata2 0",
    "-Cpp_exceptions on",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Include",
    "-i src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include",
]

# The same without pooled data (Game/EffectObject.cpp, Game/EffectCommandExec.cpp,
# Game/EffectParticle.cpp, Game/EffectRay.cpp): retail
# addresses every float constant of .rodata on its own (lis/lfs per use); with -pool on, GC/2.7
# keeps a base register for the unit's constants instead.
cflags_effect_nopool = [
    *cflags_effect,
    "-pool off",
]

# Sonic Team's effect library (Effect::System and Effect::RW3, between MSL/CRI and RenderWare; see
# Game/EffectLocus.cpp): the game flags with C++ exceptions (the units have exception tables) and
# without small data (their constants are in .rodata and their RTTI records in .data).
cflags_effect_lib = [
    *cflags_game_cpp,
    "-Cpp_exceptions on",
    "-sdata 0",
    "-sdata2 0",
    "-pool off",
]

# MetroTRK, the debugger nub (TRK_MINNOW_DOLPHIN.a): the Metrowerks library flags without small
# data (its globals are addressed absolutely), with deferred inlining (functions come out in
# reverse definition order) and with strings kept apart instead of pooled per unit.
cflags_trk = [
    *cflags_runtime,
    "-sdata 0",
    "-sdata2 0",
    "-inline deferred",
    "-str reuse,nopool,readonly",
]

# The debugger-connection glue linked with the nub (the DDH and GDEV drivers and their helpers):
# the same, but with small data.
cflags_trk_cc = [
    *cflags_runtime,
    "-inline deferred",
    "-str reuse,nopool,readonly",
]

# REL flags
cflags_rel = [
    *cflags_base,
    "-sdata 0",
    "-sdata2 0",
]

config.linker_version = "GC/2.7"

# Sets unused, uninitialized padding bytes of an object's exception tables to retail's, in place
# (tools/extabpad.py). The template's own `extab_padding` option rewrites the object with
# `dtk extab clean`, which loses the flag that makes the linker keep a pooled data section whole
# (Runtime.PPCEABI.H/Gecko_ExceptionPPC.cp's strings), so that unit uses this step instead. The
# step runs after the compile and before the link ("post-compile").
config.custom_build_rules = [
    {
        "name": "extab_pad",
        "command": "$python tools/extabpad.py $in $out $pads",
        "description": "EXTABPAD $in",
    },
    {
        "name": "tail_code",
        "command": "$python tools/tailcode.py $in $out $funcs",
        "description": "TAILCODE $in",
    },
]
config.custom_build_steps = {
    "post-compile": [
        {
            "rule": "extab_pad",
            "inputs": Path("build") / config.version / "src" / "Runtime.PPCEABI.H" / "Gecko_ExceptionPPC.o",
            "outputs": Path("build") / config.version / "Gecko_ExceptionPPC.extabpad",
            "implicit": Path("tools") / "extabpad.py",
            "variables": {"pads": "__unexpected:0x1A=0255"},
        },
    ],
}

# Moves functions' code to the end of a unit's .text, in place (tools/tailcode.py). Retail's effect
# library has the code of these out-of-line copies after the unit's own functions while their
# exception records stay where the compiler generated them, right behind the record of the
# function that first needed them (the index follows the code). That is what the linker makes of a
# function in a code section of its own, so the original build evidently emitted these copies
# that way; GC/2.7 writes every function into the unit's one .text right behind its record, so
# the step moves the code after the compile ("post-compile"). The functions go last in the order
# given. See docs/research-notes.md ("Exception records out of step with the code").
tail_code = {
    "Game/EffectObject": [
        "__dt__Q36Effect6System17EffectCommandExecFv",
        "__dl__Q36Effect6System17EffectCommandExecFPv",
        "__dl__Q36Effect6System22UnkEffectPool_8042A344FPv",
        "__dt__Q36Effect6System15EffCmd3DVelExecFv",
        "__dt__Q36Effect6System15EffCmd3DRotExecFv",
        "__dt__Q36Effect6System15EffCmd3DPosExecFv",
    ],
    "Game/EffectParticle": ["__dl__Q36Effect6System22EffectParticleExecUnitFPv"],
    "Game/EffectRay": ["__dl__Q36Effect6System17EffectRayExecUnitFPv"],
    "Game/EffectLocus": ["__dl__Q36Effect6System19EffectLocusExecUnitFPv"],
    "Game/EffectLensFlareRW3": ["__ct__Q36Effect3RW326UnkLensFlareParam_8043232CFUcUcUc"],
    "Game/EffectManagerRW3": ["__dl__Q36Effect6System13EffectElementFPv"],
    # vector<void *>::reserve after the forward copy it calls, and the vector members behind it
    # (see the unit's header comment).
    "Game/FleetHolder": [
        "reserve__Q23std32vector<Pv,Q23std13allocator<Pv>>FUl",
        "erase__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>FPQ25boost22shared_ptr<9EggCannon>",
        "destroy__Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>FPQ25boost22shared_ptr<9EggCannon>",
        "first__Q23std70__vec_cap_pair<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>Fv",
        "copy<PQ25boost22shared_ptr<9EggCannon>,PQ25boost22shared_ptr<9EggCannon>>__3stdFPQ25boost22shared_ptr<9EggCannon>PQ25boost22shared_ptr<9EggCannon>PQ25boost22shared_ptr<9EggCannon>",
        "__copy<PQ25boost22shared_ptr<9EggCannon>,PQ25boost22shared_ptr<9EggCannon>>__3stdFPQ25boost22shared_ptr<9EggCannon>PQ25boost22shared_ptr<9EggCannon>PQ25boost22shared_ptr<9EggCannon>",
        "__as__Q25boost22shared_ptr<9EggCannon>FRCQ25boost22shared_ptr<9EggCannon>",
        "insert_n__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>FPQ25boost22shared_ptr<9EggCannon>UlRCQ25boost22shared_ptr<9EggCannon>",
        "__vec_swap<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>__3stdFRQ23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>RQ23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>",
        "swap__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>FRQ23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>",
        "__vec_swap<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>__3stdFRQ23std70__vec_cap_pair<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>RQ23std70__vec_cap_pair<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>",
        "swap__Q23std70__vec_cap_pair<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>FRQ23std70__vec_cap_pair<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>",
        "swap__Q23std73__vec_cap_storage<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>FRQ23std73__vec_cap_storage<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>",
        "allocate__Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>FUlPCv",
        "second__Q23std70__vec_cap_pair<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>Fv",
        "__ct__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>FRCQ23std43allocator<Q25boost22shared_ptr<9EggCannon>>",
        "__ct__Q23std70__vec_cap_pair<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>FRCQ23std43allocator<Q25boost22shared_ptr<9EggCannon>>Ul",
        "__ct__Q23std73__vec_cap_storage<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>FRCQ23std43allocator<Q25boost22shared_ptr<9EggCannon>>Ul",
        "fill_n<PQ25boost22shared_ptr<9EggCannon>,Ul,Q25boost22shared_ptr<9EggCannon>>__3stdFPQ25boost22shared_ptr<9EggCannon>UlRCQ25boost22shared_ptr<9EggCannon>",
        "copy_backward<PQ25boost22shared_ptr<9EggCannon>,PQ25boost22shared_ptr<9EggCannon>>__3stdFPQ25boost22shared_ptr<9EggCannon>PQ25boost22shared_ptr<9EggCannon>PQ25boost22shared_ptr<9EggCannon>",
        "__copy_backward<PQ25boost22shared_ptr<9EggCannon>,PQ25boost22shared_ptr<9EggCannon>>__3stdFPQ25boost22shared_ptr<9EggCannon>PQ25boost22shared_ptr<9EggCannon>PQ25boost22shared_ptr<9EggCannon>",
        "construct__Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>FPQ25boost22shared_ptr<9EggCannon>RCQ25boost22shared_ptr<9EggCannon>",
        "__ct__Q25boost22shared_ptr<9EggCannon>FRCQ25boost22shared_ptr<9EggCannon>",
        "capacity__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>CFv",
        "second__Q23std70__vec_cap_pair<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>CFv",
        "max_size__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>CFv",
        "max_size__Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>CFv",
        "first__Q23std70__vec_cap_pair<Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>,Ul>CFv",
        "reserve__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>FUl",
        "destroy_all__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>Fv",
        "__dt__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>Fv",
        "data__Q23std96__vec_base<Q25boost22shared_ptr<9EggCannon>,Q23std43allocator<Q25boost22shared_ptr<9EggCannon>>>Fv",
        "__sinit_FleetHolder_cpp",
    ],
    # The list members the range insert asks for, between the bound callback's instances in retail
    # (see the unit's header comment).
    "Game/PlayerCharaColliImpl": [
        "insert<Q23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>>__Q23std85__list_imp<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>FQ23std90__list_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>Q23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>Q23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>Q23std16__list_input_tag",
        "splice__Q23std85__list_imp<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>FQ23std90__list_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>RQ23std85__list_imp<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>",
        "__ct<Q23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>>__Q23std86__list_base<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>FQ23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>Q23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>RCQ23std97__list_value_allocator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>",
        "__cl__Q25boost86function1<v,RQ26Player18CollisionEventArgs,Q23std34allocator<Q25boost13function_base>>CFRQ26Player18CollisionEventArgs",
        "init<Q23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>>__Q23std86__list_base<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>FQ23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>Q23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>",
        "do_splice__Q23std85__list_imp<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>FQ23std90__list_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>RQ23std85__list_imp<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>",
        "__ct__Q23std85__list_imp<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>FRCQ23std97__list_value_allocator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>",
        "__ct__Q23std126__list_size_pair<Q23std97__list_value_allocator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>,Ul>FRCQ23std97__list_value_allocator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>Ul",
        "__ct__Q23std126__list_size_base<Q23std97__list_value_allocator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>,Ul>FRCQ23std97__list_value_allocator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>Ul",
        "__sinit_PlayerCharaColliImpl_cpp",
    ],
    # The vector, list, tree, RCPtr and string members GC/2.7 emits out of retail order (see the
    # unit's header comment), in retail order behind the unit's code.
    "Game/TPjsCsd": [
        "destroy_all__Q23std80__vec_base<Q213TPjsSceneTour6Motion,Q23std35allocator<Q213TPjsSceneTour6Motion>>Fv",
        "__dt__Q23std80__vec_base<Q213TPjsSceneTour6Motion,Q23std35allocator<Q213TPjsSceneTour6Motion>>Fv",
        "data__Q23std80__vec_base<Q213TPjsSceneTour6Motion,Q23std35allocator<Q213TPjsSceneTour6Motion>>Fv",
        "destroy_all__Q23std92__vec_base<28UnkCsdSceneSetEntry_8003D5D8,Q23std41allocator<28UnkCsdSceneSetEntry_8003D5D8>>Fv",
        "__dt__Q23std92__vec_base<28UnkCsdSceneSetEntry_8003D5D8,Q23std41allocator<28UnkCsdSceneSetEntry_8003D5D8>>Fv",
        "data__Q23std92__vec_base<28UnkCsdSceneSetEntry_8003D5D8,Q23std41allocator<28UnkCsdSceneSetEntry_8003D5D8>>Fv",
        "erase__Q23std50__list_imp<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>FQ23std55__list_iterator<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>Q23std55__list_iterator<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>",
        "sz__Q23std50__list_imp<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>Fv",
        "node_alloc__Q23std50__list_imp<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>Fv",
        "destroy__Q23std62__list_value_allocator<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>FPQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>",
        "alloc__Q23std50__list_imp<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>Fv",
        "__ct__Q23std50__list_imp<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>Fv",
        "__ct__Q23std107__list_end_pair<Q23std82__list_node_allocator<Q23std51__list_node<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>>FRCQ23std82__list_node_allocator<Q23std51__list_node<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>",
        "__ct__Q23std82__list_node_allocator<Q23std51__list_node<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>FRCQ23std82__list_node_allocator<Q23std51__list_node<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>",
        "__ct__Q23std91__list_size_pair<Q23std62__list_value_allocator<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Ul>FUl",
        "__ct__Q23std91__list_size_base<Q23std62__list_value_allocator<Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Ul>FUl",
        "erase__Q23std45__list_imp<Q34Chao3CSD20UnkSReorder_8003E874>FQ23std50__list_iterator<Q34Chao3CSD20UnkSReorder_8003E874>Q23std50__list_iterator<Q34Chao3CSD20UnkSReorder_8003E874>",
        "sz__Q23std45__list_imp<Q34Chao3CSD20UnkSReorder_8003E874>Fv",
        "node_alloc__Q23std45__list_imp<Q34Chao3CSD20UnkSReorder_8003E874>Fv",
        "alloc__Q23std45__list_imp<Q34Chao3CSD20UnkSReorder_8003E874>Fv",
        "__rf__Q23std50__list_iterator<Q34Chao3CSD20UnkSReorder_8003E874>CFv",
        "__ct__Q23std45__list_imp<Q34Chao3CSD20UnkSReorder_8003E874>Fv",
        "__ct__Q23std102__list_end_pair<Q23std77__list_node_allocator<Q23std46__list_node<Q34Chao3CSD20UnkSReorder_8003E874>>>FRCQ23std77__list_node_allocator<Q23std46__list_node<Q34Chao3CSD20UnkSReorder_8003E874>>",
        "__ct__Q23std77__list_node_allocator<Q23std46__list_node<Q34Chao3CSD20UnkSReorder_8003E874>>FRCQ23std77__list_node_allocator<Q23std46__list_node<Q34Chao3CSD20UnkSReorder_8003E874>>",
        "__ct__Q23std86__list_size_pair<Q23std57__list_value_allocator<Q34Chao3CSD20UnkSReorder_8003E874>,Ul>FUl",
        "__ct__Q23std86__list_size_base<Q23std57__list_value_allocator<Q34Chao3CSD20UnkSReorder_8003E874>,Ul>FUl",
        "__as__Q34Chao3CSD9RCPtr<Uc>FRCQ34Chao3CSD9RCPtr<Uc>",
        "Assign__Q34Chao3CSD9RCPtr<Uc>FRCQ34Chao3CSD9RCPtr<Uc>",
        "destroy__Q23std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>FPQ33std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>4node",
        "__dt__Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>Fv",
        "deallocate__Q23std252__tree_node_allocator<Q33std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>4node>FPQ33std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>4nodeUl",
        "node_alloc__Q23std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>Fv",
        "destroy__Q23std81__tree_value_allocator<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>FPQ23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>",
        "value_alloc__Q23std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>Fv",
        "__ct__Q23std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>FRCQ34Chao3CSD20UnkLessName_8003F0A8RCQ23std81__tree_value_allocator<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>",
        "begin_node__Q23std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>Fv",
        "__ct<Q34Chao3CSD20UnkLessName_8003F0A8>__Q23std128__tree_begin_pair<Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare>FRCQ34Chao3CSD20UnkLessName_8003F0A8",
        "__ct__Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compareFRCQ34Chao3CSD20UnkLessName_8003F0A8",
        "__ct__Q23std278__tree_end_pair<Q23std252__tree_node_allocator<Q33std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>4node>>FRCQ23std252__tree_node_allocator<Q33std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>4node>",
        "__ct__Q23std281__tree_end_node_of<Q23std252__tree_node_allocator<Q33std215__multi_tree<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std86multimap<PCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q34Chao3CSD20UnkLessName_8003F0A8>13value_compare,Q34Chao3CSD20UnkLessName_8003F0A8>4node>>Fv",
        "__ct__Q23std110__tree_size_pair<Q23std81__tree_value_allocator<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>,Ul>FRCQ23std81__tree_value_allocator<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>Ul",
        "__ct__Q23std110__tree_size_base<Q23std81__tree_value_allocator<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>,Ul>FRCQ23std81__tree_value_allocator<Q23std49pair<CPCc,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>Ul",
        "destroy__Q23std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>FPQ33std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>4node",
        "__dt__Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>Fv",
        "deallocate__Q23std210__tree_node_allocator<Q33std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>4node>FPQ33std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>4nodeUl",
        "node_alloc__Q23std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>Fv",
        "destroy__Q23std79__tree_value_allocator<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>FPQ23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>",
        "value_alloc__Q23std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>Fv",
        "__ct__Q23std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>FRCQ23std7less<f>RCQ23std79__tree_value_allocator<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>",
        "begin_node__Q23std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>Fv",
        "__ct<Q23std7less<f>>__Q23std107__tree_begin_pair<Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare>FRCQ23std7less<f>",
        "__ct__Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compareFRCQ23std7less<f>",
        "__ct__Q23std236__tree_end_pair<Q23std210__tree_node_allocator<Q33std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>4node>>FRCQ23std210__tree_node_allocator<Q33std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>4node>",
        "__ct__Q23std239__tree_end_node_of<Q23std210__tree_node_allocator<Q33std173__multi_tree<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>,Q33std65multimap<f,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>,Q23std7less<f>>13value_compare,Q23std7less<f>>4node>>Fv",
        "__ct__Q23std108__tree_size_pair<Q23std79__tree_value_allocator<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>,Ul>FRCQ23std79__tree_value_allocator<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>Ul",
        "__ct__Q23std108__tree_size_base<Q23std79__tree_value_allocator<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>,Ul>FRCQ23std79__tree_value_allocator<Q23std47pair<Cf,Q34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>>>Ul",
        "assign__Q23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>FRCQ23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>UlUl",
        "begin__Q23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>CFv",
        "__ct__Q23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>FRCQ23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>",
        "length__Q23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>CFv",
        "__ct__Q33std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>10__cap_pairFRCQ33std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>10__cap_pair",
        "__init<PCc>__Q23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>FPCcPCcRCQ23std12allocator<c>Q23std20forward_iterator_tag",
        "replace__Q23std59basic_string<c,Q23std14char_traits<c>,Q23std12allocator<c>>FUlUlUlc",
        "__fill_chars<c>__3stdFPcUlc",
    ],
    # The local boost instances, in retail order behind the unit's own code.
    "Game/EffectManager": [
        "__dt__Q35boost6detail113sp_counted_base_impl<PQ36Effect6System13EffectElement,Q25boost48checked_deleter<Q36Effect6System13EffectElement>>Fv",
        "__ct<PQ36Effect6System13EffectElement,Q25boost48checked_deleter<Q36Effect6System13EffectElement>>__Q35boost6detail12shared_countFPQ36Effect6System13EffectElementQ25boost48checked_deleter<Q36Effect6System13EffectElement>",
        "__ct__Q35boost6detail113sp_counted_base_impl<PQ36Effect6System13EffectElement,Q25boost48checked_deleter<Q36Effect6System13EffectElement>>FPQ36Effect6System13EffectElementQ25boost48checked_deleter<Q36Effect6System13EffectElement>",
        "dispose__Q35boost6detail113sp_counted_base_impl<PQ36Effect6System13EffectElement,Q25boost48checked_deleter<Q36Effect6System13EffectElement>>Fv",
        "get_deleter__Q35boost6detail113sp_counted_base_impl<PQ36Effect6System13EffectElement,Q25boost48checked_deleter<Q36Effect6System13EffectElement>>FRCQ23std9type_info",
        "__eq<Q36Effect6System13EffectElement,Q36Effect6System13EffectElement>__5boostFRCQ25boost43shared_ptr<Q36Effect6System13EffectElement>RCQ25boost43shared_ptr<Q36Effect6System13EffectElement>",
        "__ct<Q36Effect6System13EffectElement>__Q25boost43shared_ptr<Q36Effect6System13EffectElement>FPQ36Effect6System13EffectElement",
        "__ct<Q36Effect6System13EffectElement>__Q25boost41weak_ptr<Q36Effect6System13EffectElement>FRCQ25boost43shared_ptr<Q36Effect6System13EffectElement>",
        "__cl__Q25boost48checked_deleter<Q36Effect6System13EffectElement>CFPQ36Effect6System13EffectElement",
    ],
}
for unit, funcs in tail_code.items():
    config.custom_build_steps["post-compile"].append(
        {
            "rule": "tail_code",
            "inputs": Path("build") / config.version / "src" / f"{unit}.o",
            "outputs": Path("build") / config.version / f"{unit.split('/')[-1]}.tailcode",
            "implicit": Path("tools") / "tailcode.py",
            "variables": {"funcs": " ".join(funcs)},
        }
    )


# Helper function for Dolphin libraries
def DolphinLib(lib_name: str, objects: List[Object]) -> Dict[str, Any]:
    return {
        "lib": lib_name,
        "mw_version": "GC/1.2.5n",
        "cflags": cflags_base,
        "progress_category": "sdk",
        "objects": objects,
    }


# Helper function for REL script objects
def Rel(lib_name: str, objects: List[Object]) -> Dict[str, Any]:
    return {
        "lib": lib_name,
        "mw_version": "GC/1.3.2",
        "cflags": cflags_rel,
        "progress_category": "game",
        "objects": objects,
    }


Matching = True                   # Object matches and should be linked
NonMatching = False               # Object does not match and should not be linked
Equivalent = config.non_matching  # Object should be linked when configured with --non-matching


# Object is only matching for specific versions
def MatchingFor(*versions):
    return config.version in versions


config.warn_missing_config = True
config.warn_missing_source = False
config.libs = [
    {
        "lib": "Runtime.PPCEABI.H",
        "mw_version": "GC/2.7",
        "cflags": cflags_runtime,
        "progress_category": "sdk",  # str | List[str]
        "objects": [
            Object(Matching, "Runtime.PPCEABI.H/__mem.c"),
            Object(Matching, "Runtime.PPCEABI.H/__va_arg.c"),
            Object(Matching, "Runtime.PPCEABI.H/global_destructor_chain.c"),
            Object(Matching, "Runtime.PPCEABI.H/CPlusLibPPC.cp"),
            Object(Matching, "Runtime.PPCEABI.H/New.cp", cflags=cflags_runtime_cpp),
            Object(Matching, "Runtime.PPCEABI.H/NMWException.cp", cflags=cflags_runtime_cpp),
            Object(Matching, "Runtime.PPCEABI.H/ptmf.c"),
            Object(Matching, "Runtime.PPCEABI.H/MWRTTI.cp", cflags=cflags_runtime_cpp),
            Object(Matching, "Runtime.PPCEABI.H/runtime.c"),
            Object(Matching, "Runtime.PPCEABI.H/__init_cpp_exceptions.cpp"),
            # The two unused bytes of __unexpected's catch (...) action are uninitialized in the
            # compiler's output; the extab_pad step (custom_build_steps, above) sets them to retail's.
            Object(Matching, "Runtime.PPCEABI.H/Gecko_ExceptionPPC.cp", cflags=cflags_runtime_cpp),
            # Its two messages are separate objects in .rodata, not one pooled string table.
            Object(Matching, "Runtime.PPCEABI.H/GCN_mem_alloc.c", cflags=[*cflags_runtime, "-str nopool"]),
        ],
    },
    {
        "lib": "MSL_C.PPCEABI.bare.H",
        "mw_version": "GC/2.7",
        "cflags": cflags_msl,
        "progress_category": "sdk",
        "objects": [
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/abort_exit.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/alloc.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/ansi_files.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/ansi_fp.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/arith.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/bsearch.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/buffer_io.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/char_io.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/PPC_EABI/SRC/critical_regions.gamecube.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/ctype.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/direct_io.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/errno.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/file_io.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/FILE_POS.C"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/locale.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/mbstring.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/mem.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/mem_funcs.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/misc_io.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/printf.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/qsort.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/scanf.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/signal.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/string.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/strtold.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/strtoul.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/wchar_io.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/float.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/PPC_EABI/SRC/uart_console_io_gcn.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/e_acos.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/e_asin.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/e_atan2.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/e_fmod.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/e_log.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/e_log10.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/e_pow.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/e_rem_pio2.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/k_cos.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/k_rem_pio2.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/k_sin.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/k_tan.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_atan.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_ceil.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_copysign.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_cos.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_floor.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_frexp.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_ldexp.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_modf.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_sin.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/s_tan.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/w_acos.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/w_asin.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/w_atan2.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/w_fmod.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/w_log.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/w_log10.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/w_pow.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/e_sqrt.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/PPC_EABI/SRC/math_ppc.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common_Embedded/Math/Double_precision/w_sqrt.c"),
            Object(Matching, "PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/extras.c"),
        ],
    },
    {
        "lib": "TRK_MINNOW_DOLPHIN",
        "mw_version": "GC/2.7",
        "cflags": cflags_trk,
        "progress_category": "sdk",
        "objects": [
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/mainloop.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/nubevent.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/nubinit.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/msg.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/msgbuf.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/serpoll.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/usr_put.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/dispatch.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/msghndlr.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/support.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/mutex_TRK.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Portable/notify.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Processor/ppc/Generic/flush_cache.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Processor/ppc/Generic/mem_TRK.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Processor/ppc/Generic/targimpl.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Processor/ppc/Export/targsupp.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Processor/ppc/Generic/mpc_7xx_603e.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Processor/ppc/Generic/__exception.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Os/dolphin/dolphin_trk.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Os/dolphin/main_TRK.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Os/dolphin/dolphin_trk_glue.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Os/dolphin/targcont.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Os/dolphin/target_options.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Os/dolphin/mslsupp.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/MetroTRK/Os/dolphin/UDP_Stubs.c"),
            Object(Matching, "TRK_MINNOW_DOLPHIN/gamedev/cust_connection/cc/exi2/GCN/EXI2_DDH_GCN/main.c", cflags=cflags_trk_cc),
            Object(Matching, "TRK_MINNOW_DOLPHIN/gamedev/cust_connection/utils/common/CircleBuffer.c", cflags=cflags_trk_cc),
            Object(Matching, "TRK_MINNOW_DOLPHIN/gamedev/cust_connection/cc/exi2/GCN/EXI2_GDEV_GCN/main.c", cflags=cflags_trk_cc),
            Object(Matching, "TRK_MINNOW_DOLPHIN/gamedev/cust_connection/utils/common/MWTrace.c", cflags=cflags_trk_cc),
            Object(Matching, "TRK_MINNOW_DOLPHIN/gamedev/cust_connection/utils/gc/MWCriticalSection_gc.cpp", cflags=cflags_trk_cc),
        ],
    },
    DolphinLib(
        "ai",
        [
            Object(Matching, "dolphin/ai/ai.c"),
        ],
    ),
    DolphinLib(
        "ar",
        [
            Object(Matching, "dolphin/ar/ar.c"),
            Object(Matching, "dolphin/ar/arq.c"),
        ],
    ),
    DolphinLib(
        "ax",
        [
            Object(Matching, "dolphin/ax/AX.c"),
            Object(Matching, "dolphin/ax/AXAlloc.c"),
            Object(Matching, "dolphin/ax/AXAux.c"),
            Object(Matching, "dolphin/ax/AXCL.c"),
            Object(Matching, "dolphin/ax/AXOut.c"),
            Object(Matching, "dolphin/ax/AXSPB.c"),
            Object(Matching, "dolphin/ax/AXVPB.c"),
            Object(Matching, "dolphin/ax/AXProf.c"),
            Object(Matching, "dolphin/ax/AXComp.c"),
            Object(Matching, "dolphin/ax/DSPCode.c"),
        ],
    ),
    DolphinLib(
        "dsp",
        [
            Object(Matching, "dolphin/dsp/dsp.c"),
            Object(Matching, "dolphin/dsp/dsp_debug.c"),
            Object(Matching, "dolphin/dsp/dsp_task.c"),
        ],
    ),
    DolphinLib(
        "axfx",
        [
            Object(Matching, "dolphin/axfx/chorus.c"),
            Object(Matching, "dolphin/axfx/reverb_hi.c"),
            Object(Matching, "dolphin/axfx/reverb_std.c"),
            Object(Matching, "dolphin/axfx/delay.c"),
            Object(Matching, "dolphin/axfx/AXFXHooks.c"),
        ],
    ),
    DolphinLib(
        "pad",
        [
            Object(Matching, "dolphin/pad/Pad.c"),
        ],
    ),
    DolphinLib(
        "si",
        [
            Object(Matching, "dolphin/si/SIBios.c"),
            Object(Matching, "dolphin/si/SISamplingRate.c"),
        ],
    ),
    DolphinLib(
        "card",
        [
            Object(Matching, "dolphin/card/CARDBios.c"),
            Object(Matching, "dolphin/card/CARDUnlock.c"),
            Object(Matching, "dolphin/card/CARDRdwr.c"),
            Object(Matching, "dolphin/card/CARDBlock.c"),
            Object(Matching, "dolphin/card/CARDDir.c"),
            Object(Matching, "dolphin/card/CARDCheck.c"),
            Object(Matching, "dolphin/card/CARDMount.c"),
            Object(Matching, "dolphin/card/CARDFormat.c"),
            Object(Matching, "dolphin/card/CARDOpen.c"),
            Object(Matching, "dolphin/card/CARDCreate.c"),
            Object(Matching, "dolphin/card/CARDRead.c"),
            Object(Matching, "dolphin/card/CARDWrite.c"),
            Object(Matching, "dolphin/card/CARDDelete.c"),
            Object(Matching, "dolphin/card/CARDStat.c"),
            Object(Matching, "dolphin/card/CARDNet.c"),
        ],
    ),
    DolphinLib(
        "mix",
        [
            Object(Matching, "dolphin/mix/MIX.c"),
        ],
    ),
    DolphinLib(
        "vi",
        [
            Object(Matching, "dolphin/vi/vi.c"),
        ],
    ),
    DolphinLib(
        "base",
        [
            Object(Matching, "dolphin/base/PPCArch.c"),
        ],
    ),
    DolphinLib(
        "db",
        [
            Object(Matching, "dolphin/db/db.c"),
        ],
    ),
    DolphinLib(
        "os",
        [
            Object(Matching, "dolphin/os/OS.c"),
            Object(Matching, "dolphin/os/OSAlarm.c"),
            Object(Matching, "dolphin/os/OSAlloc.c"),
            Object(Matching, "dolphin/os/OSArena.c"),
            Object(Matching, "dolphin/os/OSAudioSystem.c"),
            Object(Matching, "dolphin/os/OSCache.c"),
            Object(Matching, "dolphin/os/OSContext.c"),
            Object(Matching, "dolphin/os/OSError.c"),
            Object(Matching, "dolphin/os/OSExec.c"),
            Object(Matching, "dolphin/os/OSFatal.c"),
            Object(Matching, "dolphin/os/OSFont.c"),
            Object(Matching, "dolphin/os/OSInterrupt.c"),
            Object(Matching, "dolphin/os/OSLink.c"),
            Object(Matching, "dolphin/os/OSMemory.c"),
            Object(Matching, "dolphin/os/OSMutex.c"),
            Object(Matching, "dolphin/os/OSReboot.c"),
            Object(Matching, "dolphin/os/OSReset.c"),
            Object(Matching, "dolphin/os/OSResetSW.c"),
            Object(Matching, "dolphin/os/OSRtc.c"),
            Object(Matching, "dolphin/os/OSSync.c"),
            Object(Matching, "dolphin/os/OSThread.c"),
            Object(Matching, "dolphin/os/OSTime.c"),
            Object(Matching, "dolphin/os/__start.c"),
            Object(Matching, "dolphin/os/__ppc_eabi_init.cpp"),
        ],
    ),
    DolphinLib(
        "mtx",
        [
            Object(Matching, "dolphin/mtx/mtx.c"),
            Object(Matching, "dolphin/mtx/mtx44.c"),
        ],
    ),
    DolphinLib(
        "dvd",
        [
            Object(Matching, "dolphin/dvd/dvdlow.c"),
            Object(Matching, "dolphin/dvd/dvdfs.c"),
            Object(Matching, "dolphin/dvd/dvd.c"),
            Object(Matching, "dolphin/dvd/dvdqueue.c"),
            Object(Matching, "dolphin/dvd/dvderror.c"),
            Object(Matching, "dolphin/dvd/dvdidutils.c"),
            Object(Matching, "dolphin/dvd/dvdFatal.c"),
            Object(Matching, "dolphin/dvd/fstload.c"),
        ],
    ),
    {
        # Same as the other Dolphin libraries, but GX was built without floating-point
        # contraction: retail keeps separate fmuls/fsubs where -fp_contract on fuses them.
        "lib": "gx",
        "mw_version": "GC/1.2.5n",
        "cflags": [*cflags_base, "-fp_contract off"],
        "progress_category": "sdk",
        "objects": [
            Object(Matching, "dolphin/gx/GXAttr.c"),
            Object(Matching, "dolphin/gx/GXBump.c"),
            Object(Matching, "dolphin/gx/GXDisplayList.c"),
            Object(Matching, "dolphin/gx/GXFifo.c"),
            Object(Matching, "dolphin/gx/GXFrameBuf.c"),
            Object(Matching, "dolphin/gx/GXGeometry.c"),
            Object(Matching, "dolphin/gx/GXInit.c"),
            Object(Matching, "dolphin/gx/GXLight.c"),
            Object(Matching, "dolphin/gx/GXMisc.c"),
            Object(Matching, "dolphin/gx/GXPerf.c"),
            Object(Matching, "dolphin/gx/GXPixel.c"),
            Object(Matching, "dolphin/gx/GXTev.c"),
            Object(Matching, "dolphin/gx/GXTexture.c"),
            Object(Matching, "dolphin/gx/GXTransform.c"),
        ],
    },
    DolphinLib(
        "amcstubs",
        [
            Object(Matching, "dolphin/amcstubs/AmcExi2Stubs.c"),
        ],
    ),
    DolphinLib(
        "odenotstub",
        [
            Object(Matching, "dolphin/odenotstub/odenotstub.c"),
        ],
    ),
    {
        # The debugger link driver was built with the unpatched 1.2.5 compiler: its epilogues
        # restore LR before the last saved register, which 1.2.5n does the other way round.
        "lib": "odemuexi2",
        "mw_version": "GC/1.2.5",
        "cflags": cflags_base,
        "progress_category": "sdk",
        "objects": [
            Object(Matching, "dolphin/odemuexi2/DebuggerDriver.c"),
        ],
    },
    DolphinLib(
        "exi",
        [
            Object(Matching, "dolphin/exi/EXIBios.c"),
            Object(Matching, "dolphin/exi/EXIUart.c"),
        ],
    ),
    {
        # CRI ADX/Sofdec middleware (0x803B61F0-0x8040ABC8, built Feb 28 2005), one unit per real
        # source file, in C. Each object names the flag set it was matched with. Middleware, so
        # counted with the SDK.
        "lib": "CRI",
        "mw_version": "GC/2.7",
        "cflags": cflags_base,
        "progress_category": "sdk",
        "objects": [
            Object(NonMatching, "CRI/axrna.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/axrna_err.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/cri_val.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/dct.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/gcci.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/mfci.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(NonMatching, "CRI/mps.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/mpv_pic.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/rnares.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_hdl.c", cflags=cflags_cri_sfd, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_hn.c", cflags=cflags_cri_sfd, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_pts.c", cflags=cflags_cri_sfd, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_strm6.c", cflags=cflags_cri_sfd, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_strm8.c", cflags=cflags_cri_sfd, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_time.c", cflags=cflags_cri_sfd, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_tmr.c", cflags=cflags_cri_sfd, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_tst.c", cflags=cflags_cri_sfd, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfh_info.c", cflags=cflags_cri_sfd, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfx.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfxa.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(NonMatching, "CRI/sfxcnv.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfxtag.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfxsud.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfxz.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/sud.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            # 0x80401744-0x8040ABC8 (share c8): the end of SFH, Sofdec's timer/arithmetic file, the MWSFD player
            # library (MWSFD/GC Ver.3.50) and CFT (CRI CFT/GC Ver.1.72).
            Object(Matching, "CRI/sfh.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/sftmr.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/mwsffrm.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/mwsflib.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/mwsfsfx.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/mwsfcre.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/mwsfd.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/mwsfply.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/mwsfsvr.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/mwstm.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(NonMatching, "CRI/cft.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(NonMatching, "CRI/cftcnv.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_adx.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_hdr.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_lib.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_m05.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_m0a.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_mps.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            Object(NonMatching, "CRI/sfd_mpv.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_mpvtbl.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_sfh.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            Object(Matching, "CRI/sfd_sj.c", cflags=cflags_cri_sfdlib, mw_version="GC/2.7"),
            # Range c4 (wave 45): CRI MPV, 0x803D6FC0..0x803E0CB4.
            Object(Matching, "CRI/mpv_ver.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_sc.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_skip.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_err.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_api.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_dec.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_lib.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_mc.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_vlctbl.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_vlc.c", cflags=cflags_cri_mpv),
            Object(NonMatching, "CRI/mpv_idct.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_gc.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/mpv_mc2.c", cflags=cflags_cri_mpv),
            Object(Matching, "CRI/adxt_init.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adxsjd.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adxb_wav.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adxb_ahx.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adxb_aiff.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adxb_au.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adxb.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adxb_spsd.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adx_sjsel.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adx_crs.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adx_dcd.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adx_err.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adxt_svr.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adx_enc.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adx_encd.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adx_stmf.c", cflags=cflags_cri_adx),
            Object(Matching, "CRI/adxt.c", cflags=cflags_cri_sf),
            Object(Matching, "CRI/adxt_exec.c", cflags=cflags_cri_sf),
            Object(Matching, "CRI/mpv_optstub.c", cflags=cflags_cri_mpv, mw_version="GC/2.7"),
            Object(Matching, "CRI/mpv_coef.c", cflags=cflags_cri_mpv, mw_version="GC/2.7"),
            Object(Matching, "CRI/adx_dhn.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/adx_gc.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/adx_gcsdk.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(NonMatching, "CRI/adx_adpcm.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/adxf_init.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/adx_fs.c", cflags=cflags_cri_sf, mw_version="GC/2.7"),
            Object(Matching, "CRI/cvfs.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/lsc_api.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/lsc.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/sj_crs.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/sj_mem.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/sj_rbf.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/sj_x.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/cri_utl.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
            Object(Matching, "CRI/svm.c", cflags=cflags_cri_adx, mw_version="GC/2.7"),
        ],
    },
    {
        # Gadget units. They have no splits yet, so none is linked.
        "lib": "Game",
        "mw_version": "GC/2.7",
        "cflags": cflags_game_cpp,
        "progress_category": "game",
        "objects": [
            Object(Matching, "Game/ActStageController.cpp"),
            Object(Matching, "Game/AdbManager.cpp"),
            Object(Matching, "Game/AdjustCosRot.cpp"),
            Object(Matching, "Game/AdjustLinerLocal.cpp"),
            Object(Matching, "Game/AdjustLinerWorld.cpp"),
            Object(Matching, "Game/AdjustOnlyAov.cpp"),
            Object(Matching, "Game/AdvBase.cpp"),
            Object(Matching, "Game/AdvCsdCache.cpp"),
            Object(Matching, "Game/AdvCsdEffect.cpp"),
            Object(Matching, "Game/AdvFolder.cpp"),
            Object(Matching, "Game/AdvBattleMode.cpp"),
            Object(Matching, "Game/AdvBgm.cpp"),
            Object(Matching, "Game/AdvLogo.cpp"),
            Object(Matching, "Game/AdvMemoryCheck.cpp"),
            Object(Matching, "Game/AdvMessage.cpp"),
            Object(Matching, "Game/AdvMovie.cpp"),
            Object(Matching, "Game/AirBoltModel.cpp"),
            Object(Matching, "Game/AirWingModel.cpp"),
            Object(Matching, "Game/AdvOption.cpp"),
            Object(Matching, "Game/AdvPadInput.cpp"),
            Object(Matching, "Game/AdvPhaseManager.cpp"),
            Object(Matching, "Game/AdvStoryLibrary.cpp"),
            Object(Matching, "Game/AdvSelectMode.cpp"),
            Object(Matching, "Game/AdvStaffRoll.cpp"),
            Object(NonMatching, "Game/AdvStaffRollFont.cpp"),
            Object(Matching, "Game/AdvStaffRollMovie.cpp"),
            Object(Matching, "Game/AdvStaffRollText.cpp"),
            Object(Matching, "Game/AdvStageTable.cpp"),
            Object(Matching, "Game/AdvSynopsis.cpp"),
            Object(Matching, "Game/AdvTitle.cpp"),
            Object(Matching, "Game/Advertise.cpp"),
            Object(Matching, "Game/ArkCannon.cpp"),
            Object(Matching, "Game/ArkLaser.cpp"),
            Object(Matching, "Game/AudioChannel.cpp"),
            Object(Matching, "Game/AudioDataBank.cpp"),
            Object(Matching, "Game/AudioGCN.cpp"),
            Object(Matching, "Game/AudioListener.cpp"),
            Object(Matching, "Game/AudioLoopManagerTask.cpp"),
            Object(Matching, "Game/AudioManagerTask.cpp"),
            Object(Matching, "Game/AttackIgnorePool.cpp"),
            Object(Matching, "Game/AttackObject.cpp"),
            Object(Matching, "Game/BAGunShip.cpp"),
            Object(Matching, "Game/BAMine.cpp"),
            Object(Matching, "Game/BAShield.cpp"),
            Object(Matching, "Game/BASwitch.cpp"),
            Object(Matching, "Game/BDHologram.cpp"),
            Object(Matching, "Game/BackDrop.cpp"),
            Object(Matching, "Game/Balloon.cpp"),
            Object(Matching, "Game/BalloonGenerator.cpp"),
            Object(Matching, "Game/BaseDoor.cpp"),
            Object(Matching, "Game/BasicMessage.cpp"),
            Object(Matching, "Game/BDTrue.cpp"),
            Object(Matching, "Game/BirdBase.cpp"),
            Object(Matching, "Game/BirdModelBase.cpp"),
            Object(Matching, "Game/BitTable.cpp"),
            Object(Matching, "Game/BkChaos.cpp"),
            Object(Matching, "Game/BkChaosAI.cpp"),
            Object(Matching, "Game/BkGiant.cpp"),
            Object(Matching, "Game/BkGiantAI.cpp"),
            Object(Matching, "Game/BkLarva.cpp"),
            Object(Matching, "Game/BkNinja.cpp"),
            Object(Matching, "Game/BkNinjaAI.cpp"),
            Object(Matching, "Game/BkSoldier.cpp"),
            Object(Matching, "Game/BkSoldierAI.cpp"),
            Object(Matching, "Game/BkWingLarge.cpp"),
            Object(Matching, "Game/BkWingLargeAI.cpp"),
            Object(Matching, "Game/BkWingSmall.cpp"),
            Object(Matching, "Game/BkWingSmallAI.cpp"),
            Object(Matching, "Game/BkWorm.cpp"),
            Object(Matching, "Game/BkWormAI.cpp"),
            Object(Matching, "Game/BlackBull0210.cpp"),
            Object(Matching, "Game/BlackBull0210CtrlUnit.cpp"),
            Object(Matching, "Game/BlackBull0210ModeCtrlUnit.cpp"),
            Object(Matching, "Game/BlackBull0412.cpp"),
            Object(Matching, "Game/BlackBull0412CtrlUnit.cpp"),
            Object(Matching, "Game/BlackBull0412ModeCtrlUnit.cpp"),
            Object(Matching, "Game/BlackBullCtrlUnit.cpp"),
            Object(Matching, "Game/BlackDoomCtrlUnit.cpp"),
            Object(Matching, "Game/BlackDoom.cpp"),
            Object(Matching, "Game/BlackDoomCtrlUnitAlterEgo.cpp"),
            Object(Matching, "Game/BlackDoomModeCtrlUnit.cpp"),
            Object(Matching, "Game/BKTank.cpp"),
            Object(Matching, "Game/BKTankColi.cpp"),
            Object(Matching, "Game/BKTankController.cpp"),
            Object(Matching, "Game/BlastBreak.cpp"),
            Object(Matching, "Game/BlockChange.cpp"),
            Object(Matching, "Game/Bomb.cpp"),
            Object(Matching, "Game/BombingWall.cpp"),
            Object(Matching, "Game/BombServer.cpp"),
            Object(Matching, "Game/BoostThrowException.cpp"),
            Object(Matching, "Game/BossAfterCtrl.cpp"),
            Object(Matching, "Game/BossCallbackContainer.cpp"),
            Object(Matching, "Game/BossCameraLamborghini.cpp"),
            Object(Matching, "Game/BossCharaColli.cpp"),
            Object(Matching, "Game/BossCtrl.cpp"),
            Object(Matching, "Game/BossCtrlUnit.cpp"),
            Object(Matching, "Game/BossDesire.cpp"),
            Object(Matching, "Game/BossDesireManager.cpp"),
            Object(Matching, "Game/BossForceClear.cpp"),
            Object(Matching, "Game/BossMotion.cpp"),
            Object(Matching, "Game/BossRender.cpp"),
            Object(Matching, "Game/BossRootTask.cpp"),
            Object(Matching, "Game/BossSonic.cpp"),
            Object(Matching, "Game/BossSonicControlAI.cpp"),
            Object(Matching, "Game/BossSonicControlRestart.cpp"),
            Object(Matching, "Game/BossSonicDesireAttack.cpp"),
            Object(Matching, "Game/BossSonicDesireBase.cpp"),
            Object(Matching, "Game/BossSonicDesireCounterAttack.cpp"),
            Object(Matching, "Game/BossSonicDesireDodge.cpp"),
            Object(Matching, "Game/BossSonicDesireMove.cpp"),
            Object(Matching, "Game/BossSonicExecuter.cpp"),
            Object(Matching, "Game/BossSonicSonicTypeControl.cpp"),
            Object(Matching, "Game/BossSonicSubControlDodge.cpp"),
            Object(Matching, "Game/BossSonicSubControlJump.cpp"),
            Object(Matching, "Game/BossSonicTarget.cpp"),
            Object(Matching, "Game/BossSonicWork.cpp"),
            Object(Matching, "Game/BossTarget.cpp"),
            Object(Matching, "Game/BreakObj.cpp"),
            Object(Matching, "Game/BreakRoad.cpp"),
            Object(Matching, "Game/BreakWall.cpp"),
            Object(Matching, "Game/BreakableOrnament.cpp"),
            Object(Matching, "Game/BulletBase.cpp"),
            Object(Matching, "Game/BulletCannon.cpp"),
            Object(Matching, "Game/BulletCannonBomb.cpp"),
            Object(Matching, "Game/BulletChaosSpear.cpp"),
            Object(Matching, "Game/BulletDummy.cpp"),
            Object(Matching, "Game/BulletGun.cpp"),
            Object(Matching, "Game/BulletHitEffect.cpp"),
            Object(Matching, "Game/BulletHoming.cpp"),
            Object(Matching, "Game/BulletLaser.cpp"),
            Object(Matching, "Game/BulletManagerTask.cpp"),
            Object(Matching, "Game/BulletRing.cpp"),
            Object(Matching, "Game/BulletSatelliteLaser.cpp"),
            Object(Matching, "Game/BulletTypeTable.cpp"),
            Object(Matching, "Game/BulletUtil.cpp"),
            Object(Matching, "Game/Cage.cpp"),
            Object(Matching, "Game/CameraAdjust.cpp"),
            Object(Matching, "Game/CameraBlend.cpp"),
            Object(Matching, "Game/CameraFactory.cpp"),
            Object(Matching, "Game/CameraManager.cpp"),
            Object(Matching, "Game/CameraManagerUnit.cpp"),
            Object(Matching, "Game/CameraMode.cpp"),
            Object(Matching, "Game/CameraModeFixEye.cpp"),
            Object(Matching, "Game/CameraModeFixEye2.cpp"),
            Object(Matching, "Game/CameraModeFixLook.cpp"),
            Object(Matching, "Game/CameraModeFixLook2.cpp"),
            Object(Matching, "Game/CameraModeFixLookChar.cpp"),
            Object(Matching, "Game/CameraModeFree.cpp"),
            Object(Matching, "Game/CameraModeGeneral.cpp"),
            Object(Matching, "Game/CameraModeLookFront.cpp"),
            Object(Matching, "Game/CameraModeMtnViewer.cpp"),
            Object(Matching, "Game/CameraModeSetCamEdit.cpp"),
            Object(Matching, "Game/CameraModeSetEditor.cpp"),
            Object(Matching, "Game/CameraModeStop.cpp"),
            Object(Matching, "Game/CameraModeTestPlayer.cpp"),
            Object(Matching, "Game/CameraModeTestPlayerNoRot.cpp"),
            Object(Matching, "Game/CameraModeUser.cpp"),
            Object(Matching, "Game/CameraMotion.cpp"),
            Object(Matching, "Game/CameraMotionPlay.cpp"),
            Object(Matching, "Game/CameraProjection.cpp"),
            Object(Matching, "Game/CameraRender.cpp"),
            Object(Matching, "Game/CameraScreenSet.cpp"),
            Object(Matching, "Game/CameraShake.cpp"),
            Object(Matching, "Game/CameraState.cpp"),
            Object(Matching, "Game/CameraTargetInfo.cpp"),
            Object(Matching, "Game/CandleStick.cpp"),
            Object(Matching, "Game/CaptureCage.cpp"),
            Object(Matching, "Game/Catapult.cpp"),
            Object(Matching, "Game/CatchStick.cpp"),
            Object(Matching, "Game/CenFile.cpp"),
            Object(Matching, "Game/CenFileNumber.cpp"),
            Object(Matching, "Game/ChaoHolder.cpp"),
            Object(Matching, "Game/CharCommand.cpp"),
            Object(Matching, "Game/CharCommandManagerTask.cpp"),
            Object(Matching, "Game/CharCommandUnit.cpp"),
            Object(Matching, "Game/CharCommands.cpp"),
            Object(Matching, "Game/CharInfo.cpp"),
            Object(Matching, "Game/CharaColliBase.cpp"),
            Object(Matching, "Game/CharaColliBaseCharInfo.cpp"),
            Object(Matching, "Game/CharaColliBody.cpp"),
            Object(Matching, "Game/CharaColliBodyCharInfo.cpp"),
            Object(Matching, "Game/CharaColliGeneral.cpp"),
            Object(Matching, "Game/CharaColliGeneralBone.cpp"),
            Object(Matching, "Game/CharaColliGeneralCharInfo.cpp"),
            Object(Matching, "Game/CharaColliManageTask.cpp"),
            Object(Matching, "Game/CharaColliManager.cpp"),
            Object(Matching, "Game/CharacterFiles.cpp"),
            Object(Matching, "Game/CircusBall.cpp"),
            Object(Matching, "Game/CircusPole.cpp"),
            Object(Matching, "Game/CityBombBig.cpp"),
            Object(Matching, "Game/CityBombSmall.cpp"),
            Object(Matching, "Game/CityChaosEmerald.cpp"),
            Object(Matching, "Game/CityGadget.cpp"),
            Object(Matching, "Game/CityLaser.cpp"),
            Object(Matching, "Game/CloseWall.cpp"),
            Object(Matching, "Game/ClumpFrameEffects.cpp"),
            Object(Matching, "Game/ClumpUpdater.cpp"),
            Object(Matching, "Game/Coaster.cpp"),
            Object(Matching, "Game/CollisionResult.cpp"),
            Object(Matching, "Game/CommandCollision.cpp"),
            Object(Matching, "Game/CommonBomb.cpp"),
            Object(Matching, "Game/ContainerBehavior.cpp"),
            Object(Matching, "Game/ContainerBreak.cpp"),
            Object(Matching, "Game/ContainerContent.cpp"),
            Object(Matching, "Game/ContainerHard.cpp"),
            Object(Matching, "Game/ContainerNormal.cpp"),
            Object(Matching, "Game/ContainerSecret.cpp"),
            Object(Matching, "Game/ContainerUnbreak.cpp"),
            Object(Matching, "Game/ContainerWeapon.cpp"),
            Object(Matching, "Game/ContinueAction.cpp"),
            Object(Matching, "Game/CountMessage.cpp"),
            Object(Matching, "Game/CountMission.cpp"),
            Object(Matching, "Game/Cream.cpp"),
            Object(Matching, "Game/DefaultDebugListener.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicUSAAngle.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on", "-sdata 0", "-sdata2 0"]),
            Object(Matching, "Game/SonicUSADamping.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on", "-sdata 0", "-sdata2 0"]),
            Object(Matching, "Game/SonicUSAEuler.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on", "-sdata 0", "-sdata2 0"]),
            Object(Matching, "Game/SonicUSAInterpolate.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on", "-sdata 0", "-sdata2 0"]),
            Object(Matching, "Game/SonicUSARandom.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on", "-sdata 0", "-sdata2 0"]),
            Object(Matching, "Game/SonicteamColor.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamHeap.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamKeyboardManager.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(NonMatching, "Game/SonicteamMatrix.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamMatrixStack.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"], extab_padding=[0xAC, 0x02]),
            Object(Matching, "Game/SonicteamMotionBank.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamMotionMatrix.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamMotionMemory.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamMotionRegistry.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamMouseManager.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamPad2KeyboardImplementor.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamPad2MouseImplementor.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamPadManager.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamQuaternion.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamRandomShift.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamRelocatableFile.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamVector2.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamVector3.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/SonicteamVectorRotate.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/csdAccess.cpp", cflags=cflags_csd),
            Object(Matching, "Game/csdBase.cpp", cflags=cflags_csd),
            Object(Matching, "Game/csdFileSystem.cpp", cflags=cflags_csd),
            Object(Matching, "Game/csdFileSystemRW.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdLoader.cpp", cflags=cflags_csd),
            Object(Matching, "Game/csdMatrix.cpp", cflags=cflags_csd),
            Object(Matching, "Game/csdmMotionPalette.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdmMotionPattern.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdmNode.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdMotionPalette.cpp", cflags=cflags_csd),
            Object(Matching, "Game/csdmProject.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdmScene.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdmSceneList.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdmSceneObserver.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdmScenePlayMode.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdPlatform.cpp", cflags=cflags_csd),
            Object(Matching, "Game/csdPlatformRW.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdRW.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdScreen.cpp", cflags=cflags_csd),
            Object(Matching, "Game/csdTexList.cpp", cflags=cflags_csd),
            Object(Matching, "Game/csdTexListRW.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/csdTexListRW2.cpp", cflags=cflags_csd_rw),
            Object(Matching, "Game/CsdOneShot.cpp"),
            Object(Matching, "Game/DamageBlock.cpp"),
            Object(Matching, "Game/DeadAction.cpp"),
            Object(Matching, "Game/DarkSpinEntrance.cpp"),
            Object(Matching, "Game/DashPanel.cpp"),
            Object(Matching, "Game/DashRing.cpp"),
            Object(Matching, "Game/DebugDisp.cpp"),
            Object(Matching, "Game/DebugDispBox.cpp"),
            Object(Matching, "Game/DebugDispCapsule.cpp"),
            Object(Matching, "Game/DebugDispCylinder.cpp"),
            Object(Matching, "Game/DebugDispLine.cpp"),
            Object(Matching, "Game/DebugDispSphere.cpp"),
            Object(Matching, "Game/DebugListener.cpp"),
            Object(Matching, "Game/DebugMissionClearCollision.cpp"),
            Object(Matching, "Game/DefenseShield.cpp"),
            Object(Matching, "Game/DefenseSystem.cpp"),
            Object(Matching, "Game/DefenseWall.cpp"),
            Object(Matching, "Game/DeltaMorphAnimManagerTask.cpp"),
            Object(Matching, "Game/DevilDoom.cpp"),
            Object(Matching, "Game/DevilDoomModeCtrlUnit.cpp"),
            Object(Matching, "Game/DevilDoomCtrlUnit.cpp"),
            Object(Matching, "Game/DevilDoomCtrlUnitBit.cpp"),
            Object(NonMatching, "Game/DevilDoomCtrlUnitPsychoObject.cpp"),
            Object(Matching, "Game/Diablon.cpp"),
            Object(Matching, "Game/DiablonBehaviorBase.cpp"),

            Object(Matching, "Game/DiablonBehaviorBeam.cpp"),
            Object(Matching, "Game/DiablonBehaviorEvent.cpp"),
            Object(Matching, "Game/DiablonBehaviorIdle.cpp"),
            Object(Matching, "Game/DiablonBehaviorBomb.cpp"),
            Object(Matching, "Game/DiablonBehaviorMove.cpp"),
            Object(Matching, "Game/DiablonBehaviorWipe.cpp"),
            Object(Matching, "Game/DiablonController.cpp"),
            Object(Matching, "Game/DiablonDesireBase.cpp"),
            Object(Matching, "Game/DiablonDesireBeam.cpp"),
            Object(Matching, "Game/DiablonDesireBomb.cpp"),
            Object(Matching, "Game/DiablonDesireEvent.cpp"),
            Object(Matching, "Game/DiablonDesireMove.cpp"),
            Object(Matching, "Game/DiablonDesireWipe.cpp"),
            Object(Matching, "Game/DiablonEffect.cpp"),
            Object(Matching, "Game/DiablonExecuter.cpp"),
            Object(Matching, "Game/DiablonParam.cpp"),
            Object(Matching, "Game/DiablonPartsBarrier.cpp"),
            Object(Matching, "Game/DiablonPartsBase.cpp"),
            Object(Matching, "Game/DiablonPartsBody.cpp"),
            Object(Matching, "Game/DiablonPartsBeam.cpp"),
            Object(Matching, "Game/DiablonPartsBomb.cpp"),
            Object(Matching, "Game/DiablonPartsCameraControl.cpp"),
            Object(Matching, "Game/DiablonPartsCharge.cpp"),
            Object(Matching, "Game/DiablonPartsChargeMeter.cpp"),
            Object(Matching, "Game/DiablonPartsHPGauge.cpp"),
            Object(Matching, "Game/DiablonPartsHead.cpp"),
            Object(Matching, "Game/DiablonPartsModelBase.cpp"),
            Object(Matching, "Game/DiablonPartsShoulder.cpp"),
            Object(Matching, "Game/DiablonSetData.cpp"),
            Object(Matching, "Game/DiscErrorHandler.cpp"),
            Object(Matching, "Game/DiscFileList.cpp"),
            Object(Matching, "Game/Door.cpp"),
            Object(Matching, "Game/EffBelt.cpp"),
            Object(Matching, "Game/EffectArranger.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectArrangerRW3.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectArrangerUSA.cpp"),
            Object(Matching, "Game/EffectCommandExec.cpp", cflags=cflags_effect_nopool),
            Object(Matching, "Game/EffectFogRW3.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectGlareRW3.cpp", cflags=cflags_effect_lib),
            Object(Matching, "Game/EffectGlobalParam.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectGlobalParamRW3.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectGlobalParamUSA.cpp"),
            Object(Matching, "Game/EffectGlowRW3.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectKage.cpp"),
            Object(Matching, "Game/EffectLauncherTable.cpp"),
            Object(Matching, "Game/EffectLensFlare.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectLensFlareRW3.cpp", cflags=cflags_effect_lib),
            Object(Matching, "Game/EffectLocus.cpp", cflags=cflags_effect_lib),
            Object(Matching, "Game/EffectLocusRW3.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectLocusUSA.cpp"),
            Object(Matching, "Game/RwObjectUtil.cpp"),
            Object(Matching, "Game/EffectManager.cpp", cflags=cflags_effect, extab_padding=[0x02, 0x55]),
            Object(Matching, "Game/EffectManagerPJS.cpp"),
            Object(Matching, "Game/EffectManagerRW3.cpp", cflags=cflags_effect_lib),
            Object(Matching, "Game/EffectManagerUSA.cpp"),
            Object(Matching, "Game/EffectObject.cpp", cflags=cflags_effect_nopool),
            Object(Matching, "Game/EffectObjectPJS.cpp"),
            Object(Matching, "Game/EffectObjectRW3.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectObjectUSA.cpp"),
            Object(Matching, "Game/EffectParticle.cpp", cflags=cflags_effect_nopool),
            Object(Matching, "Game/EffectParticle3DPJS.cpp"),
            Object(Matching, "Game/EffectParticleRW3.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectParticleUSA.cpp"),
            Object(Matching, "Game/EffectRay.cpp", cflags=cflags_effect_nopool),
            Object(Matching, "Game/EffectRayRW3.cpp", cflags=cflags_effect_lib),
            Object(Matching, "Game/EffectRayUSA.cpp"),
            Object(Matching, "Game/EffectPJS.cpp"),
            Object(Matching, "Game/EffectScreenBlurRW3.cpp", cflags=cflags_effect_lib),
            Object(Matching, "Game/EffectShimmer.cpp", cflags=cflags_effect),
            Object(NonMatching, "Game/EffectShimmerRW3.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectSystem.cpp", cflags=cflags_effect),
            Object(Matching, "Game/EffectSystemUSA.cpp"),
            Object(Matching, "Game/EffectTask.cpp"),
            Object(Matching, "Game/EffLocusMultiVtx.cpp"),
            Object(Matching, "Game/EggBalloon.cpp"),
            Object(Matching, "Game/EggBalloonColi.cpp"),
            Object(Matching, "Game/EggBalloonController.cpp"),
            Object(Matching, "Game/EggLastMech.cpp"),
            Object(Matching, "Game/EggLastMechAIState.cpp"),
            Object(Matching, "Game/EggLastMechArea.cpp"),
            Object(Matching, "Game/EggLastMechCamera.cpp"),
            Object(Matching, "Game/EggLastMechEffects.cpp"),
            Object(Matching, "Game/EggLastMechFeverRing.cpp"),
            Object(Matching, "Game/EggLastMechPart.cpp"),
            Object(Matching, "Game/EggLastMechSlot.cpp"),
            Object(Matching, "Game/EggLastMechSlotDisp2D.cpp"),
            Object(Matching, "Game/EggLastMechSlotSwitch.cpp"),
            Object(Matching, "Game/EggLastMechTask.cpp"),
            Object(Matching, "Game/EggMecaCtrlUnit.cpp"),
            Object(Matching, "Game/EggMeca310.cpp"),
            Object(Matching, "Game/EggMeca411.cpp"),
            Object(Matching, "Game/EggMeca511.cpp"),
            Object(Matching, "Game/EggMecaModeCtrlUnit.cpp"),
            Object(Matching, "Game/EggPawn.cpp"),
            Object(Matching, "Game/EggPawnAI.cpp"),
            Object(Matching, "Game/EggPierrot.cpp"),
            Object(Matching, "Game/EggPierrotAI.cpp"),
            Object(Matching, "Game/EggShadowAndroid.cpp"),
            Object(Matching, "Game/EggShadowAndroidAI.cpp"),
            Object(Matching, "Game/ElecAccessPanel.cpp"),
            Object(Matching, "Game/ElecBar.cpp"),
            Object(Matching, "Game/ElecBarrier.cpp"),
            Object(Matching, "Game/ElecBlock.cpp"),
            Object(Matching, "Game/ElecBomb.cpp"),
            Object(Matching, "Game/ElecCircuit.cpp"),
            Object(Matching, "Game/ElecCircuitColli.cpp"),
            Object(Matching, "Game/ElecCircuitEntrance.cpp"),
            Object(Matching, "Game/ElecCircuitExit.cpp"),
            Object(Matching, "Game/ElecCoreProgram.cpp"),
            Object(Matching, "Game/ElecCoreWall.cpp"),
            Object(Matching, "Game/ElecCube.cpp"),
            Object(Matching, "Game/ElecCristalWall.cpp"),
            Object(Matching, "Game/ElecCristalWallSwitch.cpp"),
            Object(Matching, "Game/ElecFan.cpp"),
            Object(Matching, "Game/ElecFireWall.cpp"),
            Object(Matching, "Game/ElecFootingRotate.cpp"),
            Object(Matching, "Game/ElecKyuu.cpp"),
            Object(Matching, "Game/ElecPanel.cpp"),
            Object(Matching, "Game/ElecPanelManagerTask.cpp"),
            Object(Matching, "Game/ElecPillar.cpp"),
            Object(Matching, "Game/ElecRollHexa.cpp"),
            Object(Matching, "Game/ElecSearchLight.cpp"),
            Object(Matching, "Game/ElecSecurityCode.cpp"),
            Object(Matching, "Game/ElecSecurityCodeGenerator.cpp"),
            Object(Matching, "Game/ElecSmallCube.cpp"),
            Object(Matching, "Game/ElecSmallPillar.cpp"),
            Object(Matching, "Game/ElecWakka.cpp"),
            Object(Matching, "Game/Elevator.cpp"),
            Object(Matching, "Game/EmbeddedWeapon.cpp"),
            Object(Matching, "Game/EndAction.cpp"),
            Object(Matching, "Game/Enemy.cpp"),
            Object(Matching, "Game/EnemyArea.cpp"),
            Object(Matching, "Game/EnemyAttack.cpp"),
            Object(Matching, "Game/EnemyBaseAI.cpp"),
            Object(Matching, "Game/EnemyCharInfo.cpp"),
            Object(Matching, "Game/EnemyDispCommon.cpp"),
            Object(Matching, "Game/EnemyEntry.cpp"),
            Object(Matching, "Game/EnemyHint.cpp"),
            Object(Matching, "Game/EnemyMission.cpp"),
            Object(Matching, "Game/EnemyModel.cpp"),
            Object(Matching, "Game/EnemyMotion.cpp"),
            Object(Matching, "Game/EnemyMoveCommon.cpp"),
            Object(Matching, "Game/EnemyParamCommon.cpp"),
            Object(Matching, "Game/EnemyPath.cpp"),
            Object(Matching, "Game/EnemyRender.cpp"),
            Object(Matching, "Game/EnemyShield.cpp"),
            Object(Matching, "Game/EnemyStatusCommon.cpp"),
            Object(Matching, "Game/EnemyTarget.cpp"),
            Object(Matching, "Game/EnemyTypeData.cpp"),
            Object(Matching, "Game/EnemyVacuumBullet.cpp"),
            Object(Matching, "Game/EnemyVacuumObject.cpp"),
            Object(Matching, "Game/EnemyWalker.cpp"),
            Object(Matching, "Game/EnemyWeapon.cpp"),
            Object(Matching, "Game/EnemyWalkerAI.cpp"),
            Object(Matching, "Game/EnergyCore.cpp"),
            Object(Matching, "Game/EscapePlane.cpp"),
            Object(Matching, "Game/EscapePlaneColi.cpp"),
            Object(Matching, "Game/EscapePlaneController.cpp"),
            Object(Matching, "Game/EscapePlaneRail.cpp"),
            Object(Matching, "Game/EventAction.cpp"),
            Object(Matching, "Game/FadeTask.cpp"),
            Object(Matching, "Game/FallBuilding.cpp"),
            Object(Matching, "Game/FallRoad.cpp"),
            Object(Matching, "Game/Fan.cpp"),
            Object(Matching, "Game/Fire.cpp"),
            Object(Matching, "Game/FireRing.cpp"),
            Object(Matching, "Game/FlashbackAction.cpp"),
            Object(Matching, "Game/FlashbackQueue.cpp"),
            Object(Matching, "Game/FleetHolder.cpp"),
            Object(Matching, "Game/FlyTypeBehaviorFactory.cpp"),
            Object(Matching, "Game/FlyTypeControlFactory.cpp"),
            Object(Matching, "Game/FlyTypeExecuter.cpp"),
            Object(Matching, "Game/FlyerCommonAI.cpp"),
            Object(Matching, "Game/FlyerCommonBase.cpp"),
            Object(Matching, "Game/FogTable.cpp"),
            Object(Matching, "Game/folderPause.cpp"),
            Object(Matching, "Game/folderStoryRoute.cpp"),
            Object(Matching, "Game/folderTargetWindow.cpp"),
            Object(Matching, "Game/Footing.cpp"),
            Object(Matching, "Game/FootingBreak.cpp"),
            Object(Matching, "Game/FootingMovable.cpp"),
            Object(Matching, "Game/FootingRoll.cpp"),
            Object(Matching, "Game/Fruit.cpp"),
            Object(Matching, "Game/GiantLantern.cpp"),
            Object(Matching, "Game/Gadget.cpp"),
            Object(Matching, "Game/GadgetBuilder.cpp"),
            Object(Matching, "Game/GadgetCharCollision.cpp"),
            Object(Matching, "Game/GadgetCharInfo.cpp"),
            Object(Matching, "Game/GadgetColliDetectUtil.cpp"),
            Object(Matching, "Game/GadgetCommand.cpp"),
            Object(Matching, "Game/GadgetCommonData.cpp"),
            Object(Matching, "Game/GadgetCrash3D.cpp"),
            Object(Matching, "Game/GadgetModelInfo.cpp"),
            Object(Matching, "Game/GadgetParticle.cpp"),
            Object(Matching, "Game/GadgetPickup.cpp"),
            Object(Matching, "Game/GadgetStageData.cpp"),
            Object(Matching, "Game/GadgetSwitch.cpp"),
            Object(Matching, "Game/GadgetUtility.cpp"),
            Object(Matching, "Game/GamePeripheralTask.cpp"),
            Object(Matching, "Game/GameSystem.cpp"),
            Object(Matching, "Game/gcaxSnd.c"),
            Object(Matching, "Game/gcaxSndMemory.c"),
            Object(Matching, "Game/gcaxSndPlayer.c"),
            Object(Matching, "Game/gcaxSndSequence.c"),
            Object(Matching, "Game/gcaxSndUtil.c"),
            Object(NonMatching, "Game/gcaxSndVoice.c"),
            Object(Matching, "Game/gcn.cpp"),
            Object(Matching, "Game/GiMissionTarget.cpp"),
            Object(Matching, "Game/GiGameOver.cpp"),
            Object(Matching, "Game/GiHPGaugeEnemy.cpp"),
            Object(Matching, "Game/GoalAction.cpp"),
            Object(Matching, "Game/GoalMission.cpp"),
            Object(Matching, "Game/GoalRing.cpp"),
            Object(Matching, "Game/Gong.cpp"),
            Object(Matching, "Game/GravityChangeCollision.cpp"),
            Object(Matching, "Game/GravityChangeSwitch.cpp"),
            Object(Matching, "Game/GravityChangeZone.cpp"),
            Object(Matching, "Game/GravityDirection.cpp"),
            Object(Matching, "Game/GravitySignBoard.cpp"),
            Object(Matching, "Game/GrindGadget.cpp"),
            Object(Matching, "Game/GroundEffectTracker.cpp"),
            Object(Matching, "Game/GunBattery.cpp"),
            Object(Matching, "Game/GunBeetle.cpp"),
            Object(Matching, "Game/GunBeetleAI.cpp"),
            Object(Matching, "Game/GunBigfoot.cpp"),
            Object(Matching, "Game/GunBigfootAI.cpp"),
            Object(Matching, "Game/GunBuilding.cpp"),
            Object(Matching, "Game/GunLift.cpp"),
            Object(Matching, "Game/GunRobot.cpp"),
            Object(Matching, "Game/GunSoldier.cpp"),
            Object(Matching, "Game/GunRobotAI.cpp"),
            Object(Matching, "Game/GunSoldierAI.cpp"),
            Object(Matching, "Game/HealingUnit.cpp"),
            Object(Matching, "Game/HeavyDog0410.cpp"),
            Object(Matching, "Game/HeavyDog0410CtrlUnit.cpp"),
            Object(Matching, "Game/HeavyDog0410ModeCtrlUnit.cpp"),
            Object(Matching, "Game/HeavyDog0510.cpp"),
            Object(Matching, "Game/HeavyDog0510CtrlUnit.cpp"),
            Object(Matching, "Game/HeavyDog0510ModeCtrlUnit.cpp"),
            Object(Matching, "Game/HeavyDogCtrlUnit.cpp"),
            Object(Matching, "Game/Helicopter.cpp"),
            Object(Matching, "Game/HintController.cpp"),
            Object(Matching, "Game/HintRing.cpp"),
            Object(Matching, "Game/IHeap.cpp"),
            Object(Matching, "Game/InitAction.cpp"),
            Object(Matching, "Game/ItemIconManagerTask.cpp"),
            Object(Matching, "Game/JumpBoard.cpp"),
            Object(Matching, "Game/KeyCounter.cpp"),
            Object(Matching, "Game/LandManager.cpp"),
            Object(Matching, "Game/LightColli.cpp"),
            Object(Matching, "Game/LightMotion.cpp"),
            Object(Matching, "Game/LineTarget.cpp"),
            Object(Matching, "Game/LongSpring.cpp"),
            Object(Matching, "Game/Magma.cpp"),
            Object(Matching, "Game/MagmaGuard.cpp"),
            Object(Matching, "Game/ManagerImpGc.cpp"),
            Object(Matching, "Game/MemoryCardCrypt.cpp"),
            Object(Matching, "Game/MemoryCardCtrl.cpp"),
            Object(Matching, "Game/MaterialBlink.cpp"),
            Object(Matching, "Game/MessageTask.cpp"),
            Object(Matching, "Game/Meteor.cpp"),
            Object(Matching, "Game/MeteorsHolder.cpp"),
            Object(Matching, "Game/Mission.cpp"),
            Object(Matching, "Game/MissionClearCollision.cpp"),
            Object(Matching, "Game/MissionManagerTask.cpp"),
            Object(Matching, "Game/MissionMessage.cpp"),
            Object(Matching, "Game/MissionTable.cpp"),
            Object(Matching, "Game/Monster.cpp"),
            Object(Matching, "Game/MonsterControl.cpp"),
            Object(Matching, "Game/MotionAram.cpp", cflags=cflags_sonicteam_eh),
            Object(Matching, "Game/MotionFile.cpp"),
            Object(Matching, "Game/MotionHalfKeyTrack.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/MotionHeap.cpp"),
            Object(Matching, "Game/MotionLib.cpp", cflags=cflags_sonicteam_eh),
            Object(NonMatching, "Game/MotionPlayWork.cpp", cflags=[*cflags_game_cpp, "-Cpp_exceptions on"]),
            Object(Matching, "Game/MotionQuat.cpp", cflags=cflags_sonicteam_eh),
            Object(Matching, "Game/MotionTrack.cpp"),
            Object(Matching, "Game/NowLoading.cpp"),
            Object(Matching, "Game/NowLoadingScreen.cpp"),
            Object(Matching, "Game/Npc.cpp"),
            Object(Matching, "Game/NpcAmy.cpp"),
            Object(Matching, "Game/NpcAmyMotion.cpp"),
            Object(Matching, "Game/NpcBee.cpp"),
            Object(Matching, "Game/NpcBeeFeather.cpp"),
            Object(Matching, "Game/NpcBeeMotion.cpp"),
            Object(Matching, "Game/NpcCommand.cpp"),
            Object(Matching, "Game/NpcControlFlyType.cpp"),
            Object(Matching, "Game/NpcControlNoControl.cpp"),
            Object(Matching, "Game/NpcControlRestartFollow.cpp"),
            Object(Matching, "Game/NpcControlSonicType.cpp"),
            Object(Matching, "Game/NpcDoomsEye.cpp"),
            Object(Matching, "Game/NpcDoomsEyeMotion.cpp"),
            Object(Matching, "Game/NpcEggMonitor.cpp"),
            Object(Matching, "Game/NpcEggMonitorMotion.cpp"),
            Object(Matching, "Game/NpcEspio.cpp"),
            Object(Matching, "Game/NpcEspioMotion.cpp"),
            Object(Matching, "Game/NpcHand.cpp"),
            Object(Matching, "Game/NpcHint.cpp"),
            Object(Matching, "Game/NpcKnuckles.cpp"),
            Object(Matching, "Game/NpcKnucklesMotion.cpp"),
            Object(Matching, "Game/NpcManageUnit.cpp"),
            Object(Matching, "Game/NpcMaker.cpp"),
            Object(Matching, "Game/NpcMaria.cpp"),
            Object(Matching, "Game/NpcMariaMotion.cpp"),
            Object(Matching, "Game/NpcMotion.cpp"),
            Object(Matching, "Game/NpcNameDisplay.cpp"),
            Object(Matching, "Game/NpcOmega.cpp"),
            Object(Matching, "Game/NpcOmegaMotion.cpp"),
            Object(Matching, "Game/NpcRangeCheck.cpp"),
            Object(Matching, "Game/NpcRouge.cpp"),
            Object(Matching, "Game/NpcRougeMotion.cpp"),
            Object(Matching, "Game/NpcSonic.cpp"),
            Object(Matching, "Game/NpcSonicMotion.cpp"),
            Object(Matching, "Game/NpcTails.cpp"),
            Object(Matching, "Game/NpcTailsMotion.cpp"),
            Object(Matching, "Game/NpcTailsTail.cpp"),
            Object(Matching, "Game/NpcVector.cpp"),
            Object(Matching, "Game/NpcVectorMotion.cpp"),
            Object(Matching, "Game/NpcWatch.cpp"),
            Object(Matching, "Game/NumberDisplayHolder.cpp"),
            Object(Matching, "Game/Ornament.cpp"),
            Object(Matching, "Game/PickupCharInfo.cpp"),
            Object(Matching, "Game/PJSCameraCollision.cpp"),
            Object(Matching, "Game/PJSCameraCollisionQuery.cpp"),
            Object(Matching, "Game/PJSCameraFactory.cpp"),
            Object(Matching, "Game/PJSCameraMode.cpp"),
            Object(Matching, "Game/PJSCameraPostTask.cpp"),
            Object(Matching, "Game/PJSCameraTargetInfo.cpp"),
            Object(Matching, "Game/PadButtons.cpp"),
            Object(Matching, "Game/Parachute.cpp"),
            Object(Matching, "Game/PathCtrl.cpp"),
            Object(Matching, "Game/PathData.cpp"),
            Object(Matching, "Game/PauseAction.cpp"),
            Object(Matching, "Game/PjsEventActionFade.cpp"),
            Object(Matching, "Game/PjsEventActionManager.cpp"),
            Object(Matching, "Game/PjsEventActionScene.cpp"),
            Object(Matching, "Game/PjsEventFolder.cpp"),
            Object(Matching, "Game/PlayAction.cpp"),
            Object(Matching, "Game/Player.cpp"),
            Object(Matching, "Game/PlayerActingInput.cpp"),
            Object(Matching, "Game/PlayerAttack.cpp"),
            Object(Matching, "Game/PlayerBarrier.cpp"),
            Object(Matching, "Game/PlayerBarrierHeatEffect.cpp"),
            Object(Matching, "Game/PlayerBarrierMagnetEffect.cpp"),
            Object(Matching, "Game/PlayerBase.cpp"),
            Object(Matching, "Game/PlayerBehaviorAirAttack.cpp"),
            Object(Matching, "Game/PlayerBehaviorChaosBlast.cpp"),
            Object(Matching, "Game/PlayerBehaviorChaosControl.cpp"),
            Object(Matching, "Game/PlayerBehaviorDamage.cpp"),
            Object(Matching, "Game/PlayerBehaviorDarkSpin.cpp"),
            Object(Matching, "Game/PlayerBehaviorDead.cpp"),
            Object(Matching, "Game/PlayerBehaviorDriveVehicle.cpp"),
            Object(Matching, "Game/PlayerBehaviorEdgeHang.cpp"),
            Object(Matching, "Game/PlayerBehaviorElectricCircuit.cpp"),
            Object(Matching, "Game/PlayerBehaviorExternalControl.cpp"),
            Object(Matching, "Game/PlayerBehaviorFall.cpp"),
            Object(Matching, "Game/PlayerBehaviorFirstMeet.cpp"),
            Object(Matching, "Game/PlayerBehaviorFly.cpp"),
            Object(Matching, "Game/PlayerBehaviorGrind.cpp"),
            Object(Matching, "Game/PlayerBehaviorGround.cpp"),
            Object(Matching, "Game/PlayerBehaviorGroundAttack.cpp"),
            Object(Matching, "Game/PlayerBehaviorHide.cpp"),
            Object(Matching, "Game/PlayerBehaviorHomingAttack.cpp"),
            Object(Matching, "Game/PlayerBehaviorHomingJump.cpp"),
            Object(Matching, "Game/PlayerBehaviorIdle.cpp"),
            Object(Matching, "Game/PlayerBehaviorJump.cpp"),
            Object(Matching, "Game/PlayerBehaviorJumpDash.cpp"),
            Object(Matching, "Game/PlayerBehaviorLanding.cpp"),
            Object(Matching, "Game/PlayerBehaviorLaunch.cpp"),
            Object(Matching, "Game/PlayerBehaviorLightDash.cpp"),
            Object(Matching, "Game/PlayerBehaviorLineHang.cpp"),
            Object(Matching, "Game/PlayerBehaviorOttotto.cpp"),
            Object(Matching, "Game/PlayerBehaviorPickupObject.cpp"),
            Object(Matching, "Game/PlayerBehaviorPickupWeapon.cpp"),
            Object(Matching, "Game/PlayerBehaviorSliding.cpp"),
            Object(Matching, "Game/PlayerBehaviorSomethingHang.cpp"),
            Object(Matching, "Game/PlayerBehaviorSpinDash.cpp"),
            Object(Matching, "Game/PlayerBehaviorStream.cpp"),
            Object(Matching, "Game/PlayerBehaviorThrow.cpp"),
            Object(Matching, "Game/PlayerBehaviorTurnOver.cpp"),
            Object(Matching, "Game/PlayerBehaviorWallHang.cpp"),
            Object(Matching, "Game/PlayerBehaviorWallJump.cpp"),
            Object(Matching, "Game/PlayerBehaviorSuper.cpp"),
            Object(Matching, "Game/PlayerCharaColliImpl.cpp"),
            Object(Matching, "Game/PlayerCharaColliMove.cpp"),
            Object(Matching, "Game/PlayerCharaParam.cpp"),
            Object(Matching, "Game/PlayerCommands.cpp"),
            Object(Matching, "Game/PlayerControlApproach.cpp"),
            Object(Matching, "Game/PlayerControlBukuu.cpp"),
            Object(Matching, "Game/PlayerControlUserInput.cpp"),
            Object(Matching, "Game/PlayerController.cpp"),
            Object(Matching, "Game/PlayerEffect.cpp"),
            Object(Matching, "Game/PlayerExecuter.cpp"),
            Object(Matching, "Game/PlayerHelpers.cpp"),
            Object(Matching, "Game/PlayerHistory.cpp"),
            Object(Matching, "Game/PlayerManageUnit.cpp"),
            Object(Matching, "Game/PlayerMotion.cpp"),
            Object(Matching, "Game/PlayerNpcSound.cpp"),
            Object(Matching, "Game/PlayerNpcTarget.cpp"),
            Object(Matching, "Game/PlayerOption.cpp"),
            Object(Matching, "Game/PlayerPadInput.cpp"),
            Object(Matching, "Game/PlayerPath.cpp"),
            Object(Matching, "Game/PlayerPostManager.cpp"),
            Object(Matching, "Game/PlayerShadow.cpp"),
            Object(Matching, "Game/PlayerShadowBehavior.cpp"),
            Object(Matching, "Game/PlayerShadowControl.cpp"),
            Object(Matching, "Game/PlayerShadowElectric.cpp"),
            Object(Matching, "Game/PlayerShadowExecuter.cpp"),
            Object(Matching, "Game/PlayerShadowMotion.cpp"),
            Object(Matching, "Game/PlayerShadowMotionEye.cpp"),
            Object(Matching, "Game/PlayerShadowMotionHand.cpp"),
            Object(Matching, "Game/PlayerShadowMotionSub.cpp"),
            Object(Matching, "Game/PlayerShadowSound.cpp"),
            Object(Matching, "Game/PlayerShadowSuper.cpp"),
            Object(Matching, "Game/PlayerShadowTarget.cpp"),
            Object(Matching, "Game/PlayerShadowWeapon.cpp"),
            Object(Matching, "Game/PlayerShadowWeaponCannon.cpp"),
            Object(Matching, "Game/PlayerShadowWeaponGun.cpp"),
            Object(Matching, "Game/PlayerShadowWeaponLockon.cpp"),
            Object(Matching, "Game/PlayerShadowWeaponStick.cpp"),
            Object(Matching, "Game/PlayerShadowWeaponVacuum.cpp"),
            Object(Matching, "Game/PlayerSoundBase.cpp"),
            Object(Matching, "Game/PlayerTargetBase.cpp"),
            Object(Matching, "Game/PlayerUtil.cpp"),
            Object(Matching, "Game/PlayerWatch.cpp"),
            Object(Matching, "Game/PlayerWeaponBase.cpp"),
            Object(Matching, "Game/PlayRecord.cpp"),
            Object(Matching, "Game/PoisonGas.cpp"),
            Object(Matching, "Game/PoleHolder.cpp"),
            Object(Matching, "Game/PooledListPool.cpp"),
            Object(Matching, "Game/PopFooting.cpp"),
            Object(Matching, "Game/PowerDeviceCage.cpp"),
            Object(Matching, "Game/PowerDeviceNaked.cpp"),
            Object(Matching, "Game/ProgressiveModeCheck.cpp"),
            Object(Matching, "Game/RailSwitch.cpp"),
            Object(Matching, "Game/RainEffect.cpp"),
            Object(Matching, "Game/RangeBase.cpp"),
            Object(Matching, "Game/RangeBox.cpp"),
            Object(Matching, "Game/RangeCapsule.cpp"),
            Object(Matching, "Game/RangeCylinder.cpp"),
            Object(Matching, "Game/RangePlane.cpp"),
            Object(Matching, "Game/RangeSphere.cpp"),
            Object(Matching, "Game/RangeTriangle.cpp"),
            Object(Matching, "Game/RegularRing.cpp"),
            Object(Matching, "Game/RenderStatic.cpp"),
            Object(Matching, "Game/RenderUnit.cpp"),
            Object(Matching, "Game/Researcher.cpp"),
            Object(Matching, "Game/ResourceManagerTask.cpp"),
            Object(Matching, "Game/ResourceOneFile.cpp"),
            Object(Matching, "Game/ResourceOneFileReq.cpp"),
            Object(Matching, "Game/RestartAction.cpp"),
            Object(Matching, "Game/Result2PAction.cpp"),
            Object(Matching, "Game/ResultTask.cpp"),
            Object(Matching, "Game/RingMission.cpp"),
            Object(Matching, "Game/Rocket.cpp"),
            Object(Matching, "Game/RollCircle.cpp"),
            Object(Matching, "Game/RwSkeleton.cpp"),
            Object(Matching, "Game/Sample.cpp"),
            Object(Matching, "Game/SaveAction.cpp"),
            Object(Matching, "Game/SaveCycle.cpp"),
            Object(Matching, "Game/SaveCycleCheck.cpp"),
            Object(Matching, "Game/SaveCycleCheckModule.cpp"),
            Object(Matching, "Game/SaveCycleLoad.cpp"),
            Object(Matching, "Game/SaveCycleMessage.cpp"),
            Object(Matching, "Game/SaveCycleSave.cpp"),
            Object(Matching, "Game/SavedataAnalyzer.cpp"),
            Object(Matching, "Game/SavePoint.cpp"),
            Object(Matching, "Game/SavePointSelect.cpp"),
            Object(Matching, "Game/SaveRecord.cpp"),
            Object(Matching, "Game/ScatteringRing.cpp"),
            Object(Matching, "Game/ScatteringWeapon.cpp"),
            Object(Matching, "Game/ScoreData.cpp"),
            Object(Matching, "Game/ScreenRect.cpp"),
            Object(Matching, "Game/ScreenViewport.cpp"),
            Object(Matching, "Game/SecretDisk.cpp"),
            Object(Matching, "Game/SecretDoor.cpp"),
            Object(Matching, "Game/SecretKey.cpp"),
            Object(Matching, "Game/SecurityLaser.cpp"),
            Object(Matching, "Game/SetAdapterState.cpp"),
            Object(Matching, "Game/SetCameraArea.cpp"),
            Object(Matching, "Game/SetCameraDataManager.cpp"),
            Object(Matching, "Game/SetCharacter.cpp"),
            Object(Matching, "Game/SetCollision.cpp"),
            Object(Matching, "Game/SetControl.cpp"),
            Object(Matching, "Game/SetGenerator.cpp"),
            Object(Matching, "Game/SetHintCollision.cpp"),
            Object(Matching, "Game/SetItem.cpp"),
            Object(Matching, "Game/SetManagerTask.cpp"),
            Object(Matching, "Game/SetParticle.cpp"),
            Object(Matching, "Game/SetSeLoop.cpp"),
            Object(Matching, "Game/SetSeOneShot.cpp"),
            Object(Matching, "Game/SetVehicle.cpp"),
            Object(Matching, "Game/SetWeapon.cpp"),
            Object(Matching, "Game/ShowAction.cpp"),
            Object(Matching, "Game/ShootingGameManager.cpp"),
            Object(Matching, "Game/ShootingGameScore.cpp"),
            Object(Matching, "Game/SoldierCommonBase.cpp"),
            Object(Matching, "Game/SoldierCommonAI.cpp"),
            Object(Matching, "Game/SonicTypeBehaviorFactory.cpp"),
            Object(Matching, "Game/SonicTypeControlFactory.cpp"),
            Object(Matching, "Game/SonicTypeExecuter.cpp"),
            Object(Matching, "Game/SpaceGadget.cpp"),
            Object(Matching, "Game/Spring.cpp"),
            Object(Matching, "Game/SpringPanel.cpp"),
            Object(Matching, "Game/StageActionManager.cpp"),
            Object(Matching, "Game/StageBase.cpp"),
            Object(Matching, "Game/StageCameraHandle.cpp"),
            Object(Matching, "Game/StageCameraList.cpp"),
            Object(Matching, "Game/StageCameraManager.cpp"),
            Object(Matching, "Game/StageCameraModeHolder.cpp"),
            Object(Matching, "Game/StageCameraPostProcess.cpp"),
            Object(Matching, "Game/StageEventList.cpp"),
            Object(Matching, "Game/StageInitalizeTask.cpp"),
            Object(Matching, "Game/StageManager.cpp"),
            Object(Matching, "Game/StageRecord.cpp"),
            Object(Matching, "Game/StageRouteDisplay.cpp"),
            Object(Matching, "Game/StageMovie.cpp"),
            Object(Matching, "Game/StageSequenceBase.cpp"),
            Object(Matching, "Game/StageSequenceManager.cpp"),
            Object(Matching, "Game/StageSequenceMovieTest.cpp"),
            Object(Matching, "Game/StageSequencePlay2POnce.cpp"),
            Object(Matching, "Game/StageSequencePlay2PThree.cpp"),
            Object(Matching, "Game/StageSequencePlayEvent.cpp"),
            Object(Matching, "Game/StageSequencePlayFlashback.cpp"),
            Object(Matching, "Game/StageSequencePlayHard.cpp"),
            Object(Matching, "Game/StageSequencePlayOnce.cpp"),
            Object(Matching, "Game/StageSequencePlayStory.cpp"),
            Object(Matching, "Game/StageStaffroll.cpp"),
            Object(Matching, "Game/StageTable.cpp"),
            Object(Matching, "Game/StageTitleTask.cpp"),
            Object(Matching, "Game/StageTimer.cpp"),
            Object(Matching, "Game/StageTriggerEventTask.cpp"),
            Object(Matching, "Game/Stick.cpp"),
            Object(Matching, "Game/StoneStatue.cpp"),
            Object(Matching, "Game/StretchGrass.cpp"),
            Object(Matching, "Game/SuctionPillar.cpp"),
            Object(Matching, "Game/SuperComputer.cpp"),
            Object(Matching, "Game/SweepMove.cpp"),
            Object(Matching, "Game/Switch.cpp"),
            Object(Matching, "Game/SystemSettings.cpp"),
            Object(Matching, "Game/Task.cpp"),
            Object(Matching, "Game/TBGRead.cpp"),
            Object(Matching, "Game/TBlockManage.cpp"),
            Object(Matching, "Game/TCsdSystem.cpp"),
            Object(Matching, "Game/TDestroyManager.cpp"),
            Object(Matching, "Game/TEnemySetTask.cpp"),
            Object(Matching, "Game/TestNakazawa.cpp"),
            Object(Matching, "Game/TExpandBG.cpp"),
            Object(Matching, "Game/TextureRasterCache.cpp"),
            Object(Matching, "Game/TFogSet.cpp"),
            Object(Matching, "Game/TGameDefaultParam.cpp"),
            Object(Matching, "Game/TGameInfomation.cpp"),
            Object(Matching, "Game/TGiCommandWindow.cpp"),
            Object(Matching, "Game/TGiHdGage.cpp"),
            Object(Matching, "Game/TGiHissatu.cpp"),
            Object(Matching, "Game/TGiHPGaugeBoss.cpp"),
            Object(Matching, "Game/TGiNumberDisplay.cpp"),
            Object(Matching, "Game/TGiPause.cpp"),
            Object(Matching, "Game/TGiRingChallenge.cpp"),
            Object(Matching, "Game/TGiScoreDisplay.cpp"),
            Object(Matching, "Game/Target.cpp"),
            Object(Matching, "Game/TargetManageTask.cpp"),
            Object(Matching, "Game/TargetSwitch.cpp"),
            Object(Matching, "Game/TextureUVAnimManagerTask.cpp"),
            Object(Matching, "Game/Thread.cpp"),
            Object(Matching, "Game/ThreatObjHolder.cpp"),
            Object(Matching, "Game/ThrowBomb.cpp"),
            Object(Matching, "Game/ThrowContainer.cpp"),
            Object(Matching, "Game/ThrowObject.cpp"),
            Object(Matching, "Game/ThrowVacuumBomb.cpp"),
            Object(Matching, "Game/TimerCountMission.cpp"),
            Object(Matching, "Game/TimerGoalMission.cpp"),
            Object(Matching, "Game/TimerMessage.cpp"),
            Object(Matching, "Game/TimerMission.cpp"),
            Object(Matching, "Game/TimeupAction.cpp"),
            Object(Matching, "Game/TMessageDisp.cpp"),
            Object(Matching, "Game/TOneFileAsync.cpp"),
            Object(Matching, "Game/TMovieManager.cpp"),
            Object(Matching, "Game/TObjBGM.cpp"),
            Object(Matching, "Game/TPauseManager.cpp"),
            Object(Matching, "Game/TPjsCsd.cpp"),
            Object(Matching, "Game/Tornado.cpp"),
            Object(Matching, "Game/TornadoCollision.cpp"),
            Object(Matching, "Game/TrigerCounter.cpp"),
            Object(Matching, "Game/TryAgainAction.cpp"),
            Object(Matching, "Game/TTextureChange.cpp"),
            Object(Matching, "Game/TurnOver.cpp"),
            Object(Matching, "Game/TVehicleBase.cpp"),
            Object(Matching, "Game/TVehicleCamera.cpp"),
            Object(Matching, "Game/TVehicleCar.cpp"),
            Object(Matching, "Game/TVehicleCarMove.cpp"),
            Object(Matching, "Game/UnkAtomicColor_800379DC.cpp"),
            Object(Matching, "Game/UnkAttackHitList_803555CC.cpp"),
            Object(Matching, "Game/UnkAxisRotation_80049778.cpp"),
            Object(Matching, "Game/UnkByteOrder_80043C58.cpp"),
            Object(Matching, "Game/UnkClumpFade_80038120.cpp"),
            Object(Matching, "Game/UnkClumpLight_80039B94.cpp"),
            Object(Matching, "Game/UnkClumpManager_800144C8.cpp"),
            Object(Matching, "Game/UnkCollisionQuery_80020D40.cpp"),
            Object(Matching, "Game/UnkEulerAngles_80049290.cpp"),
            Object(Matching, "Game/UnkEventCamera_80171F80.cpp"),
            Object(Matching, "Game/UnkEventCharaList_80172D4C.cpp"),
            Object(Matching, "Game/UnkEventModel_80170A9C.cpp"),
            Object(Matching, "Game/UnkEventPropList_8017251C.cpp"),
            Object(Matching, "Game/UnkEventState_80172EE8.cpp"),
            Object(Matching, "Game/UnkFileSystem_800371D8.cpp"),
            Object(Matching, "Game/UnkFrameMatrix_802C8068.cpp"),
            Object(Matching, "Game/UnkGadgetRegistry_80260E48.cpp"),
            Object(Matching, "Game/UnkGeometry_8003B03C.cpp"),
            Object(Matching, "Game/UnkGlobals_8004DEDC.cpp"),
            Object(Matching, "Game/UnkHandles_800459CC.cpp"),
            Object(Matching, "Game/UnkHandleTable_80045AD0.cpp"),
            Object(Matching, "Game/UnkImmediateDraw_800396D0.cpp"),
            Object(Matching, "Game/UnkMotion_8022F058.cpp"),
            Object(Matching, "Game/UnkNameTable_802DFC7C.cpp"),
            Object(Matching, "Game/UnkObject_801E29CC.cpp"),
            Object(Matching, "Game/UnkPathManager_8001B494.cpp"),
            Object(Matching, "Game/UnkPlayerAttacker_8021C958.cpp"),
            Object(Matching, "Game/UnkRenderer_800289B0.cpp"),
            Object(Matching, "Game/UnkSaveData_800BB74C.cpp"),
            Object(Matching, "Game/UnkSkeletonSetting_80051AB4.cpp"),
            Object(Matching, "Game/UnkSkeletonWrappers_80049AF4.cpp"),
            Object(Matching, "Game/UnkSnnAnim_80048A44.cpp"),
            Object(Matching, "Game/UnkSnnFile_802289B0.cpp"),
            Object(Matching, "Game/UnkSphereSweep_800221A8.cpp"),
            Object(Matching, "Game/UnkSphereTriangle_8002483C.cpp"),
            Object(Matching, "Game/UnkStageCallbacks_8016A9E0.cpp"),
            Object(Matching, "Game/UnkStageCallbacks_80286D4C.cpp"),
            Object(Matching, "Game/UnkStageCallbacks_80328048.cpp"),
            Object(Matching, "Game/UnkSystemManager_801E2128.cpp"),
            Object(Matching, "Game/UnkTaskLayers_801EB424.cpp"),
            Object(Matching, "Game/UnkTime_801E46E4.cpp"),
            Object(Matching, "Game/UpDownReel.cpp"),
            Object(Matching, "Game/VacuumBomb.cpp"),
            Object(Matching, "Game/VacuumContainer.cpp"),
            Object(Matching, "Game/VacuumObject.cpp"),
            Object(Matching, "Game/VacuumRing.cpp"),
            Object(Matching, "Game/VehicleArrow.cpp"),
            Object(Matching, "Game/VehicleAttack.cpp"),
            Object(Matching, "Game/VehicleAirBolt.cpp"),
            Object(Matching, "Game/VehicleAirSaucer.cpp"),
            Object(Matching, "Game/VehicleAirWing.cpp"),
            Object(Matching, "Game/VehicleAirWingCamera.cpp"),
            Object(Matching, "Game/VehicleBatteryArmy.cpp"),
            Object(Matching, "Game/VehicleBatteryBlackKiller.cpp"),
            Object(Matching, "Game/VehicleBirdPath.cpp"),
            Object(Matching, "Game/VehicleCarResource.cpp"),
            Object(Matching, "Game/VehicleCharaColliMove.cpp"),
            Object(Matching, "Game/VehicleData.cpp"),
            Object(Matching, "Game/VehicleColliMove.cpp"),
            Object(Matching, "Game/VehicleEffect.cpp"),
            Object(Matching, "Game/VehicleTable.cpp"),
            Object(Matching, "Game/VehicleGun.cpp"),
            Object(Matching, "Game/VehiclePathMove.cpp"),
            Object(Matching, "Game/VehicleSweep.cpp"),
            Object(Matching, "Game/VehicleWalker.cpp"),
            Object(Matching, "Game/Vine.cpp"),
            Object(Matching, "Game/VibrationManagerTask.cpp"),
            Object(Matching, "Game/VibrationManagerUnit.cpp"),
            Object(Matching, "Game/VibrationPattern.cpp"),
            Object(Matching, "Game/VibrationRequest.cpp"),
            Object(Matching, "Game/VibrationServer.cpp"),
            Object(Matching, "Game/VibrationServerGC.cpp"),
            Object(Matching, "Game/WaitInitialize.cpp"),
            Object(Matching, "Game/WalkerModel.cpp"),
            Object(Matching, "Game/WarpHole.cpp"),
            Object(Matching, "Game/WatchCamera.cpp"),
            Object(Matching, "Game/WeaponAirBolt.cpp"),
            Object(Matching, "Game/WeaponAntiAircraftRifle.cpp"),
            Object(Matching, "Game/WeaponAntiTankMissile.cpp"),
            Object(Matching, "Game/WeaponAutoRifle.cpp"),
            Object(Matching, "Game/WeaponBase.cpp"),
            Object(Matching, "Game/WeaponBazooka.cpp"),
            Object(Matching, "Game/WeaponBigBarrel.cpp"),
            Object(Matching, "Game/WeaponBlackBarrel.cpp"),
            Object(Matching, "Game/WeaponBlackSword.cpp"),
            Object(Matching, "Game/WeaponCannonBase.cpp"),
            Object(Matching, "Game/WeaponChaosSpear.cpp"),
            Object(Matching, "Game/WeaponDarkHammer.cpp"),
            Object(Matching, "Game/WeaponData.cpp"),
            Object(Matching, "Game/WeaponEggBazooka.cpp"),
            Object(Matching, "Game/WeaponEggGun.cpp"),
            Object(Matching, "Game/WeaponFlashShot.cpp"),
            Object(Matching, "Game/WeaponGrenade.cpp"),
            Object(Matching, "Game/WeaponGunBase.cpp"),
            Object(Matching, "Game/WeaponHandGun.cpp"),
            Object(Matching, "Game/WeaponHeavyShot.cpp"),
            Object(Matching, "Game/WeaponItem.cpp"),
            Object(Matching, "Game/WeaponLaserRifle.cpp"),
            Object(Matching, "Game/WeaponLightShot.cpp"),
            Object(Matching, "Game/WeaponLockonBase.cpp"),
            Object(Matching, "Game/WeaponLockonMark.cpp"),
            Object(Matching, "Game/WeaponModel.cpp"),
            Object(Matching, "Game/WeaponReflector.cpp"),
            Object(Matching, "Game/WeaponRingShot.cpp"),
            Object(Matching, "Game/WeaponRocketLauncher.cpp"),
            Object(Matching, "Game/WeaponSpecial.cpp"),
            Object(Matching, "Game/WeaponSpecialHealCannon.cpp"),
            Object(Matching, "Game/WeaponSpecialKatana.cpp"),
            Object(Matching, "Game/WeaponSpecialOmochaoGun.cpp"),
            Object(Matching, "Game/WeaponSpecialSatelliteLaser.cpp"),
            Object(Matching, "Game/WeaponSpecialShadowRifle.cpp"),
            Object(Matching, "Game/WeaponSpecialVacuumEgg.cpp"),
            Object(Matching, "Game/WeaponSplitter.cpp"),
            Object(Matching, "Game/WeaponStick.cpp"),
            Object(Matching, "Game/WeaponStickBase.cpp"),
            Object(Matching, "Game/WeaponSubMachineGun.cpp"),
            Object(Matching, "Game/WeaponTable.cpp"),
            Object(Matching, "Game/WeaponTankCannon.cpp"),
            Object(Matching, "Game/WeaponTorch.cpp"),
            Object(Matching, "Game/WeaponUtil.cpp"),
            Object(Matching, "Game/WeaponVacuumBase.cpp"),
            Object(Matching, "Game/WeaponVacuumPod.cpp"),
            Object(Matching, "Game/WeaponVulcan.cpp"),
            Object(Matching, "Game/WeaponWormShooter.cpp"),
            Object(Matching, "Game/Weight.cpp"),
        ],
    },
    {
        # RenderWare 3.7.0.2 and its toolkits/plugins, re-cut from the size-cut Game/RwCpp*.cpp units into
        # one unit per real source file (wave 41). RenderWare was a C library: its files are C, and each
        # object names the flag set it was matched with. Middleware, so counted with the SDK.
        "lib": "RenderWare",
        "mw_version": "GC/2.7",
        "cflags": cflags_base,
        "progress_category": "sdk",
        "objects": [
            Object(Matching, "RenderWare/RpWorldGameCubeVertexConvert.c", cflags=cflags_rw_132, mw_version="GC/1.3.2"),
            Object(Matching, "RenderWare/RpWorldGameCubeListSize.c", cflags=cflags_rw_132, mw_version="GC/1.3.2"),
            Object(Matching, "RenderWare/RpGeometryGameCubeInstance.c", cflags=cflags_rw_132, mw_version="GC/1.3.2"),
            Object(Matching, "RenderWare/RpWorldSectorGameCubeInstance.c", cflags=cflags_rw_132, mw_version="GC/1.3.2"),
            Object(Matching, "RenderWare/RpWorldGameCubeStripCount.c", cflags=cflags_rw_132, mw_version="GC/1.3.2"),
            Object(Matching, "RenderWare/RpWorldGameCubeDisplayList.c", cflags=cflags_rw_132, mw_version="GC/1.3.2"),
            Object(Matching, "RenderWare/RpWorldGameCubeVertexFormat.c", cflags=cflags_rw_132, mw_version="GC/1.3.2"),
            Object(Matching, "RenderWare/Rt2dBrush.c", cflags=cflags_rw_132, mw_version="GC/1.3.2"),
            Object(Matching, "RenderWare/Rt2dFont.c", cflags=cflags_rw_132_sdata, mw_version="GC/1.3.2"),
            # Range r8 (wave 41), 0x8049EA2C..0x804A9BF8.  PowerPipe and Im3D files (RxHeap, RxRenderStateVector,
            # RxKeySort, RwIm3DGameCubePipes) build with cflags_rw_driver: C, -O4,p, no lmw/stmw, writable
            # strings (the Im3D node names sit in .data) and only functions declared inline are inlined (the
            # dependency chase they serve calls small earlier functions out of line).  The plugin files
            # (RpMatFX*, RpMultiTexture*) build with cflags_rw_r5: the same with automatic inlining, which
            # expands their small static helpers and earlier API functions (fn_804A0C50 in the stream
            # callbacks, fn_804A55CC in the effect write, fn_804A932C in fn_804A95D4) and whose absence across
            # a call marks the file boundaries at 0x804A6128 and 0x804A6C74.  Measured on RxHeap.c and
            # RpMultiTextureGameCubeEffect.c: GC 2.5..2.7 give retail's code; 1.3.2/2.0 break the effect
            # stream write and 3.0a3/a5 and 1.2.5 break nearly everything.
            Object(Matching, "RenderWare/RxHeap.c", cflags=cflags_rw_driver),
            Object(Matching, "RenderWare/RxRenderStateVector.c", cflags=cflags_rw_driver),
            Object(Matching, "RenderWare/RxKeySort.c", cflags=cflags_rw_driver),
            Object(Matching, "RenderWare/RwIm3DGameCubePipes.c", cflags=cflags_rw_driver),
            Object(Matching, "RenderWare/RpMatFX.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RpMatFXGameCube.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RpMultiTextureGameCubeEffect.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RpMultiTextureGameCubeRender.c", cflags=cflags_rw_r5),
            Object(NonMatching, "RenderWare/RpMultiTextureGameCube.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RpMultiTexture.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/Rt2dDevice.c", cflags=cflags_rw_r5),
            Object(NonMatching, "RenderWare/Rt2dPath.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/Rt2dStroke.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/Rt2dFreeLists.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RtAnim.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RtCharset.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RtDict.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RtFSyst.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RtFSystDVD.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RtIntersection.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RwStreamChunk.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RwColor.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RwError.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RwSList.c", cflags=cflags_rw_r5),
            Object(NonMatching, "RenderWare/RwMatrix.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RwFreeList.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RwResources.c", cflags=cflags_rw_r5),
            Object(Matching, "RenderWare/RpGeometry.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpLight.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpMaterial.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpMaterialList.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpMesh.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpTriStrip.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpWorldSector.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpWorld.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpWorldObject.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpWorldPipe.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpGameCubeRender.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpGameCubePipelines.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpAtomicGameCube.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpWorldSectorGameCube.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpLightGameCube.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpInterpolatorGameCube.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpNativeDataGameCube.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpMaterialGameCube.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpGameCubeVertex.c", cflags=cflags_rw_r3),
            Object(Matching, "RenderWare/RpCollision.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpDMorphGeometry.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpDMorph.c", cflags=cflags_rw_c),
            Object(NonMatching, "RenderWare/RpDMorphGameCube.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpHAnim.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpPTank.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RwStreamIo.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwPluginStream.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwPlugin.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwV3d.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwResourcesHeap.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwChunkGroup.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwString.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwOsPath.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwBBox.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwCameraBinary.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwFrameBinary.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwTextureBinary.c", cflags=cflags_rw_core),
            Object(NonMatching, "RenderWare/RwCamera.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwEngine.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwFrame.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwImage.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwRaster.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwImageResample.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwFrameSync.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwTexture.c", cflags=cflags_rw_core),
            Object(Matching, "RenderWare/RwObjectHasFrame.c", cflags=cflags_rw_core),
            Object(NonMatching, "RenderWare/RwPaletteQuantize.c", cflags=cflags_rw_core),
            # 0x804485BC-0x80458CF8 (wave 41, agent q2): C with cflags_rw_c, the flags the code of
            # these files was matched with in wave 40 (RwCpp10-RwCpp13 as C; RwCpp14-RwCpp19 were C++
            # drafts and are now C as well). RpUVAnim.c keeps its one string ("UVAnim") in .sdata, as
            # RenderWare's files with strings do, so its strings are writable.
            Object(Matching, "RenderWare/RpPTankGameCube.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpPTankGameCubeRender.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpSkin.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpSkinGameCube.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpUserData.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpUVAnimKeyFrame.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpUVAnimParam.c", cflags=cflags_rw_c),
            Object(NonMatching, "RenderWare/RpUVAnim.c", cflags=[*cflags_rw_c, "-str noreadonly"]),
            Object(Matching, "RenderWare/RpWorldStream.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RpClump.c", cflags=cflags_rw_c),
            Object(Matching, "RenderWare/RwGameCubeIm2D.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwGameCubeRasterConvert.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwGameCubeDevice.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwGameCubeRaster.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwGameCubeRenderState.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwGameCubeRasterRender.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwGameCubeNativeTexture.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwGameCubeTexture.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwGameCubeDrawSync.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwGameCubeIm3D.c", cflags=[*cflags_rw_driver, "-lang=c"]),
            Object(Matching, "RenderWare/RwPowerPipe.c", cflags=[*cflags_rw_driver, "-lang=c", "-inline noauto,deferred"]),
            # The PowerPipe dependency chase, 0x8049D408..0x8049EA2C (wave 42: old Game/RwCpp63 plus the
            # requirements-list helpers cut from the end of RwPowerPipe.c): the driver's flags with
            # automatic, deferred inlining (fn_8049D4FC is expanded into itself twice, the third level
            # calls it and the helpers, which come out first, in retail's order and sizes).
            Object(Matching, "RenderWare/RxDependencyChase.c", cflags=[*cflags_rw_driver, "-lang=c", "-inline auto,deferred"]),
        ],
    },
]


# Optional callback to adjust link order. This can be used to add, remove, or reorder objects.
# This is called once per module, with the module ID and the current link order.
#
# For example, this adds "dummy.c" to the end of the DOL link order if configured with --non-matching.
# "dummy.c" *must* be configured as a Matching (or Equivalent) object in order to be linked.
def link_order_callback(module_id: int, objects: List[str]) -> List[str]:
    # Don't modify the link order for matching builds
    if not config.non_matching:
        return objects
    if module_id == 0:  # DOL
        return objects + ["dummy.c"]
    return objects


# Uncomment to enable the link order callback.
# config.link_order_callback = link_order_callback


# Optional extra categories for progress tracking
# Adjust as desired for your project
config.progress_categories = [
    ProgressCategory("game", "Game Code"),
    ProgressCategory("sdk", "SDK Code"),
]
config.progress_each_module = args.verbose
# Optional extra arguments to `objdiff-cli report generate`
config.progress_report_args = [
    # Marks relocations as mismatching if the target value is different
    # Default is "functionRelocDiffs=none", which is most lenient
    # "--config functionRelocDiffs=data_value",
]

if args.mode == "configure":
    # Write build.ninja and objdiff.json
    generate_build(config)
elif args.mode == "progress":
    # Print progress information, then refresh docs/progress.html
    calculate_progress(config)
    from tools.progress_page import write_page_for_build

    write_page_for_build(config.version)
else:
    sys.exit("Unknown mode: " + args.mode)
