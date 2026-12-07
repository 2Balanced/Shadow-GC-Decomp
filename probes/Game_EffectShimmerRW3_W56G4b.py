"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw), on the index-association source: retail's
alpha is a declared local's node (pushed with this, the quad index and camera in the last pass),
ours the load's temporary. Variants that keep alpha's node."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
HEAD = "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {"
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"


def pr(*names):
    return [(HEAD, "#pragma pool_data on\n" + "".join("#pragma %s\n" % n for n in names) +
             "void EffectShimmerRW3::vf_0x10() {")]


def mk(*reps):
    d = DRAW
    for o, n in reps:
        assert o in d, o
        d = d.replace(o, n)
    return [(DRAW, d)]


REPL = {"base": [],
        "prop_off": pr("opt_propagation off"),
        "al_int": mk((AL, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")),
        "al_split": mk((AL, "    u8 alpha;\n    alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")),
        "al_vol": mk((AL, "    const u8 *descBytes = reinterpret_cast<const u8 *>(m_desc);\n    u8 alpha = descBytes[0x30];\n")),
        }
