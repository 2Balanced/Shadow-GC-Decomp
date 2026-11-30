/* CRI ADX: ADXGCSDK, the GameCube SDK glue (0x803C4700..0x803C4A78, wave 45, share c2).
 * The banner "ADXGCSDK Ver.20Apr2004Patch2" (0x805159B8, after 7 bytes of padding that close the
 * ADXGC file) starts its .rodata. Its first function registers the two CVFS devices ("MFS", the
 * memory file system, and "GCD", the DVD) and makes "GCD" the default device, then starts the
 * DVD layer; the rest forward the ADX play-device calls to the DTX/AXRNA layer of the next
 * share (0x803CDAB8..0x803CF374) one to one.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"

typedef void (*CvFsErrFunc)(void *obj, const char *msg);
void fn_803C6B98(CvFsErrFunc func, void *obj);                    /* CVFS: error callback */
void cvFsAddDev(const char *name, void *(*getif)(void), void *obj); /* CVFS: adds a device */
void cvFsSetDefDev(const char *name);                               /* CVFS: default device */
void *fn_803CC9BC(void); /* the memory file system's interface */
void *fn_803CDA4C(void); /* the DVD file system's interface */
void fn_803CDAB8(void *a, void *b, void *c, void *d);

s32 fn_803CDB70(void *hn);
void fn_803CDB88(void *hn);
void fn_803CDB80(void *hn);
void fn_803CDB90(void *hn);
void fn_803CDBA0(void *hn);
void fn_803CDC54(void *hn);
void fn_803CDD00(void *hn);
void fn_803CDE54(void *hn);
void fn_803CDE64(void *hn);
void fn_803CE534(void *hn);
void fn_803CE58C(void *hn);
void fn_803CE600(void *hn, s32 x);
void fn_803CE78C(void *hn, s32 x);
void fn_803CE990(void *hn);
void fn_803CEA60(void *hn);
void fn_803CF374(void *hn);
void fn_803CF1E0(void *hn);
void fn_803CF300(void *hn);

static const char lbl_805159B8[] = "\nADXGCSDK Ver.20Apr2004Patch2 Build:Feb 28 2005 15:49:05\n";
const char *const volatile lbl_805159F4 = lbl_805159B8;

void fn_803C47C0(void *obj, const char *msg);

void fn_803C4700(void **param) {
    lbl_805159F4;
    fn_803C6B98(fn_803C47C0, NULL);
    cvFsAddDev("MFS", fn_803CC9BC, NULL);
    fn_803C6B98(fn_803C47C0, NULL);
    cvFsAddDev("GCD", fn_803CDA4C, NULL);
    cvFsSetDefDev("GCD");
    if (param != NULL) {
        fn_803CDAB8(NULL, NULL, NULL, param[0]);
    } else {
        fn_803CDAB8(NULL, NULL, NULL, NULL);
    }
}

void fn_803C47C0(void *obj, const char *msg) {
    fn_803BD09C(msg);
}

s32 fn_803C4808(void *hn);

s32 fn_803C47E4(void **hn) {
    return fn_803C4808(hn[3]);
}

s32 fn_803C4808(void *hn) {
    return fn_803CDB70(hn);
}

s32 fn_803C4828(void *hn) {
    fn_803CDB88(hn);
    return 0;
}

void fn_803C484C(void *hn) {
}

void fn_803C4850(void *hn) {
    fn_803CDB80(hn);
}

void fn_803C4870(void *hn) {
    fn_803CDB90(hn);
}

void fn_803C4890(void *hn) {
}

void fn_803C4894(void *hn) {
    fn_803CDBA0(hn);
}

void fn_803C48B4(void *hn) {
    fn_803CDC54(hn);
}

void fn_803C48D4(void *hn) {
    fn_803CDD00(hn);
}

void fn_803C48F4(void *hn) {
    fn_803CDE54(hn);
}

void fn_803C4914(void *hn) {
    fn_803CDE64(hn);
}

void fn_803C4934(void *hn) {
    fn_803CE534(hn);
}

void fn_803C4954(void *hn) {
    fn_803CE58C(hn);
}

void fn_803C4974(void *hn, s32 x) {
    fn_803CE600(hn, x);
}

void fn_803C4994(void *hn, s32 x) {
    fn_803CE78C(hn, x);
}

void fn_803C49B4(void *hn) {
    fn_803CE600(hn, 0);
    fn_803CE78C(hn, 0);
    fn_803CE990(hn);
}

void fn_803C49F8(void *hn) {
    fn_803CEA60(hn);
}

void fn_803C4A18(void *hn) {
    fn_803CF374(hn);
}

void fn_803C4A38(void *hn) {
    fn_803CF1E0(hn);
}

void fn_803C4A58(void *hn) {
    fn_803CF300(hn);
}
