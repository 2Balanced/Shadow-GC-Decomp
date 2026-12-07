/* The story's event lists (file name invented; no class of the unit has RTTI): which events follow
 * which stage, the memory-card event list (UnkCard_801D3140, the vector of event records behind
 * fn_801D3140) that is filled from them and read back by the stage sequences and the goal action,
 * the event numbers of the stage voices, and a small registry of the tasks that are on screen, kept
 * in the object fn_80014B90 returns. Names marked "(name inferred)" are not original. Definitions
 * are in reverse address order (deferred inlining emits functions last-defined first); the vector's
 * members defined out of line come out at the end of the unit. */
#define MSL_VECTOR_MIDDLE
#define MSL_VECTOR_SWAP_GLOBAL
#define MSL_VECTOR_BACK
#define MSL_VECTOR_ERASE_ONE
#define MSL_VECTOR_ERASE_ONE_DATA
#define MSL_ALGORITHM_COPY
#include <dolphin/types.h>
#include "size_assert.h"
#include <string.h>
#include <vector>

class Task;
class UnkObject_800B74B4;

/* The game state (struct name unknown; as far as this unit reads it). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x88];
    /* 0x088 */ u32 field_0x88; /* bit 0 picks the voice event (meaning unknown) */
    /* 0x08C */ u8 field_0x8C[0xC0 - 0x8C];
    /* 0x0C0 */ u8 field_0xC0; /* (meaning unknown; see Game/ActStageController.cpp) */
    /* 0x0C1 */ u8 field_0xC1[0xCC - 0xC1];
    /* 0x0CC */ s32 m_mode; /* the event list is used in modes 1 and 7 (meaning inferred) */
    /* 0x0D0 */ u8 field_0xD0; /* set: no events (meaning unknown) */
    /* 0x0D1 */ u8 field_0xD1[0x150 - 0xD1];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* The save data fn_800BB74C returns (class unknown; as far as this unit reads it). */
struct UnkSaveData_800BB74C {
    /* 0x00 */ u8 field_0x0[0x98];
    /* 0x98 */ s32 field_0x98; /* (meaning unknown) */
};

/* What fn_80176C3C returns (struct name unknown; as far as this unit reads it). */
struct UnkStage_80176C3C {
    /* 0x00 */ u8 field_0x0[0x8];
    /* 0x08 */ u32 m_flags; /* bit 2: a voice from the second table; bit 3: event 0x39E */
    /* 0x0C */ u8 field_0xC[0x4C - 0xC];
    /* 0x4C */ s32 field_0x4C; /* the column of the voice table */
};

/* An event and the value that goes with it (struct name unknown). */
struct UnkEventPair_8025D280 {
    /* 0x0 */ s32 m_event;
    /* 0x4 */ s32 m_value;
};

/* A memory-card event record (struct name unknown; see Game/GoalAction.cpp): an event pair, and
 * which list of the stage's events it came from (0 or 1). */
struct UnkCardSlot_8025D41C {
    /* 0x0 */ UnkEventPair_8025D280 m_pair;
    /* 0x8 */ s32 field_0x8;
};

/* The events that follow the stage m_to when it is reached from m_from (struct name unknown; m_type
 * 1 and 2 also need the save data's field_0x98 to be 3 and 5). */
struct UnkStageEvents_8025D504 {
    /* 0x00 */ s32 m_from;
    /* 0x04 */ s32 m_to;
    /* 0x08 */ s32 m_type;
    /* 0x0C */ const UnkEventPair_8025D280 *m_first[7];
    /* 0x28 */ const UnkEventPair_8025D280 *m_second[7];
};
SIZE_ASSERT(UnkStageEvents_8025D504, 0x44);

/* A task on screen (struct name unknown). */
struct UnkTaskEntry_8025D1C4 {
    /* 0x00 */ u8 m_used;
    /* 0x04 */ Task *m_task;
    /* 0x08 */ s32 m_kind;
    /* 0x0C */ u8 field_0xC[0x38 - 0xC];
};
SIZE_ASSERT(UnkTaskEntry_8025D1C4, 0x38);

/* The registry of the tasks on screen fn_80014B90 returns (struct name unknown). */
struct UnkTaskRegistry_80014B90 {
    /* 0x0000 */ UnkTaskEntry_8025D1C4 m_entries[128];
    /* 0x1C00 */ s32 m_cursor;
};

extern "C" {
UnkObject_800B74B4 *fn_800B74B4(void);
UnkStage_80176C3C *fn_80176C3C(UnkObject_800B74B4 *object, int index);
UnkSaveData_800BB74C *fn_800BB74C(void);
}

/* The memory-card event list (struct name unknown; see Game/Advertise.cpp). */
struct UnkCard_801D3140 {
    /* 0x0 */ std::vector<UnkCardSlot_8025D41C> m_slots;
};
SIZE_ASSERT(UnkCard_801D3140, 0xC);

/* Empties the event list (name inferred). */
extern "C" void fn_8025D6FC(UnkCard_801D3140 *card) {
    card->m_slots.clear();
}

/* Reported when no events follow a stage (name inferred; it does nothing). */
inline void ReportNoEvents(UnkObject_800B74B4 *a, UnkObject_800B74B4 *b) {}

/* The event pairs (0x805F77F8.., in .sdata2). */
// lbl_805F77F8: pair 00
static const UnkEventPair_8025D280 lbl_805F77F8 = {0x3E9, 0x0};
// lbl_805F7800: pair 01
static const UnkEventPair_8025D280 lbl_805F7800 = {0x44D, 0x388};
// lbl_805F7808: pair 02
static const UnkEventPair_8025D280 lbl_805F7808 = {0x7D1, 0x64};
// lbl_805F7810: pair 03
static const UnkEventPair_8025D280 lbl_805F7810 = {0x835, 0x64};
// lbl_805F7818: pair 04
static const UnkEventPair_8025D280 lbl_805F7818 = {0x836, 0xC9};
// lbl_805F7820: pair 05
static const UnkEventPair_8025D280 lbl_805F7820 = {0x899, 0x64};
// lbl_805F7828: pair 06
static const UnkEventPair_8025D280 lbl_805F7828 = {0x8A3, 0xD2};
// lbl_805F7830: pair 07
static const UnkEventPair_8025D280 lbl_805F7830 = {0x8FD, 0x386};
// lbl_805F7838: pair 08
static const UnkEventPair_8025D280 lbl_805F7838 = {0xBB9, 0x385};
// lbl_805F7840: pair 09
static const UnkEventPair_8025D280 lbl_805F7840 = {0xBC3, 0x136};
// lbl_805F7848: pair 10
static const UnkEventPair_8025D280 lbl_805F7848 = {0xC1D, 0x12D};
// lbl_805F7850: pair 11
static const UnkEventPair_8025D280 lbl_805F7850 = {0xC81, 0x12E};
// lbl_805F7858: pair 12
static const UnkEventPair_8025D280 lbl_805F7858 = {0xFA1, 0x387};
// lbl_805F7860: pair 13
static const UnkEventPair_8025D280 lbl_805F7860 = {0xFA2, 0x190};
// lbl_805F7868: pair 14
static const UnkEventPair_8025D280 lbl_805F7868 = {0x1005, 0x0};
// lbl_805F7870: pair 15
static const UnkEventPair_8025D280 lbl_805F7870 = {0x1006, 0x0};
// lbl_805F7878: pair 16
static const UnkEventPair_8025D280 lbl_805F7878 = {0x100F, 0x19A};
// lbl_805F7880: pair 17
static const UnkEventPair_8025D280 lbl_805F7880 = {0x1069, 0x0};
// lbl_805F7888: pair 18
static const UnkEventPair_8025D280 lbl_805F7888 = {0x106A, 0x5};
// lbl_805F7890: pair 19
static const UnkEventPair_8025D280 lbl_805F7890 = {0x10CD, 0x385};
// lbl_805F7898: pair 20
static const UnkEventPair_8025D280 lbl_805F7898 = {0x10D7, 0x19B};
// lbl_805F78A0: pair 21
static const UnkEventPair_8025D280 lbl_805F78A0 = {0x1131, 0x388};
// lbl_805F78A8: pair 22
static const UnkEventPair_8025D280 lbl_805F78A8 = {0x113B, 0x19C};
// lbl_805F78B0: pair 23
static const UnkEventPair_8025D280 lbl_805F78B0 = {0x1389, 0x38A};
// lbl_805F78B8: pair 24
static const UnkEventPair_8025D280 lbl_805F78B8 = {0x1393, 0x1FE};
// lbl_805F78C0: pair 25
static const UnkEventPair_8025D280 lbl_805F78C0 = {0x139D, 0x190};
// lbl_805F78C8: pair 26
static const UnkEventPair_8025D280 lbl_805F78C8 = {0x139E, 0x388};
// lbl_805F78D0: pair 27
static const UnkEventPair_8025D280 lbl_805F78D0 = {0x139F, 0x387};
// lbl_805F78D8: pair 28
static const UnkEventPair_8025D280 lbl_805F78D8 = {0x13A0, 0x0};
// lbl_805F78E0: pair 29
static const UnkEventPair_8025D280 lbl_805F78E0 = {0x13ED, 0x386};
// lbl_805F78E8: pair 30
static const UnkEventPair_8025D280 lbl_805F78E8 = {0x1451, 0x1F6};
// lbl_805F78F0: pair 31
static const UnkEventPair_8025D280 lbl_805F78F0 = {0x145B, 0x1FF};
// lbl_805F78F8: pair 32
static const UnkEventPair_8025D280 lbl_805F78F8 = {0x14B5, 0x1F6};
// lbl_805F7900: pair 33
static const UnkEventPair_8025D280 lbl_805F7900 = {0x14B6, 0x38A};
// lbl_805F7908: pair 34
static const UnkEventPair_8025D280 lbl_805F7908 = {0x14B5, 0x1F6};
// lbl_805F7910: pair 35
static const UnkEventPair_8025D280 lbl_805F7910 = {0x151A, 0x38A};
// lbl_805F7918: pair 36
static const UnkEventPair_8025D280 lbl_805F7918 = {0x151B, 0x389};
// lbl_805F7920: pair 37
static const UnkEventPair_8025D280 lbl_805F7920 = {0x1771, 0x388};
// lbl_805F7928: pair 38
static const UnkEventPair_8025D280 lbl_805F7928 = {0x17D5, 0x389};
// lbl_805F7930: pair 39
static const UnkEventPair_8025D280 lbl_805F7930 = {0x17D6, 0x38C};
// lbl_805F7938: pair 40
static const UnkEventPair_8025D280 lbl_805F7938 = {0x17D7, 0x1F5};
// lbl_805F7940: pair 41
static const UnkEventPair_8025D280 lbl_805F7940 = {0x17D8, 0x1F6};
// lbl_805F7948: pair 42
static const UnkEventPair_8025D280 lbl_805F7948 = {0x1839, 0x1F5};
// lbl_805F7950: pair 43
static const UnkEventPair_8025D280 lbl_805F7950 = {0x183A, 0x1F6};
// lbl_805F7958: pair 44
static const UnkEventPair_8025D280 lbl_805F7958 = {0x183B, 0x1F7};
// lbl_805F7960: pair 45
static const UnkEventPair_8025D280 lbl_805F7960 = {0x189D, 0x1FE};
// lbl_805F7968: pair 46
static const UnkEventPair_8025D280 lbl_805F7968 = {0x189E, 0x38B};
// lbl_805F7970: pair 47
static const UnkEventPair_8025D280 lbl_805F7970 = {0x189F, 0x1FE};
// lbl_805F7978: pair 48
static const UnkEventPair_8025D280 lbl_805F7978 = {0x1901, 0x389};
// lbl_805F7980: pair 49
static const UnkEventPair_8025D280 lbl_805F7980 = {0x1902, 0x1FE};
// lbl_805F7988: pair 50
static const UnkEventPair_8025D280 lbl_805F7988 = {0x1B59, 0x263};
// lbl_805F7990: pair 51
static const UnkEventPair_8025D280 lbl_805F7990 = {0x1B63, 0x263};
// lbl_805F7998: pair 52
static const UnkEventPair_8025D280 lbl_805F7998 = {0x1BBD, 0x262};
// lbl_805F79A0: pair 53
static const UnkEventPair_8025D280 lbl_805F79A0 = {0x1BC7, 0x262};
// lbl_805F79A8: pair 54
static const UnkEventPair_8025D280 lbl_805F79A8 = {0x1C21, 0x265};
// lbl_805F79B0: pair 55
static const UnkEventPair_8025D280 lbl_805F79B0 = {0x1C2B, 0x265};
// lbl_805F79B8: pair 56
static const UnkEventPair_8025D280 lbl_805F79B8 = {0x1C85, 0x264};
// lbl_805F79C0: pair 57
static const UnkEventPair_8025D280 lbl_805F79C0 = {0x1C8F, 0x264};
// lbl_805F79C8: pair 58
static const UnkEventPair_8025D280 lbl_805F79C8 = {0x1CE9, 0x266};
// lbl_805F79D0: pair 59
static const UnkEventPair_8025D280 lbl_805F79D0 = {0x1CF3, 0x266};
// lbl_805F79D8: pair 60
static const UnkEventPair_8025D280 lbl_805F79D8 = {0x1D4D, 0x266};
// lbl_805F79E0: pair 61
static const UnkEventPair_8025D280 lbl_805F79E0 = {0x1D57, 0x266};
// lbl_805F79E8: pair 62
static const UnkEventPair_8025D280 lbl_805F79E8 = {0x1DB1, 0x267};
// lbl_805F79F0: pair 63
static const UnkEventPair_8025D280 lbl_805F79F0 = {0x1DBB, 0x267};
// lbl_805F79F8: pair 64
static const UnkEventPair_8025D280 lbl_805F79F8 = {0x1E15, 0x268};
// lbl_805F7A00: pair 65
static const UnkEventPair_8025D280 lbl_805F7A00 = {0x1E1F, 0x268};
// lbl_805F7A08: pair 66
static const UnkEventPair_8025D280 lbl_805F7A08 = {0x1E79, 0x26A};
// lbl_805F7A10: pair 67
static const UnkEventPair_8025D280 lbl_805F7A10 = {0x1E83, 0x26A};
// lbl_805F7A18: pair 68
static const UnkEventPair_8025D280 lbl_805F7A18 = {0x1EDD, 0x269};
// lbl_805F7A20: pair 69
static const UnkEventPair_8025D280 lbl_805F7A20 = {0x1EE7, 0x269};
// lbl_805F7A28: pair 70
static const UnkEventPair_8025D280 lbl_805F7A28 = {0x1F41, 0x64};
// lbl_805F7A30: pair 71
static const UnkEventPair_8025D280 lbl_805F7A30 = {0x1F42, 0x38D};
// lbl_805F7A38: pair 72
static const UnkEventPair_8025D280 lbl_805F7A38 = {0x1F43, 0x0};
// lbl_805F7A40: pair 73
static const UnkEventPair_8025D280 lbl_805F7A40 = {0x1F44, 0x38D};
// lbl_805F7A48: pair 74
static const UnkEventPair_8025D280 lbl_805F7A48 = {0x1F45, 0x38B};
// lbl_805F7A50: pair 75
static const UnkEventPair_8025D280 lbl_805F7A50 = {0x1F46, 0x38D};
// lbl_805F7A58: pair 76
static const UnkEventPair_8025D280 lbl_805F7A58 = {0x1FA5, 0x38E};
// lbl_805F7A60: pair 77
static const UnkEventPair_8025D280 lbl_805F7A60 = {0x1FA6, 0x389};
// lbl_805F7A68: pair 78
static const UnkEventPair_8025D280 lbl_805F7A68 = {0x1FA7, 0x38E};
// lbl_805F7A70: pair 79
static const UnkEventPair_8025D280 lbl_805F7A70 = {0x1FA8, 0x388};
// lbl_805F7A78: pair 80
static const UnkEventPair_8025D280 lbl_805F7A78 = {0x1FA9, 0x38D};
// lbl_805F7A80: pair 81
static const UnkEventPair_8025D280 lbl_805F7A80 = {0x1FAA, 0x38E};
// lbl_805F7A88: pair 82
static const UnkEventPair_8025D280 lbl_805F7A88 = {0x2009, 0x0};
// lbl_805F7A90: pair 83
static const UnkEventPair_8025D280 lbl_805F7A90 = {0x200A, 0x38F};
// lbl_805F7A98: pair 84
static const UnkEventPair_8025D280 lbl_805F7A98 = {0x200B, 0x388};
// lbl_805F7AA0: pair 85
static const UnkEventPair_8025D280 lbl_805F7AA0 = {0x200C, 0x389};

/* The pairs in event order (fn_8025D280). */
// lbl_8054A230: pairs
static const UnkEventPair_8025D280 *lbl_8054A230[86] = {
    &lbl_805F77F8, &lbl_805F7800, &lbl_805F7808, &lbl_805F7810, &lbl_805F7818, &lbl_805F7820,
    &lbl_805F7828, &lbl_805F7830, &lbl_805F7838, &lbl_805F7840, &lbl_805F7848, &lbl_805F7850,
    &lbl_805F7858, &lbl_805F7860, &lbl_805F7868, &lbl_805F7870, &lbl_805F7878, &lbl_805F7880,
    &lbl_805F7888, &lbl_805F7890, &lbl_805F7898, &lbl_805F78A0, &lbl_805F78A8, &lbl_805F78B0,
    &lbl_805F78B8, &lbl_805F78C0, &lbl_805F78C8, &lbl_805F78D0, &lbl_805F78D8, &lbl_805F78E0,
    &lbl_805F78E8, &lbl_805F78F0, &lbl_805F78F8, &lbl_805F7900, &lbl_805F7908, &lbl_805F7910,
    &lbl_805F7918, &lbl_805F7920, &lbl_805F7928, &lbl_805F7930, &lbl_805F7938, &lbl_805F7940,
    &lbl_805F7948, &lbl_805F7950, &lbl_805F7958, &lbl_805F7960, &lbl_805F7968, &lbl_805F7970,
    &lbl_805F7978, &lbl_805F7980, &lbl_805F7988, &lbl_805F7990, &lbl_805F7998, &lbl_805F79A0,
    &lbl_805F79A8, &lbl_805F79B0, &lbl_805F79B8, &lbl_805F79C0, &lbl_805F79C8, &lbl_805F79D0,
    &lbl_805F79D8, &lbl_805F79E0, &lbl_805F79E8, &lbl_805F79F0, &lbl_805F79F8, &lbl_805F7A00,
    &lbl_805F7A08, &lbl_805F7A10, &lbl_805F7A18, &lbl_805F7A20, &lbl_805F7A28, &lbl_805F7A30,
    &lbl_805F7A38, &lbl_805F7A40, &lbl_805F7A48, &lbl_805F7A50, &lbl_805F7A58, &lbl_805F7A60,
    &lbl_805F7A68, &lbl_805F7A70, &lbl_805F7A78, &lbl_805F7A80, &lbl_805F7A88, &lbl_805F7A90,
    &lbl_805F7A98, &lbl_805F7AA0,
};

/* The events that follow each stage. */
// lbl_8054A388: stage events
static UnkStageEvents_8025D504 lbl_8054A388[65] = {
    {-1, 5, 0, {&lbl_805F77F8}},
    {5, 6, 0, {&lbl_805F7800, &lbl_805F7808}},
    {5, 7, 0, {&lbl_805F7800, &lbl_805F7810, &lbl_805F7818}},
    {5, 8, 0, {&lbl_805F7800, &lbl_805F7820}},
    {6, 9, 0, {&lbl_805F7830, &lbl_805F7838}},
    {6, 10, 0, {&lbl_805F7830, &lbl_805F7848}},
    {7, 9, 0, {&lbl_805F7830, &lbl_805F7838}},
    {7, 10, 0, {&lbl_805F7830, &lbl_805F7848}},
    {7, 11, 0, {&lbl_805F7830, &lbl_805F7850}},
    {8, 28, 0, {&lbl_805F7828}},
    {28, 10, 0, {&lbl_805F7830, &lbl_805F7848}},
    {28, 11, 0, {&lbl_805F7830, &lbl_805F7850}},
    {9, 29, 0, {&lbl_805F7840}},
    {29, 12, 0, {&lbl_805F7858, &lbl_805F7860}},
    {29, 13, 0, {&lbl_805F7870}},
    {29, 14, 0, {&lbl_805F7880, &lbl_805F7888}},
    {10, 13, 0, {&lbl_805F7868}},
    {10, 14, 0, {&lbl_805F7880, &lbl_805F7888}},
    {10, 15, 0, {&lbl_805F7890}},
    {11, 14, 0, {&lbl_805F7880, &lbl_805F7888}},
    {11, 15, 0, {&lbl_805F7890}},
    {11, 16, 0, {&lbl_805F78A0}},
    {12, 17, 0, {&lbl_805F78B0}},
    {12, 18, 0, {&lbl_805F78E0}},
    {13, 30, 0, {&lbl_805F7878}},
    {30, 17, 0, {&lbl_805F78B0}},
    {30, 18, 0, {&lbl_805F78E0}},
    {30, 19, 0, {&lbl_805F78E8}},
    {14, 18, 0, {&lbl_805F78E0}},
    {14, 19, 0, {&lbl_805F78E8}},
    {14, 20, 0, {&lbl_805F78F8, &lbl_805F7900}},
    {15, 31, 0, {&lbl_805F7898}},
    {31, 19, 0, {&lbl_805F78E8}},
    {31, 20, 0, {&lbl_805F78F8, &lbl_805F7900}},
    {31, 21, 0, {&lbl_805F7908, &lbl_805F7910, &lbl_805F7918}},
    {16, 32, 0, {&lbl_805F78A8}},
    {32, 20, 0, {&lbl_805F78F8, &lbl_805F7900}},
    {32, 21, 0, {&lbl_805F7908, &lbl_805F7910, &lbl_805F7918}},
    {17, 33, 0, {&lbl_805F78B8}},
    {33, 22, 0, {&lbl_805F78C0, &lbl_805F78C8, &lbl_805F78D0, &lbl_805F78D8, &lbl_805F7920}},
    {33, 23, 0, {&lbl_805F78C0, &lbl_805F78C8, &lbl_805F78D0, &lbl_805F7928, &lbl_805F7930}},
    {18, 22, 0, {&lbl_805F7920}},
    {18, 23, 0, {&lbl_805F7938, &lbl_805F7930}},
    {18, 24, 0, {&lbl_805F7948}},
    {19, 34, 0, {&lbl_805F78F0}},
    {34, 23, 0, {&lbl_805F7940, &lbl_805F7930}},
    {34, 24, 0, {&lbl_805F7950}},
    {34, 25, 0, {&lbl_805F7960, &lbl_805F7968, &lbl_805F7970}},
    {20, 24, 0, {&lbl_805F7958}},
    {20, 25, 0, {&lbl_805F7960, &lbl_805F7968, &lbl_805F7970}},
    {20, 26, 0, {&lbl_805F7978, &lbl_805F7980}},
    {21, 25, 0, {&lbl_805F7960, &lbl_805F7968, &lbl_805F7970}},
    {21, 26, 0, {&lbl_805F7978, &lbl_805F7980}},
    {22, 36, 0, {&lbl_805F7988}, {&lbl_805F7990}},
    {22, 35, 0, {&lbl_805F7998}, {&lbl_805F79A0}},
    {23, 38, 0, {&lbl_805F79A8}, {&lbl_805F79B0}},
    {23, 37, 0, {&lbl_805F79B8}, {&lbl_805F79C0}},
    {24, 39, 1, {&lbl_805F79C8}, {&lbl_805F79D0}},
    {24, 39, 0, {&lbl_805F79D8}, {&lbl_805F79E0}},
    {25, 40, 0, {&lbl_805F79E8}, {&lbl_805F79F0}},
    {25, 41, 0, {&lbl_805F79F8}, {&lbl_805F7A00}},
    {26, 43, 0, {&lbl_805F7A08}, {&lbl_805F7A10}},
    {26, 42, 0, {&lbl_805F7A18}, {&lbl_805F7A20}},
    {-1, 27, 0, {&lbl_805F7A28, &lbl_805F7A30, &lbl_805F7A38, &lbl_805F7A40, &lbl_805F7A48, &lbl_805F7A50}},
    {27, 44, 0, {&lbl_805F7A58, &lbl_805F7A60, &lbl_805F7A68, &lbl_805F7A70, &lbl_805F7A78, &lbl_805F7A80}, {&lbl_805F7A88, &lbl_805F7A90, &lbl_805F7A98, &lbl_805F7AA0}},
};

/* The event of each stage voice, by voice and column (0: event 0x384). */
// lbl_8054B4CC: voice events
static s32 lbl_8054B4CC[13][8] = {
    {0x384, 0, 0x320, 0x321, 0x385, 0x322, 0, 0x323},
    {0x386, 0, 0x329, 0x32A, 0x387, 0x32B, 0x32C, 0x32D},
    {0x39A, 0, 0, 0, 0x39B, 0x335, 0, 0},
    {0x392, 0, 0, 0x331, 0x393, 0, 0x332, 0x333},
    {0x388, 0, 0, 0, 0x389, 0, 0, 0},
    {0x398, 0, 0, 0x32E, 0x399, 0, 0x32F, 0x330},
    {0x396, 0, 0, 0, 0x397, 0x336, 0x337, 0x338},
    {0x39C, 0, 0, 0, 0x39D, 0, 0x339, 0x33A},
    {0x390, 0, 0, 0, 0x391, 0, 0, 0},
    {0x394, 0, 0, 0, 0x395, 0, 0, 0},
    {0x38A, 0, 0, 0, 0x38B, 0, 0, 0},
    {0x38E, 0, 0, 0, 0x38F, 0, 0x334, 0},
    {0x38C, 0, 0x324, 0x325, 0x38D, 0x326, 0x327, 0x328},
};

/* The voice events of the second kind of stage (by field_0x88 bit 0; only column 1 is read). */
// lbl_8054B66C: boss voice events
static s32 lbl_8054B66C[2][2] = {
    {0x3B6, 0x3C0},
    {0x3B7, 0x3C1},
};

/* Adds the events that follow stage to to the event list (name inferred). */
extern "C" void fn_8025D504(UnkCard_801D3140 *card, int from, int to) {
    if (lbl_8057D6A0.field_0xD0 != 0) {
        return;
    }
    if (lbl_8057D6A0.m_mode == 1 || lbl_8057D6A0.m_mode == 7) {
        const s32 *type;
        UnkStageEvents_8025D504 *events;
        int k;
        u32 i;
        int j;
        for (i = 0; i < 65; i++) {
            UnkStageEvents_8025D504 *entry = &lbl_8054A388[i];
            if (from == entry->m_from && to == entry->m_to) {
                type = &entry->m_type;
                if (*type == 0) {
                    break;
                }
                if (*type == 1 && fn_800BB74C()->field_0x98 == 3) {
                    break;
                }
                if (*type == 2 && fn_800BB74C()->field_0x98 == 5) {
                    break;
                }
            }
        }
        if (i == 65) {
            ReportNoEvents(fn_800B74B4(), fn_800B74B4());
            return;
        }
        events = &lbl_8054A388[i];
        for (j = 0; j < 7; j++) {
            const UnkEventPair_8025D280 *pair = events->m_first[j];
            if (pair != 0) {
                UnkCardSlot_8025D41C slot;
                slot.m_pair.m_event = pair->m_event;
                slot.m_pair.m_value = pair->m_value;
                slot.field_0x8 = 0;
                card->m_slots.push_back(slot);
            }
        }
        for (k = 0; k < 7; k++) {
            const UnkEventPair_8025D280 *pair = events->m_second[k];
            if (pair != 0) {
                UnkCardSlot_8025D41C slot;
                slot.m_pair.m_event = pair->m_event;
                slot.m_pair.m_value = pair->m_value;
                slot.field_0x8 = 1;
                card->m_slots.push_back(slot);
            }
        }
    }
}

/* Takes the first event of type (2: any) from the event list into slot (name inferred). */
extern "C" bool fn_8025D41C(UnkCard_801D3140 *card, UnkCardSlot_8025D41C *slot, int type, bool pop) {
    if (lbl_8057D6A0.field_0xD0 != 0) {
        return false;
    }
    if (lbl_8057D6A0.m_mode == 1 || lbl_8057D6A0.m_mode == 7) {
        if (card->m_slots.empty()) {
            return false;
        }
        UnkCardSlot_8025D41C &first = *card->m_slots.begin();
        if (type == 2 || type == first.field_0x8) {
            if (slot != 0) {
                *slot = first;
            }
            if (pop) {
                card->m_slots.erase(&first);
            }
            return true;
        }
    }
    return false;
}

/* Sets the list each event came from to value (name inferred). */
extern "C" void fn_8025D38C(UnkCard_801D3140 *card, int value) {
    for (UnkCardSlot_8025D41C *it = card->m_slots.begin(); it != card->m_slots.end(); it++) {
        it->field_0x8 = value;
    }
}

/* The event of stage voice id (name inferred). */
extern "C" s32 fn_8025D2C4(UnkCard_801D3140 *card, s32 id) {
    if (id < 0 || id > 12) {
        id = 0;
    }
    UnkStage_80176C3C *stage = fn_80176C3C(fn_800B74B4(), -1);
    if (stage != 0) {
        if (stage->m_flags & 4) {
            return lbl_8054B66C[lbl_8057D6A0.field_0x88 & 1][1];
        }
        if (stage->m_flags & 8) {
            return 0x39E;
        }
        s32 column = fn_80176C3C(fn_800B74B4(), -1)->field_0x4C;
        s32 event = lbl_8054B4CC[id][column];
        if (event == 0) {
            event = 0x384;
        }
        return event;
    }
    return 0;
}

/* The index of event in the pair table, or -1 (name inferred). */
extern "C" int fn_8025D280(int event) {
    for (int i = 0; i < 86; i++) {
        if (event == lbl_8054A230[i]->m_event) {
            return i;
        }
    }
    return -1;
}

/* Set while the registry is being changed (name inferred). */
// lbl_805F0028: registry busy
static u8 lbl_805F0028;

/* Clears the registry (name inferred). */
extern "C" UnkTaskRegistry_80014B90 *fn_8025D240(UnkTaskRegistry_80014B90 *registry) {
    registry->m_cursor = 0;
    memset(registry, 0, sizeof(registry->m_entries));
    return registry;
}

/* Adds task to the registry (name inferred). */
extern "C" bool fn_8025D1C4(UnkTaskRegistry_80014B90 *registry, Task *task, int kind, const char *name) {
    lbl_805F0028 = 1;
    s32 start = registry->m_cursor;
    do {
        if (registry->m_entries[registry->m_cursor].m_used == 0) {
            registry->m_entries[registry->m_cursor].m_used = 1;
            UnkTaskEntry_8025D1C4 *entry = &registry->m_entries[registry->m_cursor];
            entry->m_task = task;
            entry->m_kind = kind;
            lbl_805F0028 = 0;
            return true;
        }
        registry->m_cursor++;
        if (registry->m_cursor >= 128) {
            registry->m_cursor = 0;
        }
    } while (registry->m_cursor != start);
    return false;
}

/* Removes task from the registry (name inferred). */
extern "C" bool fn_8025D144(UnkTaskRegistry_80014B90 *registry, Task *task) {
    lbl_805F0028 = 1;
    s32 start = registry->m_cursor;
    do {
        UnkTaskEntry_8025D1C4 *entry = &registry->m_entries[registry->m_cursor];
        if (entry->m_used != 0 && entry->m_task == task) {
            entry->m_used = 0;
            lbl_805F0028 = 0;
            return true;
        }
        registry->m_cursor++;
        if (registry->m_cursor > 128) {
            registry->m_cursor = 0;
        }
    } while (registry->m_cursor != start);
    lbl_805F0028 = 0;
    return false;
}

/* Whether a task of kind is on screen (name inferred). */
extern "C" bool fn_8025D104(UnkTaskRegistry_80014B90 *registry, int kind) {
    for (int i = 0; i < 128; i++) {
        if (registry->m_entries[i].m_used != 0 && kind == registry->m_entries[i].m_kind) {
            return true;
        }
    }
    return false;
}
