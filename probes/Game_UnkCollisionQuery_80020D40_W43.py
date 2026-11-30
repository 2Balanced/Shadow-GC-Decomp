"""Wave 43: the triangles made by a new expression with a pool operator new (wave 40 lever:
`new T(...)` and operator new plus the constructor called by its symbol colour differently)."""
SCORE = ["fn_800201D4", "fn_8001EE0C"]
OLD0 = """#define NEW_TRIANGLE(var, triangle, material)                                                                   \
    var = static_cast<RangeTriangle *>(fn_8001FFA4(0x6C));                                                     \
    if (var != 0) {                                                                                            \
        var = __ct__Q412SonicteamUSA6System5Range13RangeTriangleFPC24UnkColliPolygon_80036038Ul(var, triangle, material);                                                            \
    }
"""
NEW = """struct UnkTrianglePool_ {};
inline void *operator new(size_t size, UnkTrianglePool_) throw() { return fn_8001FFA4(size); }
#define NEW_TRIANGLE(var, triangle, material) \
    var = new (UnkTrianglePool_()) RangeTriangle(reinterpret_cast<const UnkColliPolygon_80036038 *>(triangle), (u32)(material));
"""
NEW2 = """struct UnkTrianglePool_ {};
inline void *operator new(size_t size, UnkTrianglePool_) { return fn_8001FFA4(size); }
#define NEW_TRIANGLE(var, triangle, material) \
    var = new (UnkTrianglePool_()) RangeTriangle(reinterpret_cast<const UnkColliPolygon_80036038 *>(triangle), (u32)(material));
"""
import os
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "UnkCollisionQuery_80020D40.cpp"), encoding="utf-8").read()
_i = _src.index("#define NEW_TRIANGLE")
_j = _src.index("#define NEW_HIT", _i)
OLD = _src[_i:_j]
REPL = {
    "base": [],
    "newexpr": [(OLD, NEW)],
    "newexpr_nothrowspec": [(OLD, NEW2)],
}
