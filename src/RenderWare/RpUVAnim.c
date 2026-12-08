/* RenderWare: RpUVAnim (plugin 0x135), the plugin itself: the engine open and close callbacks
 * (free list, the UV animation dictionary schema and the two keyframe schemes), RpUVAnimPluginAttach
 * (fn_80453A78), the material extension's constructor, destructor, copy and stream callbacks,
 * the UV animation objects (create, destroy, add-ref, name, keyframe lists), and the material API
 * (apply update, set current time, add time, exists).
 *
 * 0x80453980-0x80454AA4 (.rodata 0x8051BD40-0x8051BD68, .data 0x8056D748-0x8056D7E0,
 * .sdata 0x805EDD88-0x805EDDA0, .sbss 0x805F1498-0x805F14A0, .sdata2 0x805FB0F8-0x805FB108,
 * .sbss2 0x805FB558-0x805FB560). RpUVAnimParam.c comes before it (see RpUVAnimKeyFrame.c for the
 * literal pools that separate the three UV animation files); RpWorldStream.c follows. The .data
 * holds the dictionary schema and both keyframe schemes, so the keyframe files reference them here;
 * fn_8045462C reaches this file's .rodata through its pool base, which is how its start at
 * 0x8051BD40 shows. The schema's name is a writable string in .sdata, as in RenderWare's other
 * files with strings (-str noreadonly).
 *
 * Built as C with cflags_rw_c plus -str noreadonly (configure.py).
 * fn_80453FB0 (the material stream read) matches with its name lookup and the stand-in animation
 * as inline helpers (the stand-in is inlined twice; its `{0}` node map is the .sbss2 initializer)
 * and the identity matrix written as chained assignments.
 * fn_80454294 and fn_804549DC test the eight interpolators in an unrolled loop whose copies step
 * the pointer (lwz 12(p); addi p,p,4); GC 1.3.2-2.7 fold every step into the offset at
 * optimization level 2 and above, unrolled by hand or by `#pragma opt_unroll_loops`
 * (probes/RenderWare_RpUVAnim_W41b.py), and none of the optimizer pragmas stops that (wave 42: a
 * plain counted loop compiled with GC 1.0-1.2.5n gives exactly retail's copies, while 1.2.5n's
 * prologues miss every other function of the file; probes/RenderWare_RpUVAnim_W42.py). Wave 44:
 * both match written out as eight copies between `#pragma optimization_level 1` and `pop`, where
 * GC/2.7 keeps each step (and still swaps it behind the next load); the last copy's step is dead
 * and has to be written, and the size's first sum is written folded, since level 1 does not fold
 * it (probes/RenderWare_RpUVAnim_W44*.py). The size function's draft tested nine slots; retail
 * tests eight.
 * Floor: fn_80453E24 (the stream write) has the same loop unrolled by four under a count of two
 * (mtctr 2), each copy stepping the counter and the pointer. GC/2.7 unrolls the plain loop the
 * same way but folds the pointer's steps (6 rows); at level 1 it does not unroll and the rest of
 * the function changes, and a hand-written count of two folds everything at level 4 (W44c.py).
 * A compiler-version difference; the unit stays NonMatching for this one function.
 * Wave 47 (probes/RenderWare_RpUVAnim_W47.py): the four copies written by hand under a count of
 * two, and the plain loop with the pointer as a second induction variable, at levels 2-4 with every
 * optimizer pragma alone and in pairs: level 2 already folds the steps; nothing below 16 rows.
 * Wave 52 (probes/RenderWare_RpUVAnim_W52R1.py): walked pointers (`tc = p++`, `p[2]; p++`, a
 * const pointer) and the loop in an inline with its own counter: still folded (19 rows).
 * Wave 57 (probes/RenderWare_RpUVAnim_W57R1.py): wave 56's lever, the function alone under
 * `#pragma optimization_level 1` (which keeps fn_80454294's steps), with the four copies by hand
 * under a count of two (counting up or down), the plain loop and the committed one, each alone and
 * with every loop and optimizer pragma turned back on: level 1 keeps the `lwz 12(p); addi p,p,4`
 * steps but never makes the mtctr/bdnz count, does not hoist the `li r3,1` of the mask bit and
 * indexes the second loop instead of walking it (best 46 rows, 109 instructions for retail's 99;
 * the committed form is 6 rows). The blocker stands.
 * Wave 58 (probes/RenderWare_RpUVAnim_W58R1.py; GC/2.7's IR read at its optimizer passes): the
 * four copies come from the ppc counter-loop unroller in the global optimizer's loop
 * transformations (ppc_unroll_instructions_limit changes the factor, the opt_unroll_* pragmas
 * nothing), and whenever a loop was transformed the optimizer runs copy and add propagation again;
 * that add propagation folds the steps. A step survives only when one of its uses cannot be
 * folded, and every such use found costs instructions: a copy of the walker per iteration under
 * opt_propagation off, or the step through an inline function (each copy keeps an `mr`, 25 rows),
 * or the step on both paths of the if (the step twice and a branch, 27 rows). GC 1.3 to 2.7 all give
 * the same 6 rows; retail looks like a compiler that does not propagate again after unrolling.
 * fn_80453C04 and fn_8045462C match (wave 42).
 */
#include <dolphin/types.h>
#include "Game/rw/r2.h"

/* Keyframe callbacks of RpUVAnimKeyFrame.c and RpUVAnimParam.c. */
void fn_804530CC(void);
void fn_804531B0(void);
void fn_804532A4(void);
void fn_804532E4(void);
void fn_80453350(void);
void fn_804533E0(void);
void fn_8045345C(void);
void fn_80453500(void);
void fn_804535C8(void);
void fn_804536B4(void);
void fn_80453770(void);
void fn_80453818(void);
void fn_8045381C(void);
void fn_80453018(u32 *, u32 *, u32 *, u32 *, f32);

/* RtDict's own stream callbacks for UV animations. */
void fn_80477978(void);
void fn_804775CC(void);
void fn_80477860(void);

u32 *fn_80454618(u32 *object);
u32 fn_8045459C(u32 *object);
u32 fn_804548E4(u32 *object);

static R2ModuleInfo uvAnimModule = {0, 0};
static s32 uvAnimFreeListBlockSize = 128;
static s32 uvAnimFreeListPreallocBlocks = 1;

static u32 uvAnimMaterialOffset;
static void *uvAnimFreeList;

/* The UV animation dictionary schema (the game's resource loaders use it too). */
R2DictSchema lbl_8056D748 = {
    "UVAnim", 0x2B, 0x1B, 0x36000, NULL, NULL,
    (void *)fn_80454618, (void *)fn_8045459C, (void *)fn_804548E4,
    (void *)fn_80477978, (void *)fn_804775CC, NULL, (void *)fn_80477860,
};

/* The linear (matrix) keyframe scheme, 0x1C0. */
R2AnimInterpInfo lbl_8056D77C = {
    0x1C0, 0x20, 0x20,
    (void *)fn_804532E4, (void *)fn_804533E0, (void *)fn_80453350, (void *)fn_80453500,
    (void *)fn_8045345C, (void *)fn_804530CC, (void *)fn_804531B0, (void *)fn_804532A4, 0x44,
};

/* The parameterised keyframe scheme, 0x1C1. */
R2AnimInterpInfo lbl_8056D7AC = {
    0x1C1, 0x20, 0x20,
    (void *)fn_804535C8, (void *)fn_80453770, (void *)fn_804536B4, (void *)fn_8045381C,
    (void *)fn_80453818, (void *)fn_804530CC, (void *)fn_804531B0, (void *)fn_804532A4, 0x44,
};

/* The half-texel offsets the parameterised scheme rotates about (RpUVAnimParam.c uses them too). */
const float lbl_8051BD40[3] = {-0.5f, -0.5f, 0.0f};
const float lbl_8051BD4C[3] = {0.5f, 0.5f, 0.0f};

void *fn_8047FC04(u32, s32, u32, s32, void *, u32);
void fn_80479040(void *);
void fn_80477344(void *);
u32 fn_8047909C(u32 *);
void fn_8047FCDC(void *);
s32 fn_80485D78(u32, u32, void *, void *);
s32 fn_8045B2CC(u32, u32, void *, void *, void *);
s32 fn_8045B30C(u32, void *, void *, void *);
void fn_8047F958(void *);
void *fn_8047F994(void);
u32 fn_80477A8C(u32);
u32 fn_804779A8(u32 *);
u32 fn_804779DC(u32, u32);
void fn_80477BF0(u32 *, u32 *);
s32 fn_80477AB8(u32 *, u32 *);
void *fn_8047CEF0(void *, u32, u32, u32, u32);
s32 fn_8047CF50(void *, u32, u32 *, u32 *);
u32 fn_8047D868(void *, void *, u32);
u32 fn_8047D458(void *, void *, u32);
u32 fn_80480D4C(void *, void *, u32);
u32 fn_80480ED0(void *, void *, u32);
u32 fn_804790C4(u32 *);
u32 *fn_804790D4(u32, u32 *);
void fn_8047759C(u32 *);
u32 *fn_80477468(u32, u32, u32, f32);
void fn_803ACABC(u32 *, u32 *, u32);
void fn_8047EBA0(u32 *);
void fn_8047F59C(u32 *, u32 *, u32);
void fn_8047EFC8(u32 *, u32 *, u32, f32);
void fn_8047F72C(u32 *, u32 *, u32);
u32 *fn_804A2BE0(u32 *, u32 *, u32 *);
void fn_804782E8(u32 *, f32);
void fn_80477ED4(u32 *, f32);

void *fn_80453FB0(void *stream, s32 length, void *object);
void *fn_80453E24(void *stream, u32 length, u8 *object);
u32 fn_80454294(u32 *object);
u32 *fn_80453B64(u32 *object);
u32 *fn_80453C04(u32 *dest, u32 *source);
void *fn_80453B24(u8 *object);
u32 *fn_80453D08(u32 *object);
u32 *fn_80453980(u32 *object);
u32 *fn_80453A14(u32 *object);
u32 *fn_80454374(void *stream);
u32 *fn_8045449C(u32 *source, u32 count, u32 config, f32 duration, u32 *dest, s32 mode);
s32 fn_804549DC(u32 *object);



/* Chunk 0x135 constructor: build the class record, then the static sub-objects. */
u32 *fn_80453980(u32 *object)
{
    uvAnimFreeList = fn_8047FC04(0x44, uvAnimFreeListBlockSize, 4, uvAnimFreeListPreallocBlocks,
                                 uvAnimFreeList, 0x40135);
    if (uvAnimFreeList == NULL) {
        object = NULL;
    }
    fn_80479040(&lbl_8056D748);
    fn_80477344(&lbl_8056D77C);
    fn_80477344(&lbl_8056D7AC);
    uvAnimModule.numInstances++;
    return object;
}

/* Chunk 0x135 destructor. */
u32 *fn_80453A14(u32 *object)
{
    uvAnimModule.numInstances--;
    fn_8047909C((u32 *)&lbl_8056D748);
    if (uvAnimFreeList != NULL) {
        fn_8047FCDC(uvAnimFreeList);
        uvAnimFreeList = NULL;
    }
    return object;
}

/* Install the chunk 0x135 plugin: an 0x28 byte payload with four callbacks, plus
   the stream trio whose read and size halves live in the next unit. */
u32 fn_80453A78(void)
{
    if (fn_80485D78(0, 0x135, fn_80453980, fn_80453A14) < 0) {
        return 0;
    }
    uvAnimMaterialOffset = fn_8045B2CC(0x28, 0x135, fn_80453B24, fn_80453B64, fn_80453C04);
    { s32 streamResult = fn_8045B30C(0x135, fn_80453FB0, fn_80453E24, fn_80454294);
    s32 result = 0;
    if (streamResult >= 0) {
        if ((s32)uvAnimMaterialOffset >= 0) {
            result = 1;
        }
    }
    return result;
 }}


void *fn_80453B24(u8 *object) {
    memset(object + uvAnimMaterialOffset, 0, 0x28);
    return object;
}

/* Chunk 0x135 destructor callback: the two frames, then release the nodes. Retail
   never clears the eight node slots here. */
u32 *fn_80453B64(u32 *object)
{
    u32 *data = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    { u32 i; for (i = 0; i < 2; i++) {
        if (data[i] != 0) {
            fn_8047F958((void *)data[i]);
        }
        data[i] = 0;
    } }
    { u32 node;
    { u32 j; for (j = 0; j < 8; j++) {
        node = data[2 + j];
        if (node != 0) {
            fn_8045459C((u32 *)*(u32 *)node);
            fn_80477A8C(node);
        }
    } }
    return object;
 }}

/* Chunk 0x135 copy: every node of the source gets a fresh list holding the same
   element count; on failure the copies made so far are released again. */
u32 *fn_80453C04(u32 *dest, u32 *source)
{
    u32 *sourceData = (u32 *)((u8 *)source + uvAnimMaterialOffset);
    u32 *destData = (u32 *)((u8 *)dest + uvAnimMaterialOffset);
    u32 slot;
    s32 ok = 1;

    for (slot = 0; slot < 8; slot++) {
        u32 *node = (u32 *)sourceData[2 + slot];
        if (node != NULL) {
            u32 *anim = (u32 *)*node;
            destData[2 + slot] = fn_804779DC(fn_804779A8(anim), *(u32 *)(*anim + 4));
            if (destData[2 + slot] != 0) {
                fn_80477BF0((u32 *)destData[2 + slot], node);
                fn_80454618(anim);
            } else {
                ok = 0;
                break;
            }
        } else {
            destData[2 + slot] = 0;
        }
    }
    if (!ok) {
        u32 i;
        for (i = 0; i < slot; i++) {
            if (destData[2 + i] != 0) {
                fn_8045459C((u32 *)*(u32 *)destData[2 + i]);
                fn_80477A8C(destData[2 + i]);
            }
        }
        return NULL;
    }
    return dest;
}


/* Create or drop the frame for each of the two slots by looking for a node whose
   element list names that slot. The argument is the payload block itself. */
u32 *fn_80453D08(u32 *object)
{
    { u32 slot; for (slot = 0; slot < 2; slot++) {
        u32 index = 0;
        u32 element = 0;
        s32 found = 0;
        while (index < 8) {
            u32 node = object[2 + index];
            if (node != 0) {
                u32 list = *(u32 *)node;
                u32 *elements = *(u32 **)((u8 *)list + 0x14);
                if (slot == *(u32 *)((u8 *)elements + 0x20 + 4 * element)) {
                    found = 1;
                    break;
                }
                element++;
                if (element >= *(u32 *)((u8 *)node + 0x2C)) {
                    element = 0;
                    index++;
                }
            } else {
                index++;
            }
        }
        if (found && object[slot] == 0) {
            object[slot] = (u32)fn_8047F994();
            if (object[slot] == 0) {
                return 0;
            }
        } else if (!found && object[slot] != 0) {
            fn_8047F958((void *)object[slot]);
            object[slot] = 0;
        }
    } }
    return object;
}

/* Chunk 0x135 stream write: a presence mask for the eight node slots, then every
   node's 0x20 byte chunk. The length handed to the header call is not used. */
void *fn_80453E24(void *stream, u32 length, u8 *object)
{
    u32 *slots = (u32 *)(object + uvAnimMaterialOffset);
    u32 mask = 0;
    u32 size = 4;
    u32 i;

    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            mask |= 1 << i;
            size += 0x20;
        }
    }
    if (fn_8047CEF0(stream, 1, size, 0x37002, 0x37) == 0) {
        return 0;
    }
    if (fn_8047D458(stream, &mask, 4) == 0) {
        return 0;
    }
    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            u32 *name = (u32 *)fn_804548E4((u32 *)*(u32 *)slots[2 + i]);
            fn_80480ED0(stream, name, 0x20);
        }
    }
    return stream;
}



/* A stand-in for an animation the dictionary does not hold: one node, two identity keyframes a
 * second apart (inlined twice below). */
static inline u32 *UVAnimCreateDefault(u32 *name) {
    u32 nodeToUVChannelMap[1] = {0};
    u32 *anim;
    R2Matrix matrix;
    u8 *first;
    u8 *second;

    anim = fn_8045449C(name, 1, 2, 1.0f, nodeToUVChannelMap, 0);
    if (anim == NULL) {
        return NULL;
    }
    first = (u8 *)anim[4];
    second = first + ((u32 *)anim[0])[2];
    matrix.right.x = matrix.up.y = matrix.at.z = 1.0f;
    matrix.right.y = matrix.right.z = matrix.up.x = 0.0f;
    matrix.up.z = matrix.at.x = matrix.at.y = 0.0f;
    matrix.pos.x = matrix.pos.y = matrix.pos.z = 0.0f;
    matrix.flags |= 0x00020003;
    fn_80453018(anim, (u32 *)first, NULL, (u32 *)&matrix, 0.0f);
    fn_80453018(anim, (u32 *)second, (u32 *)first, (u32 *)&matrix, 1.0f);
    return anim;
}

/* Reads an animation name and finds the animation in the current dictionary. */
static inline void *UVAnimStreamReadName(void *stream, u32 **animOut) {
    char name[32];
    u32 dict;
    u32 *anim;

    if (fn_80480D4C(stream, name, 32) == 0) {
        return NULL;
    }
    dict = fn_804790C4((u32 *)&lbl_8056D748);
    if (dict != 0) {
        *animOut = fn_804790D4(dict, (u32 *)name);
        if (*animOut != NULL) {
            fn_80454618(*animOut);
        } else {
            *animOut = UVAnimCreateDefault((u32 *)name);
        }
    } else {
        *animOut = UVAnimCreateDefault((u32 *)name);
    }
    if (*animOut == NULL) {
        return NULL;
    }
    return stream;
}

/* Material stream read callback: the mask of the eight animation slots, then each animation's
 * name; every named animation gets an interpolator. */
void *fn_80453FB0(void *stream, s32 length, void *object) {
    u32 *slot;
    u32 *slots;
    u32 i;
    u32 mask;

    slots = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    if (fn_8047CF50(stream, 1, NULL, NULL) == 0 || fn_8047D868(stream, &mask, 4) == 0) {
        return NULL;
    }
    for (i = 0, slot = slots; i < 8; i++, slot++) {
        if (mask & (1 << i)) {
            u32 *anim;

            if (UVAnimStreamReadName(stream, &anim) == NULL) {
                return NULL;
            }
            if (anim != NULL) {
                if ((slot[2] = fn_804779DC(fn_804779A8(anim), ((u32 *)anim[0])[1])) == 0 ||
                    fn_80477AB8((u32 *)slot[2], anim) == 0) {
                    fn_8045459C(anim);
                    return NULL;
                }
            }
        }
    }
    if (fn_80453D08(slots) != NULL) {
        return stream;
    }
    return NULL;
}


/* Level 1 keeps the pointer steps of the eight copies (see the header). */
#pragma push
#pragma optimization_level 1
u32 fn_80454294(u32 *object) {
    if (fn_804549DC(object) == 0) {
        goto failure;
    }
    { u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    u32 size = 16;
    if (entry[2] != 0) {
        size = 48;
    }
    entry++;
    if (entry[2] != 0) {
        size += 32;
    }
    entry++;
    if (entry[2] != 0) {
        size += 32;
    }
    entry++;
    if (entry[2] != 0) {
        size += 32;
    }
    entry++;
    if (entry[2] != 0) {
        size += 32;
    }
    entry++;
    if (entry[2] != 0) {
        size += 32;
    }
    entry++;
    if (entry[2] != 0) {
        size += 32;
    }
    entry++;
    if (entry[2] != 0) {
        size += 32;
    }
    goto success;
failure:
    return 0;
success:
    return size;
 }}
#pragma pop

u32 *fn_80454374(void *stream) {
    u32 *object = ((u32 *(*)(u32 *, u32))*(u32 *)((u8 *)lbl_805F15B4 + 0x118))(
        (u32 *)uvAnimFreeList, 0x00030135);
    if (object == NULL) {
        return NULL;
    }
    if (fn_80480D4C(stream, object, 32) == 0) {
        return NULL;
    }
    if (fn_8047D868(stream, object + 8, 32) == 0) {
        return NULL;
    }
    object[16] = 1;
    return object;
}

u32 *fn_8045441C(u32 *object, void *stream) {
    if (fn_80480ED0(stream, object, 32) == 0) {
        return NULL;
    }
    if (fn_8047D458(stream, object + 8, 32) != 0) {
        return object;
    }
    return NULL;
}

u32 fn_80454494(void) {
    return 0x40;
}


u32 *fn_8045449C(u32 *source, u32 count, u32 config, f32 duration, u32 *dest, s32 mode) {
    u32 *owner = NULL;
    switch (mode) {
    case 0:
        owner = fn_80477468(lbl_8056D77C.typeID, config, 0, duration);
        break;
    case 1:
        owner = fn_80477468(lbl_8056D7AC.typeID, config, 0, duration);
        break;
    default:
        break;
    }
    if (owner == NULL) {
        goto failure;
    }
    { u32 *object = ((u32 *(*)(u32 *, u32))*(u32 *)((u8 *)lbl_805F15B4 + 0x118))(
        (u32 *)uvAnimFreeList, 0x00030135);
    if (object == NULL) {
        return NULL;
    }
    fn_803ACABC(object, source, 32);
    ((u8 *)object)[31] = 0;
    memcpy(object + 8, dest, count * 4);
    object[16] = 1;
    { u32 *result = owner;
    owner[5] = (u32)object;
    goto success;
failure:
    result = NULL;
success:
    return result;
 } }}

u32 fn_8045459C(u32 *object) {
    u32 *nested = (u32 *)object[5];
    nested[16] = nested[16] - 1;
    { u32 released;
    if (nested[16] != 0) {
        released = 0;
    } else {
        ((void (*)(u32 *, u32 *))*(u32 *)((u8 *)lbl_805F15B4 + 0x11C))(
            (u32 *)uvAnimFreeList, (u32 *)object[5]);
        released = 1;
    }
    if ((s32)released != 0) {
        fn_8047759C(object);
    }
    return 1;
 }}

u32 *fn_80454618(u32 *object) {
    ((u32 *)object[5])[0x10]++;
    return object;
}



/* RpUVAnimMaterialApplyUpdate: resets the material's two UV matrices, then builds each animated
 * channel's matrix from its interpolated keyframe and multiplies it in. Retail forms the two
 * keyframe callbacks' addresses inside the loop; GC/2.7 hoists them unless loop-invariant code
 * motion is off for this function. */
#pragma push
#pragma opt_loop_invariants off
u32 *fn_8045462C(u32 *object) {
    u32 *channel;
    u32 *slot;
    u32 *ext = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    f32 first = 1.0f;
    f32 second = 0.0f;
    R2Matrix *uv;
    s32 k;
    s32 i;
    u32 *interp;
    u32 stride;
    u32 callback;
    s32 j;
    f32 *data;
    R2Matrix *target;

    for (k = 0; k < 2; k++) {
        uv = (R2Matrix *)ext[k];
        if (uv != NULL) {
            uv->at.z = first;
            uv->up.y = first;
            uv->right.x = first;
            uv->up.x = second;
            uv->right.z = second;
            uv->right.y = second;
            uv->at.y = second;
            uv->at.x = second;
            uv->up.z = second;
            uv->pos.z = second;
            uv->pos.y = second;
            uv->pos.x = second;
            uv->flags |= 0x00020003;
        }
    }
    for (i = 0, slot = ext; i < 8; i++) {
        interp = (u32 *)slot[2];
        if (interp != NULL) {
            data = (f32 *)(interp + 19);
            stride = interp[9];
            j = 0;
            channel = (u32 *)(((u32 *)interp[0])[5] + 0x20);
            callback = interp[15];

            for (; j < (s32)interp[11]; j++) {
                if (*channel < 2) {
                    target = (R2Matrix *)ext[*channel];
                    if (target != NULL) {
                        R2Matrix matrix;
                        if ((u32)fn_804532E4 == callback) {
                            matrix.right.x = data[2];
                            matrix.right.y = data[3];
                            matrix.right.z = 0.0f;
                            matrix.up.x = data[4];
                            matrix.up.y = data[5];
                            matrix.up.z = 0.0f;
                            matrix.at.x = 0.0f;
                            matrix.at.y = 0.0f;
                            matrix.at.z = 0.0f;
                            matrix.pos.x = data[6];
                            matrix.pos.y = data[7];
                            matrix.pos.z = 0.0f;
                            fn_8047EBA0((u32 *)&matrix);
                        } else if ((u32)fn_804535C8 == callback) {
                            R2V3d axis = {0.0f, 0.0f, 1.0f};
                            matrix.right.x = data[3];
                            matrix.right.y = data[5];
                            matrix.right.z = 0.0f;
                            matrix.up.x = 0.0f;
                            matrix.up.y = data[4];
                            matrix.up.z = 0.0f;
                            matrix.at.x = 0.0f;
                            matrix.at.y = 0.0f;
                            matrix.at.z = 0.0f;
                            matrix.pos.x = data[6];
                            matrix.pos.y = data[7];
                            matrix.pos.z = 0.0f;
                            fn_8047EBA0((u32 *)&matrix);
                            fn_8047F59C((u32 *)&matrix, (u32 *)lbl_8051BD40, 2);
                            fn_8047EFC8((u32 *)&matrix, (u32 *)&axis, 2, 180.0f * (data[2] / 3.1415927f));
                            fn_8047F59C((u32 *)&matrix, (u32 *)lbl_8051BD4C, 2);
                        } else {
                            ((void (*)(R2Matrix *, f32 *))callback)(&matrix, data);
                        }
                        fn_8047F72C((u32 *)target, (u32 *)&matrix, 1);
                        data = (f32 *)((u8 *)data + stride);
                    }
                }
                channel++;
            }
        }
        slot++;
    }
    fn_804A2BE0(object, (u32 *)ext[0], (u32 *)ext[1]);
    return object;
}
#pragma pop

u32 fn_804548E4(u32 *object) {
    return object[5];
}

u32 *fn_804548EC(u32 *object, f32 value) {
    u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    { u32 i; for (i = 0; i < 8; i++) {
        u32 *target = (u32 *)entry[2];
        if (target != NULL) {
            fn_804782E8(target, value);
        }
        entry++;
    } }
    return object;
}

u32 *fn_80454964(u32 *object, f32 value) {
    u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    { u32 i; for (i = 0; i < 8; i++) {
        u32 *target = (u32 *)entry[2];
        if (target != NULL) {
            fn_80477ED4(target, value);
        }
        entry++;
    } }
    return object;
}


/* Level 1 keeps the pointer steps of the eight copies (see the header). */
#pragma push
#pragma optimization_level 1
s32 fn_804549DC(u32 *object) {
    u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    return 0;
}
#pragma pop
