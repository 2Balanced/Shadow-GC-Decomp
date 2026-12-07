"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): retail adds the vertex index as
((row * (count * 2) + i) + col * 2) - row in both cases; ours as ((row * (count * 2) + col * 2) + i)
- row. Variants of the index expression (both cases)."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
IDX = "int index = row * (count * 2) + i + col * 2 - row;"


def mk(new):
    return [(DRAW, DRAW.replace(IDX, "int index = %s;" % new))]


REPL = {"base": [],
        "i1": mk("row * (count * 2) + col * 2 + i - row"),
        "i2": mk("i + row * (count * 2) + col * 2 - row"),
        "i3": mk("row * (count * 2) - row + col * 2 + i"),
        "i4": mk("col * 2 + i + row * (count * 2) - row"),
        "i5": mk("row * (count * 2) + (i + col * 2) - row"),
        "i6": mk("row * (count * 2) + (col * 2 + i) - row"),
        "i7": mk("row * count * 2 + i + col * 2 - row"),
        "i8": mk("i + col * 2 + row * (count * 2) - row"),
        "i9": mk("row * (count * 2) + i - row + col * 2"),
        "i10": mk("(row * (count * 2) - row) + i + col * 2"),
        }
