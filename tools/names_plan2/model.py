"""Source model: tokens, classes (bodies, bases, member declarations, access) and function bodies."""
import re
from pathlib import Path

TOKEN = re.compile(r"//[^\n]*|/\*.*?\*/|\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'|^[ \t]*#(?:\\\r?\n|[^\n])*"
                   r"|[A-Za-z_][A-Za-z0-9_]*|::|->|\.\.\.|[0-9][A-Za-z0-9_.]*|\S", re.S | re.M)
KW_SKIP = {"public", "protected", "private", "virtual"}
CLASS_KEYS = {"class", "struct", "union"}


class Tok:
    __slots__ = ("s", "pos", "i", "e")

    def __init__(self, s, pos, i, e=None):
        self.s, self.pos, self.i, self.e = s, pos, i, e

    def __repr__(self):
        return self.s


def tokenize(text):
    out = []
    for m in TOKEN.finditer(text):
        t = m.group()
        c = t[0]
        if c in "\"'":
            out.append(Tok('"', m.start(), len(out), m.end()))  # literal placeholder
            continue
        if c == "/" and len(t) > 1 and t[1] in "/*":
            continue
        if c in " \t#" and t.lstrip().startswith("#"):
            continue
        out.append(Tok(t, m.start(), len(out), m.end()))
    for i, t in enumerate(out):
        t.i = i
    return out


def match_brace(toks, i, o="{", c="}"):
    d = 0
    for j in range(i, len(toks)):
        s = toks[j].s
        if s == o:
            d += 1
        elif s == c:
            d -= 1
            if d == 0:
                return j
    return len(toks) - 1


def match_angle(toks, i):
    """i at '<': index of the matching '>' (template args), counting parens."""
    d = 0
    p = 0
    for j in range(i, len(toks)):
        s = toks[j].s
        if s in "([":
            p += 1
        elif s in ")]":
            p -= 1
        elif p == 0 and s == "<":
            d += 1
        elif p == 0 and s == ">":
            d -= 1
            if d == 0:
                return j
        elif p == 0 and s == ">>":
            d -= 2
            if d <= 0:
                return j
        elif s in ";{}":
            return None
    return None


class ClassDef:
    def __init__(self, f, qual, key, name_tok, open_i, close_i, bases, templ):
        self.file, self.qual, self.key, self.name_tok = f, qual, key, name_tok
        self.open_i, self.close_i, self.bases, self.templ = open_i, close_i, bases, templ
        self.members = []  # Member

    def __repr__(self):
        return "ClassDef(%s %s:%d)" % ("::".join(self.qual), self.file, self.open_i)


class Member:
    """A member declaration inside a class body (depth 1)."""

    def __init__(self, cls, name_i, start_i, end_i, kind, access, params, is_virtual, is_static, body):
        self.cls, self.name_i, self.start_i, self.end_i = cls, name_i, start_i, end_i
        self.kind, self.access, self.params = kind, access, params  # kind: 'f' or 'd'
        self.is_virtual, self.is_static, self.body = is_virtual, is_static, body  # body: (open, close) or None


class FuncDef:
    def __init__(self, f, ctx, qual_toks, name_i, params, open_i, close_i, cls_ctx):
        self.file, self.ctx, self.qual_toks, self.name_i = f, ctx, qual_toks, name_i
        self.params, self.open_i, self.close_i, self.cls_ctx = params, open_i, close_i, cls_ctx


class FileModel:
    def __init__(self, rel, text):
        self.rel, self.text = rel, text
        self.toks = tokenize(text)
        self.classes = []
        self.funcs = []
        self.scope_of = {}  # token index -> innermost (ctx tuple of names, class ClassDef or None)
        self._parse()

    # ------------------------------------------------------------------ parse
    def _parse(self):
        toks = self.toks
        n = len(toks)
        self._ranges = []  # (open, close, kind, payload)
        self.ns_ranges = []
        self._walk(0, n, (), None)

    def _stmt_start(self, i, lo):
        j = i - 1
        while j >= lo:
            s = self.toks[j].s
            if s in (";", "{", "}"):
                return j + 1
            if s == ":" and j - 1 >= lo and self.toks[j - 1].s in ("public", "private", "protected"):
                return j + 1
            j -= 1
        return lo

    def _walk(self, lo, hi, ctx, cls):
        toks = self.toks
        i = lo
        while i < hi:
            s = toks[i].s
            if s == "namespace":
                j = i + 1
                name = ""
                if j < hi and toks[j].s not in ("{",) and re.match(r"[A-Za-z_]", toks[j].s):
                    name = toks[j].s
                    j += 1
                if j < hi and toks[j].s == "{":
                    c = match_brace(toks, j)
                    self.ns_ranges.append((j, c, ctx + ((name, "ns"),)))
                    self._walk(j + 1, c, ctx + ((name, "ns"),), None)
                    i = c + 1
                    continue
                i = j
                continue
            if s == "extern" and i + 2 < hi and toks[i + 1].s == '"' and toks[i + 2].s == "{":
                c = match_brace(toks, i + 2)
                self._walk(i + 3, c, ctx, cls)
                i = c + 1
                continue
            if s == "enum":
                j = i + 1
                while j < hi and toks[j].s not in ("{", ";"):
                    j += 1
                if j < hi and toks[j].s == "{":
                    i = match_brace(toks, j) + 1
                    continue
                i = j
                continue
            if s in CLASS_KEYS:
                r = self._class_head(i, hi, ctx, cls)
                if r is not None:
                    i = r
                    continue
            if s == "{":
                # function body or initializer block at this scope
                c = match_brace(toks, i)
                st = self._stmt_start(i, lo)
                self._func_head(st, i, c, ctx, cls)
                i = c + 1
                continue
            i += 1

    def _class_head(self, i, hi, ctx, cls):
        toks = self.toks
        key = toks[i].s
        j = i + 1
        if j < hi and toks[j].s == "{" :
            # anonymous struct/union: walk body as part of the enclosing scope
            c = match_brace(toks, j)
            return c + 1
        if j >= hi or not re.match(r"[A-Za-z_]", toks[j].s):
            return None
        names = [toks[j]]
        j += 1
        while j + 1 < hi and toks[j].s == "::" and re.match(r"[A-Za-z_]", toks[j + 1].s):
            names.append(toks[j + 1])
            j += 2
        templ = False
        if j < hi and toks[j].s == "<":
            e = match_angle(toks, j)
            if e is None:
                return None
            templ = True
            j = e + 1
        bases = []
        if j < hi and toks[j].s == ":":
            k = j + 1
            depth = 0
            cur = []
            while k < hi and not (toks[k].s == "{" and depth == 0):
                t = toks[k].s
                if t in (";", "}") and depth == 0:
                    return None
                if t == "<":
                    depth += 1
                elif t == ">":
                    depth -= 1
                if t == "," and depth == 0:
                    bases.append(cur)
                    cur = []
                elif t not in KW_SKIP or depth:
                    cur.append(t)
                k += 1
            if cur:
                bases.append(cur)
            j = k
        if j >= hi or toks[j].s != "{":
            return None
        # template specialisation / class template: mark
        st = self._stmt_start(i, 0)
        if any(toks[x].s == "template" for x in range(st, i)):
            templ = True
        c = match_brace(toks, j)
        qual = tuple(x[0] for x in ctx if x[0]) + tuple(t.s for t in names)
        if cls is not None:
            qual = cls.qual + tuple(t.s for t in names)
        cd = ClassDef(self.rel, qual, key, names[-1], j, c, ["".join(b) for b in bases], templ)
        cd.ctx = ctx
        cd.outer = cls
        self.classes.append(cd)
        self._class_body(cd, j + 1, c)
        return c + 1

    def _class_body(self, cd, lo, hi):
        toks = self.toks
        access = "private" if cd.key == "class" else "public"
        cd.access_labels = []
        i = lo
        st = lo
        ctx = cd.ctx + ((cd.qual[-1], "cls"),)
        while i < hi:
            s = toks[i].s
            if s in ("public", "private", "protected") and i + 1 < hi and toks[i + 1].s == ":":
                access = s
                cd.access_labels.append((i, s))
                i += 2
                st = i
                continue
            if s in CLASS_KEYS:
                r = self._class_head(i, hi, ctx, cd)
                if r is not None:
                    # skip possible declarators after nested class '} name;'
                    i = r
                    while i < hi and toks[i].s != ";":
                        i += 1
                    i += 1
                    st = i
                    continue
            if s == "enum":
                j = i + 1
                while j < hi and toks[j].s not in ("{", ";"):
                    j += 1
                if j < hi and toks[j].s == "{":
                    j = match_brace(toks, j) + 1
                while j < hi and toks[j].s != ";":
                    j += 1
                i = j + 1
                st = i
                continue
            if s == ";":
                self._member(cd, st, i, access, None)
                i += 1
                st = i
                continue
            if s == "{":
                c = match_brace(toks, i)
                self._member(cd, st, i, access, (i, c))
                i = c + 1
                if i < hi and toks[i].s == ";":
                    i += 1
                st = i
                continue
            if s == "(":
                i = match_brace(toks, i, "(", ")") + 1
                continue
            i += 1

    def _member(self, cd, st, end, access, body):
        toks = self.toks
        seg = [t.s for t in toks[st:end]]
        if not seg or seg[0] in ("friend", "typedef", "using", "template") and seg[0] != "template":
            if seg and seg[0] == "using":
                cd.members.append(Member(cd, None, st, end, "u", access, None, False, False, None))
            return
        if seg and seg[0] == "template":
            return
        # find declarator name: first identifier followed by '(' at depth 0 (function), else last identifier
        depth = 0
        name_i = None
        params = None
        for k in range(st, end):
            t = toks[k].s
            if t == "<":
                depth += 1
            elif t == ">":
                depth -= 1
            elif t == "(" and depth <= 0:
                if k - 1 >= st and re.match(r"[A-Za-z_~]", toks[k - 1].s) and toks[k - 1].s not in ("operator",):
                    name_i = k - 1
                    pe = match_brace(toks, k, "(", ")")
                    params = (k, pe)
                break
        kind = "f"
        if name_i is None:
            kind = "d"
            # data: identifier before '=', '[', ':' (bitfield) or end
            k = st
            last = None
            while k < end:
                t = toks[k].s
                if t in ("=", "[", ":", ","):
                    break
                if re.match(r"[A-Za-z_]", t):
                    last = k
                k += 1
            name_i = last
        if name_i is None:
            return
        is_v = "virtual" in seg
        is_s = "static" in seg
        cd.members.append(Member(cd, name_i, st, end, kind, access, params, is_v, is_s, body))

    def _func_head(self, st, open_i, close_i, ctx, cls):
        toks = self.toks
        # find first '(' at paren-depth 0 in [st, open_i) preceded by a (qualified) name
        k = st
        depth = 0
        while k < open_i:
            t = toks[k].s
            if t == "<":
                depth += 1
            elif t == ">":
                depth -= 1
            if t == "(" and k > st and depth <= 0:
                nm = k - 1
                if toks[nm].s == "=" or not re.match(r"[A-Za-z_~]", toks[nm].s):
                    # operator() etc.
                    pass
                if re.match(r"[A-Za-z_]", toks[nm].s):
                    q = [nm]
                    j = nm - 1
                    if j >= st and toks[j].s == "~":
                        j -= 1
                    while j - 1 >= st and toks[j].s == "::" and re.match(r"[A-Za-z_>]", toks[j - 1].s):
                        if toks[j - 1].s == ">":
                            # template-qualified class: skip args back to '<'
                            d = 0
                            m = j - 1
                            while m >= st:
                                if toks[m].s == ">":
                                    d += 1
                                elif toks[m].s == "<":
                                    d -= 1
                                    if d == 0:
                                        break
                                m -= 1
                            q.insert(0, m - 1)
                            j = m - 2
                        else:
                            q.insert(0, j - 1)
                            j -= 2
                    pe = match_brace(toks, k, "(", ")")
                    fd = FuncDef(self.rel, ctx, q, nm, (k, pe), open_i, close_i, cls)
                    self.funcs.append(fd)
                return
            k += 1


def load_models(root, rels):
    out = {}
    for rel in rels:
        p = Path(root) / rel
        out[rel] = FileModel(rel, p.read_bytes().decode("latin1"))
    return out
