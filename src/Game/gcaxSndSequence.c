/* AX SDLIB, the game's GameCube AX sound library (see include/Game/rw/r1.h), 0x8043FB58..0x80440410:
 * the sequencer: pausing, resuming, stopping and starting a player's sequence (a standard MIDI file
 * track in a 'gcax' 'MSBM' chunk) and stepping it every tick. The file name is descriptive. Its
 * .sdata2 pool (0x805FAF68..0x805FAF88) holds the int-to-float constant 0x4330000080000000 that
 * Game/gcaxSnd.c's pool has too. RenderWare starts after it.
 * C with the game's flags: definitions in reverse address order.
 * Function and member names are inferred from behavior. Matching since wave 44:
 * - fn_8043FDF8: retail stores the format through the sequence pointer and gives the file pointer
 *   the player's r30; GC/2.7 folded the store into 72(player) and gave the file the table's r29
 *   whatever the spelling of the sequence's address or the optimiser pragma (waves 42 and 43,
 *   probes/Game_gcaxSndSequence*.py; the set-up as an inline function over the sequence and the
 *   file, wave 44, 18 rows). The fold is a peephole that needs the player still in its register,
 *   so it was the file's register that mattered: declared ahead of the table, the file is coloured
 *   first and takes r30 (found by tools/shapesearch.py).
 * - fn_8043FF5C (the tick) was a draft over word offsets; written over the structs it matches.
 *   What the code shows: the elapsed time is the low word of a 64-bit difference (subfc); the
 *   step is built in a local by `*=` statements (the frame count converted as unsigned, the
 *   division as signed) with the previous tick copied after them; the variable-length delta is
 *   read by an inline function that leaves its loop with a goto and whose locals are declared
 *   scan, length, read (the read pointer in r4, the length in r5); the cursor is only moved once
 *   the event is due; the tempo and the queued messages are sums written without inner
 *   parentheses (`(a << 16) + (b << 8) + c`: grouped, the bytes load in another order); and the
 *   loop's two ways back share one block (a goto).
 */
#include <dolphin/types.h>
#include "size_assert.h"
#include "Game/rw/r1.h"

void fn_8043E004(GcaxPlayer *, u32);
void fn_8043B6D0(GcaxListNode **);
void fn_8043B794(GcaxListNode **);
void fn_8043B840(GcaxListNode **);

/* The bus clock the SDK keeps in low memory (OS_BUS_CLOCK). */
#define GCAX_BUS_CLOCK (*(u32 *)0x800000F8)

/* A queued channel message: status, two data bytes and the sequence's flag byte. */
#define GCAX_MESSAGE(status, a, b, flags) (((status) << 24) + ((a) << 16) + ((b) << 8) + ((flags) & 0xFF))

/* Reads a MIDI variable-length quantity of at most four bytes at *cursor and moves the cursor
 * past it; -1 (cursor unmoved) when it does not end within four bytes. */
static inline int ReadVariableLength(u8 **cursor) {
    u8 *scan = *cursor;
    int length;
    u8 *read = *cursor;
    int value;
    int i;
    for (length = 0; length < 4; length++) {
        if ((scan[length] & 0x80) == 0) {
            goto found;
        }
    }
    return -1;
found:
    value = 0;
    for (i = 0; i < length + 1; i++) {
        value = (value << 7) + (*read++ & 0x7F);
    }
    *cursor = read;
    return value;
}

/* Steps the player's sequence by the time since the last tick and queues its due events. */
void fn_8043FF5C(GcaxPlayer *player) {
    u8 *cursor;
    u8 *next;
    int delta;
    u8 status;
    u32 frames;
    float step;
    if ((player->m_flags & 0x80000000) == 0) {
        return;
    }
    if ((player->m_state & 2) == 0) {
        return;
    }
    if ((player->m_state & 1) != 0) {
        return;
    }
    cursor = player->m_sequence.m_cursor;
    if (cursor == NULL) {
        return;
    }
    lbl_805F1404->field_0x28 = lbl_805F1404->m_tickTime - player->m_sequence.m_lastTime;
    if ((int)lbl_805F1404->field_0x28 < 0) {
        lbl_805F1404->field_0x28 = -(int)lbl_805F1404->field_0x28;
    }

restart:
    player->m_sequence.m_beatSeconds = 60.0f / player->m_sequence.m_tempo;
    frames = lbl_805F1404->field_0x28 * 8 / ((GCAX_BUS_CLOCK / 4) / 125000);
    step = (float)frames;
    step *= lbl_805F1404->field_0x13A44;
    step *= (float)(int)player->m_sequence.m_division;
    step *= player->m_sequence.m_tempo;
    step /= 60000000.0f;
    player->m_sequence.m_previousTick = player->m_sequence.m_tick;
    player->m_sequence.m_step = step;
    player->m_sequence.m_tick += step;

    do {
        next = cursor;
        delta = ReadVariableLength(&next);
        if (delta < 0) {
            cursor = NULL;
            break;
        }
        if (player->m_sequence.m_eventTick + (float)delta > player->m_sequence.m_tick) {
            break;
        }
        cursor = next;
        player->m_sequence.m_previousEventTick = player->m_sequence.m_eventTick;
        player->m_sequence.m_eventTick += (float)delta;

        if ((*cursor & 0x80) != 0) {
            status = *cursor++;
        } else {
            status = player->m_sequence.m_status;
        }
        if (status == 0xFF) {
            player->m_sequence.m_status = 0xFF;
            switch (*cursor) {
            case 0x51:
                player->m_sequence.m_tempo =
                    60000000.0f / (float)((cursor[2] << 16) + (cursor[3] << 8) + cursor[4]);
                cursor += 5;
                break;
            case 0x2F:
                cursor = NULL;
                goto done;
            }
        } else {
            switch (status & 0xF0) {
            case 0x80:
            case 0x90:
            case 0xE0:
                fn_8043E004(player, GCAX_MESSAGE(status, cursor[0], cursor[1],
                                                 player->m_sequence.m_messageFlags));
                player->m_sequence.m_status = status;
                cursor += 2;
                break;
            case 0xB0:
                if (cursor[0] == 0x1F) {
                    if (player->m_sequence.m_loopCursor == NULL) {
                        player->m_sequence.m_loopCursor = cursor + 2;
                        player->m_sequence.m_loopCount = cursor[1];
                        cursor += 2;
                        player->m_sequence.m_loopEventTick = player->m_sequence.m_eventTick;
                        player->m_sequence.m_loopTick = player->m_sequence.m_previousTick;
                        player->m_sequence.m_loopTempo = player->m_sequence.m_tempo;
                    } else if (player->m_sequence.m_loopCount == 0) {
                    loop:
                        cursor = player->m_sequence.m_loopCursor;
                        player->m_sequence.m_tick = player->m_sequence.m_loopTick;
                        player->m_sequence.m_eventTick = player->m_sequence.m_loopEventTick;
                        player->m_sequence.m_tempo = player->m_sequence.m_loopTempo;
                        goto restart;
                    } else if (player->m_sequence.m_loopCount > 0) {
                        player->m_sequence.m_loopCount--;
                        if (player->m_sequence.m_loopCount > 0) {
                            goto loop;
                        }
                        cursor += 2;
                        player->m_sequence.m_status = 0;
                    }
                } else {
                    fn_8043E004(player, GCAX_MESSAGE(status, cursor[0], cursor[1],
                                                 player->m_sequence.m_messageFlags));
                    player->m_sequence.m_status = status;
                    cursor += 2;
                }
                break;
            case 0xA0:
            case 0xC0:
            case 0xD0:
                fn_8043E004(player, (status << 24) + (cursor[0] << 16));
                player->m_sequence.m_status = status;
                cursor++;
                break;
            }
        }
    } while (player->m_sequence.m_eventTick < player->m_sequence.m_tick);

done:
    player->m_sequence.m_cursor = cursor;
    player->m_sequence.m_lastTime = lbl_805F1404->m_tickTime;
    if (cursor == NULL) {
        player->m_state &= ~2;
        if (player->m_groups != NULL) {
            fn_8043B840(&player->m_groups);
            player->m_groups = NULL;
        }
        memset(&player->m_sequence, 0, sizeof(GcaxSequence));
    }
}

/* Starts sequence `id` of a sequence bank on the player. */
int fn_8043FDF8(GcaxPlayer *player, int bank, u32 id, u32 flags) {
    /* The file is declared first: it is then coloured ahead of the table, takes the dead
     * player's r30 instead of the table's r29, and the format's store cannot be folded into
     * 72(player) (wave 44, tools/shapesearch.py; see the header). */
    u8 *file;
    u32 *table;
    u32 *entry;
    GcaxChunk *header;
    u32 interrupt;
    GcaxSequence *sequence;
    if ((player->m_flags & 0x80000000) == 0) {
        return -1;
    }
    table = (u32 *)lbl_805F1404->m_sequenceBanks[bank].m_data;
    if (table == NULL) {
        return -1;
    }
    for (entry = table; *entry != 0; entry++) {
        if ((*entry >> 24) == id) {
            goto found;
        }
    }
    return -1;
found:
    header = (GcaxChunk *)((u8 *)table + (*entry & 0xFFFFFF));
    if (header->m_magic != 0x67636178 || header->m_type != 0x4D53424D) {
        return -1;
    }
    interrupt = OSDisableInterrupts();
    player->m_state = 0;
    player->m_state |= 2;
    if (player->m_groups != NULL) {
        fn_8043B840(&player->m_groups);
        player->m_groups = NULL;
    }
    sequence = &player->m_sequence;
    file = (u8 *)table + (*entry & 0xFFFFFF);
    sequence->m_format = *(u16 *)(file + 0x10);
    memset(sequence, 0, sizeof(GcaxSequence));
    sequence->m_division = *(u16 *)(file + 0x1E);
    sequence->m_lastTime = sequence->m_startTime = lbl_805F1404->m_tickTime;
    sequence->m_tempo = 120.0f;
    sequence->m_messageFlags = flags;
    sequence->m_start = file + 0x28;
    sequence->m_cursor = file + 0x28;
    OSRestoreInterrupts(interrupt);
    return 0;
}

/* Stops the player's sequence. */
int fn_8043FD70(GcaxPlayer *player) {
    u32 interrupt;
    if ((player->m_flags & 0x80000000) == 0) {
        return -1;
    }
    interrupt = OSDisableInterrupts();
    player->m_state &= ~2;
    if (player->m_groups != NULL) {
        fn_8043B840(&player->m_groups);
        player->m_groups = NULL;
    }
    memset(&player->m_sequence, 0, sizeof(GcaxSequence));
    OSRestoreInterrupts(interrupt);
    return 0;
}

/* Pauses the player: its voices are paused or freed (m_pauseVoices). */
void fn_8043FC98(GcaxPlayer *player) {
    u32 interrupt;
    if ((player->m_flags & 0x80000000) == 0) {
        return;
    }
    interrupt = OSDisableInterrupts();
    GcaxLock();
    if ((player->m_state & 1) == 0) {
        player->m_pauseTime = lbl_805F1404->m_tickTime;
        player->m_state |= 1;
        if (player->m_groups != NULL) {
            if (lbl_805F1404->m_pauseVoices == 1) {
                fn_8043B6D0(&player->m_groups);
            } else {
                fn_8043B840(&player->m_groups);
                player->m_groups = NULL;
            }
        }
    }
    GcaxUnlock();
    OSRestoreInterrupts(interrupt);
}

/* Resumes a paused player. */
void fn_8043FB58(GcaxPlayer *player) {
    u32 interrupt;
    if ((player->m_flags & 0x80000000) == 0) {
        return;
    }
    interrupt = OSDisableInterrupts();
    GcaxLock();
    if ((player->m_state & 2) == 0) {
        player->m_state &= ~1;
        GcaxUnlock();
        OSRestoreInterrupts(interrupt);
        return;
    }
    if ((player->m_state & 1) != 0) {
        player->m_sequence.m_startTime += lbl_805F1404->m_tickTime - player->m_pauseTime;
        player->m_sequence.m_lastTime += lbl_805F1404->m_tickTime - player->m_pauseTime;
        player->m_state &= ~1;
        if (lbl_805F1404->m_pauseVoices == 1) {
            fn_8043B794(&player->m_groups);
        }
    }
    GcaxUnlock();
    OSRestoreInterrupts(interrupt);
}
