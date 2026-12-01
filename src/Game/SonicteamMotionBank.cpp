/* The motion library's motion banks (no class with RTTI; file name and all names inferred). A bank
 * holds a run of motion ids starting at its base id: each id has a record of its name, its motion
 * data (a header, then a chain of half-float key tracks, see Game/MotionHalfKeyTrack.cpp) and an
 * optional list of events. Registering a bank (fn_80413058) gives it free ids when it asks for
 * them, enters every motion's skeleton through the registry (Game/SonicteamMotionRegistry.cpp)
 * and then moves the bank into ARAM (fn_80413538): from then on its records are only described,
 * and a motion is read back into main memory on demand (fn_80413318) and kept with a reference
 * count until it is released. The event readers (fn_80411818, fn_80411DEC) walk a motion's
 * events one at a time and report the ones the current frame range passes.
 * Other units call these by their fn_ names, so they keep them; the file name is invented and
 * everything here is named from what the code does. Definitions are in reverse address order
 * (deferred inlining emits functions last-defined first).
 *
 * Matching since wave 49 (fn_80413318 closed; see below).
 * Wave 49 (agent g3, tools/schedtrace.py, probes/Game_SonicteamMotionBank_W49g3.py): fn_80413318
 * matches. Its last 4 rows were the scheduler's: in the first pass the third read's subf r4 (height
 * 1, not urgent) lost cycle 0's second slot to mr r5 on the opcode class. With the source address in
 * a local and `#pragma opt_dead_assignments off` around the function, the subtraction goes into the
 * local and is copied to r4, so it has a successor (height 2, urgent in cycle 0); the allocator then
 * deletes the copy and the block is scheduled again after allocation from that order, without the
 * class rule: add, subf, mr r3, mr r5, as retail has it. The local alone, or the pragma alone, keeps
 * 4 rows.
 * Wave 47 (agent g2, tools/alloctrace.py, probes/Game_SonicteamMotionBank_W47g2.py): fn_80411DEC
 * matches. The trace showed PassesPoint's hit (an inline's local, index above the loop's hoisted
 * masks) coloured ahead of them, and the hoisted (u16)type numbered above type & 0x8000; a
 * what-if replay of the colouring said the hit wants an index below the masks and (u16)type one
 * between the two masks. PassesPoint's body written out in fn_80411DEC with `int hit` a local of
 * the function (17 rows to 4), and the 0x4000 test spelled `(int)(u32)type & 0x4000` (the
 * zero-extension common to it and the compare becomes a common subexpression, created before the
 * loop-invariant masks; `(u32)type & 0x4000` alone gives the registers with an unsigned compare)
 * give retail's registers. fn_80413318's third ARAM read was tried with the source address in a
 * local before or after the cursor step, the cursor step inside the call, the length in a local
 * and the subtraction respelled (probes/Game_SonicteamMotionBank_W47g2b.py): 4 rows each.
 * Wave 45 (probes/Game_SonicteamMotionBank_W45*.py): fn_80412BFC matches (see there).
 * fn_80413318 is at 4 rows of 136 (75 before): the second misalignment read through an inline
 * (`buffer += 0x20 - Misalign32(buffer);`, the test written out) gives entry retail's r31, the
 * cursor declared ahead of the buffer, the offsets and lengths computed name first
 * (nameOffset, nameLength, dataOffset, dataLength), the event length's sum cast to s32 and the
 * allocation size written 0x40 + name + data + event give the rest; left is the third ARAM read's
 * argument set-up (retail subf r4, mr r3, mr r5; GC/2.7 mr r5, mr r3, subf r4), which inline
 * wrappers with the subtraction inside or outside, argument casts, the callee's parameter types,
 * the cursor's step written into the call and the pragmas (alone and in pairs) leave.
 * fn_80411DEC (before wave 47; 17 rows) reads as retail colouring the hoisted address of lbl_805E12A0, then
 * type & 0x8000, (u16)type, type & 0x4000 (in type's own register) and the inline's hit; GC/2.7
 * takes (u16)type before type & 0x8000, which leaves type live and pushes the rest down; the
 * compare's casts and the flag tests spelled `!= 0`, with u32 casts or unsigned masks do not
 * change its code.
 * Wave 46 (agent g1, probes/Game_SonicteamMotionBank_W46g1.py): with scheduling off the third
 * read's set-up is generated add, mr r3, subf, mr r5, so the scheduler, not the source order,
 * moves mr r5 ahead of the subf; the source named first, the event length or offset unsigned
 * (the length's rounding then loses four instructions) and a cast on the length leave 4 rows.
 * - fn_80413318 (before wave 45): retail keeps a branch for the event offset
 *   (desc->m_eventAddr ? addr & 0x1F : 0) where GC/2.7 turned the one-assignment if/else into a
 *   subfic/subfe mask (if/else, ternary, "init then if", an inline helper and `% 32` all tried).
 *   Wave 42 (probes/Game_SonicteamMotionBank_W42.py): with two statements in the taken arm
 *   (the address, then `&= 0x1F`) the branch is kept and the function has retail's 136
 *   instructions. Retail's saved registers follow the declaration list below exactly (entry r31
 *   ... eventLength r22); ours do too, except that entry falls to r21 and the rest move up one
 *   (entry declared second or last, initialised, assigned in the test or through a void pointer,
 *   and copy propagation off do not move it; _W42b.py).
 * - fn_80412BFC (before wave 45; 29 rows of 96): only the saved register of the bare name is left (r31 in retail,
 *   above the parameters; r27 here, below them; declaring it first, `register`, a for loop and
 *   using it as the first strstr argument do not move it). The allocation size matched once the
 *   0x20 was added in its own statement: any single expression folds 4 + 0x20 into one subfic.
 * - fn_80411DEC (before wave 47; 17 rows of 380): the three values hoisted out of the loop ((u16)type, type &
 *   0x8000, type & 0x4000) and PassesPoint's result take r24, r23, r22 and r26 where retail has
 *   r23, r24, r26 and r22. Comparing as `(u32)event->m_type == (u32)type` is what puts the
 *   hoisted type below the parameters (84 rows before); naming the three as locals in any order
 *   (15 shapes) is worse.
 * Wave 41 (probes/Game_SonicteamMotionBank_W41.py): the event offset reached through labels (the
 * lever that kept Game/Target.cpp's test a branch) still becomes the subfic/subfe mask, and copy
 * propagation off does not move fn_80412BFC's bare name; nor (wave 42) the separator as a literal,
 * the name declared ahead of the separator, or a static separator. Wave 43
 * (probes/Game_SonicteamMotionBank_W43.py): entry reused as the search loop's variable (one
 * variable, two live ranges) leaves fn_80413318's entry in the last saved register. Later in wave
 * 43, the optimizer-pragma sweep (probes/Game_SonicteamMotionBank_W43p.py: each of
 * opt_common_subs, opt_loop_invariants, opt_lifetimes, opt_pointer_analysis on, opt_propagation,
 * opt_strength_reduction, opt_dead_assignments, scheduling and peephole around one of the three):
 * none closes one. Common subexpressions off takes fn_80413318 from 75 rows to 55 but turns the
 * event length's mask into a branch; scheduling off takes fn_80412BFC from 33 to 25 (its bare
 * name stays in r27); fn_80411DEC stays at 17 or worse.
 *
 * What matched the others in wave 39, as it may help elsewhere in this library:
 * - fn_804124DC: FindRecord names the bank's base id (`int base = bank->m_base;`).
 * - fn_80413058: the list head is assigned inside the condition (`if ((last = lbl) != 0)`), which
 *   keeps the load in `last`'s own register instead of a forwarded copy, and the skeleton loop is
 *   an inline function (EnterSkeletons): a loop inlined from a function starts its strength-
 *   reduced offset with `mr rOffset,rCounter`, a loop written in place with `li rOffset,0`.
 * - fn_80413538: ROUND_UP_32 repeats `size % 32` instead of naming the remainder; with a named
 *   remainder the size being rounded takes r5 instead of r0.
 * - fn_80411818 (and the same lines of fn_80411DEC): `float end; float start;` in that order and
 *   an if/else for the start; the earlier declaration takes the lower float register. */
#include <dolphin/types.h>
#include <string.h>
#include "Game/MotionHalfKeyTrack.h"
#include "size_assert.h"

/* MSL's std::fabs for floats, which the game calls out of line (as in DevilDoomCtrlUnit.cpp). */
namespace std {
float fabs(float x);
}

/* The frame range, speed and current frame of a motion (as in Game/MotionPlayWork.cpp). */
struct MotionFrames {
    /* 0x0 */ float m_start;
    /* 0x4 */ float m_end;
    /* 0x8 */ float m_speed;
    /* 0xC */ float m_frame;
};

/* An event of a motion: a range (bit 15 of the type) with its start and end frames, a point (bit
 * 14) with its frame, or neither; its parameters follow. A size of -1 ends the list. */
struct MotionBankEvent {
    /* 0x0 */ u16 m_type;
    /* 0x2 */ u16 m_size;
    /* 0x4 */ float m_start;
    /* 0x8 */ float m_end;
};

/* A motion's data (layout from the functions below). */
struct MotionBankData {
    /* 0x00 */ u8 m_version;
    /* 0x01 */ u8 m_bigEndian;
    /* 0x02 */ u8 field_0x2[2];
    /* 0x04 */ void *m_skeleton;
    /* 0x08 */ u32 m_size;
    /* 0x0C */ u8 field_0xC;
    /* 0x0D */ u8 m_flags;
    /* 0x0E */ u8 field_0xE[2];
    /* 0x10 */ u16 m_start;
    /* 0x12 */ u16 m_end;
    /* 0x14 */ char m_name[0x20];
    /* 0x34 */ HalfKeyTrackData m_tracks[1];
};

/* What a bank knows of one motion. */
struct MotionBankRecord {
    /* 0x0 */ char *m_name;
    /* 0x4 */ MotionBankData *m_data;
    /* 0x8 */ MotionBankEvent *m_events;
};
SIZE_ASSERT(MotionBankRecord, 0xC);

/* A motion read back from ARAM, with its reference count. */
struct MotionBankEntry {
    /* 0x00 */ u16 m_id;
    /* 0x02 */ s16 m_refs;
    /* 0x04 */ MotionBankRecord m_record;
    /* 0x10 */ MotionBankEntry *m_next;
};
SIZE_ASSERT(MotionBankEntry, 0x14);

/* Where a motion's name, data and events are in ARAM, and their sizes. */
struct MotionBankAramDesc {
    /* 0x00 */ u32 m_nameAddr;
    /* 0x04 */ u32 m_nameSize;
    /* 0x08 */ u32 m_dataAddr;
    /* 0x0C */ u32 m_dataSize;
    /* 0x10 */ u32 m_eventAddr;
    /* 0x14 */ u32 m_eventSize;
};
SIZE_ASSERT(MotionBankAramDesc, 0x18);

/* A bank. A loaded bank file is one, with offsets for pointers until it is registered. */
struct MotionBank {
    /* 0x00 */ u16 m_base;
    /* 0x02 */ u16 m_count;
    /* 0x04 */ u8 m_owned;
    /* 0x05 */ u8 m_bigEndian;
    /* 0x06 */ u8 m_inAram;
    /* 0x07 */ u8 field_0x7;
    /* 0x08 */ void (*m_release)(void *data);
    /* 0x0C */ MotionBank *m_next;
    /* 0x10 */ MotionBankRecord *m_records;
    /* 0x14 */ u32 m_aram;
    /* 0x18 */ MotionBankEntry *m_entries;
    /* 0x1C */ MotionBankAramDesc m_descs[1];
};

extern "C" {
char *fn_803AC6C0(const char *s, const char *sub);                 /* strstr */
char *fn_803ACABC(char *dst, const char *src, unsigned long size); /* strncpy */
/* The library's memory (Game/SonicteamMotionMemory.cpp). */
void *fn_80411134(int kind, u32 size);
void fn_804110FC(void *data);
/* The registry entry called name (Game/SonicteamMotionRegistry.cpp). */
void *fn_804106C0(const char *name);
/* The host's byte order and swapping halfwords and words in place (Game/MotionLib.cpp). */
int fn_804211CC(void);
void fn_8042118C(void *dst, const void *src, int count);
void fn_804210E4(void *dst, const void *src, int count);
/* ARAM: allocate, free, write and read (Game/MotionAram.cpp). */
u32 fn_80421368(u32 size);
void fn_80421300(u32 addr);
void fn_80421270(u32 aram, void *mram, u32 length);
void fn_804211E4(void *mram, u32 aram, u32 length);

int fn_804139B4(MotionBankData *data);
MotionBank *fn_80413538(MotionBank *bank);
void fn_80413318(u16 id);
void fn_80413240(u16 id);
u16 fn_80413058(MotionBank *bank);
void fn_80412D7C(MotionBank *bank);
u16 fn_80412BFC(void *data, const char *path, void (*release)(void *data), int autoId);
u16 fn_80412B74(void *data, void (*release)(void *data), int autoId);
void fn_804129D4(u16 base);
MotionBankData *fn_80412920(u16 id);
char *fn_80412820(u16 id);
u16 fn_80412738(const char *name);
int fn_804125F4(MotionFrames *frames, u16 id);
HalfKeyTrackData *fn_804124DC(u16 id);
void *fn_804123DC(u16 id);
int fn_80411DEC(u16 id, u16 type, MotionFrames *frames, void *params, int stopped);
int fn_80411818(u16 id, u16 *type, MotionFrames *frames, void **params, int stopped);
void fn_80411714(void);
}

/* The registered banks. */
MotionBank *lbl_805F13B0;
/* The event the readers reported last. */
u8 *lbl_805F13B4;
/* The motions the two event readers hold, and two more ids that are forgotten with their bank. */
u16 lbl_805F13B8;
u16 lbl_805F13BA;
u16 lbl_805F13BC;
u16 lbl_805F13BE;

/* A name returned by fn_80412820. */
char lbl_805E11A0[0x100];
/* The frame ranges of the motions the two event readers hold. */
MotionFrames lbl_805E12A0;
MotionFrames lbl_805E12B0;

/* Whether data is in the other byte order. */
#define NEEDS_SWAP(bigEndian) (((bigEndian) && !fn_804211CC()) || (!(bigEndian) && fn_804211CC()))

/* Checks a motion's version and byte-swaps it when it is in the other byte order. */
inline int ConvertData(MotionBankData *data) {
    if (data->m_version >= 3) {
        if (NEEDS_SWAP(data->m_bigEndian)) {
            fn_804210E4(&data->m_skeleton, &data->m_skeleton, 1);
            fn_804210E4(&data->m_size, &data->m_size, 1);
            fn_8042118C(&data->m_start, &data->m_start, 1);
            fn_8042118C(&data->m_end, &data->m_end, 1);
            for (HalfKeyTrackData *track = data->m_tracks; track != 0;
                 track = (s8)track->field_0x7 ? (HalfKeyTrackData *)((u8 *)track + track->m_size) : 0) {
                fn_804210E4(&track->m_size, &track->m_size, 1);
                fn_8042118C(&track->m_count, &track->m_count, 1);
                s32 keySize = track->m_size - 8;
                if (data->m_flags & 1) {
                    fn_8042118C(track->m_keys, track->m_keys, keySize / 2);
                } else {
                    fn_804210E4(track->m_keys, track->m_keys, keySize / 4);
                }
            }
        }
        return 1;
    }
    return 0;
}

/* The record of a motion id, or 0. */
inline MotionBankRecord *FindRecord(u16 id) {
    if (lbl_805F13B0 == 0) {
        return 0;
    }
    for (MotionBank *bank = lbl_805F13B0; bank != 0; bank = bank->m_next) {
        int base = bank->m_base;
        if (base <= (int)id && base + bank->m_count > (int)id) {
            int index = id - base;
            if (bank->m_inAram) {
                for (MotionBankEntry *entry = bank->m_entries; entry != 0; entry = entry->m_next) {
                    if (entry->m_id == id) {
                        return &entry->m_record;
                    }
                }
                return 0;
            }
            return &bank->m_records[index];
        }
    }
    return 0;
}

/* Drops a reference to a motion read back from ARAM, freeing it with the last one. */
inline void ReleaseRecord(u16 id) {
    MotionBank *bank = lbl_805F13B0;
    if (id == 0) {
        return;
    }
    for (; bank != 0; bank = bank->m_next) {
        if (bank->m_base <= id && id < bank->m_base + bank->m_count) {
            if (!bank->m_inAram) {
                return;
            }
            MotionBankEntry *prev = 0;
            for (MotionBankEntry *entry = bank->m_entries; entry != 0; entry = entry->m_next) {
                if (entry->m_id == id) {
                    if (--entry->m_refs == 0) {
                        if (prev != 0) {
                            prev->m_next = entry->m_next;
                        } else {
                            bank->m_entries = entry->m_next;
                        }
                        fn_804110FC(entry);
                    }
                    return;
                }
                prev = entry;
            }
            return;
        }
    }
}

/* Forgets the held motions that belong to bank. */
inline void ForgetHeld(MotionBank *bank) {
    if (lbl_805F13B8 >= bank->m_base && lbl_805F13B8 < bank->m_base + bank->m_count) {
        lbl_805F13B8 = 0;
    }
    if (lbl_805F13BA >= bank->m_base && lbl_805F13BA < bank->m_base + bank->m_count) {
        lbl_805F13BA = 0;
    }
    if (lbl_805F13BC >= bank->m_base && lbl_805F13BC < bank->m_base + bank->m_count) {
        lbl_805F13BC = 0;
    }
    if (lbl_805F13BE >= bank->m_base && lbl_805F13BE < bank->m_base + bank->m_count) {
        lbl_805F13BE = 0;
    }
}

/* Rounds a size up to a multiple of 32. */
#define ROUND_UP_32(size)                                                                              if ((size) % 32) {                                                                                     (size) = (size) + (32 - (size) % 32);                                                          }

/* Checks a motion's data (converting it to the host's byte order); it must have all three
 * channels. */
int fn_804139B4(MotionBankData *data) {
    int result = 1;
    if (!ConvertData(data)) {
        return 0;
    }
    if (!(data->m_flags & 1)) {
        result = 0;
    }
    if (!(data->m_flags & 2)) {
        result = 0;
    }
    if (!(data->m_flags & 4)) {
        result = 0;
    }
    return result;
}

/* Moves a bank's names, data and events to ARAM; returns the bank that replaces it (bank itself
 * when that fails). */
MotionBank *fn_80413538(MotionBank *bank) {
    int i;
    MotionBank *aram = (MotionBank *)fn_80411134(1, bank->m_count * sizeof(MotionBankAramDesc) + 0x1C);
    if (aram == 0) {
        return bank;
    }
    MotionBankAramDesc *descs = aram->m_descs;
    if (bank->m_owned) {
        if (bank->m_count != 1) {
            return bank;
        }
        u32 nameStart = (u32)bank->m_records->m_name;
        if (nameStart & 0x1F) {
            nameStart -= nameStart & 0x1F;
        }
        descs->m_nameSize = strlen(bank->m_records->m_name) + 1;
        descs->m_nameAddr = (u32)bank->m_records->m_name - nameStart;
        s32 nameLength = (u32)bank->m_records->m_name + descs->m_nameSize - nameStart;
        ROUND_UP_32(nameLength);
        u32 dataStart = (u32)bank->m_records->m_data;
        if (dataStart & 0x1F) {
            dataStart -= dataStart & 0x1F;
        }
        descs->m_dataSize = bank->m_records->m_data->m_size;
        descs->m_dataAddr = nameLength + ((u32)bank->m_records->m_data - dataStart);
        s32 dataLength = (u32)bank->m_records->m_data + descs->m_dataSize - dataStart;
        ROUND_UP_32(dataLength);
        aram->m_aram = fn_80421368(nameLength + dataLength);
        if (aram->m_aram == 0) {
            fn_804110FC(aram);
            return bank;
        }
        fn_80421270(aram->m_aram, (void *)nameStart, nameLength);
        fn_80421270(aram->m_aram + nameLength, (void *)dataStart, dataLength);
    } else {
        u32 start = (u32)bank->m_records[0].m_name;
        if (start & 0x1F) {
            start -= start & 0x1F;
        }
        i = 0;
        u32 end = 0;
        for (; i < bank->m_count; i++) {
            if (bank->m_records[i].m_name != 0) {
                descs[i].m_nameSize = strlen(bank->m_records[i].m_name) + 1;
                descs[i].m_nameAddr = (u32)bank->m_records[i].m_name - start;
                u32 last = (u32)bank->m_records[i].m_name + descs[i].m_nameSize;
                if (end < last) {
                    end = last;
                }
            }
            if (bank->m_records[i].m_data != 0) {
                descs[i].m_dataSize = bank->m_records[i].m_data->m_size;
                descs[i].m_dataAddr = (u32)bank->m_records[i].m_data - start;
                u32 last = (u32)bank->m_records[i].m_data + descs[i].m_dataSize;
                if (end < last) {
                    end = last;
                }
            }
            MotionBankEvent *events = bank->m_records[i].m_events;
            if (events != 0) {
                descs[i].m_eventSize = 4;
                for (MotionBankEvent *event = events; (s16)event->m_size != -1;
                     event = (MotionBankEvent *)((u8 *)event + event->m_size)) {
                    descs[i].m_eventSize += event->m_size;
                }
                descs[i].m_eventAddr = (u32)bank->m_records[i].m_events - start;
                u32 last = (u32)bank->m_records[i].m_events + descs[i].m_eventSize;
                if (end < last) {
                    end = last;
                }
            }
        }
        s32 length = end - start;
        ROUND_UP_32(length);
        aram->m_aram = fn_80421368(length);
        if (aram->m_aram == 0) {
            fn_804110FC(aram);
            return bank;
        }
        fn_80421270(aram->m_aram, (void *)start, length);
    }
    aram->m_base = bank->m_base;
    aram->m_count = bank->m_count;
    aram->m_owned = bank->m_owned;
    aram->m_bigEndian = bank->m_bigEndian;
    aram->m_inAram = bank->m_inAram;
    aram->field_0x7 = bank->field_0x7;
    aram->m_release = bank->m_release;
    aram->m_next = bank->m_next;
    aram->m_records = bank->m_records;
    aram->m_records = 0;
    aram->m_inAram = 1;
    aram->m_owned = 0;
    aram->m_release = fn_804110FC;
    for (i = 0; i < aram->m_count; i++) {
        descs[i].m_nameAddr = aram->m_aram + descs[i].m_nameAddr;
        descs[i].m_dataAddr = aram->m_aram + descs[i].m_dataAddr;
        if (descs[i].m_eventAddr != 0) {
            descs[i].m_eventAddr = aram->m_aram + descs[i].m_eventAddr;
        }
    }
    for (MotionBank *other = lbl_805F13B0; other != 0; other = other->m_next) {
        if (other->m_next == bank) {
            other->m_next = aram;
            break;
        }
    }
    if (lbl_805F13B0 == bank) {
        lbl_805F13B0 = aram;
    }
    void (*release)(void *data) = bank->m_release;
    if (bank->m_owned) {
        if (release != 0) {
            release(bank->m_records->m_data);
        }
        fn_804110FC(bank);
    } else if (release != 0) {
        release(bank);
    }
    return aram;
}

/* strstr and the library's allocation as inline wrappers (not original): fn_80412BFC calls them
 * through these, whose results are values of their own (see fn_80412BFC). */
inline char *FindInName(const char *s, const char *sub) {
    return fn_803AC6C0(s, sub);
}
inline void *AllocBankMemory(int size) {
    return fn_80411134(1, size);
}

/* How far p lies past a 32-byte boundary (not original; see fn_80413318). */
inline u32 Misalign32(const u8 *p) {
    return (u32)p & 0x1F;
}
/* Takes a reference to a motion, reading it back from ARAM when it is not in memory. */
#pragma opt_dead_assignments off
void fn_80413318(u16 id) {
    MotionBankEntry *entry;
    s32 eventOffset;
    MotionBank *bank;
    MotionBankEntry *prev;
    MotionBankAramDesc *desc;
    s32 nameOffset;
    s32 nameLength;
    s32 dataOffset;
    s32 dataLength;
    s32 eventLength;
    u8 *cursor;
    u8 *buffer;
    MotionBankAramDesc *descs;
    MotionBankEntry *other;

    bank = lbl_805F13B0;
    if (id == 0) {
        return;
    }
    for (; bank != 0; bank = bank->m_next) {
        if (bank->m_base <= id && id < bank->m_base + bank->m_count) {
            if (!bank->m_inAram) {
                return;
            }
            descs = bank->m_descs;
            prev = 0;
            for (other = bank->m_entries; other != 0; other = other->m_next) {
                if (other->m_id == id) {
                    other->m_refs++;
                    return;
                }
                prev = other;
            }
            desc = &descs[id - bank->m_base];
            nameOffset = desc->m_nameAddr & 0x1F;
            nameLength = nameOffset + desc->m_nameSize;
            dataOffset = desc->m_dataAddr & 0x1F;
            dataLength = dataOffset + desc->m_dataSize;
            if (desc->m_eventAddr != 0) {
                eventOffset = desc->m_eventAddr;
                eventOffset &= 0x1F;
            } else {
                eventOffset = 0;
            }
            eventLength = desc->m_eventSize != 0 ? (s32)(eventOffset + desc->m_eventSize) : 0;
            ROUND_UP_32(nameLength);
            ROUND_UP_32(dataLength);
            ROUND_UP_32(eventLength);
            entry = (MotionBankEntry *)fn_80411134(1, 0x40 + nameLength + dataLength + eventLength);
            if (entry == 0) {
                return;
            }
            buffer = (u8 *)entry + 0x20;
            entry->m_refs = 1;
            entry->m_id = id;
            if ((u32)buffer & 0x1F) {
                buffer += 0x20 - Misalign32(buffer);
            }
            fn_804211E4(buffer, desc->m_nameAddr - nameOffset, nameLength);
            entry->m_record.m_name = (char *)(buffer + nameOffset);
            cursor = buffer + nameLength;
            fn_804211E4(cursor, desc->m_dataAddr - dataOffset, dataLength);
            entry->m_record.m_data = (MotionBankData *)(cursor + dataOffset);
            if (desc->m_eventAddr != 0) {
                cursor += dataLength;
                u32 source = desc->m_eventAddr - eventOffset;
                fn_804211E4(cursor, source, eventLength);
                entry->m_record.m_events = (MotionBankEvent *)(cursor + eventOffset);
            }
            if (prev != 0) {
                prev->m_next = entry;
            } else {
                bank->m_entries = entry;
            }
            return;
        }
    }
}
#pragma opt_dead_assignments reset

/* Drops a reference to a motion. */
void fn_80413240(u16 id) {
    ReleaseRecord(id);
}

/* Enters the skeleton of every motion of a bank through the registry. */
inline void EnterSkeletons(MotionBank *bank) {
    for (int i = 0; i < bank->m_count; i++) {
        bank->m_records[i].m_data->m_skeleton = fn_804106C0(bank->m_records[i].m_data->m_name);
    }
}

/* Registers a bank (giving it the first free run of ids when its base is 0) and moves it to
 * ARAM; returns its base id, or 0. */
u16 fn_80413058(MotionBank *bank) {
    MotionBank *last;
    if ((last = lbl_805F13B0) != 0) {
        for (MotionBank *other = last; other != 0; other = other->m_next) {
            if (other == bank) {
                return 0;
            }
        }
    }
    if (bank->m_base != 0) {
        if (last != 0) {
            for (MotionBank *other = last; other != 0; other = other->m_next) {
                last = other;
                if (other->m_base > bank->m_base && other->m_base - bank->m_count < bank->m_base) {
                    return 0;
                }
                if (other->m_base < bank->m_base && other->m_base + other->m_count > bank->m_base) {
                    return 0;
                }
            }
            last->m_next = bank;
        } else {
            lbl_805F13B0 = bank;
        }
    } else if (last != 0) {
        int id = 1;
        u16 used = 0;
        for (;;) {
            MotionBank *other;
            for (other = last; other != 0; other = other->m_next) {
                if (other->m_base <= id && other->m_base + other->m_count > id) {
                    id = used = other->m_base + other->m_count - 1;
                    break;
                }
            }
            if (other == 0 && id - used >= bank->m_count) {
                bank->m_base = used + 1;
                break;
            }
            if (id == 0xFFFF) {
                return 0;
            }
            id++;
        }
        last = lbl_805F13B0;
        while (last->m_next != 0) {
            last = last->m_next;
        }
        last->m_next = bank;
    } else {
        bank->m_base = 1;
        lbl_805F13B0 = bank;
    }
    EnterSkeletons(bank);
    return fn_80413538(bank)->m_base;
}

/* Turns a loaded bank file's offsets into pointers, byte-swapping what is in the other byte
 * order. */
void fn_80412D7C(MotionBank *bank) {
    int i;
    int swap = 0;
    if (NEEDS_SWAP(bank->m_bigEndian)) {
        swap = 1;
        fn_8042118C(&bank->m_base, &bank->m_base, 1);
        fn_8042118C(&bank->m_count, &bank->m_count, 1);
        fn_804210E4(&bank->m_records, &bank->m_records, 1);
    }
    bank->m_records = (MotionBankRecord *)((u32)bank->m_records + (u32)bank);
    for (i = 0; i < bank->m_count; i++) {
        if (swap) {
            fn_804210E4(&bank->m_records[i].m_name, &bank->m_records[i].m_name, 1);
            fn_804210E4(&bank->m_records[i].m_data, &bank->m_records[i].m_data, 1);
            fn_804210E4(&bank->m_records[i].m_events, &bank->m_records[i].m_events, 1);
        }
        bank->m_records[i].m_name = (char *)((u32)bank + (u32)bank->m_records[i].m_name);
        bank->m_records[i].m_data = (MotionBankData *)((u32)bank + (u32)bank->m_records[i].m_data);
        ConvertData(bank->m_records[i].m_data);
        if (bank->m_records[i].m_events != 0) {
            bank->m_records[i].m_events = (MotionBankEvent *)((u32)bank + (u32)bank->m_records[i].m_events);
            if (swap) {
                MotionBankEvent *event = bank->m_records[i].m_events;
                fn_8042118C(event, event, 2);
                while ((s16)event->m_size != -1) {
                    if (event->m_type & 0x8000) {
                        fn_8042118C(&event->m_start, &event->m_start, 2);
                    } else if (event->m_type & 0x4000) {
                        fn_8042118C(&event->m_start, &event->m_start, 1);
                    }
                    event = (MotionBankEvent *)((u8 *)event + event->m_size);
                    fn_8042118C(event, event, 2);
                }
            }
        }
    }
}

/* Registers one motion held in memory as a bank of its own, named after the file name of path
 * (without directory and extension); returns its id, or 0 (release frees the data then).
 * Matches since wave 45: retail colours the bare name first, ahead of the parameters, which
 * have 19+ interference neighbours; the first search and the allocation through inline wrappers
 * add the neighbours that give it 19 too (33 rows to 1), and with copy propagation off
 * `size = length + size` keeps the length first in the add without moving the 0x20 behind it
 * (probes/Game_SonicteamMotionBank_W45*.py). */
#pragma opt_propagation off
u16 fn_80412BFC(void *data, const char *path, void (*release)(void *data), int autoId) {
    const char *separator = "/";
    if (!fn_804139B4((MotionBankData *)data)) {
        if (release != 0) {
            release(data);
        }
        return 0;
    }
    const char *name = path;
    char *found = FindInName(path, separator);
    while (found != 0) {
        name = found + strlen(separator);
        found = fn_803AC6C0(name, separator);
    }
    char *dot = fn_803AC6C0(name, ".");
    int length;
    if (dot != 0) {
        length = dot - name + 1;
    } else {
        length = strlen(name) + 1;
    }
    /* The header and its one record, the name and its padding. */
    int size = 4 - length % 4;
    size += 0x20;
    size = length + size;
    MotionBank *bank = (MotionBank *)AllocBankMemory(size);
    bank->m_count = 1;
    bank->m_owned = 1;
    bank->m_release = release;
    bank->m_records = (MotionBankRecord *)&bank->m_aram;
    bank->m_records->m_name = (char *)(bank->m_records + 1);
    bank->m_records->m_data = (MotionBankData *)data;
    fn_803ACABC(bank->m_records->m_name, name, length - 1);
    if (autoId) {
        bank->m_base = 0;
    }
    u16 id = fn_80413058(bank);
    if (id == 0) {
        if (release != 0) {
            release(data);
        }
        fn_804110FC(bank);
    }
    return id;
}
#pragma opt_propagation reset

/* Registers a loaded bank file; returns its base id, or 0 (release frees the file then). */
u16 fn_80412B74(void *data, void (*release)(void *data), int autoId) {
    MotionBank *bank = (MotionBank *)data;
    if (bank == 0) {
        return 0;
    }
    fn_80412D7C(bank);
    bank->m_release = release;
    if (autoId) {
        bank->m_base = 0;
    }
    u16 id = fn_80413058(bank);
    if (id == 0 && release != 0) {
        release(data);
    }
    return id;
}

/* Unregisters the bank whose base id is base. */
void fn_804129D4(u16 base) {
    if (lbl_805F13B0 == 0) {
        return;
    }
    MotionBank *prev = 0;
    for (MotionBank *bank = lbl_805F13B0; bank != 0; prev = bank, bank = bank->m_next) {
        if (bank->m_base == base) {
            if (prev != 0) {
                prev->m_next = bank->m_next;
            } else {
                lbl_805F13B0 = bank->m_next;
            }
            void (*release)(void *data) = bank->m_release;
            if (bank->m_inAram) {
                MotionBankEntry *entry = bank->m_entries;
                fn_80421300(bank->m_aram);
                while (entry != 0) {
                    MotionBankEntry *next = entry->m_next;
                    fn_804110FC(entry);
                    entry = next;
                }
                ForgetHeld(bank);
            }
            if (bank->m_owned) {
                if (release != 0) {
                    release(bank->m_records->m_data);
                }
                fn_804110FC(bank);
            } else if (release != 0) {
                release(bank);
            }
            return;
        }
    }
}

/* The data of a motion in memory, or 0. */
MotionBankData *fn_80412920(u16 id) {
    MotionBankRecord *record = FindRecord(id);
    if (record != 0) {
        return record->m_data;
    }
    return 0;
}

/* The name of a motion (in a buffer the next call overwrites), or 0. */
char *fn_80412820(u16 id) {
    char *name = 0;
    fn_80413318(id);
    MotionBankRecord *record = FindRecord(id);
    if (record != 0) {
        name = record->m_name;
    }
    if (name != 0) {
        strcpy(lbl_805E11A0, name);
        name = lbl_805E11A0;
    }
    return name;
}

/* The id of the motion called name, or 0. */
u16 fn_80412738(const char *name) {
    if (name == 0) {
        return 0;
    }
    if (lbl_805F13B0 == 0) {
        return 0;
    }
    int i;
    for (MotionBank *bank = lbl_805F13B0; bank != 0; bank = bank->m_next) {
        for (i = 0; i < bank->m_count; i++) {
            if (bank->m_inAram) {
                if (strcmp(name, fn_80412820(bank->m_base + i)) == 0) {
                    return i + bank->m_base;
                }
            } else if (strcmp(name, bank->m_records[i].m_name) == 0) {
                return i + bank->m_base;
            }
        }
    }
    return 0;
}

/* The frame range of a motion; 0 when it is not known. */
int fn_804125F4(MotionFrames *frames, u16 id) {
    int found = 0;
    fn_80413318(id);
    MotionBankData *data = fn_80412920(id);
    if (data != 0) {
        found = 1;
        frames->m_start = frames->m_frame = data->m_start;
        frames->m_end = data->m_end;
    }
    ReleaseRecord(id);
    return found;
}

/* The first key track of a motion, then (with id 0) each next one, then 0. */
HalfKeyTrackData *fn_804124DC(u16 id) {
    static HalfKeyTrackData *s_track = 0;
    if (id != 0) {
        MotionBankRecord *record = FindRecord(id);
        if (record != 0) {
            s_track = record->m_data->m_tracks;
        } else {
            s_track = 0;
        }
    } else if (s_track != 0) {
        if ((s8)s_track->field_0x7 != 0) {
            s_track = (HalfKeyTrackData *)((u8 *)s_track + s_track->m_size);
        } else {
            s_track = 0;
        }
    }
    return s_track;
}

/* The skeleton of a motion, or 0. */
void *fn_804123DC(u16 id) {
    void *skeleton = 0;
    fn_80413318(id);
    MotionBankData *data = fn_80412920(id);
    if (data != 0) {
        skeleton = data->m_skeleton;
    }
    ReleaseRecord(id);
    return skeleton;
}

/* A frame, or the default when it is negative. */
inline float FrameOr(float frame, const float *fallback) {
    if (frame < 0.0f) {
        return *fallback;
    }
    return frame;
}

/* Whether the frames passed the point time this step (or stand on it when stopped). */
inline int PassesPoint(MotionFrames *frames, MotionBankEvent *event, int stopped) {
    int hit = 0;
    if (std::fabs(frames->m_speed) <= 0.0f) {
        if (stopped && std::fabs(frames->m_frame - event->m_start) < 0.0001f) {
            hit = 1;
        }
    } else if (frames->m_speed > 0.0f) {
        if (frames->m_speed >= frames->m_end - frames->m_start) {
            if (frames->m_start <= event->m_start && frames->m_end >= event->m_start) {
                hit = 1;
            }
        } else {
            if ((frames->m_frame - frames->m_speed) < frames->m_start) {
                if (frames->m_start <= event->m_start && frames->m_frame >= event->m_start) {
                    hit = 1;
                } else if (frames->m_end - (frames->m_start - (frames->m_frame - frames->m_speed)) < event->m_start && frames->m_end >= event->m_start) {
                    hit = 1;
                }
            } else if ((frames->m_frame - frames->m_speed) < event->m_start && frames->m_frame >= event->m_start) {
                hit = 1;
            }
        }
    } else {
        if (frames->m_speed <= frames->m_start - frames->m_end) {
            if (frames->m_start <= event->m_start && frames->m_end >= event->m_start) {
                hit = 1;
            }
        } else {
            if ((frames->m_frame - frames->m_speed) > frames->m_end) {
                if (frames->m_frame <= event->m_start && frames->m_end >= event->m_start) {
                    hit = 1;
                } else {
                    float wrapped = frames->m_start + ((frames->m_frame - frames->m_speed) - frames->m_end);
                    if (frames->m_start <= event->m_start && wrapped > event->m_start) {
                        hit = 1;
                    }
                }
            } else if (frames->m_frame <= event->m_start && (frames->m_frame - frames->m_speed) > event->m_start) {
                hit = 1;
            }
        }
    }
    return hit;
}

/* The next event of type type of a motion (a new id starts the motion's list) that the frames
 * pass, with its parameters copied to params; 0 at the end of the list. */
int fn_80411DEC(u16 id, u16 type, MotionFrames *frames, void *params, int stopped) {
    static u8 *s_cursor;
    MotionBankEvent *event;
    int found = 0;
    lbl_805F13B4 = 0;
    if (id != 0) {
        s_cursor = 0;
        fn_80413318(id);
        MotionBankRecord *record = FindRecord(id);
        if (record != 0) {
            fn_804125F4(&lbl_805E12A0, id);
            s_cursor = (u8 *)record->m_events;
            ReleaseRecord(lbl_805F13B8);
            lbl_805F13B8 = id;
        }
    }
    if (s_cursor == 0) {
        return 0;
    }
    for (event = (MotionBankEvent *)s_cursor; (s16)event->m_size != -1;
         event = (MotionBankEvent *)(s_cursor += event->m_size)) {
        if ((u32)event->m_type == (u32)type) {
            if (type & 0x8000) {
                if (frames == 0) {
                    break;
                }
                float end;
                float start;
                if (event->m_start < 0.0f) {
                    start = lbl_805E12A0.m_start;
                } else {
                    start = event->m_start;
                }
                end = event->m_end;
                if (end < 0.0f) {
                    end = lbl_805E12A0.m_end;
                }
                if (frames->m_frame >= start && frames->m_frame <= end) {
                    if (event->m_size != 12 && params != 0) {
                        memcpy(params, s_cursor + 12, event->m_size - 12);
                    }
                    found = 1;
                    lbl_805F13B4 = s_cursor;
                    s_cursor += event->m_size;
                    break;
                }
            } else if ((int)(u32)type & 0x4000) {
                if (frames == 0) {
                    break;
                }
                /* PassesPoint written out: its hit is a local of this function (see the header). */
                int hit = 0;
                if (std::fabs(frames->m_speed) <= 0.0f) {
                    if (stopped && std::fabs(frames->m_frame - event->m_start) < 0.0001f) {
                        hit = 1;
                    }
                } else if (frames->m_speed > 0.0f) {
                    if (frames->m_speed >= frames->m_end - frames->m_start) {
                        if (frames->m_start <= event->m_start && frames->m_end >= event->m_start) {
                            hit = 1;
                        }
                    } else {
                        if ((frames->m_frame - frames->m_speed) < frames->m_start) {
                            if (frames->m_start <= event->m_start && frames->m_frame >= event->m_start) {
                                hit = 1;
                            } else if (frames->m_end - (frames->m_start - (frames->m_frame - frames->m_speed)) < event->m_start && frames->m_end >= event->m_start) {
                                hit = 1;
                            }
                        } else if ((frames->m_frame - frames->m_speed) < event->m_start && frames->m_frame >= event->m_start) {
                            hit = 1;
                        }
                    }
                } else {
                    if (frames->m_speed <= frames->m_start - frames->m_end) {
                        if (frames->m_start <= event->m_start && frames->m_end >= event->m_start) {
                            hit = 1;
                        }
                    } else {
                        if ((frames->m_frame - frames->m_speed) > frames->m_end) {
                            if (frames->m_frame <= event->m_start && frames->m_end >= event->m_start) {
                                hit = 1;
                            } else {
                                float wrapped = frames->m_start + ((frames->m_frame - frames->m_speed) - frames->m_end);
                                if (frames->m_start <= event->m_start && wrapped > event->m_start) {
                                    hit = 1;
                                }
                            }
                        } else if (frames->m_frame <= event->m_start && (frames->m_frame - frames->m_speed) > event->m_start) {
                            hit = 1;
                        }
                    }
                }
                if (hit) {
                    if (event->m_size != 8 && params != 0) {
                        memcpy(params, s_cursor + 8, event->m_size - 8);
                    }
                    found = 1;
                    lbl_805F13B4 = s_cursor;
                    s_cursor += event->m_size;
                    break;
                }
            } else {
                if (event->m_size != 4 && params != 0) {
                    memcpy(params, s_cursor + 4, event->m_size - 4);
                }
                found = 1;
                lbl_805F13B4 = s_cursor;
                s_cursor += event->m_size;
                break;
            }
        }
    }
    if (!found) {
        s_cursor = 0;
        ReleaseRecord(lbl_805F13B8);
        lbl_805F13B8 = 0;
    }
    return found;
}

/* The next event of a motion (a new id starts the motion's list) that the frames pass, with its
 * type and a pointer to its parameters (0 when it has none); 0 at the end of the list. */
int fn_80411818(u16 id, u16 *type, MotionFrames *frames, void **params, int stopped) {
    static u8 *s_cursor;
    MotionBankEvent *event;
    int found = 0;
    lbl_805F13B4 = 0;
    if (id != 0) {
        s_cursor = 0;
        fn_80413318(id);
        MotionBankRecord *record = FindRecord(id);
        if (record != 0) {
            fn_804125F4(&lbl_805E12B0, id);
            s_cursor = (u8 *)record->m_events;
            ReleaseRecord(lbl_805F13BA);
            lbl_805F13BA = id;
        }
    }
    if (s_cursor == 0) {
        return 0;
    }
    for (event = (MotionBankEvent *)s_cursor; (s16)event->m_size != -1;
         event = (MotionBankEvent *)(s_cursor += event->m_size)) {
        *type = event->m_type;
        if (*type & 0x8000) {
            if (frames == 0) {
                break;
            }
            float end;
            float start;
            if (event->m_start < 0.0f) {
                start = lbl_805E12B0.m_start;
            } else {
                start = event->m_start;
            }
            end = event->m_end;
            if (end < 0.0f) {
                end = lbl_805E12B0.m_end;
            }
            if (frames->m_frame >= start && frames->m_frame <= end) {
                *params = 0;
                if (event->m_size != 12) {
                    *params = s_cursor + 12;
                }
                found = 1;
                lbl_805F13B4 = s_cursor;
                s_cursor += event->m_size;
                break;
            }
        } else if (*type & 0x4000) {
            if (frames == 0) {
                break;
            }
            if (PassesPoint(frames, event, stopped)) {
                *params = 0;
                if (event->m_size != 8) {
                    *params = s_cursor + 8;
                }
                found = 1;
                lbl_805F13B4 = s_cursor;
                s_cursor += event->m_size;
                break;
            }
        } else {
            *params = 0;
            if (event->m_size != 4) {
                *params = s_cursor + 4;
            }
            found = 1;
            lbl_805F13B4 = s_cursor;
            s_cursor += event->m_size;
            break;
        }
    }
    if (!found) {
        s_cursor = 0;
        ReleaseRecord(lbl_805F13BA);
        lbl_805F13BA = 0;
    }
    return found;
}

/* Frees every motion read back from ARAM. */
void fn_80411714(void) {
    for (MotionBank *bank = lbl_805F13B0; bank != 0; bank = bank->m_next) {
        if (bank->m_inAram) {
            MotionBankEntry *entry = bank->m_entries;
            while (entry != 0) {
                MotionBankEntry *next = entry->m_next;
                fn_804110FC(entry);
                entry = next;
            }
            bank->m_entries = 0;
            ForgetHeld(bank);
        }
    }
}


