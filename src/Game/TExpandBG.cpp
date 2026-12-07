/* TExpandBG and TExpandNotice (class names from RTTI): a thread that expands compressed data in the
 * background and, once done, a task that reports the expanded size to a callback on the main
 * thread. Names marked "(name inferred)" are not original. Definitions are in reverse address
 * order (deferred inlining emits functions last-defined first).
 *
 * The expander fn_80043FB8. What matched most of it in wave 39: the source pointer of a match is
 * a signed integer that first holds the offset (retail forms the offset in its register and adds
 * dst to it there), the count is signed and compared unsigned, and both are declared before the
 * other locals. Wave 44 closed the rest:
 * - The `blr` behind the loop is the function's own unreachable exit, which GC/2.7 emits like
 *   retail's compiler; dtk had split it off as a function of its own that nothing calls
 *   (fn_800440EC, written as an empty function here until now). It is the only function of the
 *   game that ends in a backward branch, and the only `b`/`blr` pair of its kind.
 * - Retail copies dst to start after the three other set-up instructions; GC/2.7 scheduled the
 *   copy second in every order of the set-up statements, with every optimizer pragma and local
 *   type (waves 39 and 43, probes/Game_TExpandBG_W43.py; tools/shapesearch.py's pragma,
 *   declaration and type search in wave 44). A test unit showed where the copy lands depends on
 *   the copies the scheduler still sees ahead of register coalescing: with the parameters taken
 *   as void pointers, dst a cast local and the input pointer cast from src and then stepped, it
 *   comes last, as retail has it.
 *
 * The byte-order helpers earlier waves kept here (0x80043C58 to 0x80043D34 and the jump table at
 * 0x8051D038) are a unit of their own, Game/UnkByteOrder_80043C58.cpp: retail's .data has the
 * helpers' jump table ahead of TExpandBG's vtable, and GC/2.7 writes the vtable of a class whose
 * key function the unit defines ahead of every jump table of that unit. */
#include "Game/Task.h"
#include "Game/Thread.h"
#include <dolphin/types.h>
#include "size_assert.h"

struct UnkTaskRegistry_80014B90;
struct UnkThreadQueue_8032CCFC;

extern "C" {
void *fn_8001C4F8(void);
Task *fn_801EB304(void *root, int layer);
/* The registry of the tasks on screen (see Game/StageEventList.cpp). */
UnkTaskRegistry_80014B90 *fn_80014B90(void);
bool fn_8025D1C4(UnkTaskRegistry_80014B90 *registry, void *task, int kind, const char *name);
bool fn_8025D144(UnkTaskRegistry_80014B90 *registry, void *task);
/* The disc error handler's queue, and OSSleepThread (see Game/DiscErrorHandler.cpp). */
UnkThreadQueue_8032CCFC *fn_8032BAE0(void);
void fn_8037847C(UnkThreadQueue_8032CCFC *queue);
}

/* Called with the expanded size and the caller's argument (type name inferred). */
typedef void (*ExpandCallback)(u32 size, void *arg);

class TExpandNotice : public Task {
  public:
    TExpandNotice(void *owner, Task *parent, ExpandCallback callback, u32 size, void *arg);
    virtual void Tick(float dt);

    static const char *lbl_805E3810;

    /* 0x28 */ ExpandCallback m_callback;
    /* 0x2C */ u32 m_size;
    /* 0x30 */ void *m_arg;
    /* 0x34 */ void *m_owner; /* the TExpandBG */
};
SIZE_ASSERT(TExpandNotice, 0x38);

class TExpandBG : public SonicteamUSA::System::Thread {
  public:
    TExpandBG(const u8 *src, u8 *dst, ExpandCallback callback, void *arg);
    virtual ~TExpandBG();
    virtual bool vf_0x0C();

    /* Starts the task that reports the size (name inferred). */
    void fn_80043D88();

    /* 0x32C */ u32 field_0x32C;
    /* 0x330 */ const u8 *m_src;
    /* 0x334 */ u8 *m_dst;
    /* 0x338 */ ExpandCallback m_callback;
    /* 0x33C */ u32 m_size;
    /* 0x340 */ void *m_arg;
    /* 0x344 */ u32 field_0x344;
};
SIZE_ASSERT(TExpandBG, 0x348);

const char *TExpandNotice::lbl_805E3810 = "TExpandNotice";

/* Expands the compressed data src into dst and returns the expanded size (name inferred). */
extern "C" u32 fn_80043FB8(const void *srcData, void *dstData) {
    u8 *dst = (u8 *)dstData;
    s32 from;
    s32 count;
    u8 *start;
    const u8 *in;
    u32 flags;
    int bits;
    in = (const u8 *)srcData;
    flags = *in++;
    bits = 9;
    start = dst;
    for (;;) {
        u32 bit;
        do {
            if (--bits == 0) {
                flags = *in++;
                bits = 8;
            }
            bit = flags & 1;
            flags >>= 1;
            if (bit == 1) {
                *dst++ = *in++;
            }
        } while (bit == 1);
        if (--bits == 0) {
            flags = *in++;
            bits = 8;
        }
        bit = flags & 1;
        flags >>= 1;
        if (bit == 1) {
            u32 lo = in[0];
            u32 hi = in[1];
            in += 2;
            if ((lo | ((hi << 8) & 0xFF00)) == 0) {
                return dst - start;
            }
            count = lo & 7;
            from = ((lo | ((hi << 8) & 0xFF00)) >> 3) | 0xFFFFE000;
            if (count == 0) {
                count = *in++ + 1;
            } else {
                count += 2;
            }
            from += (u32)dst;
        } else {
            count = 0;
            for (int i = 0; i < 2; i++) {
                if (--bits == 0) {
                    flags = *in++;
                    bits = 8;
                }
                bit = flags & 1;
                flags >>= 1;
                count = (count << 1) | bit;
            }
            count += 2;
            from = (*in++ | 0xFFFFFF00) + (u32)dst;
        }
        for (; count != 0u; count--) {
            *dst++ = *(u8 *)from;
            from++;
        }
    }
}


TExpandNotice::TExpandNotice(void *owner, Task *parent, ExpandCallback callback, u32 size, void *arg)
    : Task(parent) {
    m_name = lbl_805E3810;
    m_flags |= 0x100;
    m_callback = callback;
    m_arg = arg;
    m_size = size;
    m_owner = owner;
    m_flags |= 0x8000;
}

void TExpandNotice::Tick(float dt) {
    if (m_flags & 0x8000) {
        if (m_owner != 0) {
            m_owner = 0;
        }
        m_callback(m_size, m_arg);
        m_flags |= 1;
    }
}

TExpandBG::TExpandBG(const u8 *src, u8 *dst, ExpandCallback callback, void *arg) : Thread(0) {
    m_src = src;
    m_dst = dst;
    m_callback = callback;
    m_arg = arg;
    m_size = 0;
    fn_8025D1C4(fn_80014B90(), this, 1, "Expanding");
}

TExpandBG::~TExpandBG() {
    fn_8025D144(fn_80014B90(), this);
}

void TExpandBG::fn_80043D88() {
    new TExpandNotice(this, fn_801EB304(fn_8001C4F8(), 0), m_callback, m_size, m_arg);
}

bool TExpandBG::vf_0x0C() {
    UnkThreadQueue_8032CCFC *queue = fn_8032BAE0();
    if (queue != 0) {
        fn_8037847C(queue);
    }
    m_size = fn_80043FB8(m_src, m_dst);
    fn_80043D88();
    return false;
}
