/* RenderWare: RpHAnim (plugin 0x11E, rwID_HANIMPLUGIN), 0x80445CF4..0x80447598: the standard
 * keyframe scheme the plugin registers with RtAnim (apply, blend, interpolate, stream read, write
 * and size, add, multiply by the inverse), then the plugin: the frame callback that links a
 * hierarchy's nodes to their frames, the engine callbacks (the hierarchy free list), the frame
 * extension's callbacks, the attach, and creating, destroying and attaching hierarchies.
 * Its .sdata2 pool (0x805FAFE8..0x805FB050) is the keyframe code's (the slerp's acos and sine
 * polynomials), its .bss the free list's in-place space (0x805E1510), its .sdata the free list's
 * block size and preallocation (0x805EDD70) and its .sbss the frame extension offset and the free
 * list (0x805F1440). The keyframe scheme reaches none of the plugin's data and may be a file of its
 * own; nothing in the binary marks a cut between them.
 * Built as C without lmw/stmw at -O4,p, inlining only what is declared inline, in definition order
 * (cflags_rw_c: cflags_rw_r3, _r5, _r6 and the game's flags give the same code for every matched
 * function here; this one emits in definition order and inlines only what is marked inline, as
 * retail's separate static helpers need). Names are inferred from behavior. fn_804474D8 matches
 * with its body in an inline function (AttachHierarchy: retail copies the zeroed counter), the
 * keyframe stream functions with their locals declared in retail's register order (the write
 * takes the animation first, as RpHAnimKeyFrameStreamWrite does).
 * Wave 45 (probes/RenderWare_RpHAnim_W45*.py): the keyframe callbacks rewritten over typed key
 * frames with void * parameters, as RenderWare's callbacks take them. fn_804468D0 (add) and
 * fn_80446790 (multiply by the inverse) match: the stores through a non-const frame make GC/2.7
 * reload the operands as retail does, the inverse is the start rotation's reciprocal (left
 * unset for a zero rotation) applied to a structure copy of the frame's rotation. fn_80445CF4
 * (apply) matches with the squares, cross terms and w products in three vector temporaries filled
 * in that order from const components. fn_80445E08 (interpolate) and fn_8044621C (blend) are the
 * spherical blend over an inline single-precision arc cosine (its float words read and written
 * through named unions) and an inline sine polynomial; each is left with 19 rows, the float
 * registers of the angle's sine polynomial and of the 1.0 of its reciprocal (retail f3-f9 and
 * f2, ours one lower and f9): statement order, the polynomial's spelling, a reciprocal helper
 * and const locals do not move them (W45e-W45k).
 * Wave 51 (R4, probes/RenderWare_RpHAnim_W51R4*.py, alloctrace/schedtrace): not only registers.
 * In retail the beta and alpha sines form their cube x2*x ahead of the polynomial's outermost
 * multiply-add (fmuls before fdivs); here the two are tied at equal height and keep the input
 * order, multiply-add first. The 1.0 of the reciprocal is temporary v177, numbered below the
 * polynomial's constants however it is written (in the sine, a cosecant inline, split from the
 * division). Tried: sine bodies with and without locals, the inner polynomial or the cube in
 * locals in every order, operand orders of the cube product, and the reciprocal formed before,
 * after or split around the other sines (about 45 variants; best still 19 rows each).
 * Wave 52 (R1, probes/RenderWare_RpHAnim_W52R1*.py, schedtrace + colsim): both match. The cube
 * in a local ahead of the polynomial gives retail's order (schedtrace); colsim then wanted
 * theta's sine numbered as a named value and the 1.0 after theta's polynomial: the reciprocal is
 * a cosecant inline that adds the odd term into its own parameter and divides 1.0 by it.
 * Wave 44: fn_804472AC matches with the free list's allocation in an inline function that returns
 * `void *`: the cast to the hierarchy keeps the result in a temporary (r0) until the interpolator
 * call's arguments are loaded, so the hierarchy takes the key frame size's r31.
 * Wave 43: fn_80446780 matches with the size in a variable multiplied with `*=` (retail's li +
 * mullw; every product with the constant, which wave 42 tried at length, is a mulli). */
#include <dolphin/types.h>
#include "Game/rw/r1.h"

extern u8 *lbl_805F15B4;

/* The frame extension's offset and the hierarchy free list. */
s32 lbl_805F1440[2];
static s32 s_freeListBlockSize = 0x80;
static s32 s_freeListPreallocBlocks = 1;
static u32 s_freeListSpace[10];

typedef void (*R1Callback)(void);

float fn_80482340(float);
u32 fn_8047D784(void *, void *, u32);
u32 fn_8047D868(void *, void *, u32);
u32 fn_8047D350(void *, void *, u32);
u32 fn_8047D458(void *, void *, u32);
void fn_8048722C(void *);
void fn_8048752C(void *, void *, void *);
void *fn_8047FC04(u32, u32, u32, u32, void *, u32);
void fn_8047FCDC(void *);
void fn_80477344(void *);
void *fn_804779DC(int, int);
u32 fn_80477A8C(void *);
s32 fn_80485D78(u32, u32, R1Callback, R1Callback);
s32 fn_804878D4(u32, u32, R1Callback, R1Callback, R1Callback);
s32 fn_804836EC(u32, R1Callback, R1Callback, R1Callback);
int fn_8044758C(void *frame);
int fn_80447418(R1Hierarchy *);
R1Hierarchy *fn_804472AC(int, int *, int *, int, int);

/* A key frame of the standard scheme: the previous frame of the same node, the time, the
 * rotation as a quaternion and the translation (36 bytes). */
typedef struct R1HAnimKeyFrame {
    struct R1HAnimKeyFrame *prevFrame;
    float time;
    R1V3d imag;
    float real;
    R1V3d t;
} R1HAnimKeyFrame;

typedef struct R1HAnimMatrix {
    R1V3d right;
    u32 flags;
    R1V3d up;
    u32 pad1;
    R1V3d at;
    u32 pad2;
    R1V3d pos;
    u32 pad3;
} R1HAnimMatrix;

/* Keyframe apply: the rotation and translation as a matrix. */
void fn_80445CF4(R1HAnimMatrix *matrix, R1HAnimKeyFrame *frame) {
    const float x = frame->imag.x;
    const float y = frame->imag.y;
    const float z = frame->imag.z;
    const float w = frame->real;
    R1V3d square;
    R1V3d cross;
    R1V3d wimag;

    square.x = x * x;
    square.y = y * y;
    square.z = z * z;
    cross.x = y * z;
    cross.y = z * x;
    cross.z = x * y;
    wimag.x = w * x;
    wimag.y = w * y;
    wimag.z = w * z;

    matrix->right.x = 1.0f - 2.0f * (square.y + square.z);
    matrix->right.y = 2.0f * (cross.z + wimag.z);
    matrix->right.z = 2.0f * (cross.y - wimag.y);
    matrix->up.x = 2.0f * (cross.z - wimag.z);
    matrix->up.y = 1.0f - 2.0f * (square.x + square.z);
    matrix->up.z = 2.0f * (cross.x + wimag.x);
    matrix->at.x = 2.0f * (cross.y + wimag.y);
    matrix->at.y = 2.0f * (cross.x - wimag.x);
    matrix->at.z = 1.0f - 2.0f * (square.x + square.y);
    matrix->pos.x = 0.0f;
    matrix->pos.y = 0.0f;
    matrix->pos.z = 0.0f;
    matrix->flags = 3;
    matrix->pos.x = frame->t.x;
    matrix->pos.y = frame->t.y;
    matrix->pos.z = frame->t.z;
}

typedef union HAnimFloatWord {
    float value;
    s32 word;
} HAnimFloatWord;

/* The arc cosine (single precision, rational approximations on three ranges). */
static inline float HAnimACos(float x) {
    HAnimFloatWord low;
    HAnimFloatWord root;
    HAnimFloatWord word;
    s32 ix;
    s32 hx;
    float z;
    float p;
    float q;
    float r;
    float s;
    float w;
    float c;
    float df;

    word.value = x;
    hx = word.word;
    ix = hx & 0x7FFFFFFF;
    if (ix >= 0x3F800000) {
        if (hx > 0) {
            return 0.0f;
        }
        return 3.1415927f;
    }
    if (ix < 0x3F000000) {
        if (ix <= 0x23000000) {
            return 1.5707964f;
        }
        z = x * x;
        p = z * (0.16666667f + z * (-0.32556581f + z * (0.20121253f + z * (-0.040055536f + z * (0.000791535f + z * 0.00003479331f)))));
        q = 1.0f + z * (-2.403395f + z * (2.0209458f + z * (-0.688284f + z * 0.077038154f)));
        r = p / q;
        return 1.5707963f - (x - (7.5497894e-08f - x * r));
    } else if (hx < 0) {
        z = (1.0f + x) * 0.5f;
        p = z * (0.16666667f + z * (-0.32556581f + z * (0.20121253f + z * (-0.040055536f + z * (0.000791535f + z * 0.00003479331f)))));
        q = 1.0f + z * (-2.403395f + z * (2.0209458f + z * (-0.688284f + z * 0.077038154f)));
        s = fn_80482340(z);
        r = p / q;
        w = r * s - 7.5497894e-08f;
        return 3.1415925f - 2.0f * (s + w);
    } else {
        s32 idf;
        z = (1.0f - x) * 0.5f;
        s = fn_80482340(z);
        df = s;
        root.value = df;
        idf = root.word;
        low.word = idf & 0xFFFFF000;
        df = low.value;
        c = (z - df * df) / (s + df);
        p = z * (0.16666667f + z * (-0.32556581f + z * (0.20121253f + z * (-0.040055536f + z * (0.000791535f + z * 0.00003479331f)))));
        q = 1.0f + z * (-2.403395f + z * (2.0209458f + z * (-0.688284f + z * 0.077038154f)));
        r = p / q;
        w = r * s + c;
        return 2.0f * (df + w);
    }
}

/* The sine (odd polynomial). */
static inline float HAnimSin(float x) {
    float x2 = x * x;
    float x3 = x2 * x;
    float p = (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
    return x + x3 * p;
}

static inline float HAnimCosec(float x) {
    float x2 = x * x;
    float x3 = x2 * x;
    float p = (-0.16666667f + x2 * (0.008333334f + x2 * (-0.0001984127f + x2 * (2.7557314e-06f + x2 * (-2.505076e-08f + x2 * 1.589691e-10f)))));
    x += x3 * p;
    return 1.0f / x;
}

/* Keyframe interpolate: a spherical blend of the rotations, a linear one of the translations,
 * at the time's fraction between the two frames. */
void fn_80445E08(void *pOut, void *pIn1, void *pIn2, float time) {
    R1HAnimKeyFrame *out = (R1HAnimKeyFrame *)pOut;
    R1HAnimKeyFrame *in1 = (R1HAnimKeyFrame *)pIn1;
    R1HAnimKeyFrame *in2 = (R1HAnimKeyFrame *)pIn2;
    float alpha = (time - in1->time) / (in2->time - in1->time);
    float beta;
    float cosTheta;

    cosTheta = in1->imag.x * in2->imag.x + in1->imag.y * in2->imag.y + in1->imag.z * in2->imag.z + in1->real * in2->real;
    out->t.x = in1->t.x + alpha * (in2->t.x - in1->t.x);
    out->t.y = in1->t.y + alpha * (in2->t.y - in1->t.y);
    out->t.z = in1->t.z + alpha * (in2->t.z - in1->t.z);

    if (cosTheta < 0.0f) {
        cosTheta = -cosTheta;
        in2->imag.x = -in2->imag.x;
        in2->imag.y = -in2->imag.y;
        in2->imag.z = -in2->imag.z;
        in2->real = -in2->real;
    }
    beta = 1.0f - alpha;
    if (!(cosTheta >= 0.999f)) {
        float theta = HAnimACos(cosTheta);
        float recip;
        beta *= theta;
        alpha *= theta;
        recip = HAnimCosec(theta);
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
        beta *= recip;
        alpha *= recip;
    }
    out->imag.x = beta * in1->imag.x + alpha * in2->imag.x;
    out->imag.y = beta * in1->imag.y + alpha * in2->imag.y;
    out->imag.z = beta * in1->imag.z + alpha * in2->imag.z;
    out->real = beta * in1->real + alpha * in2->real;
}

/* Keyframe blend: the same at a given fraction. */
void fn_8044621C(void *pOut, void *pIn1, void *pIn2, float alpha) {
    R1HAnimKeyFrame *out = (R1HAnimKeyFrame *)pOut;
    R1HAnimKeyFrame *in1 = (R1HAnimKeyFrame *)pIn1;
    R1HAnimKeyFrame *in2 = (R1HAnimKeyFrame *)pIn2;
    float beta;
    float cosTheta;

    cosTheta = in1->imag.x * in2->imag.x + in1->imag.y * in2->imag.y + in1->imag.z * in2->imag.z + in1->real * in2->real;
    out->t.x = in1->t.x + alpha * (in2->t.x - in1->t.x);
    out->t.y = in1->t.y + alpha * (in2->t.y - in1->t.y);
    out->t.z = in1->t.z + alpha * (in2->t.z - in1->t.z);

    if (cosTheta < 0.0f) {
        cosTheta = -cosTheta;
        in2->imag.x = -in2->imag.x;
        in2->imag.y = -in2->imag.y;
        in2->imag.z = -in2->imag.z;
        in2->real = -in2->real;
    }
    beta = 1.0f - alpha;
    if (!(cosTheta >= 0.999f)) {
        float theta = HAnimACos(cosTheta);
        float recip;
        beta *= theta;
        alpha *= theta;
        recip = HAnimCosec(theta);
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
        beta *= recip;
        alpha *= recip;
    }
    out->imag.x = beta * in1->imag.x + alpha * in2->imag.x;
    out->imag.y = beta * in1->imag.y + alpha * in2->imag.y;
    out->imag.z = beta * in1->imag.z + alpha * in2->imag.z;
    out->real = beta * in1->real + alpha * in2->real;
}

/* Keyframe stream read. */
void *fn_80446620(void *stream, u32 *animation) {
    u32 *entry;
    int i;
    u8 *frames;
    frames = (u8 *)animation[4];
    entry = (u32 *)frames;
    for (i = 0; i < (int)animation[1]; i++) {
        u32 value;
        if (fn_8047D784(stream, entry + 1, 0x20) == 0) return NULL;
        if (fn_8047D868(stream, &value, 4) == 0) return NULL;
        entry[0] = (u32)(frames + (value / 0x24) * 0x24);
        entry += 9;
    }
    return animation;
}

/* Keyframe stream write. */
u32 fn_804466DC(const u32 *animation, void *stream) {
    int count;
    u32 *entry;
    int i;
    u8 *frames;
    frames = (u8 *)animation[4];
    entry = (u32 *)frames;
    count = animation[1];
    for (i = 0; i < count; i++) {
        u32 value;
        if (fn_8047D350(stream, entry + 1, 0x20) == 0) return 0;
        value = entry[0] - (u32)frames;
        if (fn_8047D458(stream, &value, 4) == 0) return 0;
        entry += 9;
    }
    return 1;
}

/* Keyframe stream size: the frames' bytes. The size is a variable multiplied with *= (retail's
 * li + mullw; a product with the constant is a mulli). */
u32 fn_80446780(u32 *object) {
    u32 size;

    size = sizeof(R1HAnimKeyFrame);
    size *= object[1];
    return size;
}

/* Keyframe multiply by the inverse: the frame relative to the start frame. */
typedef struct HAnimQuat {
    R1V3d imag;
    float real;
} HAnimQuat;

static inline float HAnimDot(const R1V3d *a, const R1V3d *b) {
    return a->x * b->x + a->y * b->y + a->z * b->z;
}

void fn_80446790(void *pFrame, void *pStart) {
    R1HAnimKeyFrame *frame = (R1HAnimKeyFrame *)pFrame;
    R1HAnimKeyFrame *start = (R1HAnimKeyFrame *)pStart;
    HAnimQuat inv;
    HAnimQuat copy;
    HAnimQuat *out;
    const HAnimQuat *src = (const HAnimQuat *)&start->imag;
    float modulus = src->imag.x * src->imag.x + src->imag.y * src->imag.y + src->imag.z * src->imag.z + src->real * src->real;
    if (modulus > 0.0f) {
        float recip = 1.0f / modulus;
        inv.real = src->real * recip;
        recip = -recip;
        inv.imag.x = src->imag.x * recip;
        inv.imag.y = src->imag.y * recip;
        inv.imag.z = src->imag.z * recip;
    }
    copy = *(HAnimQuat *)&frame->imag;
    out = (HAnimQuat *)&frame->imag;
    out->real = inv.real * copy.real - (inv.imag.x * copy.imag.x + inv.imag.y * copy.imag.y + inv.imag.z * copy.imag.z);
    out->imag.x = inv.imag.y * copy.imag.z - inv.imag.z * copy.imag.y;
    out->imag.y = inv.imag.z * copy.imag.x - inv.imag.x * copy.imag.z;
    out->imag.z = inv.imag.x * copy.imag.y - inv.imag.y * copy.imag.x;
    out->imag.x += copy.imag.x * inv.real;
    out->imag.y += copy.imag.y * inv.real;
    out->imag.z += copy.imag.z * inv.real;
    out->imag.x += inv.imag.x * copy.real;
    out->imag.y += inv.imag.y * copy.real;
    out->imag.z += inv.imag.z * copy.real;
    frame->t.x -= start->t.x;
    frame->t.y -= start->t.y;
    frame->t.z -= start->t.z;
}

/* Keyframe add: the rotations multiplied, the translations added. */
void fn_804468D0(void *pOut, void *pIn1, void *pIn2) {
    R1HAnimKeyFrame *out = (R1HAnimKeyFrame *)pOut;
    R1HAnimKeyFrame *in1 = (R1HAnimKeyFrame *)pIn1;
    R1HAnimKeyFrame *in2 = (R1HAnimKeyFrame *)pIn2;

    out->real = in1->real * in2->real - (in1->imag.x * in2->imag.x + in1->imag.y * in2->imag.y + in1->imag.z * in2->imag.z);
    out->imag.x = in1->imag.y * in2->imag.z - in1->imag.z * in2->imag.y;
    out->imag.y = in1->imag.z * in2->imag.x - in1->imag.x * in2->imag.z;
    out->imag.z = in1->imag.x * in2->imag.y - in1->imag.y * in2->imag.x;
    out->imag.x += in2->imag.x * in1->real;
    out->imag.y += in2->imag.y * in1->real;
    out->imag.z += in2->imag.z * in1->real;
    out->imag.x += in1->imag.x * in2->real;
    out->imag.y += in1->imag.y * in2->real;
    out->imag.z += in1->imag.z * in2->real;
    out->t.x = in1->t.x + in2->t.x;
    out->t.y = in1->t.y + in2->t.y;
    out->t.z = in1->t.z + in2->t.z;
}

/* Frame callback: points the hierarchy's nodes whose ID is the frame's at the frame, then recurses
 * into the frame's children. */
void *fn_80446A04(void *frame, R1Hierarchy *hierarchy) {
    int i;
    for (i = 0; i < hierarchy->m_nodeCount; i++) {
        if (hierarchy->m_nodes[i].m_id == fn_8044758C(frame)) {
            hierarchy->m_nodes[i].m_frame = frame;
        }
    }
    fn_8048722C(frame);
    fn_8048752C(frame, (void *)fn_80446A04, hierarchy);
    return frame;
}

void *fn_80446AA8(u32 *object) {
    void *result = fn_8047FC04(0x24, s_freeListBlockSize, 4, s_freeListPreallocBlocks,
                               s_freeListSpace, 0x4011E);
    u32 callbacks[12];
    ((u32 *)lbl_805F1440)[1] = (u32)result;
    if (result == NULL) object = NULL;
    callbacks[0] = 1;
    callbacks[1] = 0x24;
    callbacks[2] = 0x24;
    callbacks[3] = (u32)fn_80445CF4;
    callbacks[4] = (u32)fn_8044621C;
    callbacks[5] = (u32)fn_80445E08;
    callbacks[6] = (u32)fn_804468D0;
    callbacks[7] = (u32)fn_80446790;
    callbacks[8] = (u32)fn_80446620;
    callbacks[9] = (u32)fn_804466DC;
    callbacks[10] = (u32)fn_80446780;
    callbacks[11] = 0;
    fn_80477344(callbacks);
    return object;
}

void *fn_80446B90(u32 *object) {
    if (((u32 *)lbl_805F1440)[1] != 0) {
        fn_8047FCDC((void *)((u32 *)lbl_805F1440)[1]);
        ((u32 *)lbl_805F1440)[1] = 0;
    }
    return object;
}

u32 *fn_80446BE0(u32 *object) {
    u32 *target = (u32 *)((u8 *)object + lbl_805F1440[0]);
    target[1] = 0;
    target[0] = 0xFFFFFFFF;
    return object;
}

/* Plugin 0x11E's frame destructor: detaches the frame from its hierarchy. */
void *fn_80446BFC(void *frame, s32 offset, s32 size) {
    R1FrameHierarchyData *data = (R1FrameHierarchyData *)((u8 *)frame + lbl_805F1440[0]);
    if (data->m_hierarchy != NULL) {
        R1Hierarchy *hierarchy = data->m_hierarchy;
        int i;
        for (i = 0; i < hierarchy->m_nodeCount; i++) {
            hierarchy->m_nodes[i].m_frame = NULL;
        }
        if (hierarchy->m_parentFrame == frame) {
            fn_80447418(hierarchy);
        }
        data->m_hierarchy = NULL;
    }
    data->m_id = -1;
    return frame;
}

/* Plugin 0x11E's frame copy callback: copies the node ID and, for a hierarchy root, the
 * hierarchy. */
void *fn_80446C94(void *dstFrame, const void *srcFrame, s32 offset, s32 size) {
    R1Hierarchy *srcHierarchy;
    R1FrameHierarchyData *dst;
    const R1FrameHierarchyData *src = (const R1FrameHierarchyData *)((const u8 *)srcFrame + lbl_805F1440[0]);
    dst = (R1FrameHierarchyData *)((u8 *)dstFrame + lbl_805F1440[0]);
    srcHierarchy = src->m_hierarchy;
    dst->m_id = src->m_id;
    if (srcHierarchy != NULL && (srcHierarchy->m_flags & 1) == 0) {
        R1Hierarchy *hierarchy = fn_804472AC(srcHierarchy->m_nodeCount, NULL, NULL, srcHierarchy->m_flags,
                                             *(int *)((u8 *)srcHierarchy->m_interpolator + 0x20));
        int i;
        for (i = 0; i < hierarchy->m_nodeCount; i++) {
            hierarchy->m_nodes[i].m_frame = NULL;
            hierarchy->m_nodes[i].m_flags = srcHierarchy->m_nodes[i].m_flags;
            hierarchy->m_nodes[i].m_index = srcHierarchy->m_nodes[i].m_index;
            hierarchy->m_nodes[i].m_id = srcHierarchy->m_nodes[i].m_id;
        }
        dst->m_hierarchy = hierarchy;
        hierarchy->m_parentFrame = dstFrame;
    }
    return dstFrame;
}

/* Plugin 0x11E's frame stream write callback: the frame's node ID and, for the root of a
 * hierarchy, the hierarchy's nodes. */
void *fn_80446D84(void *stream, s32 length, const void *frame, s32 offset, s32 size) {
    R1FrameHierarchyData *data;
    int i;
    R1HierarchyNode *node;
    R1Hierarchy *hierarchy;
    u32 version = 0x100;
    if (fn_8047D458(stream, &version, 4) == 0) {
        return NULL;
    }
    data = (R1FrameHierarchyData *)((const u8 *)frame + lbl_805F1440[0]);
    if (fn_8047D458(stream, &data->m_id, 4) == 0) {
        return NULL;
    }
    hierarchy = data->m_hierarchy;
    if (hierarchy != NULL && (hierarchy->m_flags & 1) == 0) {
        if (fn_8047D458(stream, &hierarchy->m_nodeCount, 4) == 0) {
            return NULL;
        }
        if (fn_8047D458(stream, &hierarchy->m_flags, 4) == 0) {
            return NULL;
        }
        if (fn_8047D458(stream, (u8 *)hierarchy->m_interpolator + 0x20, 4) == 0) {
            return NULL;
        }
        node = hierarchy->m_nodes;
        for (i = 0; i < hierarchy->m_nodeCount; i++) {
            if (fn_8047D458(stream, &node->m_id, 4) == 0) {
                return NULL;
            }
            if (fn_8047D458(stream, &node->m_index, 4) == 0) {
                return NULL;
            }
            if (fn_8047D458(stream, &node->m_flags, 4) == 0) {
                return NULL;
            }
            node++;
        }
    } else {
        u32 none = 0;
        if (fn_8047D458(stream, &none, 4) == 0) {
            return NULL;
        }
    }
    return stream;
}

/* Plugin 0x11E's frame stream read callback. */
void *fn_80446F40(void *stream, s32 length, void *frame, s32 offset, s32 size) {
    int nodeCount;
    s32 version;
    int flags;
    int keyFrameSize;
    R1FrameHierarchyData *data = (R1FrameHierarchyData *)((u8 *)frame + lbl_805F1440[0]);
    if (fn_8047D868(stream, &version, 4) == 0) {
        return NULL;
    }
    if (version != 0x100) {
        return NULL;
    }
    if (fn_8047D868(stream, &data->m_id, 4) == 0) {
        return NULL;
    }
    if (fn_8047D868(stream, &nodeCount, 4) == 0) {
        return NULL;
    }
    if (nodeCount > 0) {
        R1Hierarchy *hierarchy;
        if (fn_8047D868(stream, &flags, 4) == 0) {
            return NULL;
        }
        if (fn_8047D868(stream, &keyFrameSize, 4) == 0) {
            return NULL;
        }
        hierarchy =
            ((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
        memset(hierarchy, 0, sizeof(R1Hierarchy));
        if (hierarchy != NULL) {
            int i;
            R1HierarchyNode *node;
            hierarchy->m_interpolator = fn_804779DC(nodeCount, keyFrameSize);
            hierarchy->m_flags = flags;
            hierarchy->m_parentFrame = frame;
            hierarchy->m_nodeCount = nodeCount;
            hierarchy->m_parentHierarchy = hierarchy;
            if ((hierarchy->m_flags & 2) != 0) {
                hierarchy->m_matrices = NULL;
                hierarchy->m_matricesUnaligned = NULL;
            } else {
                void *memory =
                    ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))((nodeCount << 6) + 0xF, 0x3011E);
                hierarchy->m_matrices = (void *)(((u32)memory + 0xF) & ~0xF);
                hierarchy->m_matricesUnaligned = memory;
            }
            hierarchy->m_nodes =
                (R1HierarchyNode *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(nodeCount << 4, 0x3011E);
            node = hierarchy->m_nodes;
            for (i = 0; i < hierarchy->m_nodeCount; i++) {
                if (fn_8047D868(stream, &node->m_id, 4) == 0) {
                    return NULL;
                }
                if (fn_8047D868(stream, &node->m_index, 4) == 0) {
                    return NULL;
                }
                if (fn_8047D868(stream, &node->m_flags, 4) == 0) {
                    return NULL;
                }
                node->m_frame = NULL;
                node++;
            }
        }
        data->m_hierarchy = hierarchy;
    }
    return stream;
}

/* Plugin 0x11E's frame stream size callback. */
s32 fn_8044719C(const void *frame, s32 offset, s32 size) {
    const R1FrameHierarchyData *data = (const R1FrameHierarchyData *)((const u8 *)frame + lbl_805F1440[0]);
    int used = 0;
    if (data->m_id != -1 || data->m_hierarchy != NULL) {
        used = 1;
    }
    if (used) {
        s32 result = 0xC;
        R1Hierarchy *hierarchy = data->m_hierarchy;
        if (hierarchy != NULL && (hierarchy->m_flags & 1) == 0) {
            result = hierarchy->m_nodeCount * 0xC + 0x14;
        }
        return result;
    }
    return 0;
}

u32 fn_80447200(void) {
    s32 result = fn_80485D78(0, 0x11E, (R1Callback)fn_80446AA8, (R1Callback)fn_80446B90);
    s32 status;
    int success;
    if (result < 0) return 0;
    result = fn_804878D4(8, 0x11E, (R1Callback)fn_80446BE0, (R1Callback)fn_80446BFC,
                         (R1Callback)fn_80446C94);
    lbl_805F1440[0] = result;
    status = fn_804836EC(0x11E, (R1Callback)fn_80446F40, (R1Callback)fn_80446D84,
                         (R1Callback)fn_8044719C);
    success = 0;
    if (status >= 0 && lbl_805F1440[0] >= 0) {
        success = 1;
    }
    return success;
}

/* Creates a hierarchy of `count` nodes from the hierarchy free list. */
/* An entry of a free list. The result is untyped: the cast at the call keeps the new entry in a
 * temporary of its own until the next call's arguments are loaded (fn_804472AC). */
static inline void *R1FreeListAlloc(u32 list, u32 hint) {
    return ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(list, hint);
}

R1Hierarchy *fn_804472AC(int count, int *flagsTable, int *ids, int flags, int keyFrameSize) {
    R1Hierarchy *hierarchy = (R1Hierarchy *)R1FreeListAlloc(lbl_805F1440[1], 0x3011E);
    int i;
    hierarchy->m_interpolator = fn_804779DC(count, keyFrameSize);
    hierarchy->m_flags = flags;
    hierarchy->m_nodeCount = count;
    hierarchy->m_parentFrame = NULL;
    if ((flags & 2) == 0) {
        void *memory = ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))((count << 6) + 0xF, 0x3011E);
        hierarchy->m_matrices = (void *)(((u32)memory + 0xF) & ~0xF);
        hierarchy->m_matricesUnaligned = memory;
    } else {
        hierarchy->m_matrices = NULL;
        hierarchy->m_matricesUnaligned = NULL;
    }
    hierarchy->m_nodes =
        (R1HierarchyNode *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(count << 4, 0x3011E);
    for (i = 0; i < count; i++) {
        hierarchy->m_nodes[i].m_frame = NULL;
        if (ids != NULL) {
            hierarchy->m_nodes[i].m_id = ids[i];
        }
        hierarchy->m_nodes[i].m_index = i;
        if (flagsTable != NULL) {
            hierarchy->m_nodes[i].m_flags = flagsTable[i];
        }
    }
    hierarchy->m_parentHierarchy = hierarchy;
    return hierarchy;
}

/* Destroys a hierarchy: its node and matrix arrays unless it shares them, its interpolator, the
 * hierarchy itself (back to the free list), and the parent frame's link to it. */
int fn_80447418(R1Hierarchy *hierarchy) {
    void *parentFrame = hierarchy->m_parentFrame;
    if ((hierarchy->m_flags & 1) == 0) {
        if ((hierarchy->m_flags & 2) == 0) {
            ((void (*)(void *))*(u32 *)(lbl_805F15B4 + 0x10C))(hierarchy->m_matricesUnaligned);
        }
        ((void (*)(void *))*(u32 *)(lbl_805F15B4 + 0x10C))(hierarchy->m_nodes);
    }
    hierarchy->m_matricesUnaligned = NULL;
    hierarchy->m_matrices = NULL;
    hierarchy->m_nodes = NULL;
    fn_80477A8C(hierarchy->m_interpolator);
    ((void (*)(u32, void *))*(u32 *)(lbl_805F15B4 + 0x11C))(lbl_805F1440[1], hierarchy);
    if (parentFrame != NULL) {
        ((R1FrameHierarchyData *)((u8 *)parentFrame + lbl_805F1440[0]))->m_hierarchy = NULL;
    }
    return 0;
}

static inline void AttachHierarchy(R1Hierarchy *hierarchy) {
    void *frame;
    int i;
    frame = hierarchy->m_parentFrame;
    for (i = 0; i < hierarchy->m_nodeCount; i++) {
        if (hierarchy->m_nodes[i].m_id == fn_8044758C(frame)) {
            hierarchy->m_nodes[i].m_frame = frame;
        }
    }
    fn_8048722C(frame);
    fn_8048752C(frame, (void *)fn_80446A04, hierarchy);
}

/* Attaches the hierarchy to its parent frame's tree: points every node at the frame with its ID. */
R1Hierarchy *fn_804474D8(R1Hierarchy *hierarchy) {
    AttachHierarchy(hierarchy);
    return hierarchy;
}

u32 fn_8044757C(u8 *object) {
    return *(u32 *)(object + lbl_805F1440[0] + 4);
}

/* The frame's node ID (the first word of plugin 0x11E's frame data). */
int fn_8044758C(void *frame) {
    return *(int *)((u8 *)frame + lbl_805F1440[0]);
}
