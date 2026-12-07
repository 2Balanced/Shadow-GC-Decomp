"""Wave 56 (R6): fn_8044DE74 - the normals flag written mask-then-shift `(node->flags & 0x10) >> 4`
as fn_80451BCC has it (wave 49: that form adds a neighbour to the shift), in each of its five places."""
import os, itertools
SCORE = ["fn_8044DE74"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = _src.index("R2Atomic *fn_8044DE74(R2Atomic *atomic, R2GxNodeData *node) {")
b = _src.index("\n}\n", a) + 3
FN = _src[a:b]
OLD = "(node->flags >> 4) & 1"
n = FN.count(OLD)
assert n == 4, n
REPL = {}
for mask in itertools.product((0, 1), repeat=n):
    parts = FN.split(OLD)
    out = parts[0]
    for k, m in enumerate(mask):
        out += ("(node->flags & 0x10) >> 4" if m else OLD) + parts[k + 1]
    REPL["m" + "".join(map(str, mask))] = [(FN, out)]
