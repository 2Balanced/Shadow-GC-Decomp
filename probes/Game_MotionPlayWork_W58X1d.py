"""Wave 58 (X1): fn_8041ED8C declared in the order of its matched sibling fn_8041F290 (entries
first), with the angle locals in several places.
Result: 76 rows at best (xzy at slot 4), 79-125 otherwise, against 61 as it stands. Not kept."""
import itertools
FNS = ["fn_8041ED8C"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
_a = SRC.index('extern "C" void fn_8041ED8C(void *data) {')
E = SRC[_a:SRC.index("\n}\n", _a) + 3]
H0 = E[:E.index("\n\n") + 1]
BODY = E[len(H0):]
def hdr(order):
    lines = ['extern "C" void fn_8041ED8C(void *data) {', "    MotionChannelArgs *args = (MotionChannelArgs *)data;"]
    D = {"entries": "void **entries = (void **)args->m_entries;", "list": "MotionLayerList *list = args->m_list;",
         "matrix": "Mtx34f matrix;", "result": "Mtx34f result;", "target": "MotionNodeWorld *target;",
         "angles": "Vec3f *angles;", "dst": "Mtx34f *dst;", "base": "Mtx34f *base;", "src": "Mtx34f *src;"}
    for o in order:
        lines.append("    " + D.get(o, "int %s;" % o))
    return "\n".join(lines) + "\n"
F290 = ["entries", "m", "n", "again", "target", "angles", "i", "list", "matrix", "result", "j", "index", "other",
        "parent", "k", "XYZ", "dst", "base", "src"]
V = {}
for xyz in (["x", "y", "z"], ["y", "z", "x"], ["z", "y", "x"], ["x", "z", "y"]):
    for pos in range(0, len(F290)):
        o = [t for t in F290 if t != "XYZ"]
        o = o[:pos] + xyz + o[pos:]
        V["f290_%s_%d" % ("".join(xyz), pos)] = [(H0, hdr(o))]
