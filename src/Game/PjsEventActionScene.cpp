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
 * Wave 52 split the old range into six units (see Game/PjsEventActionScene.h); the unit links
 * since wave 53 (fn_80170C58's const id).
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
// lbl_805F4C28: asobi tag
static const char lbl_805F4C28[] = "ASOBI";
// lbl_805F4C30: txd extension
static const char lbl_805F4C30[] = ".TXD";
// lbl_805F4C38: adb extension
static const char lbl_805F4C38[] = ".ADB";

/* Game/AdbManager.cpp: no texture-change frame pinned. */
void fn_8005001C();

const char *TPjsEventActionScene::lbl_805E6810 = "TPjsEventActionScene";

TPjsEventActionScene::TPjsEventActionScene(Task *parent, s32 scene)
    : Task(parent), m_scene(scene), m_startTime(0.0f), m_endTime(0.0f), m_time(0.0f),
      m_lastTime(0.0f), m_propTime(-1.0f), m_state(1), m_archive(0), m_visible(0), m_fileSize(0),
      m_retries(0), m_textures(0) {
    m_adb = 0;
    m_name = lbl_805E6810;
    m_paused = 1;
    m_charas.m_scene = this;
    m_props.m_scene = this;
}

TPjsEventActionScene::~TPjsEventActionScene() {
    m_camera.fn_80171ECC();
    fn_8022890C(&m_snn);
    m_charas.fn_80172C98();
    m_props.fn_80172468();
    m_asobi.fn_80172468();
    fn_801716EC();
    fn_8005001C();
}

// fn_801717BC: start load
bool TPjsEventActionScene::fn_801717BC() {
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
    fn_8004CC6C(m_archive, m_fileName, fn_801716E0, this, buffer, m_fileSize);
    m_state = 2;
    return true;
}

void TPjsEventActionScene::fn_801716EC() {
    if (m_visible) {
        m_props.fn_80172064(false);
        m_charas.fn_8017262C(false);
        if (m_propTime >= 0.0f) {
            m_asobi.fn_80172064(false);
        } else {
            m_asobi.fn_80172064(false);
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

// fn_801716E0: on archive opened
void TPjsEventActionScene::fn_801716E0(void *user) {
    ((TPjsEventActionScene *)user)->m_state = 3;
}

// fn_801715C8: sort files
bool TPjsEventActionScene::fn_801715C8() {
    int i;
    bool loadingTextures;
    if (m_state != 3 || !fn_8004CAF8(m_archive)) {
        m_state = 8;
        return false;
    }
    loadingTextures = false;
    int count = m_archive->m_header->m_count;
    for (i = 2; i < count + 2; i++) {
        if (fn_80170F94(fn_8004CA28(m_archive, i))) {
            fn_8004BF40(m_archive, i, fn_80171580, this);
            loadingTextures = true;
        } else if (fn_80170DF8(fn_8004CA28(m_archive, i))) {
            fn_8004C358(m_archive, i, fn_80171544, this);
        }
    }
    if (!loadingTextures) {
        m_state = 5;
        return true;
    }
    m_state = 4;
    return true;
}

void TPjsEventActionScene::fn_80171580(void *data, void *user) {
    TPjsEventActionScene *scene = (TPjsEventActionScene *)user;
    scene->m_textures = data;
    scene->m_state = 5;
    if (data != 0) {
        fn_80039618(fn_80014534(), data, 6);
    }
}

// fn_80171544: on adb loaded
void TPjsEventActionScene::fn_80171544(void *data, void *user) {
    ((TPjsEventActionScene *)user)->m_adb = fn_8004FE88(fn_80013BC4(), data);
}

bool TPjsEventActionScene::fn_80171378() {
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
        if (fn_80170F94(fn_8004CA28(m_archive, i))) {
        } else if (fn_80170F2C(fn_8004CA28(m_archive, i))) {
            m_camera.fn_80171DEC(m_archive, i);
        } else if (fn_80170E5C(fn_8004CA28(m_archive, i))) {
            fn_80329420(&m_cen, m_archive, i);
        } else if (fn_80170EC4(fn_8004CA28(m_archive, i))) {
            fn_8022887C(&m_snn, m_archive, i);
        } else if (fn_80172EB8(fn_8004CA28(m_archive, i))) {
            m_charas.fn_801729F0(m_archive, i);
        } else {
            bool isAsobi = fn_803AC6C0(fn_8004CA28(m_archive, i), lbl_805F4C28) != 0;
            if (isAsobi) {
                m_asobi.fn_80172248(m_archive, i);
            } else {
                m_props.fn_80172248(m_archive, i);
            }
        }
    }
    m_charas.fn_80172930();
    m_state = 6;
    return true;
}

/* Shows or hides the scene's models (name inferred; the event manager calls it). */
extern "C" void fn_801712F4(TPjsEventActionScene *scene, bool visible) {
    if (visible != scene->m_visible) {
        scene->m_props.fn_80172064(visible);
        scene->m_charas.fn_8017262C(visible);
        if (scene->m_propTime >= 0.0f) {
            scene->m_asobi.fn_80172064(visible);
        } else {
            scene->m_asobi.fn_80172064(false);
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
            if (lbl_805EF2BC && lbl_805EF2A8 >= m_camera.fn_80171B38()) {
                lbl_805EF2A8 = m_camera.fn_80171B38() - 1.0f;
            }
            m_time = lbl_805EF2A8 - m_startTime;
            if (m_time < 0.0f) {
                m_time = 0.0f;
            } else if ((fn_80051734()->m_flags & 1) == 1) {
                m_propTime = m_time;
            }
            lbl_805E39A0 = lbl_805EF2A8;
            m_camera.fn_80171DB8(lbl_805EF2A8 + dt);
            if (fn_803290D0(&m_cen, lbl_805EF2A8)) {
                fn_80228844(&m_snn, lbl_805EF2A8);
                m_charas.fn_80172560(lbl_805EF2A8);
                m_props.fn_80171FE0(lbl_805EF2A8);
                m_asobi.fn_80171FE0(m_time - m_propTime);
                fn_80173CD4(fn_80170D8C(), m_scene, lbl_805EF2A8, previous);
                fn_8016F990()->fn_80328290();
                m_lastTime = m_time;
            }
        }
    } else {
        fn_80170FF8();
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

// fn_80170FF8: update loading
void TPjsEventActionScene::fn_80170FF8() {
    switch (m_state) {
    case 1:
        if (!lbl_805EF2B4 && fn_801717BC()) {
            lbl_805EF2B4 = 1;
        }
        break;
    case 3:
        fn_801715C8();
        break;
    case 5:
        fn_80171378();
        break;
    case 2:
    case 4:
    case 7:
        break;
    case 6:
        if (m_cen.m_state != 1 && !m_props.fn_80172400() && !m_camera.fn_80171DDC() &&
            !fn_80228874(&m_snn) && !m_charas.fn_80172C30() && fn_80170D8C()->m_state != 1 &&
            !m_asobi.fn_80172400()) {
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
            m_endTime = m_camera.fn_80171B38();
        }
        break;
    }
}

// fn_80170F94: is txd file
bool TPjsEventActionScene::fn_80170F94(const char *name) {
    if (IsExtension(name, lbl_805F4C30)) {
        return true;
    }
    return false;
}

// fn_80170F2C: is snb file
bool TPjsEventActionScene::fn_80170F2C(const char *name) {
    if (IsExtension(name, lbl_805F4C60)) {
        return true;
    }
    return false;
}

// fn_80170EC4: is snn file
bool TPjsEventActionScene::fn_80170EC4(const char *name) {
    if (IsExtension(name, lbl_805F6F80)) {
        return true;
    }
    return false;
}

// fn_80170E5C: is cen file
bool TPjsEventActionScene::fn_80170E5C(const char *name) {
    if (IsExtension(name, lbl_805F9CA8)) {
        return true;
    }
    return false;
}

// fn_80170DF8: is adb file
bool TPjsEventActionScene::fn_80170DF8(const char *name) {
    if (IsExtension(name, lbl_805F4C38)) {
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
/* The effect id is a const parameter (wave 53): GC/2.7 then copies the parameters in retail's order
 * (r3, r6, r4, r5) and colours them as retail does (start r31, name r30, scene r29, id r27); a u32
 * id does the same. Every non-const form tried in waves 41 to 52 left the registers reversed. */
extern "C" void fn_80170C58(TPjsEventActionScene *scene, const char *name, bool start,
                            const int id) {
    for (u32 i = 0; i < 64; i++) {
        UnkEventModel_80170A9C *model = scene->m_charas.m_models[i].m_model;
        if (model != 0) {
            RwFrame *const &frame = model->fn_8016F67C(name);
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
            RwFrame *const &frame = model->fn_8016F67C(name);
            if (frame != 0 && start) {
                Mtx34f matrix;
                fn_8040C148(&matrix, &RefM(fn_800635A4(&frame->modelling)));
                fn_801D2B74(0, &matrix, id, 0);
            }
        }
    }
}
