"""Phases: targets, declaration names, textual resolution of uses."""
import re, collections
from . import dm as DM
from . import model as MD

IDRE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*$")


def owner_of(e):
    p = DM.parse(e["mangled"])
    e["shape"] = p["params"]
    e["mconst"] = p["const"]
    own = p["owner"]
    if own is None:
        return None
    raw = tuple(own)
    own = tuple(re.sub(r"<.*", "", x) for x in raw if not x.startswith("@unnamed@"))
    return own


class Resolver:
    def __init__(self, eng):
        self.eng = eng
        self.edits = {}  # (rel, tok_i) -> (old, new)
        self.drop = {}  # ident -> reason
        self.drop_cls = {}  # (qual, ident) -> reason
        self.notes = []

    # ---------------------------------------------------------------- targets
    def targets(self):
        eng = self.eng
        self.tmap = collections.defaultdict(list)  # (qual, ident) -> entries
        self.plain = collections.defaultdict(list)  # ident -> entries (l/p/n kinds)
        for e in eng.entries:
            own = owner_of(e)
            e["owner"] = own
            k = e["kind"]
            if k in "vmd":
                if own == ():
                    e["kind"] = "l"
                elif own not in eng.class_index and own in eng.namespaces:
                    e["kind"] = "n"
                elif own not in eng.class_index:
                    e["kind"] = "s"  # symbol only: no class in source
            if e["kind"] in "vmd":
                self.tmap[(own, e["old"])].append(e)
            elif e["kind"] in "lpn":
                self.plain[e["old"]].append(e)
        self.idents = {e["old"] for e in eng.entries if e["kind"] != "s"}

    # ---------------------------------------------------- declaration names
    def decl_names(self):
        """assign each class member declaration its new name: self.dnew[(rel, name_i)] = new"""
        eng = self.eng
        self.dnew = {}
        # a member the plan calls non-virtual (no vtable lists it) that the source declares virtual: it
        # overrides a slot, so it takes the slot name the family's other overrides have
        for (q, ident), es in list(self.tmap.items()):
            for e in es:
                if e["kind"] == "v":
                    continue
                virt = any(mem.is_virtual for c in [q] + eng.ancestors(q) for rel, mem in eng.decls.get((c, ident), ()))
                if not virt:
                    continue
                root = q
                for a in eng.ancestors(q):
                    if eng.decls.get((a, ident)):
                        root = a
                fam = [root] + eng.descendants(root)
                names = set()
                for c in fam:
                    for x in self.tmap.get((c, ident), ()):
                        if x["kind"] == "v" and (x["shape"] is None or e["shape"] is None or
                                                 DM.shape_match(x["shape"], [tuple(y) for y in e["shape"]])):
                            names.add(x["new"])
                if len(names) == 1:
                    e["kind"] = "v"
                    e["new"] = names.pop()
                    e["slot_from_family"] = True
        want = {}  # (qual, ident) -> list of (new, shape, entry or None)
        for (q, ident), es in self.tmap.items():
            want.setdefault((q, ident), []).extend((e["new"], e["shape"], e) for e in es)
        # virtual slots: the same name for every source class of the hierarchy declaring the identifier
        for (q, ident), es in list(self.tmap.items()):
            for e in es:
                if e["kind"] != "v":
                    continue
                root = q
                for a in eng.ancestors(q):
                    if eng.decls.get((a, ident)):
                        root = a  # keep the topmost declaring ancestor
                fam = [root] + eng.descendants(root) + [a for a in eng.ancestors(q) if eng.decls.get((a, ident))]
                for c in fam:
                    if not eng.decls.get((c, ident)):
                        continue
                    lst = want.setdefault((c, ident), [])
                    if not any(x[0] == e["new"] and DM.shape_match(e["shape"], x[1]) if x[1] is not None else x[0] == e["new"]
                               for x in lst):
                        lst.append((e["new"], e["shape"], None))
        for (q, ident), cands in want.items():
            decls = eng.decls.get((q, ident), [])
            if not decls:
                continue
            news = {c[0] for c in cands}
            for rel, mem in decls:
                if mem.kind == "u":
                    continue
                m = eng.models[rel]
                if len(news) == 1 and (len(decls) == 1 or len({id(x[1]) for x in decls}) == len(decls) and
                                       self._all_same_sig(decls, m)):
                    self.dnew[(rel, mem.name_i)] = next(iter(news))
                    continue
                if mem.kind == "d":
                    if len(news) == 1:
                        self.dnew[(rel, mem.name_i)] = next(iter(news))
                    else:
                        self._failc(q, ident, "data member with several names in %s" % "::".join(q))
                    continue
                ps = self._src_params(m, mem)
                hit = {c[0] for c in cands if c[1] is not None and DM.shape_match(c[1], ps)}
                if len(hit) > 1:
                    mc = self._mconst(m, mem)
                    hit2 = {c[0] for c in cands if c[1] is not None and DM.shape_match(c[1], ps) and
                            c[2] is not None and c[2].get("mconst") == mc}
                    if len(hit2) == 1:
                        hit = hit2
                if len(hit) == 1:
                    self.dnew[(rel, mem.name_i)] = next(iter(hit))
                elif len(news) == 1 and not hit:
                    # an overload with no symbol (inline): leave it
                    pass
                elif not hit:
                    pass
                else:
                    self._failc(q, ident, "overloads of %s::%s not told apart" % ("::".join(q), ident))
        # virtual declared in source but planned as non-virtual
        for (q, ident), es in self.tmap.items():
            if all(e["kind"] == "v" for e in es):
                continue
            virt = False
            for c in [q] + eng.ancestors(q):
                for rel, mem in eng.decls.get((c, ident), ()):
                    if mem.is_virtual:
                        virt = True
            if virt:
                self._failc(q, ident, "%s::%s is virtual in the source but has no known vtable slot" % ("::".join(q), ident))
        # dropped families keep their names
        for (rel, ni), nn in list(self.dnew.items()):
            m = eng.models[rel]
            for cd in m.classes:
                if cd.open_i < ni < cd.close_i and (cd.qual, m.toks[ni].s) in self.drop_cls:
                    if any(mem.name_i == ni for mem in cd.members):
                        del self.dnew[(rel, ni)]

    def _mconst(self, m, mem):
        if not mem.params:
            return False
        k = mem.params[1] + 1
        return k < len(m.toks) and m.toks[k].s == "const"

    def _all_same_sig(self, decls, m):
        return len(decls) == 1

    def _src_params(self, m, mem):
        if not mem.params:
            return None
        a, b = mem.params
        return DM.src_shape([t.s for t in m.toks[a + 1:b]])

    def _failc(self, q, ident, why):
        eng = self.eng
        root = q
        for a in eng.ancestors(q):
            if eng.decls.get((a, ident)):
                root = a
        added = []
        for c in [q, root] + eng.descendants(root) + eng.ancestors(q):
            if eng.decls.get((c, ident)) or (c, ident) in self.tmap:
                if (c, ident) not in self.drop_cls:
                    self.drop_cls[(c, ident)] = why
                    added.append(c)
        # the same slot group reaches classes the source does not link (template parameters):
        # drop every class the plan gives the same slot name for this identifier
        news = {e["new"] for c in added for e in self.tmap.get((c, ident), ()) if e["kind"] == "v"}
        if news:
            for (q2, i2), es in list(self.tmap.items()):
                if i2 == ident and (q2, i2) not in self.drop_cls and any(e["kind"] == "v" and e["new"] in news for e in es):
                    self._failc(q2, i2, why)

    def _fail(self, ident, why):
        if ident not in self.drop:
            self.drop[ident] = why

    # ------------------------------------------------------------- contexts
    def contexts(self):
        """per file: sorted list of (open, close, class qual or None, ctx names, kind)"""
        eng = self.eng
        self.ctxs = {}
        for rel, m in eng.models.items():
            lst = []
            for f in m.funcs:
                q = [m.toks[x].s for x in f.qual_toks]
                cls = None
                if f.cls_ctx is not None:
                    cls = f.cls_ctx.qual
                    if len(q) > 1:
                        cls = eng.resolve(tuple(q[:-1]), f.cls_ctx.qual, rel)
                elif len(q) > 1:
                    cls = eng.resolve(tuple(q[:-1]), f.ctxn, rel)
                st0 = f.name_i if f.name_i is not None and f.name_i < f.open_i else f.open_i
                lst.append((st0, f.close_i, cls, f.ctxn, "f", f))
            for cd in m.classes:
                for mem in cd.members:
                    if mem.body:
                        lst.append((mem.body[0], mem.body[1], cd.qual, cd.qual, "i", mem))
                lst.append((cd.open_i, cd.close_i, cd.qual, cd.qual, "c", cd))
            for o, c, ctx in m.ns_ranges:
                lst.append((o, c, None, tuple(x[0] for x in ctx if x[0]), "n", None))
            lst.sort(key=lambda x: (x[0], -x[1]))
            self.ctxs[rel] = lst

    def ctx_at(self, rel, i):
        best = None
        for o, c, cls, ctxn, kind, obj in self.ctxs[rel]:
            if o > i:
                break
            if o <= i <= c:
                if best is None or o >= best[0]:
                    best = (o, c, cls, ctxn, kind, obj)
        return best

    # ------------------------------------------------------- name of a use
    def name_from_decls(self, found, rel, i):
        """found: [(qual, rel, Member)] -> new name or None (no rename) or False (ambiguous)"""
        news = set()
        for q, r, mem in found:
            news.add(self.dnew.get((r, mem.name_i)))
        if len(news) == 1:
            return next(iter(news))
        # overloads: choose by argument count at the call
        m = self.eng.models[rel]
        n = self._argc(m, i)
        if n is None:
            return False
        cand = set()
        for q, r, mem in found:
            if mem.kind != "f":
                continue
            lo, hi = self._arity(self.eng.models[r], mem)
            if lo <= n <= hi:
                cand.add(self.dnew.get((r, mem.name_i)))
        if len(cand) == 1:
            return next(iter(cand))
        return False

    def _argc(self, m, i):
        toks = m.toks
        if i + 1 >= len(toks) or toks[i + 1].s != "(":
            return None
        e = MD.match_brace(toks, i + 1, "(", ")")
        if e == i + 2:
            return 0
        n = 1
        d = 0
        for k in range(i + 2, e):
            s = toks[k].s
            if s in "([{":
                d += 1
            elif s in ")]}":
                d -= 1
            elif s == "," and d == 0:
                n += 1
        return n

    def _arity(self, m, mem):
        if not mem.params:
            return (0, 99)
        a, b = mem.params
        toks = m.toks
        if b == a + 1 or (b == a + 2 and toks[a + 1].s == "void"):
            return (0, 0)
        n = 1
        dflt = 0
        d = 0
        for k in range(a + 1, b):
            s = toks[k].s
            if s in "([{<":
                d += 1
            elif s in ")]}>":
                d -= 1
            elif s == "," and d == 0:
                n += 1
            elif s == "=" and d == 0:
                dflt += 1
        return (n - dflt, n)

    # ------------------------------------------------------- textual phase
    def qualifier(self, m, i):
        """tokens before toks[i] when it is qualified: list of names (outermost first) or None"""
        toks = m.toks
        if i < 2 or toks[i - 1].s != "::":
            return None
        q = []
        j = i - 1
        while j >= 1 and toks[j].s == "::":
            t = toks[j - 1].s
            if t == ">":
                d = 0
                k = j - 1
                while k >= 0:
                    if toks[k].s == ">":
                        d += 1
                    elif toks[k].s == "<":
                        d -= 1
                        if d == 0:
                            break
                    k -= 1
                q.insert(0, toks[k - 1].s)
                j = k - 1
            elif IDRE.match(t):
                q.insert(0, t)
                j -= 2
            else:
                break
        return q

    def textual(self):
        eng = self.eng
        self.pending = []  # (rel, i)
        decl_pos = set(self.dnew)
        for rel, m in eng.models.items():
            toks = m.toks
            for i, t in enumerate(toks):
                s = t.s
                if s not in self.idents or s in self.drop:
                    continue
                if (rel, i) in decl_pos:
                    self.edits[(rel, i)] = (s, self.dnew[(rel, i)])
                    continue
                prev = toks[i - 1].s if i else ""
                cx = self.ctx_at(rel, i)
                if prev == "::":
                    q = self.qualifier(m, i)
                    ctx = cx[3] if cx else ()
                    k0 = i - 1 - 2 * len(q) if q else i - 1
                    if q and k0 >= 0 and toks[k0].s == "::":
                        ctx = ()  # ::A::b names from the global scope
                    cq = eng.resolve(tuple(q), tuple(ctx), rel) if q else None
                    if cq:
                        found = eng.lookup(cq, s)
                        if found:
                            nn = self.name_from_decls(found, rel, i)
                            if nn:
                                self.edits[(rel, i)] = (s, nn)
                            elif nn is False:
                                self.pending.append((rel, i))
                            continue
                    # namespace-qualified: a plain entry?
                    self._plain(rel, m, i, s, cx, qualified=q)
                    continue
                if prev in ("->", "."):
                    if i >= 2 and toks[i - 2].s == "this" and cx and cx[2]:
                        found = eng.lookup(cx[2], s)
                        nn = self.name_from_decls(found, rel, i) if found else None
                        if nn:
                            self.edits[(rel, i)] = (s, nn)
                        elif nn is False:
                            self.pending.append((rel, i))
                        continue
                    self.pending.append((rel, i))
                    continue
                # bare
                if cx and cx[2]:
                    found = eng.lookup(cx[2], s)
                    if found:
                        if cx[4] == "c":
                            continue  # a declaration of another overload / non-target in a class body
                        nn = self.name_from_decls(found, rel, i)
                        if nn:
                            self.edits[(rel, i)] = (s, nn)
                        elif nn is False:
                            self.pending.append((rel, i))
                        continue
                self._plain(rel, m, i, s, cx, qualified=None)

    def _plain(self, rel, m, i, s, cx, qualified):
        es = self.plain.get(s)
        if not es:
            return
        unit = None
        cand = []
        for e in es:
            if e["kind"] == "l":
                if rel != "src/" + e["unit"]:
                    continue
                cand.append(e)
            elif e["kind"] == "p":
                cand.append(e)
            elif e["kind"] == "n":
                own = e["owner"]
                ctx = tuple(cx[3]) if cx else ()
                q = tuple(qualified or ())
                ok = False
                if q:
                    for k in range(len(ctx), -1, -1):
                        if ctx[:k] + q == own:
                            ok = True
                    if q == own:
                        ok = True
                else:
                    if ctx[:len(own)] == own or own in self.eng.file_using_ns[rel]:
                        ok = True
                if ok:
                    cand.append(e)
        if not cand:
            return
        news = {e["new"] for e in cand}
        if len(news) == 1:
            self.edits[(rel, i)] = (s, cand[0]["new"])
            return
        # overloads: definition/declaration by parameter shape, call by argument count
        toks = m.toks
        if i + 1 < len(toks) and toks[i + 1].s == "(":
            e2 = MD.match_brace(toks, i + 1, "(", ")")
            ps = DM.src_shape([t.s for t in toks[i + 2:e2]])
            hit = {e["new"] for e in cand if DM.shape_match(e["shape"], ps)}
            if len(hit) == 1:
                self.edits[(rel, i)] = (s, next(iter(hit)))
                return
            n = self._argc(m, i)
            hit = {e["new"] for e in cand if e["shape"] is not None and len(e["shape"]) == n}
            if len(hit) == 1:
                self.edits[(rel, i)] = (s, next(iter(hit)))
                return
        self.pending.append((rel, i))


def _conflicts(self):
    """drop renames that would make one visible name stand for members that had different names"""
    eng = self.eng
    sys_rec = __import__("sys")
    sys_rec.setrecursionlimit(10000)
    for it in range(20):
        own = collections.defaultdict(lambda: collections.defaultdict(set))
        oldname = {}
        for (q, ident), lst in eng.decls.items():
            for rel, mem in lst:
                if mem.kind not in "fd":
                    continue
                key = (rel, mem.name_i)
                n = self.dnew.get(key, ident)
                own[q][n].add(key)
                oldname[key] = (q, ident)
        memo = {}

        def vis(q, stack=()):
            if q in memo:
                return memo[q]
            if q in stack:
                return {}
            acc = collections.defaultdict(set)
            for b in eng.bases.get(q, ()):
                for n, ds in vis(b, stack + (q,)).items():
                    if n not in own[q]:
                        acc[n] |= ds
            for n, ds in own[q].items():
                acc[n] = set(ds)
            memo[q] = acc
            return acc
        bad = set()
        for q in list(eng.class_index):
            v = vis(q)
            allnames = set(own[q])
            per = collections.defaultdict(set)
            for b in eng.bases.get(q, ()):
                for n, ds in vis(b).items():
                    per[n] |= ds
            for n in set(per) | allnames:
                ds = set(per.get(n, ())) | own[q].get(n, set())
                if len(ds) < 2:
                    continue
                olds = {oldname[d][1] for d in ds}
                if len(olds) > 1 and any(d in self.dnew for d in ds):
                    for d in ds:
                        if d in self.dnew:
                            bad.add((oldname[d], n, q))
        if not bad:
            return
        for (cq, ident), n, q in bad:
            self._failc(cq, ident, "the slot name %s would meet another member of that name in %s" % (n, "::".join(q)))
        for (rel, ni) in list(self.dnew):
            m = eng.models[rel]
            for cd in m.classes:
                if cd.open_i < ni < cd.close_i and (cd.qual, m.toks[ni].s) in self.drop_cls and any(
                        mem.name_i == ni for mem in cd.members):
                    self.dnew.pop((rel, ni), None)


Resolver.conflicts = _conflicts
