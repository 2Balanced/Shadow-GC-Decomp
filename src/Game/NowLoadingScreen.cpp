/* UnkNowLoadingScreen_801E26C8 (class name inferred; see Game/NowLoading.h): the "Now Loading" screen that
 * CNowLoadingThread draws while a stage without a title loads. File name from the class; names
 * marked "(inferred)" are not original. Definitions are in reverse address order (deferred inlining
 * emits functions last-defined first).
 *
 * A translation unit of its own (wave 42): the game's NowLoading split held two objects. This
 * one's .rodata (the project name) and .sdata2 (the constants of Update, Load and the constructor)
 * each end on an 8-byte boundary ahead of Game/NowLoading.cpp's, which is why the RTTI name
 * "CNowLoadingThread" stands 7 bytes behind the project name in .rodata and "Task" behind the
 * float constants in .sdata2; compiled as one unit, GC/2.7 put both elsewhere. */
#include "Game/NowLoading.h"

#include <stdio.h>

#include <dolphin/types.h>
#include "size_assert.h"

/* The game state (struct name unknown; see Game/AdvMemoryCheck.cpp). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x50];
    /* 0x050 */ s32 m_frameRate; /* (meaning inferred) */
    /* 0x054 */ u8 field_0x54[0x58 - 0x54];
    /* 0x058 */ s32 m_language; /* indexes lbl_8051D528 */
    /* 0x05C */ u8 field_0x5C[0x150 - 0x5C];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* The language suffixes of the file names (see Game/TGi.h). */
extern const char *lbl_8051D528[];

class UnkCsdHandle_80042DF0 {
  public:
    UnkCsdHandle_80042DF0(const UnkCsdHandle_80042DF0 &other);
    ~UnkCsdHandle_80042DF0();

    /* 0x0 */ void *m_object;
};

extern "C" {
/* The time in ticks (behaviour inferred). */
u64 fn_80051A94(void);

/* CSD projects (see Game/TGi.h). */
void *fn_8003F8D4(void);
const char *fn_800423B8(void *arg0, const char *name, int arg2);
int fn_8036E114(Chao::CSD::UnkCProject_8003E808 *resource, const char *file);
UnkCsdHandle_80042DF0 fn_8036D598(Chao::CSD::UnkCProject_8003E808 *project, int arg1);
void fn_8036DA1C(Chao::CSD::UnkCProject_8003E808 *project, float dt);
void fn_8036D94C(Chao::CSD::UnkCProject_8003E808 *project);
}

/* The project of the "Now Loading" screen, before its language suffix. */
static const char lbl_804FF618[] = "csdFiles/Loading";

UnkNowLoadingScreen_801E26C8::UnkNowLoadingScreen_801E26C8() {
    m_time = 0.0f;
}

/* Copy propagation is off for this function: retail keeps the game state's address in r6 (the
 * register the suffix is loaded into), which GC/2.7 gives only to a named language local that
 * propagation does not fold back (wave 40, probes/Game_NowLoading.py rerun with the pragma). */
#pragma opt_propagation off
bool UnkNowLoadingScreen_801E26C8::fn_802BE410() {
    char path[0x20];
    s32 language = lbl_8057D6A0.m_language;
    sprintf(path, "%s%s", lbl_804FF618, lbl_8051D528[language]);
    m_loaded = fn_8036E114(&m_project, fn_800423B8(fn_8003F8D4(), path, 0)) != 0;
    if (m_loaded) {
        fn_8036D598(&m_project, 0);
    }
    return m_loaded;
}
#pragma opt_propagation reset

bool UnkNowLoadingScreen_801E26C8::fn_802BE374() {
    if (m_loaded) {
        float time = 1e-6f * fn_80051A94();
        fn_8036DA1C(&m_project, 1.0f / lbl_8057D6A0.m_frameRate);
        fn_8036D94C(&m_project);
        m_time = time;
    }
    return m_loaded;
}
