/* The event camera (UnkEventCamera_80171F80, class name unknown): the scene's camera path (.SNB)
 * played on a user camera mode. Split from Game/PjsEventActionScene.cpp (wave 52; see
 * Game/PjsEventActionScene.h). Definitions are in reverse address order. */
#include "Game/PjsEventActionScene.h"

UnkEventCamera_80171F80::UnkEventCamera_80171F80()
    : m_data(0), m_resource(0), m_time(0.0f), m_finished(0), m_started(0) {
    m_name[0] = 0;
}

UnkEventCamera_80171F80::~UnkEventCamera_80171F80() {
    Release();
}

void UnkEventCamera_80171F80::Release() {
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

bool UnkEventCamera_80171F80::Load(UnkOneFile_8004CFB0 *archive, int index) {
    if (fn_80171E74(fn_8004CA28(archive, index), lbl_805F4C60)) {
        strcpy(m_name, fn_8004CA28(archive, index));
        fn_8004C358(archive, index, OnLoaded, this);
        return true;
    }
    return false;
}

bool UnkEventCamera_80171F80::IsLoading() {
    return m_data == 0;
}

void UnkEventCamera_80171F80::SetTime(float time) {
    m_time = time;
    Update();
}

/* Sets a user camera mode's angles of view (name inferred). */
inline void SetAngles(CameraModeUser *mode, const Vec2f &angles) {
    fn_8000D968(mode, &angles);
}

/* NonMatching (stack slots only, 15 rows): retail has the Vec2f temporary at 0x24, above the three
 * shared/weak_ptr temporaries (0x1C, 0x14, 0x0C); GC/2.7 puts it below them. By the frame rule
 * (docs/research-notes.md, "How GC/2.7 colours saved registers") the Vec2f was a named local or the
 * pointer temporaries belonged to expanded inline functions. Wave 51: a named Vec2f expands its
 * constructor (retail calls it out of line); a const reference, a direct call or a by-value
 * SetAngles do not help. Wave 52: the start block as an inline helper is not expanded (76 rows),
 * fn_80009704 or fn_801CED24 behind inline wrappers change the code (26 and 40 rows). */
void UnkEventCamera_80171F80::Update() {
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
    SetAngles(m_mode.operator->(), Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1])));
    step = 1.0f / lbl_8057D6A0.m_frameRate;
    m_time -= step;
    if (fn_80011B7C(m_data, &m_time, &step) != 0) {
        m_finished = 1;
    }
}

void UnkEventCamera_80171F80::OnLoaded(void *data, void *user) {
    UnkEventCamera_80171F80 *camera = (UnkEventCamera_80171F80 *)user;
    camera->m_resource = data;
    if (fn_80010648(camera->m_resource) != 0) {
        camera->m_data = fn_80011CE8(camera->m_resource, 2);
    }
}

float UnkEventCamera_80171F80::GetEndTime() {
    if (m_data != 0) {
        return m_data->m_endTime;
    }
    return 0.0f;
}

