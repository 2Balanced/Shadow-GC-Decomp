"""Wave 42: EnemyMotion - experiment: the map lookups (find_or_insert, find) in a class template of their
own, derived from the tree, to see whether boost::function1::operator() is then emitted between them
and the tree's members (order only; the names change)."""
DECL = """/* The bone matrices of the motion by bone id (class name unknown). */
struct UnkMap_801A4D28 {
    typedef UnkTree<UnkTreeValue_801A4D28> Tree;
"""
LOOKUP = """template <class T> class UnkTreeLookup42 : public UnkTree<T> {
  public:
    typedef typename UnkTree<T>::KeyCompare KeyCompare;
    typedef typename UnkTree<T>::ValueAllocator ValueAllocator;
    typedef typename UnkTree<T>::Iterator Iterator;
    typedef typename UnkTree<T>::Node Node;
    UnkTreeLookup42(const KeyCompare &comp, const ValueAllocator &a) : UnkTree<T>(comp, a) {}
    template <class Key> T &find_or_insert(const Key &k);
    template <class Key> Iterator find(const Key &k);
};

"""
DEFS = """
template <class T> template <class Key> T &UnkTreeLookup42<T>::find_or_insert(const Key &k) {
    Node *last = 0;
    UnkTreeNodeBase *y = this->header();
    UnkTreeNodeBase *x = this->root();
    bool left = true;
    bool leftmost = true;
    while (x != 0) {
        y = x;
        if (this->comp()(k, static_cast<Node *>(x)->value)) {
            x = x->left;
            left = true;
        } else {
            last = static_cast<Node *>(x);
            x = x->right;
            left = false;
            leftmost = false;
        }
    }
    if (last == 0 || this->comp()(last->value, k)) {
        return this->insert_node(y, left, leftmost, T(k, typename T::MappedType()))->value;
    }
    return last->value;
}

template <class T> template <class Key> typename UnkTreeLookup42<T>::Iterator UnkTreeLookup42<T>::find(const Key &k) {
    UnkTreeNodeBase *x = this->root();
    UnkTreeNodeBase *y = this->header();
    while (x != 0) {
        if (!this->comp()(static_cast<Node *>(x)->value, k)) {
            y = x;
            x = x->left;
        } else {
            x = x->right;
        }
    }
    if (y == this->header() || this->comp()(k, static_cast<Node *>(y)->value)) {
        return this->end();
    }
    return Iterator(y);
}
"""
TAIL = "#include \"Game/UnkTreeMap.h\"\n"
REPL = {
  "lookup_derived": [(DECL, LOOKUP + DECL.replace("typedef UnkTree<UnkTreeValue_801A4D28> Tree;", "typedef UnkTreeLookup42<UnkTreeValue_801A4D28> Tree;")), (TAIL, TAIL + DEFS)],
}
HDR = {"lookup_derived": {"Game/UnkSingletons.h": [("  private:\n#ifdef UNK_TREE_MAP\n    u32 &size_ref() {", "  protected:\n#ifdef UNK_TREE_MAP\n    u32 &size_ref() {")]}}
