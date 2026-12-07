/* The event models (UnkEventModel_80170A9C, class name unknown): a clump with its bones, morph,
 * motions and cloned parts, played on the event's clock, and the statics behind fn_8016F990,
 * fn_80170234 and fn_801702E4. Split from Game/PjsEventActionScene.cpp (wave 52; see
 * Game/PjsEventActionScene.h). Definitions are in reverse address order (deferred inlining emits
 * functions last-defined first). */
#include "Game/PjsEventActionScene.h"


/* Retail emits the name table vector's storage members here, after the models' constructor: the
 * original included <vector> at this point. The vector has the class between it and its storage
 * (see <vector>). */
#define MSL_VECTOR_MIDDLE
#include <vector>

/* The name table (class name unknown; constructed by 0x802DFC7C in its own unit, which also holds
 * its lookups): a vector of 8-byte entries and a word. */
struct UnkNameTableEntry_802DFC7C {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ u32 field_0x4;
};

class UnkNameTable_802DFC7C {
  public:
    UnkNameTable_802DFC7C();
    ~UnkNameTable_802DFC7C();

    /* 0x0 */ std::vector<UnkNameTableEntry_802DFC7C> m_entries;
    /* 0xC */ u32 field_0xC;
};
SIZE_ASSERT(UnkNameTable_802DFC7C, 0x10);

/* The vector's storage members, as explicit specializations so that they are emitted here, after the
 * models' constructor, where retail has them (GC/2.7 emits template instances at the end of the
 * unit). Their code is that of <vector>. */
typedef std::allocator<UnkNameTableEntry_802DFC7C> UnkNameTableAllocator;
namespace std {
template <> __vec_base<UnkNameTableEntry_802DFC7C, UnkNameTableAllocator>::~__vec_base();
template <> UnkNameTableAllocator &__vec_cap_pair<UnkNameTableAllocator, size_t>::first();
template <> UnkNameTableEntry_802DFC7C *&__vec_base<UnkNameTableEntry_802DFC7C, UnkNameTableAllocator>::data();
template <> size_t &__vec_cap_pair<UnkNameTableAllocator, size_t>::second();
template <> void __vec_base<UnkNameTableEntry_802DFC7C, UnkNameTableAllocator>::destroy_all();

template <> void __vec_base<UnkNameTableEntry_802DFC7C, UnkNameTableAllocator>::destroy_all() {
    pointer first = data_;
    pointer last = first + size_;
    while (last > first) {
        cap_.first().destroy(--last);
    }
    size_ = 0;
}

template <> size_t &__vec_cap_pair<UnkNameTableAllocator, size_t>::second() {
    return __vec_ref(this->second_);
}

template <> UnkNameTableEntry_802DFC7C *&__vec_base<UnkNameTableEntry_802DFC7C, UnkNameTableAllocator>::data() {
    return __vec_ref(data_);
}

template <> UnkNameTableAllocator &__vec_cap_pair<UnkNameTableAllocator, size_t>::first() {
    return __vec_ref<UnkNameTableAllocator>(*this);
}

template <> __vec_base<UnkNameTableEntry_802DFC7C, UnkNameTableAllocator>::~__vec_base() {
    destroy_all();
    if (data_ != 0) {
        cap_.first().deallocate(data(), cap_.second());
    }
}
} // namespace std


UnkEventModel_80170A9C::UnkEventModel_80170A9C(const char *name, TPjsEventActionScene *scene)
    : m_layer(4), m_name(name), m_first(1), field_0xE2C(0), m_brightness(0.0f), m_scene(scene),
      m_visible(0) {
    memset(&m_clump, 0, 0x8);
    memset(&m_morph, 0, 0x14);
    memset(&m_motion, 0, 0x84);
    memset(&m_followTarget, 0, 0x10);
    memset(m_parts, 0, sizeof(m_parts));
    m_currentMotion = -1;
    for (int i = 0; i < 20; i++) {
        m_parts[i].m_currentMotion = -1;
    }
    memset(m_pending, 0, sizeof(m_pending));
}

/* Takes the parts out of their worlds, and releases the motions (names inferred). Inline functions:
 * the destructor's registers need their counters numbered as expanded inlines' locals, and the
 * stored zero copied from the counter's (wave 51). */
inline void UnkEventModel_80170A9C::RemovePartsFromWorld() {
    for (int i = 1; i < 20; i++) {
        if (m_parts[i].m_clump != 0) {
            void *world = fn_8046256C(m_parts[i].m_clump);
            if (world != 0) {
                fn_804623EC(world, m_parts[i].m_clump);
            }
        }
    }
}

inline void UnkEventModel_80170A9C::ReleaseMotions() {
    if (m_motionState == 2) {
        for (int i = 0; i < 12; i++) {
            if (m_motion != 0) {
                fn_8041B884(m_motion);
                m_motion = 0;
            }
        }
    }
    if (m_currentMotion >= 0) {
        fn_804129D4(m_motionId);
        m_currentMotion = -1;
    }
    for (int i = 0; i < 12; i++) {
        if (m_motionStates[i] == 2 && m_motions[i] != 0) {
            fn_80049B34(m_motions[i]);
            m_motions[i] = 0;
        }
    }
}

UnkEventModel_80170A9C::~UnkEventModel_80170A9C() {
    m_visible = 0;
    if (field_0x2C != 0) {
        void *world = fn_8046256C(field_0x2C);
        if (world != 0) {
            fn_804623EC(world, field_0x2C);
        }
    }
    RemovePartsFromWorld();
    fn_8017079C();
    if (m_updater != 0) {
        delete m_updater;
    }
    ReleaseMotions();
    memset(&m_motion, 0, 0x84);
    if (m_morph != 0) {
        fn_80442B98(m_morph);
        m_morphState = 0;
    }
    memset(&m_morph, 0, 0x14);
    if (m_clump != 0) {
        void *world = fn_8046256C(m_clump);
        if (world != 0) {
            fn_804623EC(world, m_clump);
        }
        fn_80457468(m_clump);
        m_clumpState = 0;
    }
    memset(&m_clump, 0, 0x8);
    memset(&m_followTarget, 0, 0x10);
}

// fn_8017079C: release parts
void UnkEventModel_80170A9C::fn_8017079C() {
    for (int i = 1; i < 20; i++) {
        if (m_parts[i].m_updater != 0) {
            delete m_parts[i].m_updater;
        }
        for (int j = 0; j < 12; j++) {
            if (m_parts[i].m_motion != 0) {
                fn_8041B884(m_parts[i].m_motion);
                m_parts[i].m_motion = 0;
            }
        }
        if (m_parts[i].m_currentMotion >= 0) {
            fn_804129D4(m_parts[i].m_motionId);
            m_parts[i].m_currentMotion = -1;
        }
        for (int j = 0; j < 12; j++) {
            if (m_parts[i].m_motionStates[j] == 2 && m_parts[i].m_motions[j] != 0) {
                fn_80049B34(m_parts[i].m_motions[j]);
                m_parts[i].m_motions[j] = 0;
            }
        }
        if (m_parts[i].m_clump != 0) {
            void *world = fn_8046256C(m_parts[i].m_clump);
            if (world != 0) {
                fn_804623EC(world, m_parts[i].m_clump);
            }
            fn_80457468(m_parts[i].m_clump);
            m_parts[i].m_clumpState = 0;
        }
    }
    memset(m_parts, 0, sizeof(m_parts));
}

bool UnkEventModel_80170A9C::fn_80170730(UnkOneFile_8004CFB0 *archive, int index) {
    fn_8004BB24(archive, index, (void (*)(void *, void *))fn_8017066C, this);
    m_clumpState = 1;
    fn_8016F9E0(fn_8004CA28(archive, index));
    return true;
}

// fn_8017066C: on clump loaded
void UnkEventModel_80170A9C::fn_8017066C(RpClump *clump, UnkEventModel_80170A9C *model) {
    RwRGBA color;
    model->m_clump = clump;
    model->m_clumpState = 2;
    model->fn_8017000C();
    void *adb;
    TPjsEventActionScene *scene;
    scene = model->m_scene;
    adb = scene->m_adb;
    if (adb != 0) {
        char out[4];
        fn_8004F9E8(out, fn_80013BC4(), clump, adb, "Event", 0, scene);
    }
    switch (model->m_layer) {
    case 10:
        color.alpha = 255.0f * model->m_brightness;
        color.red = 0xFF;
        color.green = 0xFF;
        color.blue = 0xFF;
        fn_80037B84(clump, &color);
        break;
    }
    fn_8003815C(clump);
}

// fn_8017061C: load morph
bool UnkEventModel_80170A9C::fn_8017061C(UnkOneFile_8004CFB0 *archive, int index) {
    fn_8004ADB0(archive, index, fn_801705EC, this);
    m_morphState = 1;
    return true;
}

// fn_801705EC: on morph loaded
void UnkEventModel_80170A9C::fn_801705EC(void *data, void *user) {
    UnkEventModel_80170A9C *model = (UnkEventModel_80170A9C *)user;
    model->m_morph = data;
    model->m_morphState = 2;
    model->fn_8017000C();
}

bool UnkEventModel_80170A9C::fn_80170540(UnkOneFile_8004CFB0 *archive, int index, int part,
                                        int motion) {
    UnkEventMotionRequest *request = (UnkEventMotionRequest *)fn_80049B90(8, 2);
    request->m_part = &m_parts[part];
    request->m_motion = motion;
    m_parts[part].m_owner = this;
    m_parts[part].m_index = part;
    fn_8004C358(archive, index, fn_80170440, request);
    m_parts[part].m_clumpState = 1;
    m_parts[part].m_motionStates[motion] = 1;
    strcpy(m_parts[part].m_name, fn_8004CA28(archive, index));
    return true;
}

// fn_80170440: on motion loaded
void UnkEventModel_80170A9C::fn_80170440(void *data, void *user) {
    UnkEventMotionRequest *request = (UnkEventMotionRequest *)user;
    UnkEventModelPart *part = request->m_part;
    UnkEventModel_80170A9C *model = part->m_owner;
    if (model->m_bonesState != 2) {
        for (int i = 0; i < 32; i++) {
            if (model->m_pending[i].m_data == 0) {
                model->m_pending[i].m_data = data;
                model->m_pending[i].m_user = user;
                model->m_pending[i].m_callback = fn_80170440;
                break;
            }
        }
    }
    if (part->m_index == 0) {
        model->m_motions[request->m_motion] = data;
        model->m_motionStates[request->m_motion] = 2;
        model->m_parts[0].m_clumpState = 0;
        model->m_parts[0].m_motionStates[0] = 2;
    } else {
        model->m_parts[part->m_index].m_motions[request->m_motion] = data;
        model->m_parts[part->m_index].m_motionStates[request->m_motion] = 2;
    }
    fn_80049B34(request);
    model->fn_8017014C();
}

// fn_801703EC: load bones
bool UnkEventModel_80170A9C::fn_801703EC(UnkOneFile_8004CFB0 *archive, int index) {
    fn_8004C358(archive, index, fn_80170298, this);
    m_motionState = 1;
    m_bonesState = 1;
    return true;
}

/* The name table's static object, written out (as fn_80170234's motion heap is): retail's .bss has
 * its destructor record, then the motion heap's, then the table itself, which a function-local
 * static cannot give under GC/2.7 (it emits the object right after its record). The constructor and
 * destructor are named by their symbols for the registration. */
extern "C" UnkNameTable_802DFC7C *__ct__21UnkNameTable_802DFC7CFv(void *table);
extern "C" void __dt__21UnkNameTable_802DFC7CFv(void *table, short flags);
/* The name table's storage (name inferred): defined after fn_80170234 below. */
extern u32 lbl_805801B8[4];

UnkNameTable_802DFC7C::~UnkNameTable_802DFC7C() {}

/* The name table (name inferred; other units call it). */
extern "C" UnkNameTable_802DFC7C *fn_801702E4(void) {
    if (lbl_805EF290 == 0) {
        static s8 s_initialized;
        static u32 s_destructorLink[3];
        if (!s_initialized) {
            __register_global_object(__ct__21UnkNameTable_802DFC7CFv(lbl_805801B8),
                                     __dt__21UnkNameTable_802DFC7CFv, s_destructorLink);
            s_initialized = 1;
        }
        lbl_805EF290 = (UnkNameTable_802DFC7C *)lbl_805801B8;
    }
    return lbl_805EF290;
}

// fn_80170298: on bones loaded
void UnkEventModel_80170A9C::fn_80170298(void *data, void *user) {
    UnkEventModel_80170A9C *model = (UnkEventModel_80170A9C *)user;
    model->m_bonesData = data;
    model->m_bonesState = 2;
    model->m_bones = fn_802DFB04(fn_801702E4(), model->m_bonesData);
    model->fn_8017014C();
}

/* The motion heap (name inferred; other units call it). */
extern "C" UnkMotionHeap_800151EC *fn_80170234(void) {
    if (lbl_805EDFF8 == 0) {
        static s8 s_initialized;
        static u8 s_object[1];
        static u32 s_destructorLink[3];
        if (!s_initialized) {
            __register_global_object(fn_800151EC(s_object), fn_80015160, s_destructorLink);
            s_initialized = 1;
        }
        lbl_805EDFF8 = (UnkMotionHeap_800151EC *)s_object;
    }
    return lbl_805EDFF8;
}

u32 lbl_805801B8[4];

// fn_8017014C: setup motions
void UnkEventModel_80170A9C::fn_8017014C() {
    if (m_bonesState == 2) {
        fn_800150FC(fn_80170234(), 1);
        if (m_motion == 0 && m_bonesState == 2) {
            m_motion = fn_8041B908(m_bones, 1);
            fn_80416F28(m_motion, 0, 15, 0);
        }
        for (int i = 1; i < 20; i++) {
                if (m_parts[i].m_motion == 0 && m_parts[i].m_motionStates[0] == 2) {
                m_parts[i].m_motion = fn_8041B908(m_bones, 1);
                fn_80416F28(m_parts[i].m_motion, 0, 15, 0);
            }
        }
        fn_800150FC(fn_80170234(), 2);
    }
    fn_8017000C();
}

/* Resets the clump's atomics if it has a morph (name inferred). */
inline void ResetAtomics(RpClump *clump, void *morph) {
    if (clump != 0 && morph != 0) {
        fn_80456C54(clump, UnkEventModel_80170A9C::fn_8016F70C, morph);
    }
}

// fn_8017000C: setup updaters
void UnkEventModel_80170A9C::fn_8017000C() {
    if (m_updater == 0 && m_clumpState == 2 && m_motion != 0) {
        m_updater = new UnkClumpUpdater_80015A7C(m_clump, m_motion);
    }
    if (!m_morphSetUp && m_clumpState == 2 && m_morphState == 2) {
        m_morphTarget = fn_80038FEC(m_clump, 0);
        ResetAtomics(m_clump, m_morph);
        m_morphSetUp = 1;
    }
    if (m_clumpState == 2) {
        for (int i = 1; i < 20; i++) {
                if (m_parts[i].m_motion != 0 && m_parts[i].m_updater == 0) {
                m_parts[i].m_clump = fn_80457090(m_clump);
                m_parts[i].m_updater = new UnkClumpUpdater_80015A7C(m_parts[i].m_clump, m_parts[i].m_motion);
            }
        }
    }
}

bool UnkEventModel_80170A9C::fn_8016FEC4() {
    bool loading = false;
    bool partLoading;
    int i;
    int idle;
    for (int i = 0; i < 12; i++) {
        if (m_motionStates[i] == 1 && m_motionStates[i] != 0) {
            loading = true;
        }
    }
    if (!loading) {
        m_motionState = 2;
    }
    for (i = 1; i < 20; i++) {
        idle = 0;
        partLoading = false;
        for (int j = 0; j < 12; j++) {
            if (m_parts[i].m_motionStates[j] == 0) {
                idle++;
            } else if (m_parts[i].m_motionStates[j] == 1) {
                m_motionState = 1;
                partLoading = true;
            }
        }
        if (m_parts[i].m_motion != 0 && (m_parts[i].m_updater == 0 || m_parts[i].m_clump == 0)) {
            partLoading = true;
        }
        if (idle != 12 && !partLoading) {
            m_parts[i].m_clumpState = 2;
        }
    }
    if (m_clumpState == 1 || m_morphState == 1 || m_motionState == 1) {
        return true;
    }
    for (int i = 0; i < 20; i++) {
        if (m_parts[i].m_clumpState == 1) {
            return true;
        }
    }
    return false;
}

/* Starts the event's current motion on each part (name inferred). An inline function: Update's
 * registers need its counter numbered as an expanded inline's local, above the part pointer (wave
 * 51, tools/alloctrace.py and colsim). */
inline void UnkEventModel_80170A9C::UpdatePartMotions() {
    for (int i = 1; i < 20; i++) {
        if (m_parts[i].m_clump != 0 && m_parts[i].m_motion != 0 && m_parts[i].m_currentMotion != lbl_805EF2B8) {
            if ((s32)m_parts[i].m_motionId >= 0) {
                fn_804129D4(m_parts[i].m_motionId);
                m_parts[i].m_motionId = -1;
            }
            m_parts[i].m_motionId =
                (u16)fn_80412BFC(m_parts[i].m_motions[lbl_805EF2B8], m_parts[i].m_name, fn_80049B34, 0);
            m_parts[i].m_motions[lbl_805EF2B8] = 0;
            m_parts[i].m_currentMotion = lbl_805EF2B8;
            fn_804173A8(m_parts[i].m_motion, &lbl_80580230, 0, 0);
            fn_80417568(m_parts[i].m_motion, m_parts[i].m_motionId);
        }
    }
}

void UnkEventModel_80170A9C::fn_8016FAAC(float previous, float time) {
    if (fn_8016FEC4()) {
        for (int i = 0; i < 32; i++) {
            if (m_pending[i].m_data != 0) {
                m_pending[i].m_callback(m_pending[i].m_data, m_pending[i].m_user);
                m_pending[i].m_data = 0;
                return;
            }
        }
        return;
    }
    if (m_motion != 0 && m_currentMotion != lbl_805EF2B8) {
        if (m_motions[lbl_805EF2B8] != 0) {
            u16 id = fn_80412BFC(m_motions[lbl_805EF2B8], m_name, fn_80049B34, 0);
            if (m_currentMotion >= 0) {
                fn_804129D4(m_motionId);
                m_currentMotion = -1;
            }
            m_motionId = id;
        }
        m_motions[lbl_805EF2B8] = 0;
        m_currentMotion = lbl_805EF2B8;
        fn_804173A8(m_motion, &lbl_80580230, 0, 0);
        fn_80417568(m_motion, m_motionId);
    }
    UpdatePartMotions();
    if (m_morph != 0) {
        if (!m_first) {
            float alpha = (time - previous) / 30.0f;
            if (m_clump != 0) {
                fn_80456C54(m_clump, fn_8016F6D8, &alpha);
            }
        } else {
            ResetAtomics(m_clump, m_morph);
        }
        if (fn_80172EB8(m_name)) {
            if (m_motion != 0) {
                void *node = GetFollowNode();
                if (node != 0) {
                    fn_804172D8(m_motion, node);
                }
            } else {
                RwMatrix matrix;
                if (fn_8016F73C(&matrix)) {
                    fn_8047F72C(&((RwFrame *)m_clump->object.parent)->modelling, &matrix, 0);
                    fn_8048722C((RwFrame *)m_clump->object.parent);
                }
            }
        } else {
            fn_804875B0((RwFrame *)m_clump->object.parent, &lbl_80580218, 0);
        }
    }
    if (m_motion != 0) {
        fn_80416E20(m_motion, 0, time);
        fn_80415EA4(m_motion);
        if (m_updater != 0) {
            fn_800159AC(m_updater);
        }
    }
    if (m_motion == 0 && m_morph == 0) {
        fn_804875B0((RwFrame *)m_clump->object.parent, &lbl_80580218, 0);
    }
    for (int i = 1; i < 20; i++) {
        if (m_parts[i].m_clump != 0 && m_parts[i].m_motion != 0) {
            fn_80416E20(m_parts[i].m_motion, 0, time);
            fn_80415EA4(m_parts[i].m_motion);
            fn_800159AC(m_parts[i].m_updater);
        }
    }
    m_first = 0;
}

// fn_8016F9E0: set layer
void UnkEventModel_80170A9C::fn_8016F9E0(const char *name) {
    if (fn_80172EB8(name)) {
        m_layer = 6;
        return;
    }
    for (int i = 0; i < 15; i++) {
        char chara[16];
        strcpy(chara, fn_8003A840()->GetCharaName(i));
        for (int j = 0; j < 8; j++) {
            if (chara[j] == '_') {
                chara[j] = '!';
            }
        }
        if (fn_803AC6C0(name, chara) != 0) {
            m_layer = i;
            return;
        }
    }
    m_layer = 4;
}

/* The clumps' frame effects (name inferred; other units call it). */
/* The frame effects' address once created (name inferred): defined after the accessor, where retail
 * has it in .sbss. */
extern UnkFrameEffects_803284B4 *lbl_805EF28C;

extern "C" UnkFrameEffects_803284B4 *fn_8016F990(void) {
    if (lbl_805EF28C == 0) {
        static UnkFrameEffects_803284B4 s_object;
        lbl_805EF28C = &s_object;
    }
    return lbl_805EF28C;
}

UnkFrameEffects_803284B4 *lbl_805EF28C;

/* Puts clump into world, out of the world it is in (name inferred). */
inline void MoveClump(RpClump *clump, void *world) {
    void *current = fn_8046256C(clump);
    if (current != world) {
        if (current != 0) {
            fn_804623EC(current, clump);
        }
        fn_804622FC(world, clump);
    }
}

bool UnkEventModel_80170A9C::fn_8016F88C() {
    bool shown = false;
    m_visible = 1;
    RpClump *clump = fn_8027E4D8();
    if (clump != 0) {
        MoveClump(clump, fn_8003A840()->fn_800593D0(m_layer));
        shown = true;
        fn_8016F990()->fn_80328344(m_clump);
    }
    for (int i = 1; i < 20; i++) {
        RpClump *partClump = m_parts[i].fn_8027E4D8();
        if (partClump != 0) {
            MoveClump(partClump, fn_8003A840()->fn_800593D0(m_layer));
            shown = true;
            fn_8016F990()->fn_80328344(m_parts[i].m_clump);
        }
    }
    return shown;
}

bool UnkEventModel_80170A9C::fn_8016F7F4() {
    bool hidden;
    m_visible = 0;
    if (field_0x2C != 0) {
        void *world = fn_8046256C(field_0x2C);
        if (world != 0) {
            fn_804623EC(world, field_0x2C);
        }
    }
    hidden = true;
    for (int i = 1; i < 20; i++) {
        if (m_parts[i].m_clump != 0) {
            void *world = fn_8046256C(m_parts[i].m_clump);
            if (world != 0) {
                fn_804623EC(world, m_parts[i].m_clump);
                hidden = true;
            }
        }
    }
    return hidden;
}

void UnkEventModel_80170A9C::fn_8016F7D0(UnkEventModel_80170A9C *target, int node) {
    if (target == 0) {
        return;
    }
    m_followTarget = target;
    m_followNode = node;
    field_0xAC = 0;
    m_following = 1;
}

// fn_8016F73C: get follow matrix
bool UnkEventModel_80170A9C::fn_8016F73C(RwMatrix *out) {
    void *node = GetFollowNode();
    if (node != 0) {
        fn_80016390(out, node);
        return true;
    }
    return false;
}

// fn_8016F70C: reset atomic
RpAtomic *UnkEventModel_80170A9C::fn_8016F70C(RpAtomic *atomic, void *data) {
    fn_804443A0(atomic, data);
    return atomic;
}

// fn_8016F6D8: set atomic alpha
RpAtomic *UnkEventModel_80170A9C::fn_8016F6D8(RpAtomic *atomic, void *data) {
    fn_80444630(atomic, *(float *)data);
    return atomic;
}

RwFrame *UnkEventModel_80170A9C::fn_8016F67C(const char *name) {
    RwFrame *frame;
    memset(&frame, 0, sizeof(frame));
    if (m_clump != 0) {
        frame = fn_80038E84((RwFrame *)m_clump->object.parent, name);
    }
    return frame;
}

/* Never called (the linker drops it): generated first, it gives 0.0f the first place in the
 * unit's .sdata2, where retail has it (the unused-function trick, docs/research-notes.md). */
void UnkEventModelConstantOrder(float *value) {
    *value = 0.0f;
}
