"""Per-symbol rename engine ."""
import re, os, sys, collections, shutil
from pathlib import Path
from . import model as MD
from . import dm as DM

GAME_PREFIX = ("src/Game/", "include/Game/", "include/Effect/")
IDRE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*$")


def lead(name):
    m = re.match(r"^@\d+@(?:\d+@)?", name)
    if m:
        name = name[m.end():]
    i = 2 if name.startswith("__") else 1
    while i < len(name):
        c = name[i]
        if c in "<$":
            return name[:i]
        if name.startswith("__", i) and i + 2 < len(name) and (name[i + 2].isdigit() or name[i + 2] in "QFC"):
            return name[:i]
        i += 1
    return name


class Engine:
    def __init__(self, root, entries, log=print):
        self.root = Path(root)
        self.entries = entries  # dicts: addr old new kind unit mangled
        self.log = log

    # ------------------------------------------------------------ source model
    def build_model(self, texts=None):
        root = self.root
        rels = []
        for top in GAME_PREFIX:
            for p in sorted((root / top).rglob("*")):
                if p.is_file() and p.suffix in (".cpp", ".h", ".hpp", ".inc", ".c"):
                    rels.append(p.relative_to(root).as_posix())
        self.rels = rels
        self.models = {}
        for rel in rels:
            t = texts[rel] if texts and rel in texts else (root / rel).read_bytes().decode("latin1")
            self.models[rel] = MD.FileModel(rel, t)
        self.class_index = collections.defaultdict(list)
        self.namespaces = set()
        for rel, m in self.models.items():
            for cd in m.classes:
                self.class_index[cd.qual].append(cd)
                cd.ctxn = tuple(x[0] for x in cd.ctx if x[0])
            for f in m.funcs:
                f.ctxn = tuple(x[0] for x in f.ctx if x[0])
                ns = tuple(x[0] for x in f.ctx if x[1] == "ns" and x[0])
                for k in range(1, len(ns) + 1):
                    self.namespaces.add(ns[:k])
        # include closure and using-declarations / directives per file (own file first)
        incs = {}
        INC = re.compile(r'^[ 	]*#[ 	]*include[ 	]*["<]([^">]+)[">]', re.M)
        relset = set(rels)
        for rel, m in self.models.items():
            lst = []
            for name in INC.findall(m.text):
                for cand in ("include/" + name, os.path.dirname(rel) + "/" + name):
                    cand = os.path.normpath(cand).replace("\\", "/")
                    if cand in relset:
                        lst.append(cand)
                        break
            incs[rel] = lst
        self.closure = {}
        for rel in rels:
            seen = [rel]
            st = [rel]
            ss = {rel}
            while st:
                x = st.pop()
                for y in incs.get(x, ()):
                    if y not in ss:
                        ss.add(y)
                        seen.append(y)
                        st.append(y)
            self.closure[rel] = seen
        own_us = {}
        own_ns = {}
        for rel, m in self.models.items():
            toks = m.toks
            us = []
            ns_ = []
            for i, t in enumerate(toks):
                if t.s != "using":
                    continue
                j = i + 1
                if j < len(toks) and toks[j].s == "namespace":
                    q = []
                    j += 1
                    while j < len(toks) and toks[j].s not in (";",):
                        if toks[j].s != "::":
                            q.append(toks[j].s)
                        j += 1
                    ns_.append(tuple(q))
                    continue
                q = []
                while j < len(toks) and toks[j].s != ";":
                    if toks[j].s != "::":
                        q.append(toks[j].s)
                    j += 1
                if len(q) >= 2 and all(IDRE.match(x) for x in q):
                    us.append(tuple(q))
            own_us[rel] = us
            own_ns[rel] = ns_
        self.file_usings = {}
        self.file_using_ns = {}
        for rel in rels:
            d = {}
            nsl = []
            for f in self.closure[rel]:
                for q in own_us[f]:
                    d.setdefault(q[-1], []).append(q)
                nsl.extend(own_ns[f])
            self.file_usings[rel] = d
            self.file_using_ns[rel] = nsl
        self.using_ns = set(x for v in own_ns.values() for x in v)
        # bases
        self.bases = collections.defaultdict(set)
        self.derived = collections.defaultdict(set)
        for q, cds in self.class_index.items():
            for cd in cds:
                for b in cd.bases:
                    bn = re.sub(r"<.*", "", b)
                    names = tuple(x for x in bn.split("::") if x)
                    if not names:
                        continue
                    r = self.resolve(names, cd.ctxn if cd.outer is None else cd.outer.qual, cd.file)
                    if r:
                        self.bases[q].add(r)
                        self.derived[r].add(q)
        self._template_bases()
        # member declarations
        self.decls = collections.defaultdict(list)  # (qual, ident) -> [(rel, Member)]
        for rel, m in self.models.items():
            for cd in m.classes:
                for mem in cd.members:
                    if mem.name_i is None:
                        continue
                    self.decls[(cd.qual, m.toks[mem.name_i].s)].append((rel, mem))

    def resolve(self, names, ctx, rel=None):
        names = tuple(names)
        for k in range(len(ctx), -1, -1):
            q = tuple(ctx[:k]) + names
            if q in self.class_index:
                return q
        if rel is None:
            return None
        for full in self.file_usings[rel].get(names[0], ()):
            q = full + names[1:]
            if q in self.class_index:
                return q
        for ns in self.file_using_ns[rel]:
            for k in range(len(ctx), -1, -1):
                q = tuple(ctx[:k]) + ns + names
                if q in self.class_index:
                    return q
        return None

    def lookup(self, q, ident, seen=None):
        """nearest declarations of ident in class q or its bases: [(qual, rel, Member)]"""
        level = [q]
        seen = set()
        while level:
            found = []
            nxt = []
            for c in level:
                if c in seen:
                    continue
                seen.add(c)
                for rel, mem in self.decls.get((c, ident), ()):
                    found.append((c, rel, mem))
                nxt.extend(sorted(self.bases.get(c, ())))
            if found:
                return found
            level = nxt
        return []

    def ancestors(self, q):
        out = []
        st = [q]
        seen = set()
        while st:
            c = st.pop()
            for b in self.bases.get(c, ()):
                if b not in seen:
                    seen.add(b)
                    out.append(b)
                    st.append(b)
        return out

    def descendants(self, q):
        out = []
        st = [q]
        seen = set()
        while st:
            c = st.pop()
            for b in self.derived.get(c, ()):
                if b not in seen:
                    seen.add(b)
                    out.append(b)
                    st.append(b)
        return out


class Plan:
    pass


def _tparams(self, cd):
    """template parameter names of a class template definition (None if not one)"""
    m = self.models[cd.file]
    toks = m.toks
    i = cd.name_tok.i
    k = i - 1
    while k >= 0 and toks[k].s not in (";", "{", "}", "template"):
        k -= 1
    if k < 0 or toks[k].s != "template" or toks[k + 1].s != "<":
        return None
    out = []
    d = 0
    j = k + 1
    while j < i:
        t = toks[j].s
        if t == "<":
            d += 1
        elif t == ">":
            d -= 1
            if d == 0:
                break
        elif d == 1 and t in ("class", "typename") and j + 1 < i and re.match(r"[A-Za-z_]", toks[j + 1].s):
            out.append(toks[j + 1].s)
        j += 1
    return out


def _split_args(b):
    i = b.find("<")
    if i < 0 or not b.endswith(">"):
        return None
    inner = b[i + 1:-1]
    out, d, cur = [], 0, ""
    for ch in inner:
        if ch == "<":
            d += 1
        elif ch == ">":
            d -= 1
        if ch == "," and d == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


def _template_bases(self):
    """a class deriving from Tmpl<A, B> where Tmpl derives from its parameters also derives from A and B;
    the template itself is treated as deriving from every argument it is given (an over-approximation)"""
    tp = {}
    for q, cds in self.class_index.items():
        for cd in cds:
            if cd.templ:
                ps = _tparams(self, cd)
                if ps:
                    tp[q] = (cd, ps)
    for q, cds in list(self.class_index.items()):
        for cd in cds:
            for b in cd.bases:
                args = _split_args(b)
                if not args:
                    continue
                bn = re.sub(r"<.*", "", b)
                names = tuple(x for x in bn.split("::") if x)
                t = self.resolve(names, cd.ctxn if cd.outer is None else cd.outer.qual, cd.file) if names else None
                if t not in tp:
                    continue
                tcd, ps = tp[t]
                for tb in tcd.bases:
                    if tb in ps and ps.index(tb) < len(args):
                        a = re.sub(r"<.*", "", args[ps.index(tb)].strip())
                        an = tuple(x for x in a.split("::") if x)
                        r = self.resolve(an, cd.ctxn if cd.outer is None else cd.outer.qual, cd.file) if an else None
                        if r and r != q:
                            self.bases[q].add(r)
                            self.derived[r].add(q)
                            if r != t:
                                self.bases[t].add(r)
                                self.derived[r].add(t)


Engine._template_bases = _template_bases
