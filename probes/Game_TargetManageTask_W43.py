"""Wave 43: fn_801E7FB4, fn_801E81B0, fn_801E8218. Retail passes the bound vector's address as the
copy's return value (bl fn_800091EC; mr r6,r3), which is what an out-of-line constructor call
gives, and copies _1 first; but value<TargetVector>'s constructors stay out of line, which needs the
vector's own copy constructor inline. A vector whose implicit copy constructor calls an
out-of-line copy constructor of a base (or member) would give both."""
SCORE = ["fn_801E7FB4", "fn_801E81B0", "fn_801E8218",
         "__ct__Q35boost3_bi21value<12TargetVector>FRC12TargetVector"]
TV = """struct TargetVector {
    TargetVector(const TargetVector &from) {
        fn_800091EC(reinterpret_cast<Vec3f *>(this), reinterpret_cast<const Vec3f *>(&from));
    }

    float x;
    float y;
    float z;
};
"""
BASE = """struct TargetVectorBase {
    TargetVectorBase(const TargetVectorBase &from);

    float x;
    float y;
    float z;
};

struct TargetVector : TargetVectorBase {
};
"""
MEMB = """struct TargetVectorBase {
    TargetVectorBase(const TargetVectorBase &from);

    float x;
    float y;
    float z;
};

struct TargetVector {
    TargetVectorBase v;
};
"""
BASE_UD = """struct TargetVectorBase {
    TargetVectorBase(const TargetVectorBase &from);

    float x;
    float y;
    float z;
};

struct TargetVector : TargetVectorBase {
    TargetVector(const TargetVector &from) : TargetVectorBase(from) {}
};
"""
REPL = {
    "base": [],
    "vbase": [(TV, BASE)],
    "vmember": [(TV, MEMB)],
    "vbase_ud": [(TV, BASE_UD)],
}
# The bound vector made by the copy routine declared as returning the vector by value (the same
# ABI: the result's address in r3, the source in r4, r3 returned), in a namespace of its own so
# that it does not clash with MathTypes.h's declaration (one symbol to the linker).
BV = TV + """
namespace TargetVectorCopy {
extern "C" TargetVector fn_800091EC(const Vec3f *from);
}
"""
C8218 = "boost::bind(StoreDistance, _1, *reinterpret_cast<const TargetVector *>(position))"
C81B0 = "boost::bind(IsFacing, _1, *reinterpret_cast<const TargetVector *>(position))"
C7FB4 = """boost::bind(IsOutsideCone, _1, *reinterpret_cast<const TargetVector *>(position),
                                             *reinterpret_cast<const TargetVector *>(direction), cosAngle)"""
def byval(c):
    return (c, c.replace("*reinterpret_cast<const TargetVector *>(position)", "TargetVectorCopy::fn_800091EC(position)")
             .replace("*reinterpret_cast<const TargetVector *>(direction)", "TargetVectorCopy::fn_800091EC(direction)"))
REPL["byval"] = [(TV, BV), byval(C8218), byval(C81B0), byval(C7FB4)]
