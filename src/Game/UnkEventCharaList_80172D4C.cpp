/* The characters of an event scene (UnkEventCharaList_80172D4C, class name unknown) and the table
 * of the event characters' models. Split from Game/PjsEventActionScene.cpp (wave 52; see
 * Game/PjsEventActionScene.h). Definitions are in reverse address order. */
#include "Game/PjsEventActionScene.h"

static const UnkEventChara lbl_804C39E0[56] = {
    {"BKBOSS!2C", 6, 1.0f},
    {"BKBOSS!4C", 6, 1.0f},
    {"BKGIANT", 6, 1.0f},
    {"BKSOLDIER", 6, 1.0f},
    {"BKWINGL", 6, 1.0f},
    {"BKWINGS", 6, 1.0f},
    {"SHADOW!ROBOT", 6, 1.0f},
    {"SOLDIERS!GRIP", 6, 1.0f},
    {"SOLDIERS", 6, 1.0f},
    {"SOLDIER!ARMED", 6, 1.0f},
    {"SOLDIER!GRIP", 6, 1.0f},
    {"SOLDIERO", 6, 1.0f},
    {"SOLDIER", 6, 1.0f},
    {"AMYL", 6, 1.0f},
    {"AMY", 6, 1.0f},
    {"BEE", 6, 1.0f},
    {"BKLARVA", 6, 1.0f},
    {"BLACKDOOMG", 13, 1.0f},
    {"BLACKDOOMN", 6, 1.0f},
    {"DOOMSEYE", 6, 1.0f},
    {"EFFSUPERSHADOW", 13, 1.0f},
    {"EGGMANGC", 6, 1.0f},
    {"EGGMANL", 6, 1.0f},
    {"EGGMAN", 6, 1.0f},
    {"ESPIOGC", 6, 1.0f},
    {"ESPIO", 6, 1.0f},
    {"EV!DAITORYO", 6, 1.0f},
    {"EV!GERALD", 6, 1.0f},
    {"EV!MARIA", 6, 1.0f},
    {"EV!OPERATOR!A", 6, 1.0f},
    {"EV!OPERATOR!B", 6, 1.0f},
    {"EV!OPERATOR!C", 6, 1.0f},
    {"EV!OPERATOR!D", 6, 1.0f},
    {"EV!OPERATOR!E", 6, 1.0f},
    {"EV!OPERATOR!F", 6, 1.0f},
    {"EV!OPERATOR!G", 6, 1.0f},
    {"EV!OPERATOR!H", 6, 1.0f},
    {"EV!OPERATOR!O", 6, 1.0f},
    {"EV!SIREIKAN1", 6, 1.0f},
    {"EV!SIREIKAN2", 6, 1.0f},
    {"KNUCKLESL", 6, 1.0f},
    {"KNUCKLES", 6, 1.0f},
    {"OMEGA", 6, 1.0f},
    {"ROUGEL2", 6, 1.0f},
    {"ROUGEL", 6, 1.0f},
    {"ROUGE", 6, 1.0f},
    {"SUPERSHADOW", 6, 1.0f},
    {"SUPERSHABE", 6, 1.0f},
    {"SHADOWL", 6, 1.0f},
    {"SHADOW", 6, 1.0f},
    {"SONICL", 6, 1.0f},
    {"SONIC", 6, 1.0f},
    {"TAILSGC", 6, 1.0f},
    {"TAILSL", 6, 1.0f},
    {"TAILS", 6, 1.0f},
    {"VECTOR", 6, 1.0f},
};


/* The parts of the characters' models (name inferred). */
static const char *lbl_8052BA58[4] = {"", "CHEEK", "EYEL", "HEAD"};

/* The tag of the cloned parts (name inferred). */
const char *lbl_805E6830 = "CLONE";

int fn_80172E24(const char *name);

/* Whether name is an event character's model (name inferred). */
// fn_80172EB8: is event chara
bool fn_80172EB8(const char *name) {
    if (fn_80172E24(name) != -1) {
        return true;
    }
    return false;
}

/* The index of the event character whose model name is in name, or -1 (name inferred). */
// fn_80172E24: get event chara
int fn_80172E24(const char *name) {
    int i;
    const char *base = fn_802DFAB4(fn_801702E4(), name);
    for (i = 0; i < 56; i++) {
        if (fn_803AC6C0(name, lbl_804C39E0[i].m_name) != 0) {
            return i;
        }
        if (fn_803AC6C0(base, lbl_804C39E0[i].m_name) != 0) {
            return i;
        }
    }
    return -1;
}

int UnkEventCharaList_80172D4C::fn_80172D90(const char *name) {
    int i;
    const char *base = fn_802DFAB4(fn_801702E4(), name);
    for (i = 1; i < 4; i++) {
        if (fn_803AC6C0(name, lbl_8052BA58[i]) != 0) {
            return i;
        }
        if (fn_803AC6C0(base, lbl_8052BA58[i]) != 0) {
            return i;
        }
    }
    return 0;
}

UnkEventCharaList_80172D4C::UnkEventCharaList_80172D4C() {
    memset(m_models, 0, sizeof(m_models));
    m_previousTime = 0.0f;
    m_time = 0.0f;
}

UnkEventCharaList_80172D4C::~UnkEventCharaList_80172D4C() {
    fn_80172C98();
}

void UnkEventCharaList_80172D4C::fn_80172C98() {
    UnkEventCharaModel *model;
    for (int i = 0; i < 64; i++) {
        model = &m_models[i];
        if (model->m_name[0] != 0) {
            delete model->m_model;
            model->m_model = 0;
            model->m_name[0] = 0;
        }
    }
}

bool UnkEventCharaList_80172D4C::fn_80172C30() {
    for (int i = 0; i < 64; i++) {
        if (m_models[i].m_model != 0 && m_models[i].m_model->fn_8016FEC4()) {
            return true;
        }
    }
    return false;
}

bool UnkEventCharaList_80172D4C::fn_801729F0(UnkOneFile_8004CFB0 *archive, int index) {
    const char *name = fn_8004CA28(archive, index);
    if (IsExtension(name, ".DFF")) {
        UnkEventCharaModel *model = fn_801726A0(name);
        model->m_model->fn_80170730(archive, index);
        model->m_model->m_layer = lbl_804C39E0[fn_80172E24(name)].m_kind;
        model->m_model->m_brightness = lbl_804C39E0[fn_80172E24(name)].m_brightness;
    } else if (IsExtension(fn_8004CA28(archive, index), ".MTN")) {
        UnkEventCharaModel *model = fn_801726A0(name);
        model->m_model->fn_80170540(archive, index, fn_80172868(name), fn_80329524(name));
    } else if (IsExtension(fn_8004CA28(archive, index), ".BON")) {
        fn_801726A0(name)->m_model->fn_801703EC(archive, index);
    } else if (IsExtension(fn_8004CA28(archive, index), ".DMA")) {
        fn_801726A0(name)->m_model->fn_8017061C(archive, index);
    } else {
        return false;
    }
    return true;
}

// fn_80172930: link parts
void UnkEventCharaList_80172D4C::fn_80172930() {
    for (int i = 0; i < 64; i++) {
        UnkEventCharaModel *model = &m_models[i];
        if (model->m_name[0] != 0 && model != 0) {
            UnkEventModel_80170A9C *target;
            /* The walk as a byte offset of its own: retail numbers the offset below the m_chara load
             * (r4 against r3), which the strength-reduced index does not give (wave 52). */
            u32 offset = 0;
            for (int j = 0; j < 64; j++, offset += sizeof(UnkEventCharaModel)) {
                UnkEventCharaModel *other = (UnkEventCharaModel *)((u8 *)m_models + offset);
                if (other->m_name[0] != 0 && other != model && model->m_chara == other->m_chara &&
                    other->m_part == 0) {
                    target = other->m_model;
                    goto found;
                }
            }
            target = 0;
        found:
            if (target != 0) {
                model->m_model->fn_8016F7D0(target, 30);
            }
        }
    }
}

// fn_80172868: get clone number
int UnkEventCharaList_80172D4C::fn_80172868(const char *name) {
    int number = 0;
    char *copy = CopyBaseName(name);
    char *tag = fn_803AC6C0(copy, lbl_805E6830);
    if (tag != 0) {
        number = (tag[5] - '0') * 10 + tag[6] - '0';
    }
    fn_80049B34(copy);
    return number;
}

/* A heap copy of a character's file name without its extension and its !LOCATOR, clone and part
 * tags (name inferred). CopyBaseName's body is written out here: an inline calling another inline
 * is never expanded, and with the copy a local of this expansion the first tag cut has no copy of
 * the result in its block (wave 53; it took Find from 5 rows to 2). */
inline char *CopyCharaName(const char *name) {
    char *copy;
    char *tag;
    if (name != 0) {
        u32 length = strlen(name);
        copy = (char *)fn_80049B90(length + 1, 2);
        strcpy(copy, name);
        for (u32 j = length - 1; j > 0; j--) {
            if (copy[j] == '.') {
                copy[j] = 0;
            }
        }
    } else {
        copy = 0;
    }
    tag = fn_803AC6C0(copy, "!LOCATOR");
    if (tag != 0) {
        *tag = 0;
    }
    tag = fn_803AC6C0(copy, lbl_805E6830);
    if (tag != 0) {
        *tag = 0;
    }
    tag = fn_803AC6C0(copy, lbl_805ED3D0);
    if (tag != 0) {
        *tag = 0;
    }
    return copy;
}

/* The character's kind is stored through m_models[free] (wave 53): its store then waits for the
 * address and GetPart's argument is set before this, as in retail (through model, the front end
 * moves this first). */
UnkEventCharaModel *UnkEventCharaList_80172D4C::fn_801726A0(const char *name) {
    UnkEventCharaModel *model;
    int i;
    int free;
    const char *base;
    char *copy;
    free = -1;
    base = fn_802DFAB4(fn_801702E4(), name);
    copy = CopyCharaName(base);
    for (i = 0; i < 64; i++) {
        if (m_models[i].m_name[0] == 0) {
            if (free < 0) {
                free = i;
            }
        } else if (strcmp(m_models[i].m_name, copy) == 0) {
            fn_80049B34(copy);
            return &m_models[i];
        }
    }
    if (free < 0) {
        fn_80049B34(copy);
        return 0;
    }
    model = &m_models[free];
    strcpy(model->m_name, copy);
    m_models[free].m_chara = fn_80172E24(copy);
    model->m_part = fn_80172D90(copy);
    fn_80049B34(copy);
    m_models[free].m_model = new UnkEventModel_80170A9C(model->m_name, m_scene);
    return model;
}

void UnkEventCharaList_80172D4C::fn_8017262C(bool visible) {
    for (int i = 0; i < 64; i++) {
        UnkEventCharaModel *model = &m_models[i];
        if (model->m_name[0] != 0 && model->m_model != 0) {
            if (visible) {
                model->m_model->fn_8016F88C();
            } else {
                model->m_model->fn_8016F7F4();
            }
        }
    }
}

void UnkEventCharaList_80172D4C::fn_80172560(float time) {
    m_previousTime = m_time;
    m_time = time;
    for (int i = 0; i < 64; i++) {
        UnkEventCharaModel *model = &m_models[i];
        if (model->m_name[0] != 0 && model->m_model != 0 && model->m_part == 0) {
            model->m_model->fn_8016FAAC(m_previousTime, m_time);
        }
    }
    for (int i = 0; i < 64; i++) {
        UnkEventCharaModel *model = &m_models[i];
        if (model->m_name[0] != 0 && model->m_model != 0 && model->m_part != 0) {
            model->m_model->fn_8016FAAC(m_previousTime, m_time);
        }
    }
}

