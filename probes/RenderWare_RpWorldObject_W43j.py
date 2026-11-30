"""Wave 43, round 10 of fn_80461658: the order of the set-up statements (retail schedules the
render-order test between the position's loads)."""
import os
import itertools

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
S = {
    "w": "    world = (RpWorld *)data;\n",
    "b": "    backToFront = world->renderOrder == 2;\n",
    "p": "    planes = camera->frustumPlanes;\n",
    "o": "    pos = ltm->pos;\n",
    "i": "    inf = camera->frustumBoundBox.inf;\n",
    "s": "    sup = camera->frustumBoundBox.sup;\n",
    "r": "    sector = ext->world->rootSector;\n",
}
BASE = "".join(S[c] for c in "wbpoisr")
assert BASE in FN


def order(o):
    return [(FN, FN.replace(BASE, "".join(S[c] for c in o), 1))]


REPL = {"cur": []}
for o in ["wpbo" + "isr", "wobpisr", "wpobisr", "pwbo" + "isr", "wbopisr", "owbpisr", "wpoisbr",
          "wpoibsr", "wposbir", "wbpoirs", "wpoisrb", "wpbisor"]:
    REPL["o_" + o] = order(o)
