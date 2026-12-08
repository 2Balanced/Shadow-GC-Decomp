/* AX SDLIB, the game's GameCube AX sound library (see include/Game/rw/r1.h), 0x8043B954..0x8043D7B4:
 * voice groups, voice envelopes, mixing and pitch, starting a program's voices, and taking and
 * giving back AX voices. The file name is descriptive. Its .sdata2 pool (0x805FAE70..0x805FAF28)
 * pools 1.0f, 0.0f and -96.0f again after Game/gcaxSndUtil.c's, its .rodata is the drop callback's
 * message (0x8051BC08, padded to 8 bytes) and its .data the volume, pan and envelope tables. The
 * pool after it (0x805FAF28) repeats 0.0f, 1.0f and 5.0f: Game/gcaxSndPlayer.c starts there.
 * C with the game's flags: definitions in reverse address order.
 * Function and member names are inferred from behavior. Matching: fn_8043C89C since wave 59
 * (see there), fn_8043CA7C since wave 56, fn_8043C9D0 since wave 42 and fn_8043C2A4 since wave 51
 * (see each). The 4 bytes .rodata lacks (0x8051BC3C) are the link's padding.
 * Wave 42: fn_8043C89C with
 * copy propagation off and its locals declared at the top in orders after retail's saved
 * registers stays at 54 rows or more (probes/Game_gcaxSndVoice_W42b.py); fn_8043C2A4's volume
 * block with one variable for the intermediate values or under the pragma stays at 35
 * (probes/Game_gcaxSndVoice_W42c.py). Wave 43: the three drafts under the common-subexpression,
 * loop-invariant, lifetime, pointer-analysis and propagation pragmas (alone, in pairs and in
 * threes): fn_8043C89C goes from 54 to 42 rows with loop invariants and propagation off, the
 * other two do not move (probes/Game_gcaxSndVoice_W43_*.py); fn_8043C89C's locals declared at the
 * top in retail's saved-register order (region, table, first, the layer count, i, the region
 * count, j; then data, key, bank, list) under opt_lifetimes off give 63 rows
 * (probes/Game_gcaxSndVoice_W43b.py). Wave 44 (probes/Game_gcaxSndVoice_W44.py): fn_8043C89C has
 * retail's 77 instructions in retail's order (10 rows, registers only). What gave the shape:
 * fn_8043CA7C takes what its caller has (int bank and typed pointers; as u32 each argument was a
 * conversion the loops hoisted: a late copy of the bank and the layer formed in r3 and copied);
 * the list's next node goes through a local of its own that is tested and read (cmplwi r3 / mr
 * r17,r3 and the item through r3, where testing the saved node gave mr.); the locals stand at the
 * top and copy propagation is off, as for its sibling fn_8043C9D0. The saved registers left are a
 * permutation over the fifteen locals' declaration order (the order kept is the best of 900
 * sampled orders and an 8-round climb of tools/shapesearch.py). fn_8043CA7C still works over
 * word offsets inside; fn_8043C2A4 and it were not reached this wave. Wave 51 (agent M8): see
 * fn_8043C2A4 and fn_8043CA7C. Wave 52 (agent G5): fn_8043CA7C's velocity became an int in wave 51,
 * so fn_8043C89C's data is an int again (as u32 it was a conversion the loop hoisted: the late
 * `mr r16,r7`); that restores wave 44's 77 instructions in retail's order with 13 of 17 saved
 * registers off. tools/alloctrace.py: the graph gets stuck (every inner-loop value has 27
 * neighbours plus the three coalesced copies of the list call's result and item); retail's
 * colours need layers, regions, node, layer and the two offsets pushed before everything else,
 * which colsim's greedy (renumbering, costs, neighbours) does not reach; retail's declaration
 * order (region, table, first, layerCount, i, regionCount, j first) gives 43 rows against 38
 * (probes/Game_gcaxSndVoice_W52G5.py). fn_8043CA7C's sample address spelt five ways stays at 31
 * (probes/Game_gcaxSndVoice_W52G5b.py). */
#include <dolphin/types.h>
#include "size_assert.h"
#include "Game/rw/r1.h"

double fn_803B1C9C(double);
double pow(double, double);
void fn_803894BC(u32, int, int, int, int, int, int, int);
void fn_803865F8(u32, void *);
void fn_80386284(u32, int);
void fn_803867AC(u32, void *);
void fn_80386708(u32, void *);
void fn_803868DC(u32, void *);
void fn_803863A4(GcaxAxVoice *, GcaxMix *);
void fn_80386844(GcaxAxVoice *, float);
void fn_80386348(GcaxAxVoice *, u32);
void fn_8038A338(GcaxAxVoice *);
void fn_80384978(int);
GcaxAxVoice *fn_80383C48(u32, void (*)(GcaxAxVoice *), void *);
float fn_8043B3A0(float);
void fn_8043B44C(GcaxListNode **, void (*)(void *));
GcaxListNode *fn_8043B3F4(GcaxListNode **, int (*)(GcaxListNode *));
void fn_8043B4B0(void *, GcaxListNode **, void (*)(void *));
int fn_8043B810(GcaxListNode *);
void fn_8043B89C(void *);
void *fn_8043B560(u32, GcaxListNode **, void (*)(void *));
GcaxListNode *fn_8043B3DC(GcaxListNode **, GcaxListNode *);
void fn_8043BB54(GcaxGroup *group);
void fn_8043C2A4(GcaxVoice *voice, GcaxPlayer *player);
void fn_8043CA7C(int bank, GcaxVoice *voice, GcaxLayer *layer, GcaxProgramBank *table,
                 GcaxRegion *region, int key, u8 *first, int velocity);
GcaxListNode *fn_8043C12C(GcaxListNode **list, void *item);
GcaxGroup *fn_8043BCDC(int priority);
GcaxGroup *fn_8043BBC8(int priority, int count);
int fn_8043C9D0(int bank, u32 program, int key);
void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, int data);
u32 fn_8043D20C(int value, float factor);
float fn_8043D3BC(int first, int second, int third);
int fn_8043D49C(void);
GcaxVoice *fn_8043D4D8(GcaxGroup *group, u32 arg2, u32 arg3);

/* 0x8056D098: attenuation in 0.375 dB steps (plus 3) for a 0..255 volume. */
// lbl_8056D098: volume steps
static u8 lbl_8056D098[0x100] = {
    0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFB, 0xF7, 0xF3, 0xEF, 0xEB, 0xE7, 0xE3, 0xDF, 0xDB,
    0xD7, 0xD1, 0xCB, 0xC5, 0xC1, 0xBB, 0xB7, 0xB3, 0xB1, 0xAD, 0xA9, 0xA5, 0xA3, 0x9F, 0x9D, 0x99,
    0x97, 0x95, 0x93, 0x91, 0x8F, 0x8D, 0x8B, 0x89, 0x87, 0x85, 0x83, 0x81, 0x7F, 0x7D, 0x7B, 0x7A,
    0x79, 0x77, 0x75, 0x74, 0x73, 0x71, 0x6F, 0x6E, 0x6D, 0x6C, 0x6B, 0x69, 0x67, 0x66, 0x65, 0x64,
    0x63, 0x62, 0x61, 0x60, 0x5F, 0x5E, 0x5D, 0x5C, 0x5B, 0x5A, 0x59, 0x58, 0x57, 0x56, 0x55, 0x54,
    0x53, 0x52, 0x51, 0x50, 0x4F, 0x4E, 0x4D, 0x4D, 0x4C, 0x4C, 0x4B, 0x4A, 0x49, 0x48, 0x47, 0x47,
    0x46, 0x46, 0x45, 0x44, 0x43, 0x42, 0x41, 0x41, 0x40, 0x40, 0x3F, 0x3E, 0x3D, 0x3D, 0x3C, 0x3C,
    0x3B, 0x3B, 0x3A, 0x3A, 0x39, 0x38, 0x37, 0x37, 0x36, 0x36, 0x35, 0x35, 0x34, 0x34, 0x33, 0x33,
    0x32, 0x32, 0x31, 0x31, 0x30, 0x30, 0x2F, 0x2F, 0x2E, 0x2E, 0x2D, 0x2D, 0x2C, 0x2C, 0x2B, 0x2B,
    0x2A, 0x2A, 0x29, 0x29, 0x28, 0x28, 0x27, 0x27, 0x26, 0x26, 0x25, 0x25, 0x24, 0x24, 0x23, 0x23,
    0x23, 0x22, 0x22, 0x22, 0x21, 0x21, 0x20, 0x20, 0x1F, 0x1F, 0x1E, 0x1E, 0x1D, 0x1D, 0x1D, 0x1C,
    0x1C, 0x1C, 0x1B, 0x1B, 0x1B, 0x1A, 0x1A, 0x1A, 0x19, 0x19, 0x18, 0x18, 0x17, 0x17, 0x17, 0x16,
    0x16, 0x16, 0x15, 0x15, 0x15, 0x14, 0x14, 0x14, 0x13, 0x13, 0x13, 0x12, 0x12, 0x12, 0x11, 0x11,
    0x11, 0x10, 0x10, 0x10, 0x0F, 0x0F, 0x0F, 0x0E, 0x0E, 0x0E, 0x0D, 0x0D, 0x0D, 0x0D, 0x0C, 0x0C,
    0x0C, 0x0C, 0x0B, 0x0B, 0x0B, 0x0A, 0x0A, 0x0A, 0x09, 0x09, 0x09, 0x08, 0x08, 0x08, 0x07, 0x07,
    0x07, 0x07, 0x06, 0x06, 0x06, 0x06, 0x05, 0x05, 0x05, 0x05, 0x04, 0x04, 0x04, 0x04, 0x03, 0x03,
};
/* 0x8056D198: pan of a region (0..31): two curves of 16. */
// lbl_8056D198: region pans
static u8 lbl_8056D198[0x20] = {
    0x40, 0x54, 0x5C, 0x64, 0x6A, 0x6E, 0x72, 0x75, 0x77, 0x79, 0x7A, 0x7B, 0x7C, 0x7D, 0x7E, 0x7F,
    0x40, 0x2B, 0x23, 0x1B, 0x15, 0x11, 0x0D, 0x0A, 0x08, 0x06, 0x05, 0x04, 0x03, 0x02, 0x01, 0x00,
};
/* 0x8056D1B8: index of the left gain in s_panGains for a 0..127 pan; the right gain is at index ^ 0x10. */
// lbl_8056D1B8: pan steps
static u8 lbl_8056D1B8[0x80] = {
    0x1F, 0x1E, 0x1D, 0x1C, 0x1B, 0x1A, 0x19, 0x19, 0x18, 0x18, 0x17, 0x17, 0x16, 0x16, 0x16, 0x16,
    0x15, 0x15, 0x15, 0x15, 0x14, 0x14, 0x14, 0x14, 0x13, 0x13, 0x13, 0x13, 0x13, 0x13, 0x13, 0x13,
    0x12, 0x12, 0x12, 0x12, 0x12, 0x12, 0x12, 0x12, 0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x11,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x01, 0x01, 0x01, 0x01, 0x01, 0x01, 0x01, 0x01, 0x02, 0x02, 0x02, 0x02, 0x02, 0x02, 0x02, 0x02,
    0x03, 0x03, 0x03, 0x03, 0x03, 0x03, 0x03, 0x03, 0x04, 0x04, 0x04, 0x04, 0x05, 0x05, 0x05, 0x05,
    0x06, 0x06, 0x06, 0x06, 0x07, 0x07, 0x08, 0x08, 0x09, 0x09, 0x0A, 0x0B, 0x0C, 0x0D, 0x0E, 0x0F,
};
/* 0x8056D238: 0..15 step for a 0..63 level, see AddLevelDecibels. */
// lbl_8056D238: level steps
static u8 lbl_8056D238[0x40] = {
    0x00, 0x01, 0x01, 0x02, 0x02, 0x03, 0x03, 0x03, 0x04, 0x04, 0x04, 0x05, 0x05, 0x05, 0x06, 0x06,
    0x06, 0x07, 0x07, 0x07, 0x08, 0x08, 0x08, 0x08, 0x09, 0x09, 0x09, 0x09, 0x0A, 0x0A, 0x0A, 0x0A,
    0x0A, 0x0B, 0x0B, 0x0B, 0x0B, 0x0B, 0x0C, 0x0C, 0x0C, 0x0C, 0x0C, 0x0D, 0x0D, 0x0D, 0x0D, 0x0D,
    0x0D, 0x0E, 0x0E, 0x0E, 0x0E, 0x0E, 0x0E, 0x0E, 0x0F, 0x0F, 0x0F, 0x0F, 0x0F, 0x0F, 0x0F, 0x0F,
};
/* 0x8056D278 */
// lbl_8056D278: pan gains
static float lbl_8056D278[0x20] = {
    1.0f, 0.708008f, 0.5f, 0.354004f, 0.25f, 0.177002f, 0.125f, 0.088501f,
    0.0625f, 0.0442505f, 0.03125f, 0.02212525f, 0.015625f, 0.011062625f, 0.0078125f, 0.0f,
    1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f,
    1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f,
};
/* 0x8056D2F8: envelope times (ms) by rate index. */
// lbl_8056D2F8: attack times
static float lbl_8056D2F8[0x40] = {
    1e+08f, 1e+08f, 8.1e+03f, 6.9e+03f, 6e+03f, 4.8e+03f, 4e+03f, 3.4e+03f,
    3e+03f, 2.4e+03f, 2e+03f, 1.7e+03f, 1.5e+03f, 1.2e+03f, 1e+03f, 8.6e+02f,
    7.6e+02f, 6e+02f, 5e+02f, 4.3e+02f, 3.8e+02f, 3e+02f, 2.5e+02f, 2.2e+02f,
    1.9e+02f, 1.5e+02f, 1.3e+02f, 1.1e+02f, 95.0f, 76.0f, 63.0f, 55.0f,
    47.0f, 38.0f, 31.0f, 27.0f, 24.0f, 19.0f, 15.0f, 13.0f,
    12.0f, 9.4f, 7.9f, 6.8f, 6.0f, 4.7f, 3.8f, 3.4f,
    3.0f, 2.4f, 2.0f, 1.8f, 1.6f, 1.3f, 1.1f, 0.93f,
    0.85f, 0.65f, 0.53f, 0.44f, 0.4f, 0.35f, 0.0f, 0.0f,
};
/* 0x8056D3F8 */
// lbl_8056D3F8: decay times
static float lbl_8056D3F8[0x40] = {
    1e+08f, 1e+08f, 1.182e+05f, 1.013e+05f, 8.86e+04f, 7.09e+04f, 5.91e+04f, 5.07e+04f,
    4.43e+04f, 3.55e+04f, 2.96e+04f, 2.53e+04f, 2.22e+04f, 1.77e+04f, 1.48e+04f, 1.27e+04f,
    1.11e+04f, 8.9e+03f, 7.4e+03f, 6.3e+03f, 5.5e+03f, 4.4e+03f, 3.7e+03f, 2.8e+03f,
    2.2e+03f, 1.8e+03f, 1.6e+03f, 1.4e+03f, 1.1e+03f, 9.2e+02f, 7.9e+02f, 6.9e+02f,
    5.5e+02f, 4.6e+02f, 3.9e+02f, 3.4e+02f, 2.7e+02f, 2.3e+02f, 2e+02f, 1.7e+02f,
    1.4e+02f, 1.1e+02f, 98.0f, 85.0f, 68.0f, 57.0f, 49.0f, 43.0f,
    34.0f, 28.0f, 25.0f, 22.0f, 18.0f, 14.0f, 12.0f, 11.0f,
    8.5f, 7.1f, 6.1f, 5.4f, 4.3f, 3.6f, 3.1f, 0.0f,
};
/* 0x8056D4F8: sine-law gains of a surround span. */
// lbl_8056D4F8: span gains
static float lbl_8056D4F8[0x80] = {
    0.0f, 0.012368f, 0.024734f, 0.037097f, 0.049454f, 0.061803f, 0.074143f, 0.086471f,
    0.098786f, 0.111087f, 0.12337f, 0.135634f, 0.147877f, 0.160098f, 0.172295f, 0.184465f,
    0.196606f, 0.208718f, 0.220798f, 0.232844f, 0.244854f, 0.256827f, 0.268761f, 0.280654f,
    0.292503f, 0.304308f, 0.316066f, 0.327776f, 0.339436f, 0.351044f, 0.362598f, 0.374097f,
    0.385538f, 0.396921f, 0.408243f, 0.419502f, 0.430697f, 0.441826f, 0.452888f, 0.463881f,
    0.474802f, 0.485651f, 0.496425f, 0.507124f, 0.517745f, 0.528287f, 0.538748f, 0.549126f,
    0.559421f, 0.56963f, 0.579752f, 0.589785f, 0.599728f, 0.609579f, 0.619337f, 0.629f,
    0.638567f, 0.648036f, 0.657406f, 0.666676f, 0.675843f, 0.684908f, 0.693867f, 0.70272f,
    0.711466f, 0.720103f, 0.72863f, 0.737045f, 0.745348f, 0.753536f, 0.76161f, 0.769566f,
    0.777405f, 0.785125f, 0.792725f, 0.800204f, 0.807561f, 0.814793f, 0.821901f, 0.828884f,
    0.835739f, 0.842467f, 0.849066f, 0.855535f, 0.861873f, 0.868079f, 0.874153f, 0.880093f,
    0.885898f, 0.891567f, 0.897101f, 0.902497f, 0.907754f, 0.912873f, 0.917853f, 0.922692f,
    0.92739f, 0.931946f, 0.936359f, 0.940629f, 0.944755f, 0.948737f, 0.952574f, 0.956265f,
    0.959809f, 0.963207f, 0.966457f, 0.96956f, 0.972514f, 0.97532f, 0.977976f, 0.980482f,
    0.982839f, 0.985045f, 0.987101f, 0.989006f, 0.990759f, 0.992361f, 0.993811f, 0.995109f,
    0.996254f, 0.997248f, 0.998088f, 0.998776f, 0.999312f, 0.999694f, 0.999924f, 1.0f,
};

/* Adds the attenuation in decibels of a 0..15 level: 0 is silence, 15 is 0 dB, 3 dB a step. */
#define GCAX_ADD_LEVEL_DECIBELS(decibels, value)                                                   \
    {                                                                                              \
        int level = (value) << 2;                                                                  \
        int step;                                                                                  \
        if (level < 0) {                                                                           \
            level = 0;                                                                             \
        }                                                                                          \
        if (level > 0x3F) {                                                                        \
            level = 0x3F;                                                                          \
        }                                                                                          \
        step = lbl_8056D238[level];                                                                \
        if (step == 0) {                                                                           \
            decibels += -96.0f;                                                                    \
        } else {                                                                                   \
            decibels += (float)(-(15 - step) * 3);                                                 \
        }                                                                                          \
    }

/* AX drop callback: AX took the voice back; marks ours and asks for another one. */
void fn_8043D6FC(GcaxAxVoice *axVoice) {
    GcaxVoice *voice = (GcaxVoice *)axVoice->m_userContext;
    fn_80386348(axVoice, 0);
    fn_8038A338(axVoice);
    voice->m_flags |= 0x40000000;
    lbl_805F1404->m_axVoiceCount--;
    voice->m_axVoice = fn_80383C48(0x1B, fn_8043D6FC, voice);
    if (voice->m_axVoice != NULL) {
        voice->m_flags &= 0xBFFFFFFF;
        fn_80386348(voice->m_axVoice, 0);
        lbl_805F1404->m_axVoiceCount++;
    } else {
        OSReport("AX SDLIB: AXAcquireVoice() failed in drop callback\n");
    }
}

/* Clears the 64 voices and acquires an AX voice for each one up to the configured limit. */
void fn_8043D61C(void) {
    int i;
    int j;
    int count;
    fn_80384978(0);
    memset(lbl_805F1404->m_voices, 0, sizeof(lbl_805F1404->m_voices));
    for (j = 0; j < 64; j++) {
        lbl_805F1404->m_voices[j].m_index = j;
    }
    count = lbl_805F1404->m_voiceLimit;
    if (count > 64) {
        count = 64;
    }
    for (i = 0; i < count; i++) {
        lbl_805F1404->m_voices[i].m_axVoice =
            fn_80383C48(0x1B, fn_8043D6FC, &lbl_805F1404->m_voices[i]);
        if (lbl_805F1404->m_voices[i].m_axVoice == NULL) {
            break;
        }
        lbl_805F1404->m_axVoiceCount++;
    }
}

static inline GcaxVoice *FindFreeVoice(void) {
    int i;
    for (i = 0; i < 64; i++) {
        GcaxVoice *voice;
        lbl_805F1404->m_nextVoice++;
        lbl_805F1404->m_nextVoice %= 64;
        voice = &lbl_805F1404->m_voices[lbl_805F1404->m_nextVoice];
        if ((voice->m_flags & 0x80000000) != 0 && (voice->m_flags & 0x40000000) != 0) {
            GcaxAxVoice *axVoice = fn_80383C48(0x1B, fn_8043D6FC, voice);
            if (axVoice != NULL) {
                lbl_805F1404->m_axVoiceCount++;
                voice->m_axVoice = axVoice;
                voice->m_flags &= 0xBFFFFFFF;
                return voice;
            }
        }
        if ((voice->m_flags & 0x80000000) == 0 && voice->m_axVoice != NULL) {
            return voice;
        }
    }
    return NULL;
}

/* Takes the next free voice (round robin) for a group. */
GcaxVoice *fn_8043D4D8(GcaxGroup *group, u32 arg2, u32 arg3) {
    GcaxVoice *voice = FindFreeVoice();
    if (voice != NULL) {
        voice->field_0x10 = 1.0f;
        voice->m_group = group;
        voice->field_0x8 = arg2;
        voice->field_0xC = arg3;
        voice->m_flags |= 0x80000000;
        voice->m_flags &= 0xFFFFFFFE;
        voice->m_flags &= 0xFFFFFFFD;
        voice->field_0x104 = 0;
    }
    return voice;
}

int fn_8043D49C(void) {
    int count = 0;
    if (((u8 *)lbl_805F1404) != NULL) {
        int i;
        for (i = 0; i < 64; i++) {
            if (*(int *)(((u8 *)lbl_805F1404) + i * 0x10C + 0x54) != 0) {
                count++;
            }
        }
    }
    return count;
}

float fn_8043D3BC(int first, int second, int third) {
    double result = 90316.8;
    int value;
    int steps;
    if (second < 0) {
        first++;
        second += 0x80;
    }
    value = first - third;
    if (value >= 0) {
        int count = value / 0xC;
        while (value >= 0xC) {
            result *= 0.5;
            value -= 0xC;
            count--;
        }
        while (value > 0) {
            result /= 1.0594630943592953;
            value--;
        }
    } else {
        int count;
        value = -value;
        count = value / 0xC;
        while (value >= 0xC) {
            result *= 2.0;
            value -= 0xC;
            count--;
        }
        while (value > 0) {
            result *= 1.0594630943592953;
            value--;
        }
    }
    steps = (second - 1) >> 4;
    while (second > 0x10) {
        result *= 1.007246412223704;
        second -= 0x10;
        steps--;
    }
    while (second > 0) {
        result *= 1.0004513695322617;
        second--;
    }
    return (float)result;
}

float fn_8043D318(int value) {
    double result = 1.0;
    if (value > 0) {
        int count = (int)((u32)value >> 8);
        while (value >= 0x100) {
            result *= 1.0594630943592953;
            value -= 0x100;
            count--;
        }
        count = (int)((u32)(value + 1) >> 1);
        while (value > 0) {
            result *= 1.0004513695322617;
            value -= 2;
            count--;
        }
    }
    if (value < 0) {
        int count = (int)((u32)-value >> 8);
        while (value <= -0x100) {
            result /= 1.0594630943592953;
            value += 0x100;
            count--;
        }
        count = (int)((u32)(1 - value) >> 1);
        while (value < 0) {
            result /= 1.0004513695322617;
            value += 2;
            count--;
        }
    }
    return (float)result;
}

u32 fn_8043D20C(int value, float factor) {
    float scale = 1.0f;
    int whole;
    int negative = 0;
    int remainder;
    int count;
    int steps;
    u32 result;
    if (value < 0) {
        negative = 1;
        value = -value;
    }
    whole = value / 0x1FFF;
    remainder = ((value % 0x1FFF) << 7) / 0x1FFE;
    count = whole / 0xC;
    while (whole >= 0xC) {
        scale *= 2.0;
        whole -= 0xC;
    }
    while (whole > 0) {
        scale *= 1.0594630943592953;
        whole--;
    }
    steps = (remainder - 1) >> 4;
    while (remainder > 0x10) {
        scale *= 1.007246412223704;
        remainder -= 0x10;
        steps--;
    }
    while (remainder > 0) {
        scale *= 1.0004513695322617;
        remainder--;
    }
    factor = negative ? factor / scale : factor * scale;
    result = (u32)factor;
    if (result < 0x200) {
        result = 0x200;
    }
    if (result > 0x40000) {
        result = 0x3FFFF;
    }
    return result;
}

/* A sample of a program bank: what a region plays (0x50 bytes, the 'MPBP' sample table; struct
 * and field names inferred). */
typedef struct GcaxSample {
    /* 0x00 */ u32 m_loop; /* 3 and above: the AX voice loops */
    /* 0x04 */ u8 field_0x4[8];
    /* 0x0C */ u16 m_format;
    /* 0x0E */ u16 field_0xE;
    /* 0x10 */ u32 m_loopStart;
    /* 0x14 */ u32 m_end;
    /* 0x18 */ u32 m_current;
    /* 0x1C */ u16 m_adpcm[0x10];
    /* 0x3C */ u16 m_adpcmState[7];
    /* 0x4A */ u8 m_type; /* 0 ADPCM, 10 16-bit PCM, 25 8-bit PCM (dolphin/ax.h formats) */
    /* 0x4C */ u32 m_offset;
} GcaxSample;
SIZE_ASSERT(GcaxSample, 0x50);

/* Starts voice on region of program bank table for key at velocity: copies the region's
 * envelope, pan and pitch into the voice and sets up its AX voice for the sample.
 * Wave 51 (agent M8, probes/Game_gcaxSndVoice_W51M8b..k.py): rewritten from the retail code (the
 * earlier draft read the sample table through the layer instead of the program bank, clamped the
 * key instead of the velocity, passed the group instead of its player to fn_8043C2A4 and called
 * the AX address setter without its block). Retail recomputes every sum it repeats (index + bit
 * four times, the ARAM sums three times each) while sharing loads and shifts: the code
 * generator's value numbering without the optimizer's common subexpressions, so the function is
 * compiled under opt_common_subs off (484 instructions, retail's count). The sums' operand orders
 * were found by searching every association and order (probes ...W51M8e/f). NonMatching: 31
 * rows left, registers and one scheduling choice: the set-up block (retail loads the group through
 * r25 and the region's bytes 6 and 5 through r7/r27, ours the other way, and adds the sample
 * table's offset to the bank before the index), case 0's two doubled offsets (r8/r9 against our
 * r7/r9) and case 25's sums (r5/r6).
 * Wave 54 (agent G3): colsim --greedy (tools/autowant.py) asks for case 0's doubled bank address
 * numbered just above start and case 25's loop start just above the offset (3 nodes still wrong
 * after both); the address as a block local (doubled or not) re-associates the sums (37-74 rows),
 * the offset as a local or the sums' operands turned round give 30-45 rows
 * (probes/Game_gcaxSndVoice_W54G3*.py). fn_8043C89C: colsim finds no single change (13 of 24
 * nodes wrong; greedy 3 leaves 10).
 * Wave 55 (agent G3, probes/Game_gcaxSndVoice_W55G3*.py): 31 -> 21 rows, the set-up block now
 * matches. Three levers: the sample address as `sample = table + offset; sample += index * 80;`
 * (one expression is re-associated into table + (offset + index * 80); W55G3 'f'); the low
 * velocity bound in a named local `lo` (a declared local is coloured after the back end's
 * temporaries, so byte 6 takes r7 and byte 5 goes through the saved region, W55G3i); and the
 * statements in the order player, sample, curve, channel (byte 5's load numbered after the index
 * multiply, W55G3j 'psch'). Case 0 is written (offset + loop start) + address, which GC/2.7
 * turns into retail's (offset + address) + loop start operand order (W55G3d 'ofaL'). Left, all
 * registers (tools/autowant.py --greedy: 0 wrong after two renumberings): case 0's end wants a
 * number among case 0's back-end temporaries after the doubled address (156..177; a declared,
 * block, reused or retyped local and the expression written twice do not give one), and case
 * 25's loop-start load wants a number after the offset's (retail creates address, offset, loop
 * start; every order and association of the three terms, casts included, either keeps loop start
 * before offset or changes the sums, W55G3l). Note for autowant here: in case 0 the retail ADD has
 * its operands the other way round from some shapes, and autowant's majority vote then names the
 * wrong registers for the two doubled values; read the slwi rows.
 * Wave 56 (agent G3, probes/Game_gcaxSndVoice_W56G3.py to W56G3f.py): matches. Case 0: `start =
 * (offset << 1) + address * 2; start = loop start + start;` under opt_propagation and opt_lifetimes
 * off (beside opt_common_subs) creates the loop-start load after the doubled address, as retail
 * does. As one sum the front end puts the leaf operand first and re-associates it; `offset * 2 +
 * address * 2` is factored into (offset + address) * 2 (the shift keeps two products); casts do
 * nothing; with propagation on the single-use first start is substituted back. Case 25: the
 * address, the globals pointer and the format as declared locals, in that order, the address read
 * in a statement of its own and the loop start added in a second one: the loads are created
 * address, offset, loop start, and the three locals, coloured after the temporaries in declaration
 * order, take r6, r7 and r8 as in retail (the zero address is read through globals; W56G3f). */
#pragma opt_common_subs off
#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_8043CA7C(int bank, GcaxVoice *voice, GcaxLayer *layer, GcaxProgramBank *table,
                 GcaxRegion *region, int key, u8 *first, int velocity) {
    u8 *r = (u8 *)region;
    int lo;
    u16 *mix = (u16 *)voice;
    GcaxPlayer *player;
    u8 *sample;
    int channel;
    u8 *curve;
    int pitch;
    u32 pitchScale;
    double ln2;
    int scaled;
    int octave;
    int index;
    double period;
    int fine;
    int bit;
    int curveIndex;

    voice->field_0xE4 = bank;
    voice->field_0xE8 = (u32)layer;
    voice->field_0xEC = (u32)table;
    voice->field_0xF0 = (u32)region;
    voice->field_0xF4 = key;
    voice->field_0xF8 = (u32)first;
    voice->field_0xFC = velocity;

    player = voice->m_group->m_owner;
    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);
    sample += *(u32 *)region * sizeof(GcaxSample);
    curve = first + r[5] * 0x80;
    channel = voice->m_group->m_channel;

    lo = r[6];
    if (velocity < lo) {
        velocity = lo;
    }
    if (velocity > r[7]) {
        velocity = r[7];
    }
    if (velocity < 0) {
        velocity = 0;
    }
    if (velocity > 0x7F) {
        velocity = 0x7F;
    }
    velocity = curve[velocity];
    if (velocity < 0) {
        velocity = 0;
    }
    if (velocity > 0x7F) {
        velocity = 0x7F;
    }
    voice->m_velocity = velocity;

    voice->field_0x20 = r[0xA];
    voice->m_pan = lbl_8056D198[r[0xB] & 0x1F];
    voice->field_0x28 = r[0x16];
    voice->field_0x10 = 1.0f;
    voice->m_baseRatio = fn_8043D3BC(r[0xC], r[0xD], key);
    voice->m_bendRangeUp = ((u8 *)layer)[4];
    voice->m_bendRangeDown = ((u8 *)layer)[5];
    pitch = player->m_channels[channel].m_bend;
    if (pitch >= 0) {
        pitch *= voice->m_bendRangeUp;
    } else {
        pitch *= voice->m_bendRangeDown;
    }
    pitchScale = fn_8043D20C(pitch, voice->m_baseRatio);
    voice->field_0xDC = r[0xE];
    voice->field_0xE0 = r[0xF];
    mix[0x24] = pitchScale >> 0x10;
    mix[0x25] = pitchScale;
    mix[0x26] = 0;
    mix[0x27] = 0;
    mix[0x28] = 0;
    mix[0x29] = 0;
    mix[0x2A] = 0;

    ln2 = fn_803B1C9C(2.0);
    scaled = (int)(0.5f + 32000.0f * ((float)pitchScale / 65536.0f));
    octave = (int)(fn_803B1C9C((double)scaled / 172.265625) / ln2);
    index = (octave - 8) & 0xF;
    period = 172.265625 / pow(2.0, (double)-octave);
    fine = (int)(1024.0 * ((double)scaled - period) / period);
    if (index > 8) {
        index = -(0x10 - index);
    }
    bit = (fine >> 9) & 1;
    curveIndex = r[0x15] + index + bit + r[0x10] * 2;
    if (curveIndex < 0) {
        curveIndex = 0;
    }
    if (curveIndex > 0x3F) {
        curveIndex = 0x3F;
    }
    ((float *)voice)[0x2D] = lbl_8056D2F8[curveIndex];
    curveIndex = r[0x15] + index + bit + r[0x11] * 2;
    if (curveIndex < 0) {
        curveIndex = 0;
    }
    if (curveIndex > 0x3F) {
        curveIndex = 0x3F;
    }
    ((float *)voice)[0x2E] = lbl_8056D3F8[curveIndex];
    curveIndex = r[0x15] + index + bit + r[0x12] * 2;
    if (curveIndex < 0) {
        curveIndex = 0;
    }
    if (curveIndex > 0x3F) {
        curveIndex = 0x3F;
    }
    ((float *)voice)[0x2F] = lbl_8056D3F8[curveIndex];
    curveIndex = r[0x15] + index + bit + r[0x14] * 2;
    if (curveIndex < 0) {
        curveIndex = 0;
    }
    if (curveIndex > 0x3F) {
        curveIndex = 0x3F;
    }
    ((float *)voice)[0x30] = lbl_8056D3F8[curveIndex];

    if (((float *)voice)[0x2D] < 5.0f) {
        voice->m_attackRate = 1.0f;
    } else {
        voice->m_attackRate = 5.0f / ((float *)voice)[0x2D];
    }
    voice->m_state = 0;
    if (voice->m_attackRate >= 1.0f) {
        voice->m_attackRate = 1.0f;
        voice->m_level = 1.0f;
        voice->m_decibels = 0.0f;
        voice->m_state = 1;
    } else {
        voice->m_level = 0.0f;
        voice->m_decibels = -96.0f;
    }
    voice->m_decayRate = 5.0f / ((float *)voice)[0x2E];
    voice->m_sustainRate = 5.0f / ((float *)voice)[0x2F];
    voice->m_releaseRate = 5.0f / ((float *)voice)[0x30];
    if (r[0x13] == 0) {
        voice->m_sustainDecibels = 0.0f;
    } else {
        voice->m_sustainDecibels = fn_8043B3A0(1.5f * -(float)(0x1F - r[0x13]));
    }
    voice->m_time = 0.0f;
    fn_803894BC((u32)voice->m_axVoice, 0, 0, -0x3C, -0x3C, 0x40, 0, 0);

    switch (((GcaxSample *)sample)->m_type) {
    case 0: {
        u32 start;
        u32 end;
        u32 current;
        start = (((GcaxSample *)sample)->m_offset << 1) + lbl_805F1404->m_aramBanks[bank].m_address * 2;
        start = ((GcaxSample *)sample)->m_loopStart + start;
        end = ((GcaxSample *)sample)->m_offset * 2 + ((GcaxSample *)sample)->m_end + lbl_805F1404->m_aramBanks[bank].m_address * 2;
        current = ((GcaxSample *)sample)->m_offset * 2 + ((GcaxSample *)sample)->m_current + lbl_805F1404->m_aramBanks[bank].m_address * 2;
        mix[0x1C] = ((GcaxSample *)sample)->m_format;
        mix[0x1D] = 0;
        mix[0x1E] = start >> 0x10;
        mix[0x1F] = start;
        mix[0x20] = end >> 0x10;
        mix[0x21] = end;
        mix[0x22] = current >> 0x10;
        mix[0x23] = current;
        memcpy(mix + 0x2B, ((GcaxSample *)sample)->m_adpcm, 0x20);
        mix[0x3B] = ((GcaxSample *)sample)->m_adpcmState[0];
        mix[0x3C] = ((GcaxSample *)sample)->m_adpcmState[1];
        mix[0x3D] = ((GcaxSample *)sample)->m_adpcmState[2];
        mix[0x3E] = ((GcaxSample *)sample)->m_adpcmState[3];
        mix[0x3F] = ((GcaxSample *)sample)->m_adpcmState[4];
        mix[0x40] = ((GcaxSample *)sample)->m_adpcmState[5];
        mix[0x41] = ((GcaxSample *)sample)->m_adpcmState[6];
        fn_803865F8((u32)voice->m_axVoice, mix + 0x1C);
        fn_80386284((u32)voice->m_axVoice, 1);
        fn_803867AC((u32)voice->m_axVoice, mix + 0x24);
        fn_80386708((u32)voice->m_axVoice, mix + 0x2B);
        fn_803868DC((u32)voice->m_axVoice, mix + 0x3F);
        fn_8043C2A4(voice, player);
        if (((GcaxSample *)sample)->m_loop >= 3) {
            fn_80386348(voice->m_axVoice, 1);
        }
        voice->m_flags |= 2;
        break;
    }
    case 10: {
        u16 format;
        u32 start = ((GcaxSample *)sample)->m_offset + ((GcaxSample *)sample)->m_loopStart * 2 + lbl_805F1404->m_aramBanks[bank].m_address;
        u32 end = ((GcaxSample *)sample)->m_offset + ((GcaxSample *)sample)->m_end * 2 + lbl_805F1404->m_aramBanks[bank].m_address;
        u32 current = ((GcaxSample *)sample)->m_offset + ((GcaxSample *)sample)->m_current * 2 + lbl_805F1404->m_aramBanks[bank].m_address;
        format = ((GcaxSample *)sample)->m_format;
        if (format == 0) {
            start = lbl_805F1404->m_aramZero;
        }
        mix[0x1C] = format;
        mix[0x1D] = 10;
        mix[0x1E] = start >> 0x11;
        mix[0x1F] = start >> 1;
        mix[0x20] = end >> 0x11;
        mix[0x21] = end >> 1;
        mix[0x22] = current >> 0x11;
        mix[0x23] = current >> 1;
        fn_803865F8((u32)voice->m_axVoice, mix + 0x1C);
        fn_80386284((u32)voice->m_axVoice, 1);
        fn_803867AC((u32)voice->m_axVoice, mix + 0x24);
        fn_8043C2A4(voice, player);
        fn_80386348(voice->m_axVoice, 1);
        voice->m_flags |= 2;
        break;
    }
    case 25: {
        u32 addr;
        GcaxGlobals *globals;
        u16 format;
        u32 start;
        u32 end;
        u32 current;
        format = ((GcaxSample *)sample)->m_format;
        globals = lbl_805F1404;
        addr = globals->m_aramBanks[bank].m_address;
        start = ((GcaxSample *)sample)->m_offset + addr;
        start = ((GcaxSample *)sample)->m_loopStart + start;
        end = addr + (((GcaxSample *)sample)->m_end + ((GcaxSample *)sample)->m_offset);
        current = addr + (((GcaxSample *)sample)->m_current + ((GcaxSample *)sample)->m_offset);
        if (format == 0) {
            start = globals->m_aramZero;
        }
        mix[0x1C] = format;
        mix[0x1D] = 25;
        mix[0x1E] = start >> 0x10;
        mix[0x1F] = start;
        mix[0x20] = end >> 0x10;
        mix[0x21] = end;
        mix[0x22] = current >> 0x10;
        mix[0x23] = current;
        fn_803865F8((u32)voice->m_axVoice, mix + 0x1C);
        fn_80386284((u32)voice->m_axVoice, 1);
        fn_803867AC((u32)voice->m_axVoice, mix + 0x24);
        fn_8043C2A4(voice, player);
        fn_80386348(voice->m_axVoice, 1);
        voice->m_flags |= 2;
        break;
    }
    }
}
#pragma opt_common_subs reset
#pragma opt_propagation reset
#pragma opt_lifetimes reset

/* Counts the regions of a program that cover the key. Matches since wave 42
 * (probes/Game_gcaxSndVoice_W42.py): with copy propagation off the program table's pointer is
 * formed before it is indexed, as in retail, and the locals take the volatile registers in their
 * declaration order (layers r8, regions r9, table r10, numLayers r11, i r12). */
#pragma opt_propagation off
int fn_8043C9D0(int bank, u32 program, int key) {
    int count;
    GcaxLayer *layers;
    GcaxRegion *regions;
    GcaxProgramBank *table;
    int numLayers;
    int i;
    GcaxTableRef *programs;
    GcaxTableRef layerRef;
    GcaxTableRef regionRef;
    int j;
    count = 0;
    table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;
    if (table != NULL && GCAX_REF_COUNT(table->m_programs) > program) {
        programs = (GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs));
        layerRef = programs[program];
        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));
        numLayers = GCAX_REF_COUNT(layerRef);
        for (i = 0; i < numLayers; i++) {
            regionRef = layers[i].m_regions;
            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));
            for (j = 0; j < (int)GCAX_REF_COUNT(regionRef); j++) {
                if (regions[j].m_keyLow <= key && key <= regions[j].m_keyHigh) {
                    count++;
                }
            }
        }
    }
    return count;
}
#pragma opt_propagation reset

/* A source-only helper, not the original's code: the identity on a list node. Under
 * opt_propagation off an inline's result stays a copy of its own, so `node = SameNode(next);`
 * gives node a definition of its own beside next (wave 59, see fn_8043C89C). */
static inline GcaxListNode *SameNode(GcaxListNode *n) {
    return n;
}

/* Starts one voice of the list for every region of the program that covers the key.
 * Wave 55 (agent G3; build/t-style colsim searches, not kept): the 17 values in saved registers
 * all interfere with each other, so after the short temporaries go every one has degree 30 (11
 * volatile registers, 16 others, the 3 coalesced copies of the list call's result and item) and
 * node 28 (it is a copy of the result). Retail's colours are the push order layers, regions, node,
 * layer, the two strength-reduced offsets, then list, bank, key, data, j, regionCount, i,
 * layerCount, first, table, region; with the declarations in the order layer, layers, node,
 * regions, region, table, first, layerCount, i, regionCount, j that order comes out of colsim's
 * model only if regions has one neighbour fewer than the second group (and node one more), or
 * layers two fewer. No declaration order alone (annealed), no coalesced copy at any program point
 * (the live sets before and inside both loops, one or two at a time), and no cost change gives it;
 * the next/node/item spellings that keep retail's 77 instructions leave the graph as it is.
 * Wave 56 (agent G3, probes/Game_gcaxSndVoice_W56G3g..j.py; costs read with colsim): a value's
 * cost is its plain reference count (layers, regions, list, data, the region count, first and the
 * layer count 2 each), so when no value is under 29 neighbours the spill choice takes the
 * highest-numbered of those; reaching retail's order that way still needs j, the region count and
 * the region one neighbour above layer and the region offset, which share their live range. Tried
 * and left: GCAX_REF_COUNT/GCAX_REF_OFFSET as inline functions at each of the seven uses (128
 * combinations, none under the base 38 pprobe rows), the list step spelt eight ways (node set only
 * when next is non-null gives node the two coalesced neighbours it lacks but moves `mr r17,r3`
 * after the branch), the layers or regions pointer through a u8 * copy (37-38: the add is
 * targeted into the copy, no neighbour is added) and &layers[i] / &regions[j] at each use
 * (40-52).
 * Wave 57 (agent G3, probes/Game_gcaxSndVoice_W57G3*.py, graphs read with colsim): with no layer
 * local (`regionRef = layers[i].m_regions;` and `&layers[i]` in the call) the call's address is
 * hoisted out of the region loop and matched with the outer loop's, a coalesced copy that is a
 * neighbour of every value: node 29, layer 30, the other fifteen 31 (52 rows, 77 instructions).
 * One more coalesced copy live in the region loop's body (a neighbour of all 17, or of all but
 * one value other than node, regions and layers) with the declarations region, table, node,
 * layers, regions, first, layerCount, i, regionCount, j (first declared numbered highest) gives
 * retail's colours exactly in colsim.simulate. No source found adds it at 77 instructions: a copy
 * between two locals keeps its mr (78) or is folded inside its block (an item local copied into
 * a voice local), a parameter copied into a local coalesces only where the parameter dies (only
 * values live before the copy gain), a parameter kept live beside its copy takes an 18th
 * register, and the table as a u8 * local, inline wrappers for the voice start, the layer or
 * region array written out at one use, item spellings, unsigned or s32 counts, counts as loop
 * conditions and six optimizer pragmas off add nothing or lose the hoisted copy.
 * Wave 58 (agent G3, probes/Game_gcaxSndVoice_W58G3.py, graphs read with colsim): the list step
 * through a static inline (NextNode, fn_8043C10C's body; gone in wave 59) keeps its result as one
 * more coalesced copy of the call's result, live in the region loop's body. With wave 57's
 * no-layer shape and declaration order that leaves 5 rows (77 instructions in retail's order;
 * node and regions take each other's registers). colsim: node needs one more neighbour (60
 * declaration orders then give retail's colours); no spelling of the inline found gives it (a
 * local or a written parameter in the inline: 42 or 43 rows; a null guard adds a branch), nor
 * fn_8043C10C itself declared inline (the same graph, and it is then not emitted).
 * Wave 59 (agent G3, probes/Game_gcaxSndVoice_W59G3*.py, graphs read with tools/alloctrace.py):
 * matches with the list call written directly and node set through SameNode (above). A dead
 * assignment adds no neighbour (dead definitions go before the graph is built), and a stuck-phase
 * model of the 17 saved values (all neighbours of each other) needs node at exactly one
 * neighbour more (30) on this shape. SameNode's result is a copy kept beside
 * next: node is defined from that copy while next stays live for the item test, so next becomes
 * node's neighbour (node 30) and nothing else gains. Wave 58's list-step inline (NextNode, a kept
 * copy of the call's result) with SameNode gives node 30 but every other value 33 (34 rows); the
 * same fork as `node = (next = ..., next)` stores next on the stack (78 instructions) and as
 * `next != NULL ? next : NULL` adds a branch (81-82). SameNode is a steering form, not the
 * original's code: it stands for whatever gave retail node's separate definition.
 * The loops are while loops: a for loop costs one @N number more, and with while the unit's
 * first constant is retail's @689 (two for loops: @691; before this wave @688). */
#pragma opt_propagation off
void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, int data) {
    GcaxRegion *region;
    GcaxProgramBank *table;
    GcaxListNode *node;
    GcaxLayer *layers;
    GcaxRegion *regions;
    u8 *first;
    int layerCount;
    int i;
    int regionCount;
    int j;
    GcaxTableRef *programs;
    GcaxListNode *next;
    GcaxTableRef regionRef;
    GcaxTableRef layerRef;
    node = NULL;
    table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;
    if (table != NULL && GCAX_REF_COUNT(table->m_programs) > program) {
        programs = (GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs));
        layerRef = programs[program];
        first = (u8 *)table + GCAX_REF_OFFSET(table->m_first);
        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));
        layerCount = GCAX_REF_COUNT(layerRef);
        i = 0;
        while (i < layerCount) {
            regionRef = layers[i].m_regions;
            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));
            regionCount = GCAX_REF_COUNT(regionRef);
            j = 0;
            while (j < regionCount) {
                region = &regions[j];
                if (region->m_keyLow <= key && key <= region->m_keyHigh) {
                    next = fn_8043B3DC(list, node);
                    node = SameNode(next);
                    if (next != NULL && next->m_item != NULL) {
                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item, &layers[i], table, region, key,
                                    first, data);
                    }
                }
                j++;
            }
            i++;
        }
    }
}
#pragma opt_propagation reset

/* Wave 51 (agent M8, probes/Game_gcaxSndVoice_W51M8.py): matches. The four levers, in the order
 * found: the product written as `scaled = volume * velocity; scaled *= 0x100 - x;` (one
 * expression is reordered by the front end, sub * prod), the volume block on one variable, the
 * mix index started from the float conversion and the shifted bits added with `+=`, the span
 * gains multiplied as table * gain (the gain written out, not in a local), and the AX mix values
 * assigned from the float without an (int) cast: the int to u16 conversion leaves a dead clrlwi
 * that the allocator deletes, which makes the block scheduled a second time and puts each lwz
 * between the two stfd (see 'The instruction scheduler (wave 49)'). */
/* Works out a voice's AX mix (main, aux A, aux B / surround) from the channel's volume,
 * expression and pan, the voice's velocity and envelope, and the player's volume. */
void fn_8043C2A4(GcaxVoice *voice, GcaxPlayer *player) {
    int channel;
    u32 product;
    int volume;
    int scaled;
    int index;
    int steps;
    float decibels;
    float gain;
    int pan;
    float right;
    float left;
    int rightStep;
    float sendScale;
    float sendDecibels;
    float send;
    float sendLeft;
    float sendRight;
    float auxLeft;
    float auxRight;
    if ((player->m_flags & 0x80000000) == 0) {
        return;
    }
    channel = voice->m_group->m_channel;
    voice->m_mix.vL = 0;
    voice->m_mix.vR = 0;
    voice->m_mix.vAuxAL = 0;
    voice->m_mix.vAuxAR = 0;
    voice->m_mix.vAuxBL = 0;
    voice->m_mix.vAuxBR = 0;
    voice->m_mix.vAuxBS = 0;
    voice->m_mix.vS = 0;
    voice->m_mix.vAuxAS = 0;
    voice->m_mix.vDeltaL = 0;
    voice->m_mix.vDeltaR = 0;
    voice->m_mix.vDeltaAuxAL = 0;
    voice->m_mix.vDeltaAuxAR = 0;
    voice->m_mix.vDeltaAuxBL = 0;
    voice->m_mix.vDeltaAuxBR = 0;
    voice->m_mix.vDeltaAuxBS = 0;
    voice->m_mix.vDeltaS = 0;
    voice->m_mix.vDeltaAuxAS = 0;

    product = (player->m_channels[channel].m_volume + 1) *
              (player->m_channels[channel].m_expression + 1);
    volume = product - 1;
    volume /= 128;
    if (volume < 0) {
        volume = 0;
    }
    if (volume > 0x7F) {
        volume = 0x7F;
    }
    volume += 1;
    scaled = volume * voice->m_velocity;
    scaled *= 0x100 - voice->field_0x28;
    index = (int)(255.0f * player->m_volume);
    index += ((scaled - 1) >> 14) & 0xFF;
    if (index < 0) {
        index = 0;
    }
    if (index > 0xFF) {
        index = 0xFF;
    }
    steps = lbl_8056D098[index] - 3;
    if (steps > 0xFF) {
        steps = 0xFF;
    }

    decibels = 0.0f;
    GCAX_ADD_LEVEL_DECIBELS(decibels, voice->field_0x20);
    decibels += lbl_805F1404->m_masterDecibels;
    if (steps & 0x01) {
        decibels += -0.375f;
    }
    if (steps & 0x02) {
        decibels += -0.75f;
    }
    if (steps & 0x04) {
        decibels += -1.5f;
    }
    if (steps & 0x08) {
        decibels += -3.0f;
    }
    if (steps & 0x10) {
        decibels += -6.0f;
    }
    if (steps & 0x20) {
        decibels += -12.0f;
    }
    if (steps & 0x40) {
        decibels += -24.0f;
    }
    if (steps & 0x80) {
        decibels += -48.0f;
    }
    decibels += voice->m_decibels;
    gain = fn_8043B3A0(decibels);

    pan = voice->m_pan + player->m_channels[channel].m_pan - 0x40;
    if (pan < 0) {
        pan = 0;
    }
    if (pan > 0x7F) {
        pan = 0x7F;
    }
    pan = lbl_8056D1B8[pan];
    rightStep = pan ^ 0x10;
    left = lbl_8056D278[pan];
    right = lbl_8056D278[rightStep];
    if (lbl_805F1404->m_mono != 0) {
        float both = 0.707f * (left + right);
        if (both > 1.0f) {
            both = 1.0f;
        }
        right = both;
        left = both;
    }
    voice->m_panLeft = left;
    left *= gain;
    voice->m_panRight = right;
    right *= gain;
    player->m_channels[channel].m_gainLeft = left;
    player->m_channels[channel].m_gainRight = right;

    if (lbl_805F1404->m_surround == 0) {
        voice->m_mix.vL = (32768.0f * (voice->field_0x10 * player->m_channels[channel].m_gainLeft));
        voice->m_mix.vR = (32768.0f * (voice->field_0x10 * player->m_channels[channel].m_gainRight));
        voice->m_mix.vAuxBL = 0;
        voice->m_mix.vAuxBR = 0;
    } else {
        float mainLeft;
        float mainRight;
        int span = player->m_channels[channel].field_0x24;
        if ((float)span < 0.0f) {
            mainLeft = voice->field_0x10 * player->m_channels[channel].m_gainLeft;
            mainRight = voice->field_0x10 * player->m_channels[channel].m_gainRight;
        } else {
            mainLeft = lbl_8056D4F8[0x7F - span] * (voice->field_0x10 * gain);
            mainRight = lbl_8056D4F8[span] * (voice->field_0x10 * gain);
        }
        if (player->m_channels[channel].m_depth <= 0x40) {
            voice->m_mix.vL = (32768.0f * mainLeft);
            voice->m_mix.vR = (32768.0f * mainRight);
            voice->m_mix.vAuxBL = 0;
            voice->m_mix.vAuxBR = 0;
        } else {
            voice->m_mix.vL = 0;
            voice->m_mix.vR = 0;
            voice->m_mix.vAuxBL = (32768.0f * mainLeft);
            voice->m_mix.vAuxBR = (32768.0f * mainRight);
        }
    }

    sendScale = -2.0f;
    if (voice->field_0xDC == 0) {
        sendScale = 1.0f;
    }
    sendDecibels = 0.0f;
    GCAX_ADD_LEVEL_DECIBELS(sendDecibels, voice->field_0xE0);
    send = sendScale * fn_8043B3A0(sendDecibels) + player->field_0x3C;
    if (send < 0.0f) {
        send = 0.0f;
    }
    if (send > 1.0f) {
        send = 1.0f;
    }
    sendLeft = left * send;
    sendRight = right * send;
    auxLeft = 32768.0f * sendLeft;
    auxRight = 32768.0f * sendRight;
    voice->m_mix.vAuxAL = auxLeft;
    voice->m_mix.vAuxAR = auxRight;
    if (lbl_805F1404->m_surround == 0) {
        voice->m_mix.vAuxAL = (32768.0f * sendLeft);
        voice->m_mix.vAuxAR = (32768.0f * sendRight);
        voice->m_mix.vAuxAS = 0;
        voice->m_mix.vAuxBS = 0;
    } else {
        float front = (127.0f - (float)player->m_channels[channel].m_depth) / 127.0f;
        float frontLeft = 32768.0f * (front * sendLeft);
        float frontRight = 32768.0f * (front * sendRight);
        voice->m_mix.vAuxAL = frontLeft;
        voice->m_mix.vAuxAR = frontRight;
        /* Retail stores both to vAuxAS. */
        voice->m_mix.vAuxAS = (32768.0f * (front * sendLeft));
        voice->m_mix.vAuxAS = (32768.0f * (front * sendRight));
    }
    fn_803863A4(voice->m_axVoice, &voice->m_mix);
}

/* Sets a voice's sample rate ratio for a pitch bend: the bend times the voice's bend range gives
 * 1/8192 semitones, applied as octaves, semitones, 1/8 semitones and 1/128 semitones. */
void fn_8043C170(GcaxVoice *voice, int bend, float scale) {
    int pitch;
    float ratio;
    int magnitude;
    int negative;
    int semitones;
    int fraction;
    float rate;
    if (bend >= 0) {
        pitch = bend * voice->m_bendRangeUp;
    } else {
        pitch = bend * voice->m_bendRangeDown;
    }
    ratio = 1.0f;
    magnitude = pitch;
    negative = 0;
    if (pitch < 0) {
        negative = 1;
        magnitude = -pitch;
    }
    semitones = magnitude / 0x2000;
    fraction = ((magnitude % 0x2000) << 7) / 0x2000;
    while (semitones >= 12) {
        ratio *= 2.0;
        semitones -= 12;
    }
    while (semitones > 0) {
        ratio *= 1.0594630943592953;
        semitones--;
    }
    while (fraction > 16) {
        ratio *= 1.007246412223704;
        fraction -= 16;
    }
    while (fraction > 0) {
        ratio *= 1.0004513695322617;
        fraction--;
    }
    if (negative) {
        ratio = 1.0f / ratio;
    }
    rate = ratio * voice->m_baseRatio;
    rate /= 65536.0f;
    rate *= scale;
    fn_80386844(voice->m_axVoice, rate);
}

GcaxListNode *fn_8043C12C(GcaxListNode **list, void *item) {
    GcaxListNode *node = (GcaxListNode *)fn_8043B560(sizeof(GcaxListNode), list, NULL);
    if (node != NULL) {
        node->m_item = item;
    }
    return node;
}

GcaxListNode *fn_8043C10C(GcaxListNode **list, GcaxListNode *node) {
    return fn_8043B3DC(list, node);
}

/* List callback: silences the node's voice and marks it free. */
void fn_8043C084(GcaxListNode *node) {
    GcaxVoice *voice;
    if (node == NULL) {
        return;
    }
    voice = (GcaxVoice *)node->m_item;
    if (voice == NULL) {
        return;
    }
    voice->field_0x104 = 0;
    if (voice->m_axVoice != NULL) {
        fn_80386348(voice->m_axVoice, 0);
        fn_8038A338(voice->m_axVoice);
    }
    voice->m_flags &= 0x7FFFFFFF;
    voice->m_flags &= 0xFFFFFFFE;
    voice->m_flags &= 0xFFFFFFFD;
    voice->field_0x8 = 0;
}

void fn_8043C05C(GcaxListNode **list) {
    fn_8043B44C(list, (void (*)(void *))fn_8043C084);
}

static inline void fn_8034F01C(GcaxVoice *voice, float level) {
    voice->m_level = level;
    voice->m_decibels = -(96.0f - 96.0f * voice->m_level);
}

/* Steps a voice's volume envelope: attack, decay to the sustain level, sustain, release. */
void fn_8043BE6C(GcaxVoice *voice) {
    if (voice->m_flags & 1) {
        return;
    }
    switch (voice->m_state) {
    case 0:
        fn_8034F01C(voice, voice->m_level + voice->m_attackRate);
        if (voice->m_level >= 1.0f) {
            fn_8034F01C(voice, 1.0f);
            voice->m_state++;
        }
        break;
    case 1:
        if (voice->m_decibels <= voice->m_sustainDecibels) {
            voice->m_state++;
        } else {
            fn_8034F01C(voice, voice->m_level - voice->m_decayRate);
            if (voice->m_level <= 0.0f) {
                fn_8034F01C(voice, 0.0f);
            }
            if (voice->m_decibels <= voice->m_sustainDecibels) {
                voice->m_state++;
            } else {
                break;
            }
        }
    case 2:
        voice->m_state++;
    case 3:
        fn_8034F01C(voice, voice->m_level - voice->m_sustainRate);
        if (voice->m_level <= 0.0f) {
            fn_8034F01C(voice, 0.0f);
        }
        break;
    case 4:
        voice->m_state++;
    case 5:
        fn_8034F01C(voice, voice->m_level - voice->m_releaseRate);
        if (voice->m_level <= 0.0f) {
            fn_8034F01C(voice, 0.0f);
        }
        break;
    }
    voice->m_time += 5.0f;
}

/* Pauses a playing voice. */
void fn_8043BE04(GcaxVoice *voice) {
    u32 flags;
    if (voice == NULL) {
        return;
    }
    if (voice->m_axVoice == NULL) {
        return;
    }
    flags = voice->m_flags;
    if ((flags & 0x80000000) != 0 && (flags & 0x40000000) == 0) {
        voice->m_flags = flags | 1;
        fn_80386348(voice->m_axVoice, 0);
        fn_8038A338(voice->m_axVoice);
    }
}

/* Restarts a paused voice with the parameters it was started with. */
void fn_8043BD80(GcaxVoice *voice) {
    if (voice == NULL) {
        return;
    }
    if (voice->m_axVoice == NULL) {
        return;
    }
    if ((voice->m_flags & 0x80000000) != 0 && (voice->m_flags & 1) != 0) {
        if ((voice->m_flags & 0x40000000) == 0) {
            fn_8043CA7C(voice->field_0xE4, voice, (GcaxLayer *)voice->field_0xE8,
                        (GcaxProgramBank *)voice->field_0xEC, (GcaxRegion *)voice->field_0xF0,
                        voice->field_0xF4, (u8 *)voice->field_0xF8, voice->field_0xFC);
        }
        voice->m_flags &= 0xFFFFFFFE;
    }
}

static inline int CountGroupVoices(GcaxGroup *group) {
    int count = 0;
    if (group != NULL) {
        GcaxListNode *node = NULL;
        while ((node = fn_8043B3DC(&group->m_voices, node)) != NULL) {
            if (node->m_item != NULL) {
                count++;
            }
        }
    }
    return count;
}

/* Frees the first group in use, from the rotating start index on, whose priority is not above
 * the given one. */
GcaxGroup *fn_8043BCDC(int priority) {
    int i;
    for (i = 0; i < 64; i++) {
        int index = (lbl_805F1404->m_nextGroup + i) % 64;
        if (lbl_805F1404->m_groups[index].m_used != 0 &&
            lbl_805F1404->m_groups[index].m_priority <= priority) {
            fn_8043BB54(&lbl_805F1404->m_groups[index]);
            lbl_805F1404->m_nextGroup = index + 1;
            return &lbl_805F1404->m_groups[index];
        }
    }
    return NULL;
}

/* The same, until the freed groups held at least `count` voices. */
GcaxGroup *fn_8043BBC8(int priority, int count) {
    int i;
    GcaxGroup *result = NULL;
    int remaining;
    if (count <= 0) {
        return fn_8043BCDC(priority);
    }
    remaining = count;
    while (remaining > 0) {
        for (i = 0; i < 64; i++) {
            int index = (lbl_805F1404->m_nextGroup + i) % 64;
            if (lbl_805F1404->m_groups[index].m_used != 0 &&
                lbl_805F1404->m_groups[index].m_priority <= priority) {
                remaining -= CountGroupVoices(&lbl_805F1404->m_groups[index]);
                fn_8043BB54(&lbl_805F1404->m_groups[index]);
                lbl_805F1404->m_nextGroup = index + 1;
                result = &lbl_805F1404->m_groups[index];
                break;
            }
        }
        if (remaining == count) {
            break;
        }
    }
    return result;
}

void fn_8043BB54(GcaxGroup *group) {
    GcaxListNode **list;
    GcaxListNode *found;
    if (group == NULL) {
        return;
    }
    list = &group->m_owner->m_groups;
    if (*list == NULL) {
        return;
    }
    lbl_805F1404->m_currentGroup = group;
    found = fn_8043B3F4(list, fn_8043B810);
    if (found != NULL) {
        fn_8043B4B0(found, list, fn_8043B89C);
    }
}

int fn_8043BB18(void) {
    int count = 0;
    if (lbl_805F1404 != NULL) {
        int i;
        for (i = 0; i < 64; i++) {
            if (lbl_805F1404->m_groups[i].m_used != 0) {
                count++;
            }
        }
    }
    return count;
}

static inline GcaxGroup *FindFreeGroup(GcaxGlobals *globals) {
    int index;
    int i;
    for (i = 0; i < 64; i++) {
        index = (globals->m_nextGroup + i) % 64;
        if (globals->m_groups[index].m_used == 0) {
            globals->m_nextGroup = index + 1;
            return &lbl_805F1404->m_groups[index];
        }
    }
    return NULL;
}

/* Starts a note: takes a group (a free one, or one stolen by priority), gives it one voice per
 * region of the channel's program that covers the key, and starts them. */
GcaxGroup *fn_8043B954(GcaxPlayer *owner, int channel, int key, int velocity, int priority) {
    GcaxGroup *group = NULL;
    int count;
    int bank;
    u32 program;
    int active;
    GcaxGlobals *globals;
    int missing;
    int i;
    program = owner->m_channels[channel].m_program;
    bank = owner->m_channels[channel].m_bank;
    count = fn_8043C9D0(bank, program, key);
    if (count <= 0) {
        return NULL;
    }
    active = fn_8043D49C();
    globals = lbl_805F1404;
    missing = count - (globals->m_voiceLimit - active);
    if (missing < 0) {
        missing = 0;
    }
    if (missing != 0) {
        group = fn_8043BBC8(priority, missing);
        if (group == NULL) {
            return NULL;
        }
    } else {
        group = FindFreeGroup(globals);
        if (group == NULL) {
            group = fn_8043BCDC(priority);
            if (group == NULL) {
                return NULL;
            }
        }
    }
    group->m_owner = owner;
    group->m_key = key;
    group->m_channel = channel;
    group->m_velocity = velocity;
    group->m_priority = priority;
    group->m_voiceCount = count;
    group->m_used = 1;
    group->m_voices = NULL;
    for (i = 0; i < count; i++) {
        GcaxVoice *voice = fn_8043D4D8(group, 5, 0);
        if (voice == NULL) {
            fn_8043BB54(group);
            return NULL;
        }
        if (fn_8043C12C(&group->m_voices, voice) == NULL) {
            fn_8043BB54(group);
            return NULL;
        }
    }
    fn_8043C89C(&group->m_voices, bank, program, key, velocity);
    return group;
}
