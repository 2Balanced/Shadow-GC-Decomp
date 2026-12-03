/* TPjsEventActionScene (class name from RTTI; vtable at 0x8052BA24, bases the empty
 * TPjsEventActionData and Task): one scene of a real-time event. It loads the scene's .ONE archive
 * (event\eventNNNN_sceneX.one, the next scene's file being checked as well), sorts the archive's
 * files by extension into the event camera (.SNB), the centre point (.CEN), a second camera file
 * (.SNN), the models of the event's characters and the models of the stage props, and then plays
 * them all on the event's clock (lbl_805EF2A8). The event manager (TPjsEventActionManager) creates
 * the scenes and drives the clock through the event state the units share
 * (Game/UnkEventState_80172EE8.cpp). File name inferred from the class. Names marked "(name
 * inferred)" are not original; the functions other units call keep their fn_ names. Definitions
 * are in reverse address order (deferred inlining emits functions last-defined first). The unit's
 * code reaches its .rodata through a pooled base address, so the linker keeps that section whole.
 * Wave 52 split the old range into six units (see Game/PjsEventActionScene.h); every section of
 * this one matches retail (checked by flipping it: the DOL differed only inside fn_80170C58).
 */
#include "Game/PjsEventActionScene.h"

/* The unreferenced constant block of the original headers at the start of .rodata (as in
 * GadgetModelInfo.cpp; the bytes are reproduced). */
static const float lbl_804C3668[19] = {
    0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f, 0.0f,
    0.0f, 1.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f, 0.0f, 0.0f,
};

/* The names of the scene's loading states (never read in this build; the link drops the table and
 * keeps the strings, which follow the constant block in retail's .rodata). */
static const char *s_statusNames[7] = {"Loading One",     "Load One Finish", "Loading Txd",
                                      "Load Txd Finish", "Loading Scene",   "Load Scene Finish",
                                      "Error(File not found)"};

/* The extensions and the prop tag the scene sorts its files by (the .SNB, .SNN and .CEN ones are
 * their units'). */
static const char s_asobiTag[] = "ASOBI";
static const char s_txdExtension[] = ".TXD";
static const char s_adbExtension[] = ".ADB";

/* Game/AdbManager.cpp: no texture-change frame pinned. */
void ResetTextureChangeTime();

const char *TPjsEventActionScene::s_taskName = "TPjsEventActionScene";

TPjsEventActionScene::TPjsEventActionScene(Task *parent, s32 scene)
    : Task(parent), m_scene(scene), m_startTime(0.0f), m_endTime(0.0f), m_time(0.0f),
      m_lastTime(0.0f), m_propTime(-1.0f), m_state(1), m_archive(0), m_visible(0), m_fileSize(0),
      m_retries(0), m_textures(0) {
    m_adb = 0;
    m_name = s_taskName;
    m_paused = 1;
    m_charas.m_scene = this;
    m_props.m_scene = this;
}

TPjsEventActionScene::~TPjsEventActionScene() {
    m_camera.Release();
    fn_8022890C(&m_snn);
    m_charas.Clear();
    m_props.Clear();
    m_asobi.Clear();
    Release();
    ResetTextureChangeTime();
}

bool TPjsEventActionScene::StartLoad() {
    char nextName[0x48];
    void *buffer;
    if (m_state != 1) {
        return false;
    }
    buffer = 0;
    char letter = 'A' + m_scene;
    sprintf(nextName, "event\\event%04d_scene%c.one", lbl_805EF2A0, letter + 1);
    sprintf(m_fileName, "event\\event%04d_scene%c.one", lbl_805EF2A0, letter);
    UnkFileSystem_800371D8 *fs = fn_800371D8();
    if (fs->m_exists(nextName)) {
        if (m_fileSize == 0) {
            s32 size = fn_80044E34(fn_800371D8(), m_fileName);
            s32 nextSize = fn_80044E34(fn_800371D8(), nextName);
            if (size > nextSize) {
                m_fileSize = size;
            } else {
                fn_803A953C("[%s]\x8e\x9f\x83\x56\x81\x5b\x83\x93\x82\xcc\x83\x54\x83\x43\x83\x59\x82\xc5\x8a\x6d\x95\xdb\n", m_fileName);
                m_fileSize = nextSize;
            }
            m_fileSize = fn_8004E85C(m_fileSize, 0x20);
        }
        fn_80049B14(0x40);
        buffer = fn_80049B90(m_fileSize, 2);
        fn_80049AF4();
        if (buffer == 0) {
            m_retries++;
            if (m_retries < 30) {
                fn_803A953C("[%s]\x82\xed\x82\xa8\x81\x41\x83\x7d\x83\x8d\x83\x62\x83\x4e\x82\xc5\x82\xab\x82\xc8\x82\xa2\n", m_fileName);
                return false;
            }
            buffer = fn_80049B90(m_fileSize, 1);
            if (buffer == 0) {
                return false;
            }
            fn_803A953C("[%s]\x82\xc5\x82\xe0\x81\x41\x82\xaa\x82\xf1\x82\xce\x82\xc1\x82\xbd\n", m_fileName);
        }
    }
    UnkOneFile_8004CFB0 *archive = (UnkOneFile_8004CFB0 *)operator new(0x58);
    if (archive != 0) {
        archive = fn_8004CFB0(archive, 0, 0);
    }
    m_archive = archive;
    fn_8004CC6C(m_archive, m_fileName, OnArchiveOpened, this, buffer, m_fileSize);
    m_state = 2;
    return true;
}

void TPjsEventActionScene::Release() {
    if (m_visible) {
        m_props.SetVisible(false);
        m_charas.SetVisible(false);
        if (m_propTime >= 0.0f) {
            m_asobi.SetVisible(false);
        } else {
            m_asobi.SetVisible(false);
        }
        m_visible = 0;
    }
    void *adb = m_adb;
    if (adb != 0) {
        fn_8004FE00(fn_80013BC4(), adb);
        m_adb = 0;
    }
    if (m_textures != 0) {
        fn_802E0600(m_textures);
    }
    if (m_archive != 0) {
        fn_8004CF68(m_archive, 1);
        m_archive = 0;
    }
}

void TPjsEventActionScene::OnArchiveOpened(void *user) {
    ((TPjsEventActionScene *)user)->m_state = 3;
}

bool TPjsEventActionScene::SortFiles() {
    int i;
    bool loadingTextures;
    if (m_state != 3 || !fn_8004CAF8(m_archive)) {
        m_state = 8;
        return false;
    }
    loadingTextures = false;
    int count = m_archive->m_header->m_count;
    for (i = 2; i < count + 2; i++) {
        if (IsTxdFile(fn_8004CA28(m_archive, i))) {
            fn_8004BF40(m_archive, i, OnTexturesLoaded, this);
            loadingTextures = true;
        } else if (IsAdbFile(fn_8004CA28(m_archive, i))) {
            fn_8004C358(m_archive, i, OnAdbLoaded, this);
        }
    }
    if (!loadingTextures) {
        m_state = 5;
        return true;
    }
    m_state = 4;
    return true;
}

void TPjsEventActionScene::OnTexturesLoaded(void *data, void *user) {
    TPjsEventActionScene *scene = (TPjsEventActionScene *)user;
    scene->m_textures = data;
    scene->m_state = 5;
    if (data != 0) {
        fn_80039618(fn_80014534(), data, 6);
    }
}

void TPjsEventActionScene::OnAdbLoaded(void *data, void *user) {
    ((TPjsEventActionScene *)user)->m_adb = fn_8004FE88(fn_80013BC4(), data);
}

bool TPjsEventActionScene::LoadFiles() {
    int i;
    if (m_state != 5 || !fn_8004CAF8(m_archive)) {
        m_state = 8;
        return false;
    }
    int count = m_archive->m_header->m_count;
    if (m_textures != 0) {
        fn_8048D0C4(m_textures);
    }
    for (i = 2; i < count + 2; i++) {
        if (IsTxdFile(fn_8004CA28(m_archive, i))) {
        } else if (IsSnbFile(fn_8004CA28(m_archive, i))) {
            m_camera.Load(m_archive, i);
        } else if (IsCenFile(fn_8004CA28(m_archive, i))) {
            fn_80329420(&m_cen, m_archive, i);
        } else if (IsSnnFile(fn_8004CA28(m_archive, i))) {
            fn_8022887C(&m_snn, m_archive, i);
        } else if (IsEventChara(fn_8004CA28(m_archive, i))) {
            m_charas.Load(m_archive, i);
        } else {
            bool isAsobi = fn_803AC6C0(fn_8004CA28(m_archive, i), s_asobiTag) != 0;
            if (isAsobi) {
                m_asobi.Load(m_archive, i);
            } else {
                m_props.Load(m_archive, i);
            }
        }
    }
    m_charas.LinkParts();
    m_state = 6;
    return true;
}

/* Shows or hides the scene's models (name inferred; the event manager calls it). */
extern "C" void fn_801712F4(TPjsEventActionScene *scene, bool visible) {
    if (visible != scene->m_visible) {
        scene->m_props.SetVisible(visible);
        scene->m_charas.SetVisible(visible);
        if (scene->m_propTime >= 0.0f) {
            scene->m_asobi.SetVisible(visible);
        } else {
            scene->m_asobi.SetVisible(false);
        }
        scene->m_visible = visible;
    }
}

void TPjsEventActionScene::Tick(float dt) {
    if (m_state == 7) {
        if (!m_paused) {
            float previous = lbl_805EF2A8;
            if (lbl_805EF2B5) {
                lbl_805EF2A8 = 30.0f * dt + previous;
            } else {
                lbl_805EF2A8 = 60.0f * dt + previous;
            }
            if (lbl_805EF2BC && lbl_805EF2A8 >= m_camera.GetEndTime()) {
                lbl_805EF2A8 = m_camera.GetEndTime() - 1.0f;
            }
            m_time = lbl_805EF2A8 - m_startTime;
            if (m_time < 0.0f) {
                m_time = 0.0f;
            } else if ((fn_80051734()->m_flags & 1) == 1) {
                m_propTime = m_time;
            }
            lbl_805E39A0 = lbl_805EF2A8;
            m_camera.SetTime(lbl_805EF2A8 + dt);
            if (fn_803290D0(&m_cen, lbl_805EF2A8)) {
                fn_80228844(&m_snn, lbl_805EF2A8);
                m_charas.Update(lbl_805EF2A8);
                m_props.Update(lbl_805EF2A8);
                m_asobi.Update(m_time - m_propTime);
                fn_80173CD4(fn_80170D8C(), m_scene, lbl_805EF2A8, previous);
                fn_8016F990()->Tick();
                m_lastTime = m_time;
            }
        }
    } else {
        UpdateLoading();
    }
}

/* Whether the scene plays and its camera has finished (name inferred; the event manager calls
 * it). */
extern "C" bool fn_80171124(TPjsEventActionScene *scene) {
    if (scene->m_state == 7) {
        if (scene->m_paused) {
            return false;
        }
        if (scene->m_camera.m_finished) {
            return true;
        }
    }
    return false;
}

void TPjsEventActionScene::UpdateLoading() {
    switch (m_state) {
    case 1:
        if (!lbl_805EF2B4 && StartLoad()) {
            lbl_805EF2B4 = 1;
        }
        break;
    case 3:
        SortFiles();
        break;
    case 5:
        LoadFiles();
        break;
    case 2:
    case 4:
    case 7:
        break;
    case 6:
        if (m_cen.m_state != 1 && !m_props.IsLoading() && !m_camera.IsLoading() &&
            !fn_80228874(&m_snn) && !m_charas.IsLoading() && fn_80170D8C()->m_state != 1 &&
            !m_asobi.IsLoading()) {
            UnkOneFile_8004CFB0 *archive = m_archive;
            if (archive != 0) {
                if (archive->m_busy != 0) {
                    return;
                }
                fn_8004CF68(archive, 1);
                m_archive = 0;
                lbl_805EF2B4 = 0;
            }
            m_state = 7;
            m_endTime = m_camera.GetEndTime();
        }
        break;
    }
}

bool TPjsEventActionScene::IsTxdFile(const char *name) {
    if (IsExtension(name, s_txdExtension)) {
        return true;
    }
    return false;
}

bool TPjsEventActionScene::IsSnbFile(const char *name) {
    if (IsExtension(name, lbl_805F4C60)) {
        return true;
    }
    return false;
}

bool TPjsEventActionScene::IsSnnFile(const char *name) {
    if (IsExtension(name, lbl_805F6F80)) {
        return true;
    }
    return false;
}

bool TPjsEventActionScene::IsCenFile(const char *name) {
    if (IsExtension(name, lbl_805F9CA8)) {
        return true;
    }
    return false;
}

bool TPjsEventActionScene::IsAdbFile(const char *name) {
    if (IsExtension(name, s_adbExtension)) {
        return true;
    }
    return false;
}

/* The stage's points (see Game/CenFile.cpp; name inferred; other units call it). */
extern "C" UnkObject_80170D8C *fn_80170D8C(void) {
    if (lbl_805EF29C == 0) {
        static u32 s_destructorLink[3];
        static u32 s_object[13];
        if (!lbl_805EF298) {
            __register_global_object(fn_80174228((UnkObject_80170D8C *)s_object), fn_801741E0,
                                     s_destructorLink);
            lbl_805EF298 = 1;
        }
        lbl_805EF29C = (UnkObject_80170D8C *)s_object;
    }
    return lbl_805EF29C;
}

/* Starts effect id at the frame name of every model of the scene, if start is set (name inferred;
 * the event manager calls it). */
/* NonMatching (register allocation only): retail has start r31, name r30, scene r29, the offset
 * r28, id r27 and the counter r26; GC/2.7 colours the four parameters last first (id r29). Wave 41:
 * copy propagation off, 24 rows to 22. Wave 51: retail colours start, name and scene first (19+
 * neighbours). Wave 52: its entry block copies the parameters in the order r3, r6, r4, r5 (ours
 * r3..r6; the entry block is not scheduled), so retail numbered id between scene and name;
 * colsim finds no single renumbering (closest five wrong). Tried: one counter for both loops, a
 * copy of id, the loop body as an inline helper (not expanded, the effect's weak_ptr temporary),
 * RefM replaced by a const reference (40 rows). */
extern "C" void fn_80170C58(TPjsEventActionScene *scene, const char *name, bool start, int id) {
    for (u32 i = 0; i < 64; i++) {
        UnkEventModel_80170A9C *model = scene->m_charas.m_models[i].m_model;
        if (model != 0) {
            RwFrame *const &frame = model->FindFrame(name);
            if (frame != 0 && start) {
                Mtx34f matrix;
                fn_8040C148(&matrix, &RefM(fn_800635A4(&frame->modelling)));
                fn_801D2B74(0, &matrix, id, 0);
            }
        }
    }
    for (u32 i = 0; i < 32; i++) {
        UnkEventModel_80170A9C *model = scene->m_props.m_props[i].m_model;
        if (model != 0) {
            RwFrame *const &frame = model->FindFrame(name);
            if (frame != 0 && start) {
                Mtx34f matrix;
                fn_8040C148(&matrix, &RefM(fn_800635A4(&frame->modelling)));
                fn_801D2B74(0, &matrix, id, 0);
            }
        }
    }
}
