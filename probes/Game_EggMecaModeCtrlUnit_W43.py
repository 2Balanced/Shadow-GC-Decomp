"""Wave 43: EggMecaModeCtrlUnit's link blocker - where the bombs' control block's vtable, RTTI
record and name, sp_counted_base's record and name and typeid(checked_deleter<Bomb>) are created.
The rows scored are the control block's functions; what decides the link is the order of the
objects in .data/.sdata/.rodata, read from each variant's object (results in the comments; the
linker drops the shock wave block's, std::exception's and bad_weak_ptr's records and names, which
nothing references once their weak vtables fold).

  spec           wave 42's explicit specialization (dtor declared, defined at the old stand-in):
                 block vtable/record/name in place; CD first, SPB early, get_deleter before dispose
  spec_ord       + get_deleter declared before dispose: dispose, get_deleter as retail
  spec_ord_extd  + BOOST_SP_EXTERN_DESTROY (destroy() declared only, the game's copy is 0x800094C8):
                 SPB's record behind ATK_MOVE's and its name behind the block's, as retail; only CD
                 is left first
  spec_ord_extd_fwd  + typeid(D) through a function template declared ahead and defined at the end
                 of the file: every object in retail's order, but get_deleter calls the template
                 out of line (bl TypeOf<...>, one weak function more)
"""
SCORE = ["get_deleter__Q35boost6detail95sp_counted_base_impl<P20EggMecaCtrlUnit_Bomb,Q25boost39checked_deleter<20EggMecaCtrlUnit_Bomb>>FRCQ23std9type_info",
         "dispose__Q35boost6detail95sp_counted_base_impl<P20EggMecaCtrlUnit_Bomb,Q25boost39checked_deleter<20EggMecaCtrlUnit_Bomb>>Fv",
         "__dt__Q35boost6detail95sp_counted_base_impl<P20EggMecaCtrlUnit_Bomb,Q25boost39checked_deleter<20EggMecaCtrlUnit_Bomb>>Fv"]
INC = "#include <cmath>\n"
TOP = "#define BOSSVARPARAM_CHARA_SHARED_PTR\n"
SPEC = r'''
namespace boost {
namespace detail {
template <>
class sp_counted_base_impl<EggMecaCtrlUnit_Bomb *, checked_deleter<EggMecaCtrlUnit_Bomb> >
    : public sp_counted_base {
  private:
    EggMecaCtrlUnit_Bomb *ptr;
    checked_deleter<EggMecaCtrlUnit_Bomb> del;

    sp_counted_base_impl(sp_counted_base_impl const &);
    sp_counted_base_impl &operator=(sp_counted_base_impl const &);

  public:
    sp_counted_base_impl(EggMecaCtrlUnit_Bomb *p, checked_deleter<EggMecaCtrlUnit_Bomb> d)
        : ptr(p), del(d) {}
    virtual ~sp_counted_base_impl();
    FIRST
    SECOND
};
template <>
class sp_counted_base_impl<EggMecaCtrlUnit_ShockWave *, checked_deleter<EggMecaCtrlUnit_ShockWave> >
    : public sp_counted_base {
  private:
    EggMecaCtrlUnit_ShockWave *ptr;
    checked_deleter<EggMecaCtrlUnit_ShockWave> del;

  public:
    sp_counted_base_impl(EggMecaCtrlUnit_ShockWave *p, checked_deleter<EggMecaCtrlUnit_ShockWave> d);
    virtual ~sp_counted_base_impl();
    virtual void dispose();
    virtual void *get_deleter(std::type_info const &ti);
};
} // namespace detail
} // namespace boost
'''
DISPOSE = "virtual void dispose() {\n        del(ptr);\n    }"
GD = "virtual void *get_deleter(std::type_info const &ti) {\n        return ti == TYPEID ? &del : 0;\n    }"
DESTROY = """/* Not called anywhere: the linker strips it. Retail emits the bombs' control block destructor
 * here, between ATK_MOVE's destructor and ATK_BOMB's Tick, and calling it from an out-of-line
 * function at this point of the file makes GC/2.7 emit it in the same place (name inferred). */
void DestroyBombCount(BombCount *count) {
    count->~BombCount();
}
"""
DTOR = "BombCount::~sp_counted_base_impl() {}\n"
LAST = "int EggMecaModeCtrlUnit::Tick(float dt) {\n    return BossModeCtrlUnit::Tick(dt);\n}\n"
TID = "typeid(checked_deleter<EggMecaCtrlUnit_Bomb>)"
FWD = "TypeOf<checked_deleter<EggMecaCtrlUnit_Bomb> >()"
EXTD = (TOP, TOP + "#define BOOST_SP_EXTERN_DESTROY\n")


def spec(first, second, tid=TID, pre=""):
    s = SPEC.replace("FIRST", first).replace("SECOND", second).replace("TYPEID", tid)
    return [(INC, INC + pre + s), (DESTROY, DTOR)]


REPL = {
    "spec": spec(DISPOSE, GD),
    "spec_ord": spec(GD, DISPOSE),
    "spec_ord_extd": spec(GD, DISPOSE) + [EXTD],
    "spec_ord_extd_fwd": spec(GD, DISPOSE, FWD, "template <class T> const std::type_info &TypeOf();\n")
    + [EXTD, (LAST, LAST + "\ntemplate <class T> inline const std::type_info &TypeOf() {\n    return typeid(T);\n}\n")],
}
DESTROY_H = ("    virtual void destroy() // nothrow\n    {\n        delete this;\n    }\n",
             "#ifdef BOOST_SP_EXTERN_DESTROY\n    virtual void destroy(); // nothrow\n#else\n    virtual void destroy() // nothrow\n    {\n        delete this;\n    }\n#endif\n")
HDR = {"spec_ord_extd": {"boost/detail/sp_counted_base_impl.hpp": [DESTROY_H]},
       "spec_ord_extd_fwd": {"boost/detail/sp_counted_base_impl.hpp": [DESTROY_H]}}
