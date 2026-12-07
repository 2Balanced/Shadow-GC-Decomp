#ifndef GAME_UNKSINGLETONS_H
#define GAME_UNKSINGLETONS_H

#include <dolphin/types.h>
#include "size_assert.h"

#ifdef UNK_TREE_MAP
/* The library parts that the search and insertion code of UnkTree_8011928C below uses. */
#include <functional>
#include <memory>
#endif

/* Three game-wide objects, each reached through an accessor that creates it on first use in a
 * function-local static and caches its address in a second one. The accessors are defined in
 * Game/SavePoint.cpp (their code and statics lie in that unit) and keep their fn_ names (other
 * units call them by those names). Class names and meanings are unknown. */

/* A 4-byte object whose constructor and destructor are out of line (0x802E5B2C, 0x802E5A5C). */
class UnkObject_802E5B2C {
  public:
    UnkObject_802E5B2C();
    ~UnkObject_802E5B2C();

    /* The object's address once created (see fn_80117514; name inferred). */
    static UnkObject_802E5B2C *lbl_805EECC4;

    /* 0x0 */ u32 field_0x0;
};
SIZE_ASSERT(UnkObject_802E5B2C, 0x4);

/* A 4-byte object cleared on construction. */
class UnkObject_801175AC {
  public:
    UnkObject_801175AC() : field_0x0(0) {}

    /* The object's address once created (see fn_80117578; name inferred). */
    static UnkObject_801175AC *lbl_805EECC8;

    /* 0x0 */ u32 field_0x0;
};
SIZE_ASSERT(UnkObject_801175AC, 0x4);

/* A node of the trees below: its links, then its value. */
struct UnkTreeNodeBase_801A323C {
#ifdef UNK_TREE_MAP
    /* Links the node under p; the parent link keeps the node's colour in its low bit. */
    void SetParent(UnkTreeNodeBase_801A323C *p) {
        parent = reinterpret_cast<UnkTreeNodeBase_801A323C *>(reinterpret_cast<u32>(p) |
                                                     (reinterpret_cast<u32>(parent) & 1));
    }

#endif
    /* 0x0 */ UnkTreeNodeBase_801A323C *left;
    /* 0x4 */ UnkTreeNodeBase_801A323C *right;
    /* 0x8 */ UnkTreeNodeBase_801A323C *parent;
};

template <class T> struct UnkTreeNode_80119798 : public UnkTreeNodeBase_801A323C {
    /* 0xC */ T value;
};

/* Do-nothing and free helpers of the allocators (names inferred). Calling an inline function keeps
 * the allocator members below from being inlined where retail calls them. */
inline void UnkTreeNothing() {}
inline void UnkTreeFree(void *p) {
    ::operator delete(p);
}

#ifdef UNK_TREE_MAP
/* Returns x (an inline call, like UnkTreeNothing, that keeps its caller out of line). */
template <class T> inline T UnkTreeId(T x) {
    return x;
}

class Enemy;

extern "C" {
/* Rebalances the tree under root after x was linked in (the library code <map> also calls). */
void fn_8000CD64(UnkTreeNodeBase_801A323C *x, UnkTreeNodeBase_801A323C *root);
#ifdef UNK_TREE_ITERATE
/* Steps an iterator to the next node (the library code <map> also calls). */
void fn_80012E90(UnkTreeNodeBase_801A323C **iterator);
#endif
}
#endif

/* A binary tree of T in the shape of a standard library map: a word, then the header node whose
 * left link is the root. It is the tree behind the library's map (<map> reconstructs the same
 * code as std::__tree); these names are the ones the instances in Game/SavePoint.cpp carry. Every
 * unit sees what the destructor needs; the search and insertion code, and the layout it uses, only
 * a unit that defines UNK_TREE_MAP (Game/EnemyEntry.cpp, which holds that code; the larger members
 * are in Game/UnkTreeMap.h). Names are inferred. */
template <class T> class UnkTree_8011928C {
  public:
    typedef UnkTreeNode_80119798<T> Node;
#ifdef UNK_TREE_MAP
    typedef typename T::KeyType KeyType;
    typedef std::less<KeyType> KeyCompare;

    /* Orders a key against a value (the values are ordered by their keys). */
    class Compare {
      public:
        Compare(const KeyCompare &c) : m_comp(c) {
            UnkTreeNothing();
        }

        bool operator()(const KeyType &x, const T &y) const {
            return m_comp(x, y.first);
        }
        bool operator()(const T &x, const KeyType &y) const {
            return m_comp(x.first, y);
        }

      protected:
        /* 0x0 */ KeyCompare m_comp;
    };

    /* A position in the tree. */
    class Iterator {
      public:
        Iterator(UnkTreeNodeBase_801A323C *node) : m_node(node) {}
        Iterator(const Iterator &x) : m_node(x.m_node) {}

        T &operator*() const {
            return static_cast<Node *>(m_node)->value;
        }
        bool operator!=(const Iterator &x) const {
            return m_node != x.m_node;
        }
#ifdef UNK_TREE_ITERATE
        bool operator==(const Iterator &x) const {
            return m_node == x.m_node;
        }
        Iterator &operator++() {
            fn_80012E90(&m_node);
            return *this;
        }
#endif

        /* 0x0 */ UnkTreeNodeBase_801A323C *m_node;
    };
#endif

    /* The allocators: values need no destruction; nodes are freed with operator delete. */
    struct UnkValueAllocator_801198B4 {
#ifdef UNK_TREE_MAP
        UnkValueAllocator_801198B4() {}

        void construct(T *p, const T &value) {
            new ((void *)p) T(value);
        }
#endif
        void destroy(T *p) {
            UnkTreeNothing();
        }
    };
    struct UnkNodeAllocator_80119888 {
#ifdef UNK_TREE_MAP
        UnkNodeAllocator_80119888() {}

        /* An allocation failure stops the game. */
        Node *allocate(u32 n, const void *hint = 0) {
            Node *p = static_cast<Node *>(::operator new(n * sizeof(Node)));
            if (p == 0) {
                std::__msl_error("Memory allocation failure");
            }
            return p;
        }
#endif
        void deallocate(Node *p, u32 n) {
            UnkTreeFree(p);
        }
    };

#ifdef UNK_TREE_MAP
    UnkTree_8011928C(const KeyCompare &comp, const UnkValueAllocator_801198B4 &a);
#endif
    ~UnkTree_8011928C() {
        if (root() != 0) {
            destroy(static_cast<Node *>(root()));
        }
    }

    /* Frees the subtree under n. Defined in Game/UnkTreeDestroy.h, which a unit includes after its
     * code (see there). */
    void destroy(Node *n);

#ifdef UNK_TREE_MAP
#ifdef UNK_TREE_ITERATE
    Iterator begin() {
        return Iterator(begin_node());
    }
#endif
    Iterator end() {
        return Iterator(header());
    }
    u32 size() const {
        return size_ref();
    }
    u32 max_size() const {
        return std::__max_size_t();
    }
    /* The value with key k, inserted first (with a default mapped value) if there is none. */
    template <class Key> T &find_or_insert(const Key &k);
    template <class Key> Iterator find(const Key &k);
    void clear();
#endif

    UnkTreeNodeBase_801A323C *&root() {
        return header()->left;
    }
    UnkTreeNodeBase_801A323C *header() {
        return HeaderNode();
    }
    UnkValueAllocator_801198B4 &value_allocator() {
        return ValueAllocatorOf();
    }
    UnkNodeAllocator_80119888 &node_allocator() {
        return NodeAllocatorOf();
    }

  private:
#ifdef UNK_TREE_MAP
    u32 &size_ref() {
        return m_size.second();
    }
    const u32 &size_ref() const {
        return m_size.second();
    }
    UnkTreeNodeBase_801A323C *&begin_node() {
        return m_begin.second();
    }
    Compare &comp() {
        return m_begin.first();
    }
    Node *insert_node(UnkTreeNodeBase_801A323C *parent, bool left, bool leftmost, const T &v);

    UnkTreeNodeBase_801A323C *HeaderNode() {
        return reinterpret_cast<UnkTreeNodeBase_801A323C *>(&m_header);
    }
#else
    UnkTreeNodeBase_801A323C *HeaderNode() {
        return &m_header;
    }
#endif
    UnkValueAllocator_801198B4 &ValueAllocatorOf() {
        return *reinterpret_cast<UnkValueAllocator_801198B4 *>(this);
    }
    UnkNodeAllocator_80119888 &NodeAllocatorOf() {
        return *reinterpret_cast<UnkNodeAllocator_80119888 *>(&m_header);
    }

  public:
#ifdef UNK_TREE_MAP
    /* The tree's three parts, each also holding an allocator or the comparison (as <map>'s tree
     * has them): the size, the end node (its left link is the root) and the leftmost node. */
    struct UnkSizeBase_801A3080 : public UnkValueAllocator_801198B4 {
        UnkSizeBase_801A3080(const UnkValueAllocator_801198B4 &a, u32 n) : m_value(UnkTreeId(n)) {}

        /* 0x0 */ u32 m_value;
    };
    struct UnkSizePair_801A3050 : public UnkSizeBase_801A3080 {
        UnkSizePair_801A3050(const UnkValueAllocator_801198B4 &a, u32 n) : UnkSizeBase_801A3080(a, n) {}

        u32 &second() {
            return this->m_value;
        }
        const u32 &second() const {
            return this->m_value;
        }
    };
    struct EndNode {
        EndNode() : m_left(UnkTreeId<UnkTreeNodeBase_801A323C *>(0)) {}

        /* 0x0 */ UnkTreeNodeBase_801A323C *m_left;
    };
    struct UnkHeaderPair_801A3014 : public UnkNodeAllocator_80119888 {
        UnkHeaderPair_801A3014(const UnkNodeAllocator_80119888 &a) {}

        /* 0x0 */ EndNode m_end;
    };
    struct UnkBeginPair_801A2FD8 : public Compare {
        UnkBeginPair_801A2FD8(const KeyCompare &c) : Compare(c) {
            UnkTreeNothing();
        }

        Compare &first() {
            return *this;
        }
        UnkTreeNodeBase_801A323C *&second() {
            return m_leftmost;
        }

        /* 0x4 */ UnkTreeNodeBase_801A323C *m_leftmost;
    };

    /* 0x0 */ UnkSizePair_801A3050 m_size;
    /* 0x4 */ UnkHeaderPair_801A3014 m_header;
    /* 0x8 */ UnkBeginPair_801A2FD8 m_begin;
#else
    /* 0x0 */ u32 m_size;
    /* 0x4 */ UnkTreeNodeBase_801A323C m_header;
#endif
};

/* The values of the two trees of UnkObject_801A2AF4: a key and what it maps to (see
 * Game/EnemyEntry.cpp; names inferred). */
struct UnkTreeValueA_801A2AF4 {
#ifdef UNK_TREE_MAP
    typedef s32 KeyType;
    typedef Enemy *MappedType;

    UnkTreeValueA_801A2AF4(const KeyType &key, const MappedType &value) : first(key), second(value) {}

    /* 0x0 */ const KeyType first; /* a handle (fn_801A29B0) */
    /* 0x4 */ MappedType second;   /* the enemy it was given to, 0 once given back */
#else
    u32 field_0x0;
#endif
};
struct UnkTreeValueB_801A2AF4 {
#ifdef UNK_TREE_MAP
    typedef s16 KeyType;
    typedef s16 MappedType;

    UnkTreeValueB_801A2AF4(const KeyType &key, const MappedType &value) : first(key), second(value) {}

    /* 0x0 */ const KeyType first; /* a switch number */
    /* 0x2 */ MappedType second;   /* the enemies placed with it that are still about */
#else
    u32 field_0x0;
#endif
};

/* The maps of UnkObject_801A2AF4 (class names unknown). */
struct UnkMapA_801A2AF4 {
#ifdef UNK_TREE_MAP
    typedef UnkTree_8011928C<UnkTreeValueA_801A2AF4> Tree;

    UnkMapA_801A2AF4() : m_tree(Tree::KeyCompare(), Tree::UnkValueAllocator_801198B4()) {}

    Enemy *&operator[](const s32 &handle) {
        return m_tree.find_or_insert(handle).second;
    }
    void clear() {
        m_tree.clear();
    }

#endif
    UnkTree_8011928C<UnkTreeValueA_801A2AF4> m_tree;
};
struct UnkMapB_801A2AF4 {
#ifdef UNK_TREE_MAP
    typedef UnkTree_8011928C<UnkTreeValueB_801A2AF4> Tree;

    UnkMapB_801A2AF4() : m_tree(Tree::KeyCompare(), Tree::UnkValueAllocator_801198B4()) {}

    s16 &operator[](const s16 &group) {
        return m_tree.find_or_insert(group).second;
    }
    Tree::Iterator fn_801A22D0(const s16 &group) {
        return m_tree.find(group);
    }
    Tree::Iterator fn_801A2270() {
        return m_tree.end();
    }
    void clear() {
        m_tree.clear();
    }

#endif
    UnkTree_8011928C<UnkTreeValueB_801A2AF4> m_tree;
};

/* A 0x68-byte object holding two maps; its constructor is out of line (0x801A2AF4). It counts the
 * stage's enemies (Game/EnemyEntry.cpp, where its functions are): those placed and destroyed of
 * each of three kinds (by type: 100 to 119, 120 to 139, 140 to 149), and the enemies still about
 * for each switch number, which turns the switch on once they are all gone. */
class UnkObject_801A2AF4 {
  public:
    UnkObject_801A2AF4();

    /* The object's address once created (see fn_80119178; name inferred). */
    static UnkObject_801A2AF4 *lbl_805EECCC;

    /* 0x00 */ UnkMapA_801A2AF4 m_mapA; /* the enemies by handle */
    /* 0x10 */ UnkMapB_801A2AF4 m_mapB; /* the enemies still about by switch number */
#ifdef UNK_TREE_MAP
    /* 0x20 */ s32 m_handles;                   /* the handles given out */
    /* 0x24 */ s32 m_placed;                    /* the enemies placed */
    /* 0x28 */ s32 m_placedOfKind[3];           /* the same by kind */
    /* 0x34 */ s32 m_destroyed[3];              /* the enemies destroyed by kind (fn_801A2140) */
    /* 0x40 */ s32 m_destroyedByPlayer[3];      /* those of them the player destroyed */
    /* 0x4C */ s32 m_savedDestroyed[3];         /* m_destroyed when the stage was last saved */
    /* 0x58 */ s32 m_savedDestroyedByPlayer[3]; /* m_destroyedByPlayer then */
    /* 0x64 */ u8 field_0x64[0x68 - 0x64];
#else
    /* 0x20 */ u8 field_0x20[0x68 - 0x20];
#endif
};
SIZE_ASSERT(UnkObject_801A2AF4, 0x68);

extern "C" {
/* The accessors, defined in Game/SavePoint.cpp (behaviour from their bodies): each returns the
 * object, creating it on first use. */
UnkObject_802E5B2C *fn_80117514(void);
UnkObject_801175AC *fn_80117578(void);
UnkObject_801A2AF4 *fn_80119178(void);
#ifdef UNK_TREE_MAP
/* Gives an enemy a handle and takes it back (Game/EnemyEntry.cpp; Game/Enemy.h declares them with
 * the counter as void * where UNK_TREE_MAP is not defined, and a unit that defines it includes this
 * header first). */
u32 fn_801A29B0(UnkObject_801A2AF4 *counter, Enemy *enemy);
void fn_801A2968(UnkObject_801A2AF4 *counter, u32 handle);
#endif
}

#endif
