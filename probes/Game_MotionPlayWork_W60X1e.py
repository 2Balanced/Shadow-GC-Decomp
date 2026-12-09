"""Wave 60 (X1), second round: W60X1d's f_next (0 rows, @N -1 from @3929 on because kind removes
type's second lifetime) plus one more optimizer-time @N number with the same code: a common
subexpression or a later lifetime of a reused variable.
Results: k_count_n2 0 rows, every @N name retail's (177 symbols identical to X2's object; APPLIED
to src); k_blend_flag 0 rows, @N -1 (a blend lifetime replaces a common subexpression);
k_early_blend 0 rows, @N -1; k_nocount 56 rows, @N +2."""
import importlib.util
import os
import re

_spec = importlib.util.spec_from_file_location("w60d", os.path.join("probes", "Game_MotionPlayWork_W60X1d.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)
S0, FB, KO, make, section = _d.S0, _d.FB, _d.KO, _d.make, _d.section


def rep(s, o, n, count=1):
    assert s.count(o) >= count, o[:70]
    return s.replace(o, n, count)


TSEC = ("        n2 = work->m_layerCount * 2;\n        for (j = 0, seen = 0;", "for (j = 0, pos = -1; j < n2; j++) {")


def in_type(body, pairs):
    a, b = section(body, *TSEC)
    s = body[a:b]
    for o, n in pairs:
        s = rep(s, o, n)
    return body[:a] + s + body[b:]


# 1. no count local: work->m_layerCount read where count was (one more common subexpression)
NOCOUNT = re.sub(r"\bcount\b", "work->m_layerCount", rep(FB, "    count = work->m_layerCount;\n", ""))
# 2. the type section reloads count for n2 only (count's second lifetime, propagated)
COUNT_N2 = in_type(FB, [("        n2 = work->m_layerCount * 2;\n", "        count = work->m_layerCount;\n        n2 = count * 2;\n")])
# 3. the type loop's blend read once into blend for the flag test only
BLEND_FLAG = in_type(FB, [("            if (!(layer->m_blend->m_flags & 2)) {\n",
                           "            blend = layer->m_blend;\n            if (!(blend->m_flags & 2)) {\n")])
# 4. the earlier type read: layer->m_blend through blend for the mode
_a = "        layer = &work->m_layers[from];\n        if (layer->m_flags2 & 0x200) {\n            type = layer->m_blend->m_mode;\n"
EARLY_BLEND = rep(FB, _a, "        layer = &work->m_layers[from];\n        if (layer->m_flags2 & 0x200) {\n"
                           "            blend = layer->m_blend;\n            type = blend->m_mode;\n")

REPL = {
    "k_nocount": make([v for v in KO if v != "count"], NOCOUNT),
    "k_count_n2": make(KO, COUNT_N2),
    "k_blend_flag": make(KO, BLEND_FLAG),
    "k_early_blend": make(KO, EARLY_BLEND),
}
SCORE = ["fn_804165D8"]
