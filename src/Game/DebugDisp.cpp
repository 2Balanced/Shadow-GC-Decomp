/* SonicteamUSA::System::DebugDisp (class name from RTTI): the task behind the debug view's shapes.
 * The draw helpers below (the gadgets call them by their fn_ names, see Game/DebugDraw.h) queue a
 * new shape at the front of one of two lists, the opaque one when the colour's first byte is 0xFF.
 * Three render callbacks, registered with three render layers, each draw their layer's lists: the
 * shapes kept from the previous frame, then the new ones (which they move to the kept list), then
 * the one-shot list, whose shapes they delete after drawing. Tick deletes the kept shapes. The
 * shapes are drawn with the models of DebugModels.one, which the constructor loads. Each layer has
 * three lists; only the first two layers' new lists are filled by the helpers that remain in the
 * game. File name from the class; names marked "(name inferred)" are not original. Definitions are
 * in reverse address order (deferred inlining emits functions last-defined first). */
#include "Game/DebugDisp.h"
#include "Game/ElecSecurityCode.h"
#include "Game/Task.h"
#include <dolphin/types.h>
#include <memory>
#include "size_assert.h"

/* The Render a layer callback is held by (Game/RenderUnit.cpp; only its destructor is needed). */
class Render {
  public:
    ~Render();
};

using SonicteamUSA::System::DebugDispBase;
using SonicteamUSA::System::DebugDispBox;
using SonicteamUSA::System::DebugDispCapsule;
using SonicteamUSA::System::DebugDispCylinder;
using SonicteamUSA::System::DebugDispLine;
using SonicteamUSA::System::DebugDispSphere;

/* The archive the models come from (class name unknown; see Game/PjsEventActionScene.cpp). */
struct UnkOneFile_8004CFB0;

extern "C" {
/* Where new tasks go (see Game/Gadget.h). */
void *fn_8001C4F8(void);
Task *fn_801EB304(void *root, int layer);

/* Opens an archive; the index of a file in it (-1 when missing); a clump made from one of its
 * files; and the archive's deleting destructor (behaviour inferred). */
UnkOneFile_8004CFB0 *fn_8004CFB0(void *file, const char *name, int arg2);
int fn_8004C910(UnkOneFile_8004CFB0 *file, const char *name);
RpClump *fn_8004BB24(UnkOneFile_8004CFB0 *file, int index, int arg2, int arg3);
void fn_8004CF68(UnkOneFile_8004CFB0 *file, int flags);
/* Destroys a clump (behaviour inferred). */
void fn_80457468(RpClump *clump);

/* Render layers (see Game/Render.h): adding a callback, which returns the Render that calls it
 * (Game/RenderUnit.cpp; deleted to remove it). */
struct UnkRenderOwner_80046178 *fn_80046178(void);
void *fn_8004E2D4(void *layer, void *user, void (*callback)(void *user));

/* More of the list implementation of Game/ElecSecurityCode.h: its end node and its first value
 * (behaviour inferred). */
ElecSecurityCodeLink *fn_8001B6A8(UnkPtrList_8001B5B8 *list);
DebugDispBase *&fn_80058F48(UnkPtrList_8001B5B8 *list);
}

/* The list is list<void *>: inserting a value before a position is its insert, an instance in
 * Game/UnkPathManager_8001B494.cpp. Only what the call needs is declared here (with <list> this
 * unit would make its own copy). */
namespace std {
template <class T> class __list_iterator;
template <class T> class __list_imp;

template <> class __list_iterator<void *> {
  public:
    __list_iterator(const __list_iterator &x) : node_(x.node_) {}

    /* 0x0 */ void *node_;
};

template <> class __list_imp<void *> {
  public:
    __list_iterator<void *> insert(__list_iterator<void *> position, void *const &x);
};
} // namespace std

/* The list's first position, as list<void *>'s iterator (the same function as fn_8001B6B0). */
namespace DebugDispListBegin {
extern "C" std::__list_iterator<void *> fn_8001B6B0(UnkPtrList_8001B5B8 *list);
}

/* The render layers DebugDisp draws in (see Game/Render.h; meanings unknown). */
struct UnkRenderOwner_80046178 {
    /* 0x00 */ u8 field_0x0[0x8];
    /* 0x08 */ void *field_0x8;
    /* 0x0C */ u8 field_0xC[0x18 - 0xC];
    /* 0x18 */ void *field_0x18;
    /* 0x1C */ u8 field_0x1C[0x38 - 0x1C];
    /* 0x38 */ void *field_0x38;
};

/* Not original: this unit's copy of the shared list constructor. Retail emits one here, after
 * the list's constructor, and the linker keeps the first unit's copy (0x8001BE04) instead; only
 * the message of its node allocation stays in this unit's .rodata. The body is not retail's. */
extern "C" inline void fn_8001BE04(UnkPtrList_8001B5B8 *list) {
    if (list == 0) {
        std::__msl_error("Memory allocation failure");
    }
    list->m_size = 0;
    list->m_end.prev = &list->m_end;
    list->m_end.next = &list->m_end;
}

/* Keeps the inline function that calls it out of line, as retail's list members are. */
inline void DebugDispListKeep() {}

/* A list of shapes: the game's list of pointers (Game/ElecSecurityCode.h) holding DebugDispBase
 * pointers. Its members are inline and emitted after their first user, as the game's list
 * template's are (names inferred). */
class UnkDebugDispList_802E0A34 : public UnkPtrList_8001B5B8 {
  public:
    struct Node : public ElecSecurityCodeLink {
        /* 0x8 */ DebugDispBase *value;
    };

    class iterator {
      public:
        iterator() {
            DebugDispListKeep();
        }
        iterator(const iterator &other) : m_node(other.m_node) {
            DebugDispListKeep();
        }
        iterator(const UnkPtrListPosition_8001B674 &position) : m_node(position.node) {
            DebugDispListKeep();
        }

        DebugDispBase *&operator*() const {
            DebugDispListKeep();
            return static_cast<Node *>(m_node)->value;
        }
        iterator operator++(int) {
            iterator old(*this);
            m_node = m_node->next;
            return old;
        }
        bool operator!=(const iterator &other) const {
            DebugDispListKeep();
            return m_node != other.m_node;
        }

        /* 0x0 */ ElecSecurityCodeLink *m_node;
    };

    UnkDebugDispList_802E0A34() {
        DebugDispListKeep();
        fn_8001BE04(this);
    }
    ~UnkDebugDispList_802E0A34() {
        DebugDispListKeep();
        fn_8001B5B8(this, 0);
    }

    iterator fn_802E13A8() {
        return iterator(fn_8001B6B0(this));
    }
    iterator fn_802E1270() {
        return iterator(fn_8001B674(this));
    }
    DebugDispBase *&fn_802E1760() {
        DebugDispListKeep();
        return fn_80058F48(this);
    }
    void fn_802E0A34(DebugDispBase *const &value) {
        fn_802E0A54(value);
    }
    void fn_802E0A54(DebugDispBase *const &value) {
        DebugDispListKeep();
        reinterpret_cast<std::__list_imp<void *> *>(static_cast<UnkPtrList_8001B5B8 *>(this))
            ->insert(DebugDispListBegin::fn_8001B6B0(this), reinterpret_cast<void *const &>(value));
    }
    void fn_802E1740(DebugDispBase *const &value) {
        DebugDispListKeep();
        fn_8001D820(this, reinterpret_cast<ElecSecurityCode *const &>(value));
    }
    // fn_802E12B8: pop front
    void fn_802E12B8() {
        reinterpret_cast<UnkElecSecurityCodeList_8015711C *>(this)->fn_80158554(
            UnkPtrListPosition_8001B674(fn_8001B6A8(this)->next));
    }
};

namespace SonicteamUSA {
namespace System {

class DebugDisp : public Task {
  public:
    DebugDisp();
    virtual ~DebugDisp();
    virtual void Tick(float dt);

    /* Loads the shapes' models (name inferred). */
    void fn_802E0F60();

    /* The render callbacks of the three layers (names inferred). */
    static void fn_802E192C(void *user);
    static void fn_802E1780(void *user);
    static void fn_802E1594(void *user);

    static const char *lbl_805EC5C8;

    /* 0x28 */ void *m_layerHandles[3];
};

} // namespace System
} // namespace SonicteamUSA

SIZE_ASSERT(SonicteamUSA::System::DebugDisp, 0x34);

using SonicteamUSA::System::DebugDisp;

/* Not original: data that only an unreferenced object of the original placed here (four rows of
 * floats). */
static const float lbl_805058E0[4][4] = {
    {0.0f, 0.0f, 0.0f, 0.0f},
    {0.0f, 0.0f, 0.0f, 1.0f},
    {0.0f, 0.0f, 0.0f, 1.0f},
    {0.0f, 0.0f, 0.0f, 1.0f},
};

const char *DebugDisp::lbl_805EC5C8 = "DebugDispDeleteList";

/* The colour the gadgets' debug views use. */
UnkColor_8040D2D8 lbl_805F06D8(0xC0, 0xFF, 0xFF, 0xFF);

RpClump *lbl_805F06DC;
RpClump *lbl_805F06E0;
RpClump *lbl_805F06E4;
RpClump *lbl_805F06E8;
RpClump *lbl_805F06EC;

/* Per layer: the new opaque and translucent shapes and a third list, the kept shapes, and the
 * one-shot shapes (names inferred). */
// lbl_80584974: new opaque
static UnkDebugDispList_802E0A34 lbl_80584974;
// lbl_8058498C: new translucent
static UnkDebugDispList_802E0A34 lbl_8058498C;
// lbl_805849A4: new layer 2
static UnkDebugDispList_802E0A34 lbl_805849A4;
// lbl_805849BC: kept opaque
static UnkDebugDispList_802E0A34 lbl_805849BC;
// lbl_805849D4: kept translucent
static UnkDebugDispList_802E0A34 lbl_805849D4;
// lbl_805849EC: kept layer 2
static UnkDebugDispList_802E0A34 lbl_805849EC;
// lbl_80584A04: once opaque
static UnkDebugDispList_802E0A34 lbl_80584A04;
// lbl_80584A1C: once translucent
static UnkDebugDispList_802E0A34 lbl_80584A1C;
// lbl_80584A34: once layer 2
static UnkDebugDispList_802E0A34 lbl_80584A34;

// fn_802E192C: draw layer 0
void DebugDisp::fn_802E192C(void *user) {
    UnkDebugDispList_802E0A34::iterator it;

    for (it = lbl_805849BC.fn_802E13A8(); it != lbl_805849BC.fn_802E1270();) {
        (*it)->vf_0x0C();
        it++;
    }
    for (it = lbl_80584974.fn_802E13A8(); it != lbl_80584974.fn_802E1270();) {
        (*it)->vf_0x0C();
        it++;
        lbl_805849BC.fn_802E1740(lbl_80584974.fn_802E1760());
        lbl_80584974.fn_802E12B8();
    }
    for (it = lbl_80584A04.fn_802E13A8(); it != lbl_80584A04.fn_802E1270();) {
        (*it)->vf_0x0C();
        delete *it;
        it++;
        lbl_80584A04.fn_802E12B8();
    }
}

// fn_802E1780: draw layer 1
void DebugDisp::fn_802E1780(void *user) {
    UnkDebugDispList_802E0A34::iterator it;

    for (it = lbl_805849D4.fn_802E13A8(); it != lbl_805849D4.fn_802E1270();) {
        (*it)->vf_0x0C();
        it++;
    }
    for (it = lbl_8058498C.fn_802E13A8(); it != lbl_8058498C.fn_802E1270();) {
        (*it)->vf_0x0C();
        it++;
        lbl_805849D4.fn_802E1740(lbl_8058498C.fn_802E1760());
        lbl_8058498C.fn_802E12B8();
    }
    for (it = lbl_80584A1C.fn_802E13A8(); it != lbl_80584A1C.fn_802E1270();) {
        (*it)->vf_0x0C();
        delete *it;
        it++;
        lbl_80584A1C.fn_802E12B8();
    }
}

// fn_802E1594: draw layer 2
void DebugDisp::fn_802E1594(void *user) {
    UnkDebugDispList_802E0A34::iterator it;

    for (it = lbl_805849EC.fn_802E13A8(); it != lbl_805849EC.fn_802E1270();) {
        (*it)->vf_0x0C();
        it++;
    }
    for (it = lbl_805849A4.fn_802E13A8(); it != lbl_805849A4.fn_802E1270();) {
        (*it)->vf_0x0C();
        it++;
        lbl_805849EC.fn_802E1740(lbl_805849A4.fn_802E1760());
        lbl_805849A4.fn_802E12B8();
    }
    for (it = lbl_80584A34.fn_802E13A8(); it != lbl_80584A34.fn_802E1270();) {
        (*it)->vf_0x0C();
        delete *it;
        it++;
        lbl_80584A34.fn_802E12B8();
    }
}

DebugDisp::DebugDisp() : Task(fn_801EB304(fn_8001C4F8(), 0)) {
    m_name = lbl_805EC5C8;
    fn_802E0F60();
    m_layerHandles[0] = fn_8004E2D4(fn_80046178()->field_0x8, this, fn_802E192C);
    m_layerHandles[1] = fn_8004E2D4(fn_80046178()->field_0x18, this, fn_802E1780);
    m_layerHandles[2] = fn_8004E2D4(fn_80046178()->field_0x38, this, fn_802E1594);
}

DebugDisp::~DebugDisp() {
    if (lbl_805F06DC != 0) {
        fn_80457468(lbl_805F06DC);
        lbl_805F06DC = 0;
    }
    if (lbl_805F06E0 != 0) {
        fn_80457468(lbl_805F06E0);
        lbl_805F06E0 = 0;
    }
    if (lbl_805F06E4 != 0) {
        fn_80457468(lbl_805F06E4);
        lbl_805F06E4 = 0;
    }
    if (lbl_805F06E8 != 0) {
        fn_80457468(lbl_805F06E8);
        lbl_805F06E8 = 0;
    }
    if (lbl_805F06EC != 0) {
        fn_80457468(lbl_805F06EC);
        lbl_805F06EC = 0;
    }
    delete static_cast<Render *>(m_layerHandles[0]);
    delete static_cast<Render *>(m_layerHandles[1]);
    delete static_cast<Render *>(m_layerHandles[2]);
}

void DebugDisp::Tick(float dt) {
    UnkDebugDispList_802E0A34::iterator it;

    for (it = lbl_805849BC.fn_802E13A8(); it != lbl_805849BC.fn_802E1270();) {
        delete *it;
        it++;
        lbl_805849BC.fn_802E12B8();
    }
    for (it = lbl_805849D4.fn_802E13A8(); it != lbl_805849D4.fn_802E1270();) {
        delete *it;
        it++;
        lbl_805849D4.fn_802E12B8();
    }
    for (it = lbl_805849EC.fn_802E13A8(); it != lbl_805849EC.fn_802E1270();) {
        delete *it;
        it++;
        lbl_805849EC.fn_802E12B8();
    }
}

/* Returns the clump made from the file name of archive, or 0 when it is missing (name inferred). */
static inline RpClump *LoadModel(UnkOneFile_8004CFB0 *archive, const char *name) {
    int index = fn_8004C910(archive, name);

    if (index != -1) {
        return fn_8004BB24(archive, index, 0, 0);
    }
    return 0;
}

void DebugDisp::fn_802E0F60() {
    UnkOneFile_8004CFB0 *archive = (UnkOneFile_8004CFB0 *)operator new(0x58);

    if (archive != 0) {
        archive = fn_8004CFB0(archive, "DebugModels.one", 0);
    }
    lbl_805F06DC = LoadModel(archive, "sphere_model.dff");
    lbl_805F06E0 = LoadModel(archive, "cube_model.dff");
    lbl_805F06E4 = LoadModel(archive, "cylinder_model.dff");
    lbl_805F06E8 = LoadModel(archive, "capsule_model.dff");
    lbl_805F06EC = LoadModel(archive, "cone_model.dff");
    fn_8004CF68(archive, 1);
}

extern "C" {
/* Debug view: a line of width (0: a thin line), and a thin line. */
void fn_802E0AA0(const UnkDebugLine_80020A20 *line, const UnkColor_8040D2D8 *color, float width);
void fn_802E0B58(const UnkDebugLine_80020A20 *line, const UnkColor_8040D2D8 *color);
/* Debug view: a cylinder, and one in the default colour. */
void fn_802E0B7C(const Vec3f *center, const Vec3f *rotation, const UnkColor_8040D2D8 *color, int axis,
                 float halfHeight, float radius);
void fn_802E0C60(const Vec3f *center, const Vec3f *rotation, int axis, float halfHeight, float radius);
/* Debug view: a capsule, and one in the default colour. */
void fn_802E0C88(const Vec3f *center, const Vec3f *rotation, const UnkColor_8040D2D8 *color, int axis,
                 float halfHeight, float radius);
void fn_802E0D6C(const Vec3f *center, const Vec3f *rotation, int axis, float halfHeight, float radius);
/* Debug view: a box, and one in the default colour. */
void fn_802E0D94(const Vec3f *center, const Vec3f *size, const Vec3f *rotation,
                 const UnkColor_8040D2D8 *color, int axis);
void fn_802E0E5C(const Vec3f *center, const Vec3f *size, const Vec3f *rotation, int axis);
/* Debug view: a sphere of radius size around at, and sphere itself. */
void fn_802E0E84(const Vec3f *at, const UnkColor_8040D2D8 *color, float size);
void fn_802E0F3C(const UnkSphere_80035CEC *sphere, const UnkColor_8040D2D8 *color);
}

extern "C" void fn_802E0F3C(const UnkSphere_80035CEC *sphere, const UnkColor_8040D2D8 *color) {
    fn_802E0E84(&sphere->m_center, color, sphere->m_radius);
}

extern "C" void fn_802E0E84(const Vec3f *at, const UnkColor_8040D2D8 *color, float size) {
    if (color->r == 0xFF) {
        lbl_80584974.fn_802E0A34(new DebugDispSphere(*at, *color, size));
    } else {
        lbl_8058498C.fn_802E0A34(new DebugDispSphere(*at, *color, size));
    }
}

extern "C" void fn_802E0E5C(const Vec3f *center, const Vec3f *size, const Vec3f *rotation, int axis) {
    fn_802E0D94(center, size, rotation, &lbl_805F06D8, axis);
}

extern "C" void fn_802E0D94(const Vec3f *center, const Vec3f *size, const Vec3f *rotation,
                            const UnkColor_8040D2D8 *color, int axis) {
    if (color->r == 0xFF) {
        lbl_80584974.fn_802E0A34(new DebugDispBox(*center, *size, *rotation, *color, axis));
    } else {
        lbl_8058498C.fn_802E0A34(new DebugDispBox(*center, *size, *rotation, *color, axis));
    }
}

extern "C" void fn_802E0D6C(const Vec3f *center, const Vec3f *rotation, int axis, float halfHeight,
                            float radius) {
    fn_802E0C88(center, rotation, &lbl_805F06D8, axis, halfHeight, radius);
}

extern "C" void fn_802E0C88(const Vec3f *center, const Vec3f *rotation, const UnkColor_8040D2D8 *color,
                            int axis, float halfHeight, float radius) {
    if (color->r == 0xFF) {
        lbl_80584974.fn_802E0A34(new DebugDispCapsule(*center, *rotation, *color, axis, halfHeight, radius));
    } else {
        lbl_8058498C.fn_802E0A34(
            new DebugDispCapsule(*center, *rotation, *color, axis, halfHeight, radius));
    }
}

extern "C" void fn_802E0C60(const Vec3f *center, const Vec3f *rotation, int axis, float halfHeight,
                            float radius) {
    fn_802E0B7C(center, rotation, &lbl_805F06D8, axis, halfHeight, radius);
}

extern "C" void fn_802E0B7C(const Vec3f *center, const Vec3f *rotation, const UnkColor_8040D2D8 *color,
                            int axis, float halfHeight, float radius) {
    if (color->r == 0xFF) {
        lbl_80584974.fn_802E0A34(new DebugDispCylinder(*center, *rotation, *color, axis, halfHeight, radius));
    } else {
        lbl_8058498C.fn_802E0A34(
            new DebugDispCylinder(*center, *rotation, *color, axis, halfHeight, radius));
    }
}

extern "C" void fn_802E0B58(const UnkDebugLine_80020A20 *line, const UnkColor_8040D2D8 *color) {
    fn_802E0AA0(line, color, 0.0f);
}

extern "C" void fn_802E0AA0(const UnkDebugLine_80020A20 *line, const UnkColor_8040D2D8 *color, float width) {
    if (color->r == 0xFF) {
        lbl_80584974.fn_802E0A34(new DebugDispLine(*line, *color, width));
    } else {
        lbl_8058498C.fn_802E0A34(new DebugDispLine(*line, *color, width));
    }
}

/* Not original: stands for the queueing functions the linker dropped from retail (unused there),
 * which emitted the list's push_front ahead of the helpers above. */
extern "C" void DebugDisp_QueueOnce(DebugDispBase *shape) {
    lbl_80584A04.fn_802E0A34(shape);
}

/* Never used: retail's .bss ends with 0xd8 bytes nothing references (0x80584A40); kept so that the
 * sections after it keep their places (wave 51). */
#pragma force_active on
// lbl_80584A40: unused bss
static u8 lbl_80584A40[0xd8];
#pragma force_active reset
