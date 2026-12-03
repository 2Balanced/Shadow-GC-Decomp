"""Wave 50 (agent L9): PsychoObjectControl::Tick. Retail forms s_groupTypes' address anew for each
debris group and moves `first` between registers (r29, then r28), as separate inline expansions
would; variants write the three groups as one inline function."""
import os
SCORE = ["Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf"]
NL = chr(10)
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "DevilDoomCtrlUnitPsychoObject.cpp"), newline="").read().replace(chr(13) + NL, NL)
F = "int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {"
_a = _src.index("        int first = s_groupTypes[0];")
_b = _src.index("        int left = total;", _a)
GROUPS = _src[_a:_b]
NEW = ("        PsychoObjectNode *a = list;\n")
def body(lines):
    return "".join("        " + l + NL for l in lines)
INL_THIS = """/* Raises one debris group (name inferred). */
inline int SpawnGroup(DevilDoomCtrlUnit_PsychoObjectControl *control, PsychoObjectNode **list, int first,
                      int group, int *total) {
    int count = s_groupCounts[control->m_owner->m_healthLevel][group];
    *total += count;
    for (; count != 0; count--) {
        fn_803358D0(control->m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                          control->m_owner, list, first + (int)(s_groupTypes[group] * fn_8040EE90())));
    }
    return first + s_groupTypes[group];
}

"""
CALLS_A = body(["int first = s_groupTypes[0];",
                "first = SpawnGroup(this, &list, first, 1, &total);",
                "first = SpawnGroup(this, &list, first, 2, &total);",
                "SpawnGroup(this, &list, first, 3, &total);"])
CALLS_B = body(["SpawnGroup(this, &list, SpawnGroup(this, &list, SpawnGroup(this, &list, s_groupTypes[0], 1, &total), 2, &total), 3, &total);"])
CALLS_C = body(["int first = SpawnGroup(this, &list, s_groupTypes[0], 1, &total);",
                "first = SpawnGroup(this, &list, first, 2, &total);",
                "SpawnGroup(this, &list, first, 3, &total);"])
REPL = {"base": []}
for n, c in (("a", CALLS_A), ("b", CALLS_B), ("c", CALLS_C)):
    REPL["inl_" + n] = [(F, INL_THIS + F), (GROUPS, c)]
    REPL["inl_%s_cse" % n] = [(F, INL_THIS + "#pragma opt_common_subs off\n" + F), (GROUPS, c),
                              ("    return false;\n}\n\nvoid DevilDoomCtrlUnit_PsychoObjectControl::UpdateAngles", "    return false;\n}\n#pragma opt_common_subs reset\n\nvoid DevilDoomCtrlUnit_PsychoObjectControl::UpdateAngles")]
# Retail keeps first in r29 for group 1 and in r28 for groups 2 and 3 (add r28,r29,r6): separate
# locals per group.
SEP = GROUPS.replace("        first += s_groupTypes[1];\n", "        int first2 = first + s_groupTypes[1];\n", 1)
SEP = SEP.replace("first + (int)(s_groupTypes[2]", "first2 + (int)(s_groupTypes[2]")
SEP = SEP.replace("        first += s_groupTypes[2];\n", "        int first3 = first2 + s_groupTypes[2];\n", 1)
SEP = SEP.replace("first + (int)(s_groupTypes[3]", "first3 + (int)(s_groupTypes[3]")
REPL["sep_first"] = [(GROUPS, SEP)]
SEP2 = SEP.replace("        int first3 = first2 + s_groupTypes[2];\n", "        first2 += s_groupTypes[2];\n").replace("first3 + (int)", "first2 + (int)")
REPL["sep_first12"] = [(GROUPS, SEP2)]
# colsim on sep_first: total wants the lowest local index and first an index above the group-1
# table address (a back-end temporary): no `first` variable, the sums written in each group.
NOF = GROUPS.replace("        int first = s_groupTypes[0];\n", "")
NOF = NOF.replace("        first += s_groupTypes[1];\n", "").replace("        first += s_groupTypes[2];\n", "")
NOF1 = NOF.replace("first + (int)(s_groupTypes[1]", "s_groupTypes[0] + (int)(s_groupTypes[1]")
NOF1 = NOF1.replace("first + (int)(s_groupTypes[2]", "s_groupTypes[0] + s_groupTypes[1] + (int)(s_groupTypes[2]")
NOF1 = NOF1.replace("first + (int)(s_groupTypes[3]", "s_groupTypes[0] + s_groupTypes[1] + s_groupTypes[2] + (int)(s_groupTypes[3]")
REPL["nofirst"] = [(GROUPS, NOF1)]
# colsim: total wants a lower index than the locals still unpushed in the last passes: declare
# those (first, count, left, row) ahead of total.
_T = "        PsychoObjectNode *list = 0;\n        int total = 0;\n"
_BLK = _src[_src.index(_T):_src.index("        boost::weak_ptr<EffectElement> effect")]
def hoist(order):
    d = "".join("        int %s;\n" % v for v in order)
    b = _BLK.replace(_T, d + _T)
    b = b.replace("        int first = s_groupTypes[0];\n", "        first = s_groupTypes[0];\n")
    b = b.replace("        int count = s_groupCounts", "        count = s_groupCounts")
    b = b.replace("        int left = total;\n", "        left = total;\n").replace("        int row = 0;\n", "        row = 0;\n")
    return [(_BLK, b)]
import itertools as _it
for _p in _it.permutations(["first", "count", "left", "row"]):
    REPL["h_" + "_".join(_p)] = hoist(_p)
# On the hoisted form: total wants one neighbour more (colsim --neighbours), left an index above row.
_H = hoist(("first", "count", "left", "row"))[0][1]
_OWN = "static inline DevilDoomVarParam *OwnerOf(DevilDoomCtrlUnit_PsychoObjectControl *self) {\n    return self->m_owner;\n}\n\n"
_GC = "static inline int GroupCount(DevilDoomVarParam *owner, int group) {\n    return s_groupCounts[owner->m_healthLevel][group];\n}\n\n"
def hv(name, pairs, pre=""):
    b = _H
    for o, n in pairs:
        assert o in b, (name, o)
        b = b.replace(o, n, 1)
    r = [(_BLK, b)]
    if pre:
        r.append((F, pre + F))
    REPL["hv_" + name] = r
hv("plain", [])
hv("gc1", [("count = s_groupCounts[m_owner->m_healthLevel][1];", "count = GroupCount(m_owner, 1);")], _GC)
hv("gc2", [("count = s_groupCounts[m_owner->m_healthLevel][2];", "count = GroupCount(m_owner, 2);")], _GC)
hv("gc3", [("count = s_groupCounts[m_owner->m_healthLevel][3];", "count = GroupCount(m_owner, 3);")], _GC)
hv("left_inl", [("        left = total;\n", "        left = *&total;\n")])
hv("total_plus", [("        total += count;\n", "        total = total + count;\n")])
hv("total0", [("        int total = 0;\n", "        int total;\n        total = 0;\n")])
hv("own_left", [("        left = total;\n", "        left = total;\n        DevilDoomVarParam *owner = m_owner;\n")])
hv("cnt0", [("            int count = (int)(m_owner->m_settings.field_0x3C * m_owner->m_timeRatio) + 1;\n            total = count;\n",
             "            int count = (int)(m_owner->m_settings.field_0x3C * m_owner->m_timeRatio) + 1;\n            total += count;\n")])
hv("cnt0b", [("            int count = (int)(m_owner->m_settings.field_0x3C * m_owner->m_timeRatio) + 1;\n            total = count;\n",
             "            total = (int)(m_owner->m_settings.field_0x3C * m_owner->m_timeRatio) + 1;\n            int count = total;\n")])
_G = {k: ("count = s_groupCounts[m_owner->m_healthLevel][%d];" % k, "count = GroupCount(m_owner, %d);" % k) for k in (1, 2, 3)}
for _o in (("first", "count", "left", "row"), ("first", "count", "row", "left"), ("count", "first", "left", "row"), ("left", "row", "first", "count")):
    for _ks in ((2,), (3,), (2, 3), (1, 2), (1, 3), (1, 2, 3)):
        _b = hoist(_o)[0][1]
        for _k in _ks:
            _b = _b.replace(*_G[_k])
        REPL["hg_%s_%s" % ("".join(x[0] for x in _o), "".join(map(str, _ks)))] = [(_BLK, _b), (F, _GC + F)]
# Hoisted and with first split per group (retail: first r29 in group 1, r28 in groups 2 and 3).
def hsep(order, ks=()):
    b = hoist([v for v in order if v not in ("first2", "first3")])[0][1]
    d = "".join("        int %s;\n" % v for v in order if v in ("first2", "first3"))
    if d:
        # put the extra declarations at the place their name has in order
        pass
    b = b.replace("        first += s_groupTypes[1];\n", "        first2 = first + s_groupTypes[1];\n", 1)
    b = b.replace("first + (int)(s_groupTypes[2]", "first2 + (int)(s_groupTypes[2]")
    b = b.replace("        first += s_groupTypes[2];\n", "        first3 = first2 + s_groupTypes[2];\n", 1)
    b = b.replace("first + (int)(s_groupTypes[3]", "first3 + (int)(s_groupTypes[3]")
    decl = "".join("        int %s;\n" % v for v in order)
    old = "".join("        int %s;\n" % v for v in order if v not in ("first2", "first3"))
    b = b.replace(old, decl, 1)
    for k in ks:
        b = b.replace(*_G[k])
    return [(_BLK, b), (F, _GC + F)] if ks else [(_BLK, b)]
for _o in (("first", "first2", "first3", "count", "left", "row"), ("first3", "first2", "first", "count", "left", "row"),
           ("count", "left", "row", "first", "first2", "first3"), ("first", "count", "left", "row", "first2", "first3")):
    for _ks in ((), (2,), (3,), (2, 3)):
        REPL["hs_%s_%s" % ("".join(x[0] + x[-1] for x in _o), "".join(map(str, _ks)))] = hsep(_o, _ks)
# 6 rows left (hs_ftf2f3ctltrw_): group 1's first wants an index above the table address, a
# back-end temporary: no declared first in group 1.
_HS = hsep(("first", "first2", "first3", "count", "left", "row"))[0][1]
def hs1(name, pairs):
    b = _HS
    for o, n in pairs:
        assert o in b, (name, o)
        b = b.replace(o, n)
    REPL["hs1_" + name] = [(_BLK, b)]
_D = ("        int first;\n", "")
_I = ("        first = s_groupTypes[0];\n", "")
hs1("expr", [_D, _I, ("first + (int)(s_groupTypes[1]", "s_groupTypes[0] + (int)(s_groupTypes[1]"),
             ("first2 = first + s_groupTypes[1];", "first2 = s_groupTypes[0] + s_groupTypes[1];")])
hs1("expr_b", [_D, _I, ("first + (int)(s_groupTypes[1]", "s_groupTypes[0] + (int)(s_groupTypes[1]"),
             ("first2 = first + s_groupTypes[1];", "first2 = s_groupTypes[1] + s_groupTypes[0];")])
# ... or the group-1 table address as a declared local (index below first's).
def hst(name, order, init_at_first=True, s1=True):
    b = _HS.replace("".join("        int %s;\n" % v for v in ("first", "first2", "first3", "count", "left", "row")),
                    "".join(("        const s32 *%s;\n" if v == "types" else "        int %s;\n") % v for v in order))
    b = b.replace("        first = s_groupTypes[0];\n", "        types = s_groupTypes;\n        first = types[0];\n")
    if s1:
        b = b.replace("first + (int)(s_groupTypes[1]", "first + (int)(types[1]")
        b = b.replace("first2 = first + s_groupTypes[1];", "first2 = first + types[1];")
    REPL["hst_" + name] = [(_BLK, b)]
_base6 = ["first", "first2", "first3", "count", "left", "row"]
for _p in range(7):
    _o = _base6[:_p] + ["types"] + _base6[_p:]
    hst("p%d" % _p, _o)
    hst("p%d_n" % _p, _o, s1=False)
_PE = ("    return false;\n}\n\nvoid DevilDoomCtrlUnit_PsychoObjectControl::UpdateAngles", "    return false;\n}\n#pragma %s reset\n\nvoid DevilDoomCtrlUnit_PsychoObjectControl::UpdateAngles")
for _k in [k for k in list(REPL) if k.startswith("hst_") or k == "hs_ftf2f3ctltrw_"]:
    for _pg in ("opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_assignments", "opt_loop_invariants"):
        REPL["%s__%s" % (_k, _pg[4:8])] = REPL[_k] + [(F, "#pragma %s off\n" % _pg + F), (_PE[0], _PE[1] % _pg)]
# The groups as an inline function (inline locals sit above declared locals) with left and row
# declared ahead of total.
def inlv(name, inl, calls, order=("left", "row")):
    b = _BLK.replace(_T, "".join("        int %s;\n" % v for v in order) + _T)
    b = b.replace(GROUPS, calls)
    b = b.replace("        int left = total;\n", "        left = total;\n").replace("        int row = 0;\n", "        row = 0;\n")
    REPL["iv_" + name] = [(_BLK, b), (F, inl + F)]
INL_REF = INL_THIS.replace("int *total)", "int &total)").replace("*total += count;", "total += count;")
CALLS_R = CALLS_A.replace("&total)", "total)")
for _o in (("left", "row"), ("row", "left")):
    _n = "".join(x[0] for x in _o)
    inlv("ptr_" + _n, INL_THIS, CALLS_A, _o)
    inlv("ref_" + _n, INL_REF, CALLS_R, _o)
    inlv("ptrc_" + _n, INL_THIS, CALLS_C, _o)
_FI = "        first = s_groupTypes[0];\n"
hs1("deref", [(_FI, "        first = *s_groupTypes;\n")])
hs1("inl_first", [(_FI, "        first = FirstType();\n")])
REPL["hs1_inl_first"].append((F, "static inline int FirstType() {\n    return s_groupTypes[0];\n}\n\n" + F))
REPL["hs1_inl_first_prop"] = REPL["hs1_inl_first"] + [(F, "#pragma opt_propagation off\n" + F), (_PE[0], _PE[1] % "opt_propagation")]
REPL["hs1_nonconst"] = REPL["hs_ftf2f3ctltrw_"] + [("static const s32 s_groupTypes[4]", "static s32 s_groupTypes[4]")]
hs1("late_first", [("        int first;\n", ""), ("        int row;\n", "        int row;\n        int first;\n")])
