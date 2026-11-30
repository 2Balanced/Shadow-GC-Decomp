/* CRI ADX: ADXGC, the GameCube thread manager (0x803C40C8..0x803C4700, wave 45, share c2).
 * The banner "ADXGC Ver.1.30" (0x80515950) and the "adxm_" error name are this file's. It starts
 * four threads (the main and V-sync servers, the file server and an idle thread), each on a stack
 * of its own, hooks the server's locks and the V-sync callback into SVM, and switches the main
 * server's priority around the idle border.
 * Its .bss is addressed from one base (0x805AB950): the counters and flags, the four threads and
 * their stacks; its .data the six thread priorities and the user's server callback.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"

typedef struct {
    u8 x[0x318];
} AdxmThread;


typedef struct {
    s32 user;   /* the caller's priority while it waits */
    s32 idle;
    s32 vsync;
    s32 fs;
    s32 x10;
    s32 main;
} AdxmPrio;

typedef struct {
    void (*func)(void *obj);
    void *obj;
} AdxmCallback;

typedef void *(*AdxmThreadFunc)(void *arg);
int fn_80377BFC(void *thread, AdxmThreadFunc func, void *arg, void *stack, u32 size, s32 prio,
                u16 attr);                    /* creates a thread */
void *fn_80377644(void);                      /* the current thread */
s32 fn_80378084(void *thread);                /* resumes a thread */
s32 OSSuspendThread(void *thread);
int OSSetThreadPriority(void *thread, s32 prio);
s32 OSGetThreadPriority(void *thread);
int OSDisableInterrupts(void);
int OSRestoreInterrupts(int level);
s32 OSDisableScheduler(void);
s32 OSEnableScheduler(void);
void fn_8037DE8C(void);                       /* waits for the next retrace */

void fn_803CB144(void);                       /* SVM */
void fn_803CB43C(void (*func)(void *), void *obj);
void fn_803CB44C(void (*func)(void *), void *obj);
s32 fn_803CB4A0(s32 id, void (*func)(void *), void *obj);
s32 fn_803CB1FC(void);
void fn_803CB28C(void);
void fn_803CB31C(void);
void fn_803CB3AC(void);
void fn_803CBADC(const char *msg);

extern s32 lbl_805A5864; /* ADXT's V-sync count */

static const char lbl_80515950[] = "\nADXGC Ver.1.30 Build:Feb 28 2005 15:49:04\n";
const char *const volatile lbl_8051597C = lbl_80515950;

static AdxmPrio lbl_80568C60 = {0};
static AdxmCallback lbl_80568C78 = {0};
s32 lbl_805AB950; /* x00 */
s32 lbl_805AB954; /* initCount */
volatile s32 lbl_805AB958; /* lockCount */
s32 lbl_805AB95C; /* toIdle */
volatile s32 lbl_805AB960; /* idleCount */
s32 lbl_805AB964; /* vsyncCount */
s32 lbl_805AB968; /* fsCount */
s32 lbl_805AB96C; /* mainCount */
s32 lbl_805AB970; /* x20 */
s32 lbl_805AB974; /* x24 */
void *lbl_805AB978; /* userThread */
s32 lbl_805AB97C; /* x2C */
AdxmThread lbl_805AB980; /* mainThread */
AdxmThread lbl_805ABC98; /* vsyncThread */
AdxmThread lbl_805ABFB0; /* fsThread */
AdxmThread lbl_805AC2C8; /* idleThread */
s32 lbl_805AC5E0; /* savedPrio */
volatile s32 lbl_805AC5E4; /* inLock */
volatile s32 lbl_805AC5E8; /* fsDone */
volatile s32 lbl_805AC5EC; /* fsRun */
volatile s32 lbl_805AC5F0; /* vsyncDone */
volatile s32 lbl_805AC5F4; /* vsyncRun */
volatile s32 lbl_805AC5F8; /* mainDone */
volatile s32 lbl_805AC5FC; /* mainRun */
volatile s32 lbl_805AC600; /* idleDone */
volatile s32 lbl_805AC604; /* idleRun */
u8 lbl_805AC608[0x2000]; /* mainStack */
u8 lbl_805AE608[0x2000]; /* fsStack */
u8 lbl_805B0608[0x2000]; /* vsyncStack */
u8 lbl_805B2608[0x1000]; /* idleStack */


/* Never called, so the linker drops it. GC/2.7 lays a file's tentative definitions out in the order
 * of their first use, and retail's .bss has the work variables in declaration order: this clear of
 * all of them comes first and fixes that order (retail had other functions here that the game
 * does not link). */
void unused_bss_order(void) {
    memset(&lbl_805AB950, 0, sizeof(lbl_805AB950));
    memset(&lbl_805AB954, 0, sizeof(lbl_805AB954));
    memset((void *)&lbl_805AB958, 0, sizeof(lbl_805AB958));
    memset(&lbl_805AB95C, 0, sizeof(lbl_805AB95C));
    memset((void *)&lbl_805AB960, 0, sizeof(lbl_805AB960));
    memset(&lbl_805AB964, 0, sizeof(lbl_805AB964));
    memset(&lbl_805AB968, 0, sizeof(lbl_805AB968));
    memset(&lbl_805AB96C, 0, sizeof(lbl_805AB96C));
    memset(&lbl_805AB970, 0, sizeof(lbl_805AB970));
    memset(&lbl_805AB974, 0, sizeof(lbl_805AB974));
    memset(&lbl_805AB978, 0, sizeof(lbl_805AB978));
    memset(&lbl_805AB97C, 0, sizeof(lbl_805AB97C));
    memset(&lbl_805AB980, 0, sizeof(lbl_805AB980));
    memset(&lbl_805ABC98, 0, sizeof(lbl_805ABC98));
    memset(&lbl_805ABFB0, 0, sizeof(lbl_805ABFB0));
    memset(&lbl_805AC2C8, 0, sizeof(lbl_805AC2C8));
    memset(&lbl_805AC5E0, 0, sizeof(lbl_805AC5E0));
    memset((void *)&lbl_805AC5E4, 0, sizeof(lbl_805AC5E4));
    memset((void *)&lbl_805AC5E8, 0, sizeof(lbl_805AC5E8));
    memset((void *)&lbl_805AC5EC, 0, sizeof(lbl_805AC5EC));
    memset((void *)&lbl_805AC5F0, 0, sizeof(lbl_805AC5F0));
    memset((void *)&lbl_805AC5F4, 0, sizeof(lbl_805AC5F4));
    memset((void *)&lbl_805AC5F8, 0, sizeof(lbl_805AC5F8));
    memset((void *)&lbl_805AC5FC, 0, sizeof(lbl_805AC5FC));
    memset((void *)&lbl_805AC600, 0, sizeof(lbl_805AC600));
    memset((void *)&lbl_805AC604, 0, sizeof(lbl_805AC604));
    memset(&lbl_805AC608, 0, sizeof(lbl_805AC608));
    memset(&lbl_805AE608, 0, sizeof(lbl_805AE608));
    memset(&lbl_805B0608, 0, sizeof(lbl_805B0608));
    memset(&lbl_805B2608, 0, sizeof(lbl_805B2608));
}

void fn_803C460C(void);
void fn_803C45A0(void);
void fn_803C44B4(void);
void fn_803C4404(void);
void fn_803C43AC(void);
void fn_803C42E0(void);
void fn_803C44E4(void *obj);

void fn_803C40C8(AdxmPrio *prio) {
    lbl_8051597C;
    if (lbl_805AB954 == 0) {
        fn_803CB144();
        fn_803CB44C((void (*)(void *))fn_803C460C, NULL);
        fn_803CB43C((void (*)(void *))fn_803C45A0, NULL);
        if (prio == NULL) {
            lbl_80568C60.x10 = 16;
            lbl_80568C60.user = 1;
            lbl_80568C60.idle = 8;
            lbl_80568C60.vsync = 12;
            lbl_80568C60.fs = 14;
            lbl_80568C60.main = 24;
        } else {
            lbl_80568C60 = *prio;
        }
        fn_80377BFC(&lbl_805AC2C8, (AdxmThreadFunc)fn_803C44B4, NULL,
                    lbl_805B2608 + sizeof(lbl_805B2608),
                    sizeof(lbl_805B2608), lbl_80568C60.idle, 1);
        fn_80377BFC(&lbl_805ABC98, (AdxmThreadFunc)fn_803C4404, NULL,
                    lbl_805B0608 + sizeof(lbl_805B0608),
                    sizeof(lbl_805B0608), lbl_80568C60.vsync, 1);
        fn_80377BFC(&lbl_805ABFB0, (AdxmThreadFunc)fn_803C43AC, NULL,
                    lbl_805AE608 + sizeof(lbl_805AE608),
                    sizeof(lbl_805AE608), lbl_80568C60.fs, 1);
        fn_80377BFC(&lbl_805AB980, (AdxmThreadFunc)fn_803C42E0, NULL,
                    lbl_805AC608 + sizeof(lbl_805AC608),
                    sizeof(lbl_805AC608), lbl_80568C60.main, 1);
        lbl_805AB978 = fn_80377644();
        lbl_805AC5EC = 1;
        lbl_805AC5FC = 1;
        lbl_805AC5F4 = 1;
        lbl_805AC604 = 1;
        lbl_805AC5E8 = 0;
        lbl_805AC5F8 = 0;
        lbl_805AC5F0 = 0;
        lbl_805AC600 = 0;
        lbl_805AC5E4 = 0;
        fn_80378084(&lbl_805ABC98);
        fn_80378084(&lbl_805ABFB0);
        fn_80378084(&lbl_805AB980);
        fn_803CB4A0(6, fn_803C44E4, NULL);
    }
    lbl_805AB954++;
}

void fn_803C42E0(void) {
    while (lbl_805AC5FC == 1) {
        lbl_805AB96C++;
        if (fn_803CB1FC() == 0 || lbl_805AB95C == 1) {
            if (lbl_805AB95C == 1) {
                lbl_805AB95C = 0;
                OSSetThreadPriority(&lbl_805AB980, lbl_80568C60.main);
            }
            if (lbl_80568C78.func != NULL) {
                lbl_80568C78.func(lbl_80568C78.obj);
            }
            OSSuspendThread(&lbl_805AB980);
        }
    }
    lbl_805AC5F8 = 1;
}

void fn_803C43AC(void) {
    while (lbl_805AC5EC == 1) {
        fn_8037DE8C();
        lbl_805AB968++;
        fn_803CB31C();
    }
    lbl_805AC5E8 = 1;
}

void fn_803C4404(void) {
    while (lbl_805AC5F4 == 1) {
        fn_8037DE8C();
        lbl_805AB964++;
        lbl_805A5864++;
        fn_803CB3AC();
        if (lbl_805AC5F8 == 0) {
            fn_80378084(&lbl_805AB980);
            if (lbl_80568C78.func != NULL) {
                lbl_80568C78.func(lbl_80568C78.obj);
            }
        }
    }
    lbl_805AC5F0 = 1;
}

void fn_803C44B4(void) {
    while (lbl_805AC604 == 1) {
        lbl_805AB960++;
    }
    lbl_805AC600 = 1;
}

/* SVM's idle-border callback: lets the main server run at the caller's priority until it says it
 * went idle. */
void fn_803C44E4(void *obj) {
    s32 i;

    if (lbl_805AC5F8 != 1) {
        lbl_805AB95C = 1;
        OSSetThreadPriority(&lbl_805AB980, lbl_80568C60.user);
        for (i = 0; i < 200000000; i++) {
            fn_80378084(&lbl_805AB980);
            if (lbl_805AB95C == 0) {
                break;
            }
        }
        if (i == 200000000) {
            fn_803CBADC("1060102: Internal Error: adxm_goto_mwidle_border");
        }
        OSSetThreadPriority(&lbl_805AB980, lbl_80568C60.main);
    }
}

void fn_803C45A0(void) {
    void *thread;

    lbl_805AB958--;
    if (lbl_805AB958 == 0) {
        thread = fn_80377644();
        OSSuspendThread(&lbl_805AC2C8);
        OSSetThreadPriority(thread, lbl_805AC5E0);
    }
}

void fn_803C460C(void) {
    int level;
    void *thread;
    s32 prio;

    if (lbl_805AB958 == 0) {
        level = OSDisableInterrupts();
        OSDisableScheduler();
        lbl_805AC5E4 = 1;
        thread = fn_80377644();
        prio = OSGetThreadPriority(thread);
        OSSetThreadPriority(thread, lbl_80568C60.user);
        lbl_805AC5E0 = prio;
        lbl_805AC5E4 = 0;
        OSEnableScheduler();
        OSRestoreInterrupts(level);
        fn_80378084(&lbl_805AC2C8);
    }
    lbl_805AB958++;
}

void fn_803C46C0(void) {
    fn_803CB28C();
}

void fn_803C46E0(void) {
    fn_8037DE8C();
}
