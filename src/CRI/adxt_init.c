/* CRI ADX: ADXT initialisation and shutdown, 0x803B61F0-0x803B6464 (rodata 0x80514558-0x805145E0,
 * bss 0x805A5850-0x805A64B0). The file's banner, "ADXT/GC Ver.9.44 Build:Feb 28 2005 15:48:49",
 * opens its rodata; the three thread procedures are named after the thread names the init passes
 * with them. The ADXT handle table and the thread ids are globals the ADXT API (adxt.c) uses. */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);

extern void fn_803C2538(void);
extern void fn_803C4A38(void);
extern void fn_803C5180(void);
extern void fn_803C09F8(void);
extern void fn_803C8958(void);
extern void fn_803BC218(void);
extern void SVM_DelCbSvr(s32 id, s32 thrd);
extern void fn_803CB07C(void);
extern void fn_803B7760(void);
extern void fn_803BD100(void);
extern void fn_803C99A0(void);
extern void fn_803CAB40(void);
extern void fn_803CAC1C(void);
extern void fn_803BC1F8(void);
extern void fn_803BC238(void);
extern void fn_803BC268(void);
extern void fn_803CAC70(void);
extern void fn_803CAB94(void);
extern void fn_803C99F4(void);
extern void fn_803BD148(void);
extern void fn_803C0A40(void);
extern void fn_803B77B0(void);
extern void fn_803C5224(void);
extern void fn_803C4A58(void);
extern void fn_803C89FC(void);
extern void fn_803CB144(void);
extern void fn_803C4A18(void (*func)(void *obj, char *msg), void *obj);
extern void fn_803C8050(void (*func)(void *obj, char *msg), void *obj);
extern void SVM_SetCbSvrId(s32 id, s32 prio, s32 (*func)(void *obj), void *obj, char *name);
extern s32 SVM_SetCbSvr(s32 id, s32 (*func)(void *obj), void *obj, char *name);
extern void fn_803C14D8(s32 n);
extern void fn_803BD190(void);
extern void fn_803C1380(void);
extern void fn_803BD3E0(void);
extern void fn_803BD09C(char *msg);

static void fn_803B6440(void *obj, char *msg);
static void fn_803B641C(void *obj, char *msg);
static s32 adxt_exec_main_thrd(void *obj);
static s32 adxt_exec_tsvr(void *obj);
static s32 adxt_exec_fssvr(void *obj);

// lbl_80514558: adxt build
static const char lbl_80514558[] = "\nADXT/GC Ver.9.44 Build:Feb 28 2005 15:48:49\n\0Append: MW2407 GC20Apr2004Patch2\n";

s32 lbl_805A5850 = 0;
s32 lbl_805A5854 = 0;
s32 lbl_805A5858 = 0;
s32 lbl_805A585C = 0;
s32 lbl_805A5860 = 0;
s32 lbl_805A5864 = 0;
u8 lbl_805A5868[0xC40];
const char *lbl_805A64A8;
s32 lbl_805A64AC;

/* Never called, so the linker drops it. With small data off GC/2.7 lays out uninitialised globals
 * in the order the code first uses them; this puts the handle table ahead of the build string
 * pointer, as retail has them. */
static void adxt_init_order(void) {
    lbl_805A5868[0] = 0;
    lbl_805A64A8 = NULL;
}

void fn_803B61F0(void) {
    if (--lbl_805A5850 == 0) {
        fn_803C2538();
        fn_803C4A38();
        fn_803C5180();
        fn_803C09F8();
        fn_803C8958();
        fn_803BC218();
        SVM_DelCbSvr(2, 1);
        SVM_DelCbSvr(4, lbl_805A5860);
        SVM_DelCbSvr(5, lbl_805A5858);
        fn_803CB07C();
        fn_803B7760();
        fn_803BD100();
        fn_803C99A0();
        fn_803CAB40();
        fn_803CAC1C();
        fn_803BC1F8();
        fn_803BC238();
    }
}

void fn_803B6288(void) {
    lbl_805A64A8 = lbl_80514558;
    if (lbl_805A5850 == 0) {
        fn_803BC268();
        fn_803BC218();
        fn_803CAC70();
        fn_803CAB94();
        fn_803C99F4();
        fn_803BD148();
        fn_803C0A40();
        fn_803B77B0();
        fn_803C5224();
        fn_803C4A58();
        fn_803C89FC();
        fn_803CB144();
        fn_803C4A18(fn_803B6440, NULL);
        fn_803C8050(fn_803B641C, NULL);
        memset(lbl_805A5868, 0, sizeof(lbl_805A5868));
        SVM_SetCbSvrId(2, 1, adxt_exec_tsvr, NULL, "adxt_exec_tsvr");
        lbl_805A5860 = SVM_SetCbSvr(4, adxt_exec_fssvr, NULL, "adxt_exec_fssvr");
        lbl_805A5858 = SVM_SetCbSvr(5, adxt_exec_main_thrd, NULL, "adxt_exec_main_thrd");
        lbl_805A5864 = 0;
        lbl_805A585C = 0;
        fn_803C14D8(60);
        fn_803BC1F8();
    }
    lbl_805A5850++;
}

static s32 adxt_exec_fssvr(void *obj) {
    fn_803BD190();
    return 0;
}

static s32 adxt_exec_tsvr(void *obj) {
    fn_803C1380();
    return 0;
}

static s32 adxt_exec_main_thrd(void *obj) {
    fn_803BD3E0();
    return 0;
}

static void fn_803B641C(void *obj, char *msg) {
    fn_803BD09C(msg);
}

static void fn_803B6440(void *obj, char *msg) {
    fn_803BD09C(msg);
}

