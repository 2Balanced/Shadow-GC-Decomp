/* RenderWare: RpCollision (plugin 0x11D, rwID_COLLISPLUGIN), 0x80440410..0x80442B98: collision
 * trees of world sectors and geometries: the tree's stream functions, the plugin's engine, atomic,
 * world-sector and geometry callbacks and its attach function, then the line, box and sphere
 * queries over a world and their dispatcher. One file: its .sbss (0x805F1410..0x805F1428, the
 * instance count and four plugin offsets) ends padded to 8 bytes before plugin 0x122's offset, and
 * its .sdata2 pool (0x805FAF88..0x805FAFA0) is used only by the queries.
 * Built as C without lmw/stmw at -O4,p, inlining only what is declared inline, in definition order
 * (cflags_rw_c; the game's flags give the same code, while the auto-inlining sets cflags_rw_r3,
 * _r5 and _r6 inline the small helpers fn_80440410 and fn_8044043C, which retail calls out of
 * line). Names are inferred from behavior.
 * Wave 42: the tree's stream read/write and the old-format builder share two inline helpers (the
 * chunk size, and the one-block allocation, which walks one byte pointer from the header to the
 * splits and the map: retail's saved register for the tree is a copy of that pointer); the tree
 * header is read through a pointer to const in the writer (the loads move above the stack stores),
 * and a split is two {type, count, index, bound} children, so the old builder's root is 8 bytes.
 * The queries walk the sector tree and then each sector's collision tree with explicit stacks held
 * in structures (their tops stay in memory); the sphere's centre is read through a pointer to
 * const (the plane distance's loads move above the normal's stores), its boxes are built as
 * copies of the centre widened inf first, and the triangle normal is a cross product of two
 * vectors held in R1V3d locals (retail's float registers follow their fields).
 * Wave 53 (R1, probes/RenderWare_RpCollision_W53R1*.py, tools/autowant.py): fn_80441188, the line
 * query, matches (90 rows before) and the file links. What it needed: the tree descent's axis
 * through an inline (R1SplitAxis: colsim wanted it numbered above the stack tops' webs, which a
 * one-expression inline result is; it also fixed the loop-invariant addresses r26-r29); the line
 * copied into the tree iterator field by field (retail reads the direction through the hoisted
 * &sectors.line.delta, r25); in both descents `recip` declared with the block's floats (ahead of
 * them) and loaded after the push, and the floats declared p1, epsilon, p0, right, left (f2/f6
 * and f1/f2 then follow). The .sbss is defined in reverse (GC/2.7 lays it out backwards). */
#include <dolphin/types.h>
#include "Game/rw/r1.h"

extern u8 *lbl_805F15B4;

/* GC/2.7 lays .sbss out in the reverse of definition order. */
s32 lbl_805F1420;
s32 lbl_805F141C;
s32 lbl_805F1418;
s32 lbl_805F1414;
s32 lbl_805F1410;

typedef void (*R1Callback)(void);

/* A child of a split: a leaf (a run of the map's triangles) or another split, and its bound on
 * the split's axis (the left child's upper bound, the right child's lower bound). */
typedef struct R1CollNode {
    u8 type;     /* the split's axis as a byte offset into a vector (0, 4, 8), bit 0 on the left */
    u8 count;    /* triangles in the leaf; 0xFF: a split */
    u16 index;   /* the leaf's first map entry, or the split's index */
    float value;
} R1CollNode;

typedef struct R1CollSplit {
    R1CollNode left;
    R1CollNode right;
} R1CollSplit;

/* A collision tree (the plugin's data in a world sector or a geometry). */
typedef struct R1CollTree {
    u32 flags; /* bit 0: the triangles go through the map */
    R1BBox bbox;
    u16 numTriangles;
    u16 numSplits;
    R1CollSplit *splits;
    u16 *map;
} R1CollTree;

u32 fn_80485D6C(void);
s32 fn_80485D78(u32, u32, R1Callback, R1Callback);
s32 fn_80458B6C(u32, u32, R1Callback, void *, void *);
s32 fn_8045F2F8(u32, u32, R1Callback, R1Callback, void *);
s32 fn_8045F338(u32, R1Callback, R1Callback, R1Callback);
s32 fn_8045994C(u32, u32, R1Callback, R1Callback, void *);
s32 fn_8045998C(u32, R1Callback, R1Callback, R1Callback);
void *fn_8047CEF0(void *, u32, u32, u32, u32);
s32 fn_8047CF50(void *, u32, u32, void *);
void fn_8047D158(void *, u32);
void fn_8047D1C8(void *, u32);
void fn_8047D254(void *, u32);
void fn_8047D2C4(void *, u32);
u32 fn_8047D458(void *, void *, u32);
u32 fn_8047D560(void *, void *, u32);
u32 fn_8047D684(void *, void *, u32);
u32 fn_8047D784(void *, void *, u32);
u32 fn_8047D868(void *, void *, u32);
u32 fn_8047DC28(u32, ...);
void fn_8047DB84(void *);
u32 fn_80480D4C(void *, void *, u32);
u32 fn_80480ED0(void *, void *, u32);
u32 fn_804810FC(void *, u32);
s32 fn_8047BDD0(void *, void *, void *, void *);
s32 fn_8047B720(const void *, void *, void *, void *, void *, void *);
float fn_80482394(float);
R1Sphere *fn_804566D0(void *);

void fn_80440410(void *object) {
    ((void (*)(void *))*(u32 *)(lbl_805F15B4 + 0x10C))(object);
}

/* The size of a tree's struct chunk: the header, the splits and, when present, the map. */
static inline s32 R1CollTreeSize(const R1CollTree *tree) {
    s32 size = tree->numSplits * sizeof(R1CollSplit) + 0x30;
    if ((tree->flags & 1) != 0) size += tree->numTriangles * sizeof(u16);
    return size;
}

s32 fn_8044043C(const R1CollTree *tree) {
    return R1CollTreeSize(tree);
}

/* The tree as the stream holds it: the flags, the box corners (inf first) and the two counts,
 * written as nine little-endian words. */
typedef struct R1CollStreamHeader {
    u32 flags;
    R1V3d inf;
    R1V3d sup;
    u32 numTriangles;
    u32 numSplits;
} R1CollStreamHeader;

/* Stream write: the chunk header (0x2C) and the struct chunk, the header, the splits, the map. */
const R1CollTree *fn_80440468(const R1CollTree *tree, void *stream) {
    s32 size;
    R1CollStreamHeader header;
    size = R1CollTreeSize(tree);
    if (fn_8047CEF0(stream, 0x2C, size, 0x37002, 0x37) == NULL) return NULL;
    if (fn_8047CEF0(stream, 1, size - 0xC, 0x37002, 0x37) == NULL) return NULL;
    header.inf = tree->bbox.inf;
    header.sup = tree->bbox.sup;
    header.flags = tree->flags;
    header.numTriangles = tree->numTriangles;
    header.numSplits = tree->numSplits;
    fn_8047D158(&header, sizeof(header));
    if (fn_80480ED0(stream, &header, sizeof(header)) == 0) return NULL;
    if (tree->numSplits != 0) {
        u32 i;
        for (i = 0; i < tree->numSplits; i++) {
            R1CollSplit split = tree->splits[i];
            fn_8047D1C8(&split.left.index, sizeof(u16));
            fn_8047D1C8(&split.right.index, sizeof(u16));
            fn_8047D158(&split.left.value, sizeof(float));
            fn_8047D158(&split.right.value, sizeof(float));
            if (fn_80480ED0(stream, &split, sizeof(split)) == 0) return NULL;
        }
    }
    if ((tree->flags & 1) != 0 &&
        fn_8047D560(stream, tree->map, tree->numTriangles * sizeof(u16)) == 0) {
        return NULL;
    }
    return tree;
}

/* An error record for fn_8047DB84: the plugin and the code fn_8047DC28 builds. */
typedef struct R1Error {
    s32 pluginID;
    s32 errorCode;
} R1Error;

#define R1Malloc(size, hint) (((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))((size), (hint)))
#define R1Free(block) (((void (*)(void *))*(u32 *)(lbl_805F15B4 + 0x10C))(block))

/* Allocates a tree in one block: the header, the splits 16-byte aligned behind it, then the map
 * (when flags bit 0 is set). fn_80440670 and the old-format builder fn_80440920 inline it. */
static inline R1CollTree *R1CollTreeCreate(u16 numTriangles, u16 numSplits, u32 flags,
                                           R1BBox *bbox) {
    u8 *memory;
    R1CollTree *tree;
    s32 size = sizeof(R1CollTree);
    if (numSplits != 0) size = numSplits * sizeof(R1CollSplit) + sizeof(R1CollTree) + 0xF;
    if ((flags & 1) != 0) size += numTriangles * sizeof(u16) + 1;
    memory = (u8 *)R1Malloc(size, 0x3002C);
    if (memory == NULL) {
        R1Error error;
        error.pluginID = 0x11D;
        error.errorCode = fn_8047DC28(0x80000013, size);
        fn_8047DB84(&error);
        return NULL;
    }
    tree = (R1CollTree *)memory;
    tree->flags = flags;
    tree->numTriangles = numTriangles;
    tree->numSplits = numSplits;
    tree->bbox = *bbox;
    memory += sizeof(R1CollTree);
    if (numSplits != 0) {
        memory = (u8 *)(((u32)memory + 0xF) & ~0xF);
        tree->splits = (R1CollSplit *)memory;
        memory += numSplits * sizeof(R1CollSplit);
    } else {
        tree->splits = NULL;
    }
    if ((flags & 1) != 0) {
        tree->map = (u16 *)(((u32)memory + 1) & ~1);
    } else {
        tree->map = NULL;
    }
    return tree;
}

/* Stream read of the struct chunk fn_80440468 writes. */
R1CollTree *fn_80440670(void *stream) {
    R1CollStreamHeader header;
    R1BBox bbox;
    R1CollTree *tree;
    u32 version;
    if (fn_8047CF50(stream, 1, 0, &version) == 0) return NULL;
    if (fn_80480D4C(stream, &header, sizeof(header)) != sizeof(header)) return NULL;
    fn_8047D254(&header, sizeof(header));
    bbox.inf = header.inf;
    bbox.sup = header.sup;
    tree = R1CollTreeCreate(header.numTriangles, header.numSplits, header.flags, &bbox);
    if (tree == NULL) return NULL;
    if (tree->numSplits != 0) {
        u32 size = tree->numSplits * sizeof(R1CollSplit);
        u32 i;
        R1CollSplit *split;
        if (size != fn_80480D4C(stream, tree->splits, size)) {
            R1Free(tree);
            return NULL;
        }
        split = tree->splits;
        for (i = 0; i < tree->numSplits; i++, split++) {
            fn_8047D2C4(&split->left.index, sizeof(u16));
            fn_8047D2C4(&split->right.index, sizeof(u16));
            fn_8047D254(&split->left.value, sizeof(float));
            fn_8047D254(&split->right.value, sizeof(float));
        }
    }
    if ((tree->flags & 1) != 0 && fn_8047D684(stream, tree->map, tree->numTriangles * sizeof(u16)) == 0) {
        R1Free(tree);
        return NULL;
    }
    return tree;
}

/* Builds a tree from the pre-3.6 stream format (fn_80440E80): each split as two words (the axis
 * and the children's kinds, then the children's indices) and its two bounds, then the leaves in
 * depth-first order (count << 16 | first triangle), then the map, one word per entry. A leaf of
 * more than 0xEF triangles sets *status and fails. */
R1CollTree *fn_80440920(void *stream, u32 numTriangles, u32 numSplits, R1BBox *bbox,
                        s32 *status) {
    R1CollNode *stack[34];
    R1CollNode root;
    R1Error error;
    R1CollTree *tree;
    *status = 0;
    tree = R1CollTreeCreate(numTriangles, numSplits, 1, bbox);
    if (tree == NULL) return NULL;
    if (tree->numSplits != 0) {
        R1CollSplit *split = tree->splits;
        u32 depth;
        u32 i;
        R1CollNode *node;
        for (i = 0; i < tree->numSplits; i++, split++) {
            u32 kinds;
            u32 indices;
            if (fn_8047D868(stream, &kinds, sizeof(kinds)) == 0 ||
                fn_8047D868(stream, &indices, sizeof(indices)) == 0 ||
                fn_8047D784(stream, &split->left.value, sizeof(float)) == 0 ||
                fn_8047D784(stream, &split->right.value, sizeof(float)) == 0) {
                R1Free(tree);
                return NULL;
            }
            split->right.type = kinds >> 16;
            split->left.type = split->right.type | 1;
            split->right.index = indices;
            split->left.index = indices >> 16;
            if (((kinds >> 8) & 0xFF) == 2) {
                split->left.count = 0xFF;
            } else {
                split->left.count = 0;
            }
            if ((kinds & 0xFF) == 2) {
                split->right.count = 0xFF;
            } else {
                split->right.count = 0;
            }
        }
        root.count = 0xFF;
        root.index = 0;
        node = &root;
        depth = 1;
        while (depth != 0) {
            if (node->count != 0xFF) {
                u32 leaf;
                u32 count;
                if (fn_8047D868(stream, &leaf, sizeof(leaf)) == 0) {
                    R1Free(tree);
                    return NULL;
                }
                count = leaf >> 16;
                if (count > 0xEF) {
                    *status = 1;
                    R1Free(tree);
                    error.pluginID = 0x11D;
                    error.errorCode = fn_8047DC28(1);
                    fn_8047DB84(&error);
                    return NULL;
                }
                node->count = count;
                depth--;
                node->index = leaf;
                node = stack[depth];
            } else {
                R1CollSplit *child = &tree->splits[node->index];
                stack[depth] = &child->right;
                depth++;
                node = &child->left;
            }
        }
    } else if (fn_804810FC(stream, 4) == 0) {
        R1Free(tree);
        return NULL;
    }
    if ((tree->flags & 1) != 0) {
        u32 i;
        for (i = 0; i < tree->numTriangles; i++) {
            u32 entry;
            if (fn_8047D868(stream, &entry, sizeof(entry)) == 0) {
                R1Free(tree);
                return NULL;
            }
            tree->map[i] = entry;
        }
    }
    return tree;
}

/* The plugin's engine constructor and destructor (registered with fn_80485D78). */
void *fn_80440D28(void *instance, s32 offset, s32 size) {
    lbl_805F1410++;
    *(u32 *)(lbl_805F15B4 + lbl_805F1414) = 0;
    return instance;
}

void *fn_80440D48(void *instance, s32 offset, s32 size) {
    lbl_805F1410--;
    return instance;
}

u32 *fn_80440D58(u32 *object, u32 offset) {
    u32 value = *(u32 *)((u8 *)object + offset);
    if (value != 0) {
        fn_80440410((void *)value);
        *(u32 *)((u8 *)object + offset) = 0;
    }
    return object;
}

void fn_80440DA8(u32 *object, u32 offset) {
    *(u32 *)((u8 *)object + offset) = 0;
}

void *fn_80440DB4(const u32 *object, u32 offset) {
    if (*(const u32 *)((const u8 *)object + offset) != 0) {
        return (u8 *)fn_8044043C((const R1CollTree *)*(const u32 *)((const u8 *)object + offset)) + 0x10;
    }
    return NULL;
}

/* Stream write callback: the engine version, then the collision tree. */
void *fn_80440DEC(void *stream, s32 length, const void *object, s32 offset, s32 size) {
    u32 value = *(const u32 *)((const u8 *)object + offset);
    if (value != 0) {
        u32 context = fn_80485D6C();
        if (fn_8047D458(stream, &context, 4) == 0) {
            return NULL;
        }
        if (fn_80440468((R1CollTree *)*(const u32 *)((const u8 *)object + offset), stream) == NULL) {
            return NULL;
        }
    }
    return stream;
}

/* Stream read callback: a pre-3.6 tree is rebuilt (fn_80440920) inside the object's box, a newer
 * one read (fn_80440670). */
void *fn_80440E80(void *stream, s32 length, void *object, s32 offset, s32 size) {
    u32 version;
    u32 type;
    R1BBox box;
    s32 status;

    if (fn_8047D868(stream, &version, 4) == 0) {
        return NULL;
    }
    if (version < 0x36001) {
        if (fn_8047D868(stream, &type, 4) == 0) {
            return NULL;
        }
        if (((R1Geometry *)object)->m_type == 8) {
            R1Sphere *sphere = &((R1Geometry *)object)->m_morphTarget->m_boundingSphere;
            box.inf.x = sphere->center.x - sphere->radius;
            box.inf.y = sphere->center.y - sphere->radius;
            box.inf.z = sphere->center.z - sphere->radius;
            box.sup.x = sphere->center.x + sphere->radius;
            box.sup.y = sphere->center.y + sphere->radius;
            box.sup.z = sphere->center.z + sphere->radius;
        } else {
            box = ((R1WorldSector *)object)->m_boundingBox;
        }
        status = 0;
        *(void **)((u8 *)object + offset) = fn_80440920(stream, type, version - 1, &box, &status);
        if (status != 0) {
            return stream;
        }
    } else {
        if (fn_8047CF50(stream, 0x2C, 0, 0) == 0) {
            return NULL;
        }
        *(void **)((u8 *)object + offset) = fn_80440670(stream);
    }
    if (*(void **)((u8 *)object + offset) != NULL) {
        return stream;
    }
    return NULL;
}

void fn_80441018(u32 *object) {
    *(u32 *)((u8 *)object + lbl_805F1418) = 0;
}

static inline u32 R1Positive(s32 value) {
    return (u32)(-value & ~value) >> 0x1F;
}

static inline u32 R1Nonnegative(s32 value) {
    return ((u32)value >> 0x1F) ^ 1;
}

static inline int R1Nonzero(int value) {
    return (u32)(-value | value) >> 0x1F;
}

int fn_80441028(void) {
    int success;
    s32 offset = fn_80485D78(4, 0x11D, (R1Callback)fn_80440D28, (R1Callback)fn_80440D48);
    lbl_805F1414 = offset;
    success = R1Positive(offset);
    if (success) {
        int attached;
        offset = fn_80458B6C(4, 0x11D, (R1Callback)fn_80441018, NULL, NULL);
        lbl_805F1418 = offset;
        success = R1Positive(offset);
        if (success) {
            offset = fn_8045F2F8(4, 0x11D, (R1Callback)fn_80440DA8, (R1Callback)fn_80440D58, NULL);
            lbl_805F1420 = offset;
            success = R1Nonnegative(offset);
            if (success) {
                success = R1Nonnegative(fn_8045F338(0x11D, (R1Callback)fn_80440E80,
                                                         (R1Callback)fn_80440DEC,
                                                         (R1Callback)fn_80440DB4));
            }
            success = R1Nonzero(success);
        }
        attached = R1Nonzero(success);
        if (attached) {
            offset = fn_8045994C(4, 0x11D, (R1Callback)fn_80440DA8, (R1Callback)fn_80440D58, NULL);
            lbl_805F141C = offset;
            success = R1Nonnegative(offset);
            if (success) {
                success = R1Nonnegative(fn_8045998C(0x11D, (R1Callback)fn_80440E80,
                                                         (R1Callback)fn_80440DEC,
                                                         (R1Callback)fn_80440DB4));
            }
            attached = R1Nonzero(success);
        }
        success = attached;
    }
    return success;
}

/* A line intersection's line. */
typedef struct R1Line {
    R1V3d start;
    R1V3d end;
} R1Line;

/* The world's sector tree: planes, with world sectors (type -1) at the leaves. */
typedef struct R1Sector {
    s32 type; /* a plane's axis as a byte offset into a vector; -1: a world sector */
} R1Sector;

typedef struct R1PlaneSector {
    s32 type;
    float value;
    R1Sector *leftSubTree;
    R1Sector *rightSubTree;
    float leftValue;  /* the left subtree's upper bound */
    float rightValue; /* the right subtree's lower bound */
} R1PlaneSector;

typedef struct R1World {
    u8 field_0x0[0x1C];
    R1Sector *rootSector;
} R1World;

/* What a query passes its callback for each triangle. */
typedef struct R1CollTriangle {
    R1V3d normal;
    R1V3d point;
    s32 index;
    R1V3d *vertices[3];
} R1CollTriangle;

typedef R1CollTriangle *(*R1CollCallback)(void *intersection, R1WorldSector *sector,
                                          R1CollTriangle *triangle, float distance, void *data);

/* The world sectors a box touches, depth first. */
typedef struct R1SectorBoxIter {
    R1BBox box;
    R1Sector *stack[65];
    R1Sector **top;
} R1SectorBoxIter;

/* The leaves of a tree a box touches; clip holds a bit per face of the inner box the node still
 * crosses (1 << axis: below inf, 2 << axis: above sup), so a leaf with none needs no test. */
typedef struct R1CollBoxEntry {
    R1CollNode *node;
    u32 clip;
} R1CollBoxEntry;

typedef struct R1CollBoxIter {
    R1CollTree *tree;
    R1BBox box;
    R1BBox inner;
    R1CollNode root;
    R1CollBoxEntry stack[33];
    R1CollBoxEntry *top;
} R1CollBoxIter;

/* A line as the line query walks it: the start, the direction to the end, its reciprocals (0
 * where a component is 0) and a tolerance per axis. */
typedef struct R1CollLine {
    R1V3d start;
    R1V3d delta;
    R1V3d recip;
    R1V3d epsilon;
} R1CollLine;

/* The world sectors a line crosses, each with the part of the line inside it (t0..t1). */
typedef struct R1SectorLineEntry {
    R1Sector *sector;
    float t0;
    float t1;
} R1SectorLineEntry;

typedef struct R1SectorLineIter {
    R1CollLine line;
    R1SectorLineEntry stack[65];
    R1SectorLineEntry *top;
} R1SectorLineIter;

/* The leaves of a tree a line crosses. */
typedef struct R1CollLineEntry {
    R1CollNode *node;
    float t0;
    float t1;
} R1CollLineEntry;

typedef struct R1CollLineIter {
    R1CollTree *tree;
    R1CollLine line;
    R1CollNode root;
    R1CollLineEntry stack[33];
    R1CollLineEntry *top;
} R1CollLineIter;

#define R1Abs(x) ((x) >= 0.0f ? (x) : -(x))
#define R1Max(a, b) ((a) >= (b) ? (a) : (b))

static inline u32 R1SplitAxis(const R1CollSplit *split) {
    return split->left.type & 0xC;
}

/* Line query: calls back for every triangle the line from start to end crosses (front faces,
 * Moller-Trumbore), with distance the fraction of the line before the hit. */
void fn_80441188(R1World *world, R1Line *line, R1CollCallback callback, void *data) {
    R1SectorLineIter sectors;
    R1CollLineIter leaves;
    R1CollTriangle triangle;
    sectors.line.start = line->start;
    sectors.line.delta.x = line->end.x - line->start.x;
    sectors.line.delta.y = line->end.y - line->start.y;
    sectors.line.delta.z = line->end.z - line->start.z;
    sectors.line.recip.x = sectors.line.delta.x != 0.0f ? 1.0f / sectors.line.delta.x : 0.0f;
    sectors.line.recip.y = sectors.line.delta.y != 0.0f ? 1.0f / sectors.line.delta.y : 0.0f;
    sectors.line.recip.z = sectors.line.delta.z != 0.0f ? 1.0f / sectors.line.delta.z : 0.0f;
    sectors.line.epsilon.x = R1Max(R1Abs(line->start.x), R1Abs(line->end.x));
    sectors.line.epsilon.y = R1Max(R1Abs(line->start.y), R1Abs(line->end.y));
    sectors.line.epsilon.z = R1Max(R1Abs(line->start.z), R1Abs(line->end.z));
    sectors.line.epsilon.x = 0.000001f * sectors.line.epsilon.x;
    sectors.line.epsilon.y = 0.000001f * sectors.line.epsilon.y;
    sectors.line.epsilon.z = 0.000001f * sectors.line.epsilon.z;
    sectors.stack[0].sector = world->rootSector;
    sectors.stack[0].t0 = 0.0f;
    sectors.stack[0].t1 = 1.0f;
    sectors.top = &sectors.stack[1];
    while (sectors.top > sectors.stack) {
        R1WorldSector *sector;
        R1CollTree *tree;
        sectors.top--;
        while (sectors.top->sector->type >= 0) {
            R1PlaneSector *plane = (R1PlaneSector *)sectors.top->sector;
            float recip;
            float start = *(float *)((u8 *)&sectors.line.start + plane->type);
            float delta = *(float *)((u8 *)&sectors.line.delta + plane->type);
            float p1 = sectors.top->t1 * delta + start;
            float epsilon = *(float *)((u8 *)&sectors.line.epsilon + plane->type);
            float p0 = sectors.top->t0 * delta + start;
            float right = plane->rightValue - epsilon;
            float left = plane->leftValue + epsilon;
            if (delta > 0.0f) {
                if (right > p1) {
                    sectors.top->sector = plane->leftSubTree;
                } else if (left < p0) {
                    sectors.top->sector = plane->rightSubTree;
                } else {
                    sectors.top++;
                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);
                    sectors.top->sector = plane->leftSubTree;
                    sectors.top->t0 = sectors.top[-1].t0;
                    sectors.top->t1 = sectors.top[-1].t1;
                    if (left < p1) sectors.top->t1 += recip * (left - p1);
                    sectors.top[-1].sector = plane->rightSubTree;
                    if (right > p0) sectors.top[-1].t0 += recip * (right - p0);
                }
            } else {
                if (left < p1) {
                    sectors.top->sector = plane->rightSubTree;
                } else if (right > p0) {
                    sectors.top->sector = plane->leftSubTree;
                } else {
                    sectors.top++;
                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);
                    sectors.top->sector = plane->rightSubTree;
                    sectors.top->t0 = sectors.top[-1].t0;
                    sectors.top->t1 = sectors.top[-1].t1;
                    if (right > p1) sectors.top->t1 += recip * (right - p1);
                    sectors.top[-1].sector = plane->leftSubTree;
                    if (left < p0) sectors.top[-1].t0 += recip * (left - p0);
                }
            }
        }
        sector = (R1WorldSector *)sectors.top->sector;
        tree = *(R1CollTree **)((u8 *)sector + lbl_805F1420);
        if (tree != NULL) {
            R1Triangle *triangles = sector->m_triangles;
            R1V3d *vertices = sector->m_vertices;
            leaves.tree = tree;
            leaves.root.index = 0;
            leaves.root.count = 0xFF;
            if (tree->numSplits == 0) leaves.root.count = tree->numTriangles;
            leaves.line.start = sectors.line.start;
            leaves.line.delta = sectors.line.delta;
            leaves.line.recip = sectors.line.recip;
            leaves.line.epsilon = sectors.line.epsilon;
            leaves.stack[0].node = &leaves.root;
            leaves.stack[0].t0 = sectors.top->t0;
            leaves.stack[0].t1 = sectors.top->t1;
            leaves.top = &leaves.stack[1];
            while (leaves.top > leaves.stack) {
                u16 i;
                u16 start;
                u16 count;
                leaves.top--;
                while (leaves.top->node->count == 0xFF) {
                    R1CollSplit *split = &leaves.tree->splits[leaves.top->node->index];
                    u32 axis = R1SplitAxis(split);
                    float recip;
                    float start = *(float *)((u8 *)&leaves.line.start + axis);
                    float delta = *(float *)((u8 *)&leaves.line.delta + axis);
                    float p1 = leaves.top->t1 * delta + start;
                    float epsilon = *(float *)((u8 *)&leaves.line.epsilon + axis);
                    float p0 = leaves.top->t0 * delta + start;
                    float right = split->right.value - epsilon;
                    float left = split->left.value + epsilon;
                    if (delta > 0.0f) {
                        if (right > p1) {
                            leaves.top->node = &split->left;
                        } else if (left < p0) {
                            leaves.top->node = &split->right;
                        } else {
                            leaves.top++;
                            recip = *(float *)((u8 *)&leaves.line.recip + axis);
                            leaves.top->node = &split->left;
                            leaves.top->t0 = leaves.top[-1].t0;
                            leaves.top->t1 = leaves.top[-1].t1;
                            if (left < p1) leaves.top->t1 += recip * (left - p1);
                            leaves.top[-1].node = &split->right;
                            if (right > p0) leaves.top[-1].t0 += recip * (right - p0);
                        }
                    } else {
                        if (left < p1) {
                            leaves.top->node = &split->right;
                        } else if (right > p0) {
                            leaves.top->node = &split->left;
                        } else {
                            leaves.top++;
                            recip = *(float *)((u8 *)&leaves.line.recip + axis);
                            leaves.top->node = &split->right;
                            leaves.top->t0 = leaves.top[-1].t0;
                            leaves.top->t1 = leaves.top[-1].t1;
                            if (right > p1) leaves.top->t1 += recip * (right - p1);
                            leaves.top[-1].node = &split->left;
                            if (left < p0) leaves.top[-1].t0 += recip * (left - p0);
                        }
                    }
                }
                start = leaves.top->node->index;
                count = leaves.top->node->count;
                for (i = start; i < start + count; i++) {
                    u32 index = tree->map != NULL ? tree->map[i] : i;
                    R1Triangle *face = &triangles[index];
                    R1V3d *v0 = &vertices[face->vertIndex[0]];
                    R1V3d *v1 = &vertices[face->vertIndex[1]];
                    R1V3d *v2 = &vertices[face->vertIndex[2]];
                    R1V3d e1;
                    R1V3d e2;
                    R1V3d p;
                    float det;
                    float t;
                    int result;
                    e1.x = v1->x - v0->x;
                    e1.y = v1->y - v0->y;
                    e1.z = v1->z - v0->z;
                    e2.x = v2->x - v0->x;
                    e2.y = v2->y - v0->y;
                    e2.z = v2->z - v0->z;
                    p.x = sectors.line.delta.y * e2.z - sectors.line.delta.z * e2.y;
                    p.y = sectors.line.delta.z * e2.x - sectors.line.delta.x * e2.z;
                    p.z = sectors.line.delta.x * e2.y - sectors.line.delta.y * e2.x;
                    det = e1.x * p.x + e1.y * p.y + e1.z * p.z;
                    result = det > 0.00000001f;
                    if (result) {
                        float lo = 0.00001f * -det;
                        float hi = det - lo;
                        R1V3d s;
                        float u;
                        s.x = sectors.line.start.x - v0->x;
                        s.y = sectors.line.start.y - v0->y;
                        s.z = sectors.line.start.z - v0->z;
                        u = s.x * p.x + s.y * p.y + s.z * p.z;
                        result = u >= lo && u <= hi;
                        if (result) {
                            R1V3d q;
                            float v;
                            q.x = s.y * e1.z - s.z * e1.y;
                            q.y = s.z * e1.x - s.x * e1.z;
                            q.z = s.x * e1.y - s.y * e1.x;
                            v = sectors.line.delta.x * q.x + sectors.line.delta.y * q.y +
                                sectors.line.delta.z * q.z;
                            result = v >= lo && u + v <= hi;
                            if (result) {
                                t = e2.x * q.x + e2.y * q.y + e2.z * q.z;
                                result = t >= lo && t <= hi;
                                if (result) t /= det;
                            }
                        }
                    }
                    if (result) {
                        R1V3d a;
                        R1V3d b;
                        float scale;
                        triangle.point = *v0;
                        triangle.index = index;
                        triangle.vertices[0] = v0;
                        triangle.vertices[1] = v1;
                        triangle.vertices[2] = v2;
                        a.x = v1->x - v0->x;
                        a.y = v1->y - v0->y;
                        a.z = v1->z - v0->z;
                        b.x = v2->x - v0->x;
                        b.y = v2->y - v0->y;
                        b.z = v2->z - v0->z;
                        triangle.normal.x = a.y * b.z - a.z * b.y;
                        triangle.normal.y = a.z * b.x - a.x * b.z;
                        triangle.normal.z = a.x * b.y - a.y * b.x;
                        scale = fn_80482394(triangle.normal.x * triangle.normal.x +
                                            triangle.normal.y * triangle.normal.y +
                                            triangle.normal.z * triangle.normal.z);
                        triangle.normal.x *= scale;
                        triangle.normal.y *= scale;
                        triangle.normal.z *= scale;
                        if (callback(line, sector, &triangle, t, data) == NULL) return;
                    }
                }
            }
        }
    }
}

/* Box query: calls back for every triangle of the collision trees whose bounds the box touches
 * (fn_8047BDD0 tests the ones the box does not wholly contain), with distance 0. */
void fn_80441BF8(R1World *world, R1BBox *box, R1CollCallback callback, void *data) {
    R1SectorBoxIter sectors;
    R1CollBoxIter leaves;
    R1CollTriangle triangle;
    sectors.box = *box;
    sectors.stack[0] = world->rootSector;
    sectors.top = &sectors.stack[1];
    while (sectors.top > sectors.stack) {
        R1WorldSector *sector;
        R1CollTree *tree;
        sectors.top--;
        while ((*sectors.top)->type >= 0) {
            R1PlaneSector *plane = (R1PlaneSector *)*sectors.top;
            if (plane->rightValue > *(float *)((u8 *)&sectors.box.sup + plane->type)) {
                *sectors.top = plane->leftSubTree;
            } else {
                *sectors.top = plane->rightSubTree;
                if (plane->leftValue >= *(float *)((u8 *)&sectors.box.inf + plane->type)) {
                    sectors.top++;
                    *sectors.top = plane->leftSubTree;
                }
            }
        }
        sector = (R1WorldSector *)*sectors.top;
        tree = *(R1CollTree **)((u8 *)sector + lbl_805F1420);
        if (tree != NULL) {
            R1Triangle *triangles = sector->m_triangles;
            R1V3d *vertices = sector->m_vertices;
            if (tree->bbox.inf.x <= box->sup.x && tree->bbox.inf.y <= box->sup.y &&
                tree->bbox.inf.z <= box->sup.z && tree->bbox.sup.x >= box->inf.x &&
                tree->bbox.sup.y >= box->inf.y && tree->bbox.sup.z >= box->inf.z) {
                leaves.tree = tree;
                leaves.root.index = 0;
                leaves.root.count = 0xFF;
                if (tree->numSplits == 0) leaves.root.count = tree->numTriangles;
                leaves.box = *box;
                leaves.inner = *box;
                leaves.stack[0].node = &leaves.root;
                leaves.stack[0].clip = (tree->bbox.inf.x < box->inf.x ? 1 : 0) |
                                       (tree->bbox.inf.y < box->inf.y ? 4 : 0) |
                                       (tree->bbox.inf.z < box->inf.z ? 0x10 : 0) |
                                       (tree->bbox.sup.x > box->sup.x ? 2 : 0) |
                                       (tree->bbox.sup.y > box->sup.y ? 8 : 0) |
                                       (tree->bbox.sup.z > box->sup.z ? 0x20 : 0);
                leaves.top = &leaves.stack[1];
            } else {
                leaves.top = &leaves.stack[0];
            }
            while (leaves.top > leaves.stack) {
                u16 i;
                u32 clip;
                u16 start;
                u16 count;
                leaves.top--;
                for (;;) {
                    R1CollNode *node = leaves.top->node;
                    R1CollSplit *split;
                    u32 axis;
                    if (node->count != 0xFF) {
                        start = node->index;
                        clip = leaves.top->clip;
                        count = node->count;
                        break;
                    }
                    if (leaves.top->clip == 0) {
                        R1CollNode *first;
                        R1CollNode *last;
                        split = &leaves.tree->splits[node->index];
                        first = &split->left;
                        while (first->count == 0xFF) first = &leaves.tree->splits[first->index].left;
                        last = &split->right;
                        while (last->count == 0xFF) last = &leaves.tree->splits[last->index].right;
                        clip = 0;
                        start = first->index;
                        count = last->index + last->count - first->index;
                        break;
                    }
                    split = &leaves.tree->splits[node->index];
                    axis = split->left.type & 0xC;
                    if (split->right.value > *(float *)((u8 *)&leaves.box.sup + axis)) {
                        leaves.top->node = &split->left;
                    } else {
                        leaves.top->node = &split->right;
                        if (split->left.value >= *(float *)((u8 *)&leaves.box.inf + axis)) {
                            leaves.top++;
                            leaves.top->node = &split->left;
                            leaves.top->clip = leaves.top[-1].clip;
                            if (split->left.value <= *(float *)((u8 *)&leaves.inner.sup + axis)) {
                                leaves.top->clip &= ~(2 << (axis >> 1));
                            }
                            if (split->right.value >= *(float *)((u8 *)&leaves.inner.inf + axis)) {
                                leaves.top[-1].clip &= ~(1 << (axis >> 1));
                            }
                        }
                    }
                }
                for (i = start; i < start + count; i++) {
                    u32 index = tree->map != NULL ? tree->map[i] : i;
                    R1Triangle *face = &triangles[index];
                    R1V3d *v0 = &vertices[face->vertIndex[0]];
                    R1V3d *v1 = &vertices[face->vertIndex[1]];
                    R1V3d *v2 = &vertices[face->vertIndex[2]];
                    R1V3d a;
                    R1V3d b;
                    float scale;
                    if (clip != 0 && fn_8047BDD0(box, v0, v1, v2) == 0) continue;
                    triangle.point = *v0;
                    triangle.index = index;
                    triangle.vertices[0] = v0;
                    triangle.vertices[1] = v1;
                    triangle.vertices[2] = v2;
                    a.x = v1->x - v0->x;
                    a.y = v1->y - v0->y;
                    a.z = v1->z - v0->z;
                    b.x = v2->x - v0->x;
                    b.y = v2->y - v0->y;
                    b.z = v2->z - v0->z;
                    triangle.normal.x = a.y * b.z - a.z * b.y;
                    triangle.normal.y = a.z * b.x - a.x * b.z;
                    triangle.normal.z = a.x * b.y - a.y * b.x;
                    scale = fn_80482394(triangle.normal.x * triangle.normal.x +
                                        triangle.normal.y * triangle.normal.y +
                                        triangle.normal.z * triangle.normal.z);
                    triangle.normal.x *= scale;
                    triangle.normal.y *= scale;
                    triangle.normal.z *= scale;
                    if (callback(box, sector, &triangle, 0.0f, data) == NULL) return;
                }
            }
        }
    }
}

/* Sphere query: the leaves the sphere's box touches, with the box of 0.57 times the radius as the
 * inner box; the triangles a leaf does not wholly contain are tested with fn_8047B720. distance is
 * the plane's distance from the centre over the radius. */
void fn_80442210(R1World *world, const R1Sphere *sphere, void *intersection, R1CollCallback callback,
                 void *data) {
    R1SectorBoxIter sectors;
    R1CollBoxIter leaves;
    R1CollTriangle triangle;
    R1BBox box;
    R1BBox inner;
    R1V3d center;
    float distance;
    float radius = sphere->radius;
    float recip = 1.0f / radius;
    float half = 0.57f * radius;
    center = sphere->center;
    box.sup = center;
    box.inf = center;
    box.inf.x -= radius;
    box.inf.y -= radius;
    box.inf.z -= radius;
    box.sup.x += radius;
    box.sup.y += radius;
    box.sup.z += radius;
    inner.sup = center;
    inner.inf = center;
    inner.inf.x -= half;
    inner.inf.y -= half;
    inner.inf.z -= half;
    inner.sup.x += half;
    inner.sup.y += half;
    inner.sup.z += half;
    sectors.box = box;
    sectors.stack[0] = world->rootSector;
    sectors.top = &sectors.stack[1];
    while (sectors.top > sectors.stack) {
        R1WorldSector *sector;
        R1CollTree *tree;
        sectors.top--;
        while ((*sectors.top)->type >= 0) {
            R1PlaneSector *plane = (R1PlaneSector *)*sectors.top;
            if (plane->rightValue > *(float *)((u8 *)&sectors.box.sup + plane->type)) {
                *sectors.top = plane->leftSubTree;
            } else {
                *sectors.top = plane->rightSubTree;
                if (plane->leftValue >= *(float *)((u8 *)&sectors.box.inf + plane->type)) {
                    sectors.top++;
                    *sectors.top = plane->leftSubTree;
                }
            }
        }
        sector = (R1WorldSector *)*sectors.top;
        tree = *(R1CollTree **)((u8 *)sector + lbl_805F1420);
        if (tree != NULL) {
            float d;
            float distance2;
            d = sphere->center.x < tree->bbox.inf.x ? tree->bbox.inf.x - sphere->center.x : (sphere->center.x > tree->bbox.sup.x ? sphere->center.x - tree->bbox.sup.x : 0.0f);
            distance2 = d * d;
            d = sphere->center.y < tree->bbox.inf.y ? tree->bbox.inf.y - sphere->center.y : (sphere->center.y > tree->bbox.sup.y ? sphere->center.y - tree->bbox.sup.y : 0.0f);
            distance2 += d * d;
            d = sphere->center.z < tree->bbox.inf.z ? tree->bbox.inf.z - sphere->center.z : (sphere->center.z > tree->bbox.sup.z ? sphere->center.z - tree->bbox.sup.z : 0.0f);
            distance2 += d * d;
            if (distance2 <= sphere->radius * sphere->radius) {
                R1Triangle *triangles = sector->m_triangles;
                R1V3d *vertices = sector->m_vertices;
                if (tree->bbox.inf.x <= box.sup.x && tree->bbox.inf.y <= box.sup.y &&
                    tree->bbox.inf.z <= box.sup.z && tree->bbox.sup.x >= box.inf.x &&
                    tree->bbox.sup.y >= box.inf.y && tree->bbox.sup.z >= box.inf.z) {
                    leaves.tree = tree;
                    leaves.root.index = 0;
                    leaves.root.count = 0xFF;
                    if (tree->numSplits == 0) leaves.root.count = tree->numTriangles;
                    leaves.box = box;
                    leaves.inner = inner;
                    leaves.stack[0].node = &leaves.root;
                    leaves.stack[0].clip = (tree->bbox.inf.x < inner.inf.x ? 1 : 0) |
                                           (tree->bbox.inf.y < inner.inf.y ? 4 : 0) |
                                           (tree->bbox.inf.z < inner.inf.z ? 0x10 : 0) |
                                           (tree->bbox.sup.x > inner.sup.x ? 2 : 0) |
                                           (tree->bbox.sup.y > inner.sup.y ? 8 : 0) |
                                           (tree->bbox.sup.z > inner.sup.z ? 0x20 : 0);
                    leaves.top = &leaves.stack[1];
                } else {
                    leaves.top = &leaves.stack[0];
                }
                while (leaves.top > leaves.stack) {
                    u16 i;
                    u32 clip;
                    u16 start;
                    u16 count;
                    leaves.top--;
                    for (;;) {
                        R1CollNode *node = leaves.top->node;
                        R1CollSplit *split;
                        u32 axis;
                        if (node->count != 0xFF) {
                            start = node->index;
                            clip = leaves.top->clip;
                            count = node->count;
                            break;
                        }
                        if (leaves.top->clip == 0) {
                            R1CollNode *first;
                            R1CollNode *last;
                            split = &leaves.tree->splits[node->index];
                            first = &split->left;
                            while (first->count == 0xFF) first = &leaves.tree->splits[first->index].left;
                            last = &split->right;
                            while (last->count == 0xFF) last = &leaves.tree->splits[last->index].right;
                            clip = 0;
                            start = first->index;
                            count = last->index + last->count - first->index;
                            break;
                        }
                        split = &leaves.tree->splits[node->index];
                        axis = split->left.type & 0xC;
                        if (split->right.value > *(float *)((u8 *)&leaves.box.sup + axis)) {
                            leaves.top->node = &split->left;
                        } else {
                            leaves.top->node = &split->right;
                            if (split->left.value >= *(float *)((u8 *)&leaves.box.inf + axis)) {
                                leaves.top++;
                                leaves.top->node = &split->left;
                                leaves.top->clip = leaves.top[-1].clip;
                                if (split->left.value <= *(float *)((u8 *)&leaves.inner.sup + axis)) {
                                    leaves.top->clip &= ~(2 << (axis >> 1));
                                }
                                if (split->right.value >= *(float *)((u8 *)&leaves.inner.inf + axis)) {
                                    leaves.top[-1].clip &= ~(1 << (axis >> 1));
                                }
                            }
                        }
                    }
                    for (i = start; i < start + count; i++) {
                        u32 index = tree->map != NULL ? tree->map[i] : i;
                        R1Triangle *face = &triangles[index];
                        R1V3d *v0 = &vertices[face->vertIndex[0]];
                        R1V3d *v1 = &vertices[face->vertIndex[1]];
                        R1V3d *v2 = &vertices[face->vertIndex[2]];
                        if (clip == 0) {
                            R1V3d a;
                            R1V3d b;
                            float scale;
                            R1V3d delta;
                            a.x = v1->x - v0->x;
                            a.y = v1->y - v0->y;
                            a.z = v1->z - v0->z;
                            b.x = v2->x - v0->x;
                            b.y = v2->y - v0->y;
                            b.z = v2->z - v0->z;
                            triangle.normal.x = a.y * b.z - a.z * b.y;
                            triangle.normal.y = a.z * b.x - a.x * b.z;
                            triangle.normal.z = a.x * b.y - a.y * b.x;
                            scale = fn_80482394(triangle.normal.x * triangle.normal.x +
                                                triangle.normal.y * triangle.normal.y +
                                                triangle.normal.z * triangle.normal.z);
                            triangle.normal.x *= scale;
                            triangle.normal.y *= scale;
                            triangle.normal.z *= scale;
                            delta.x = sphere->center.x - v0->x;
                            delta.y = sphere->center.y - v0->y;
                            delta.z = sphere->center.z - v0->z;
                            distance = delta.x * triangle.normal.x + delta.y * triangle.normal.y + delta.z * triangle.normal.z;
                        } else if (fn_8047B720(sphere, v0, v1, v2, &triangle.normal, &distance) == 0) {
                            continue;
                        }
                        distance *= recip;
                        triangle.point = *v0;
                        triangle.index = index;
                        triangle.vertices[0] = v0;
                        triangle.vertices[1] = v1;
                        triangle.vertices[2] = v2;
                        if (callback(intersection, sector, &triangle, distance, data) == NULL) return;
                    }
                }
            }
        }
    }
}

/* Calls back for every collision triangle of the world the intersection (type at 0x18: 1 line,
 * 3 sphere, 4 box, 5 an atomic's bounding sphere) touches. */
void *fn_80442AA4(void *world, u32 *intersection, void *callback, void *data) {
    switch (intersection[6]) {
    case 1:
        fn_80441188(world, (R1Line *)intersection, callback, data);
        return world;
    case 3:
        fn_80442210(world, (R1Sphere *)intersection, intersection, callback, data);
        return world;
    case 4:
        fn_80441BF8(world, (R1BBox *)intersection, callback, data);
        return world;
    case 5: {
        R1Sphere sphere = *fn_804566D0((void *)intersection[0]);
        fn_80442210(world, &sphere, intersection, callback, data);
        return world;
    }
    }
    return world;
}
