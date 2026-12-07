/* The event camera (UnkEventCamera_80171F80, class name unknown): the scene's camera path (.SNB)
 * played on a user camera mode. Split from Game/PjsEventActionScene.cpp (wave 52; see
 * Game/PjsEventActionScene.h). Definitions are in reverse address order. */
#define MATHTYPES_VEC2F_SET
#include "Game/PjsEventActionScene.h"

UnkEventCamera_80171F80::UnkEventCamera_80171F80()
    : m_data(0), m_resource(0), m_time(0.0f), m_finished(0), m_started(0) {
    m_name[0] = 0;
}

UnkEventCamera_80171F80::~UnkEventCamera_80171F80() {
    fn_80171ECC();
}

void UnkEventCamera_80171F80::fn_80171ECC() {
    if (m_resource != 0) {
        fn_801CEAD4(&m_request);
        fn_80009618(&m_mode);
        fn_80049B34(m_resource);
        m_resource = 0;
    }
}

/* Whether name ends in the extension ext (name inferred; the unit at 0x80228104 calls it). */
extern "C" bool fn_80171E74(const char *name, const char *ext) {
    const char *dot = strchr(name, '.');
    if (dot != 0 && fn_803AC8DC(dot, ext, 4) == 0) {
        return true;
    }
    return false;
}
extern const char lbl_805F4C60[];

/* The camera files' extension (the scene's IsSnbFile uses it too). */
const char lbl_805F4C60[] = ".SNB";

bool UnkEventCamera_80171F80::fn_80171DEC(UnkOneFile_8004CFB0 *archive, int index) {
    if (fn_80171E74(fn_8004CA28(archive, index), lbl_805F4C60)) {
        strcpy(m_name, fn_8004CA28(archive, index));
        fn_8004C358(archive, index, fn_80171B54, this);
        return true;
    }
    return false;
}

bool UnkEventCamera_80171F80::fn_80171DDC() {
    return m_data == 0;
}

void UnkEventCamera_80171F80::fn_80171DB8(float time) {
    m_time = time;
    fn_80171BA0();
}

/* Sets a user camera mode's angles of view (name inferred). */
inline void SetAngles(CameraModeUser *mode, const UnkVec2f_8000A9E8 &angles) {
    fn_8000D968(mode, &angles);
}

/* The angles are a named UnkVec2f_8000A9E8: retail builds it with the out-of-line constructor (0x80171D6C)
 * and keeps it above the start block's pointer temporaries, as a named local. UnkVec2f_8000A9E8's constructor
 * calling Set (MATHTYPES_VEC2F_SET, Game/MathTypes.h) is never expanded under -inline level=1. */
void UnkEventCamera_80171F80::fn_80171BA0() {
    Vec3f position;
    float step;
    if (m_time < 0.0f) {
        return;
    }
    if (!m_started) {
        m_mode = fn_80009704(0, 0);
        m_request = fn_801CED24(boost::shared_ptr<CameraMode>(m_mode), 0, 0, 0, 0, 0, 1);
        m_started = 1;
    }
    fn_80008E1C(&position, lbl_80580218.x, lbl_80580218.y, lbl_80580218.z);
    m_time = (int)m_time;
    fn_80010010(m_data, &position, m_time);
    UnkVec2f_8000A9E8 angles(fn_8000AB90(lbl_805E6838[0]), fn_8000AB90(lbl_805E6838[1]));
    SetAngles(m_mode.operator->(), angles);
    step = 1.0f / lbl_8057D6A0.m_frameRate;
    m_time -= step;
    if (fn_80011B7C(m_data, &m_time, &step) != 0) {
        m_finished = 1;
    }
}

void UnkEventCamera_80171F80::fn_80171B54(void *data, void *user) {
    UnkEventCamera_80171F80 *camera = (UnkEventCamera_80171F80 *)user;
    camera->m_resource = data;
    if (fn_80010648(camera->m_resource) != 0) {
        camera->m_data = fn_80011CE8(camera->m_resource, 2);
    }
}

// fn_80171B38: get end time
float UnkEventCamera_80171F80::fn_80171B38() {
    if (m_data != 0) {
        return m_data->m_endTime;
    }
    return 0.0f;
}

