/* The props of an event scene (UnkEventPropList_8017251C, class name unknown) and the event's
 * task holder fn_801723E0. Split from Game/PjsEventActionScene.cpp (wave 52; see
 * Game/PjsEventActionScene.h). Definitions are in reverse address order. */
#include "Game/PjsEventActionScene.h"

UnkEventPropList_8017251C::UnkEventPropList_8017251C() {
    memset(m_props, 0, sizeof(m_props));
    m_previousTime = 0.0f;
    m_time = 0.0f;
}

UnkEventPropList_8017251C::~UnkEventPropList_8017251C() {
    fn_80172468();
}

void UnkEventPropList_8017251C::fn_80172468() {
    UnkEventProp *prop;
    for (int i = 0; i < 32; i++) {
        prop = &m_props[i];
        if (prop->m_name[0] != 0) {
            delete prop->m_model;
            prop->m_model = 0;
            prop->m_name[0] = 0;
        }
    }
}

bool UnkEventPropList_8017251C::fn_80172400() {
    for (int i = 0; i < 32; i++) {
        if (m_props[i].m_model != 0 && m_props[i].m_model->fn_8016FEC4()) {
            return true;
        }
    }
    return false;
}

/* The event's task holder (name inferred; other units call it). */
extern "C" UnkEventHolder_801723E0 *fn_801723E0(void) {
    if (lbl_805EF294 == 0) {
        static u32 s_object[4];
        lbl_805EF294 = (UnkEventHolder_801723E0 *)s_object;
    }
    return lbl_805EF294;
}

bool UnkEventPropList_8017251C::fn_80172248(UnkOneFile_8004CFB0 *archive, int index) {
    const char *name = fn_8004CA28(archive, index);
    if (IsExtension(name, ".DFF")) {
        fn_801720D8(name)->m_model->fn_80170730(archive, index);
    } else if (IsExtension(fn_8004CA28(archive, index), ".MTN")) {
        UnkEventProp *prop = fn_801720D8(name);
        prop->m_model->fn_80170540(archive, index, 0, fn_80329524(name));
    } else if (IsExtension(fn_8004CA28(archive, index), ".BON")) {
        fn_801720D8(name)->m_model->fn_801703EC(archive, index);
    } else {
        fn_80174250(fn_801723E0(), "[%s]...\x83\x77\x83\x93\x82\xc8\x83\x66\x81\x5b\x83\x5e\x82\xaa\x83\x49\x83\x75\x83\x57\x83\x46\x83\x4e\x83\x67\x82\xc6\x82\xb5\x82\xc4\x93\xc7\x82\xdc\x82\xea\x82\xc4\x82\xe9\x89\xc2\x94\x5c\x90\xab\x82\xa0\x82\xe8", name);
        return false;
    }
    return true;
}

UnkEventProp *UnkEventPropList_8017251C::fn_801720D8(const char *name) {
    UnkEventProp *prop;
    int i;
    int free = -1;
    const char *base = fn_802DFAB4(fn_801702E4(), name);
    char *copy = CopyBaseName(base);
    char *tag = fn_803AC6C0(copy, lbl_805ED3D0);
    if (tag != 0) {
        *tag = 0;
    }
    for (i = 0; i < 32; i++) {
        prop = &m_props[i];
        if (prop->m_name[0] == 0) {
            if (free < 0) {
                free = i;
            }
        } else if (strcmp(prop->m_name, copy) == 0) {
            fn_80049B34(copy);
            return prop;
        }
    }
    if (free < 0) {
        fn_80049B34(copy);
        return 0;
    }
    prop = &m_props[free];
    strcpy(prop->m_name, copy);
    fn_80049B34(copy);
    m_props[free].m_model = new UnkEventModel_80170A9C(prop->m_name, m_scene);
    return prop;
}

void UnkEventPropList_8017251C::fn_80172064(bool visible) {
    for (int i = 0; i < 32; i++) {
        UnkEventProp *prop = &m_props[i];
        if (prop->m_name[0] != 0 && prop->m_model != 0) {
            if (visible) {
                prop->m_model->fn_8016F88C();
            } else {
                prop->m_model->fn_8016F7F4();
            }
        }
    }
}

void UnkEventPropList_8017251C::fn_80171FE0(float time) {
    if (time < 0.0f) {
        time = 0.0f;
    }
    m_previousTime = m_time;
    m_time = time;
    for (int i = 0; i < 32; i++) {
        UnkEventProp *prop = &m_props[i];
        if (prop->m_name[0] != 0 && prop->m_model != 0) {
            prop->m_model->fn_8016FAAC(m_previousTime, m_time);
        }
    }
}

