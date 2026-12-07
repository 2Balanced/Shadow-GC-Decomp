"""CodeWarrior mangled names: owner, member, parameter shapes."""
import re

INTS = set("csilxbw")
FLOATS = set("fdr")


class _P:
    def __init__(self, t):
        self.t, self.i = t, 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else ""

    def num(self):
        j = self.i
        while self.i < len(self.t) and self.t[self.i].isdigit():
            self.i += 1
        if j == self.i:
            raise ValueError("num")
        return int(self.t[j:self.i])

    def name(self):
        n = self.num()
        s = self.t[self.i:self.i + n]
        if len(s) != n:
            raise ValueError("short")
        self.i += n
        return s

    def qname(self):
        if self.peek() == "Q":
            self.i += 1
            k = int(self.t[self.i])
            self.i += 1
            return tuple(self.name() for _ in range(k))
        return (self.name(),)

    def typ(self):
        """-> (ptr string, const flag, base)"""
        ptr = ""
        const = False
        while True:
            c = self.peek()
            if c == "C":
                const = True
                self.i += 1
            elif c == "V":
                self.i += 1
            elif c in "PR":
                ptr += c
                self.i += 1
            else:
                break
        c = self.peek()
        if c == "A":
            self.i += 1
            self.num()
            if self.peek() == "_":
                self.i += 1
            p, k, b = self.typ()
            return (ptr + "A" + p, const or k, b)
        if c == "F":
            self.i += 1
            self.params()
            if self.peek() == "_":
                self.i += 1
                self.typ()
            return (ptr, const, "<fn>")
        if c == "M":
            self.i += 1
            self.qname()
            self.typ()
            return (ptr, const, "<mp>")
        if c == "Q" or c.isdigit():
            q = self.qname()
            return (ptr, const, re.sub(r"<.*", "", q[-1]))
        if c in ("U", "S"):
            self.i += 1
            c = self.peek()
        if c in INTS:
            self.i += 1
            return (ptr, const, "i")
        if c in FLOATS:
            self.i += 1
            return (ptr, const, "f")
        if c == "v":
            self.i += 1
            return (ptr, const, "v")
        if c == "e":
            self.i += 1
            return (ptr, const, "...")
        raise ValueError("type %r in %s" % (c, self.t))

    def params(self):
        out = []
        while self.i < len(self.t) and self.peek() != "_":
            out.append(self.typ())
        return out


def split_member(n):
    start = 2 if n.startswith("__") else 0
    dep = 0
    i = start
    while i < len(n) - 2:
        c = n[i]
        if c == "<":
            dep += 1
        elif c == ">":
            dep -= 1
        elif dep == 0 and n.startswith("__", i) and i > 0:
            nx = n[i + 2] if i + 2 < len(n) else ""
            if nx.isdigit() or nx in "QF" or (nx == "C" and n[i + 3:i + 4] == "F"):
                return n[:i], n[i + 2:]
        i += 1
    return n, None


def parse(n):
    """-> dict(member, owner (tuple, templates kept) or None, params (list of shapes) or None, const)"""
    mem, rest = split_member(n)
    r = dict(member=mem, owner=None, params=None, const=False, data=False)
    if rest is None:
        r["data"] = True
        return r
    p = _P(rest)
    if rest[0] != "F":
        r["owner"] = p.qname()
        if p.peek() == "C":
            r["const"] = True
            p.i += 1
    if p.peek() == "F":
        p.i += 1
        ps = p.params()
        if len(ps) == 1 and ps[0] == ("", False, "v"):
            ps = []
        r["params"] = ps
    else:
        r["data"] = True
    return r


def norm_owner(t):
    """owner tuple without anonymous-namespace parts"""
    return tuple(x for x in t if not x.startswith("@unnamed@")) if t else t


SRC_INT = {"u8", "s8", "u16", "s16", "u32", "s32", "u64", "s64", "int", "long", "short", "char", "bool", "unsigned",
           "signed", "BOOL", "size_t", "wchar_t", "uint", "uchar", "ushort", "ulong", "vu8", "vu16", "vu32", "vs32",
           "vs16", "vs8", "u_int", "uint8_t", "uint16_t", "uint32_t", "int32_t", "int16_t", "int8_t"}
SRC_FLT = {"f32", "f64", "float", "double", "vf32"}
SKIPW = {"const", "volatile", "struct", "class", "union", "enum", "typename", "register"}


def src_shape(ptoks):
    """parameter tokens (strings, between the parens) -> list of shapes; None if unparseable"""
    parts = []
    cur = []
    d = 0
    for t in ptoks:
        if t in "(<[":
            d += 1
        elif t in ")>]":
            d -= 1
        elif t == ">>":
            d -= 2
        if t == "," and d == 0:
            parts.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        parts.append(cur)
    out = []
    for p in parts:
        if "=" in p:
            p = p[:p.index("=")]
        if p == ["void"]:
            continue
        if p == ["..."]:
            out.append(("", False, "..."))
            continue
        if "(" in p:  # function pointer
            out.append(("P" if "*" in p else "", False, "<fn>"))
            continue
        const = False
        ptr = ""
        base = None
        idents = []
        d = 0
        for t in p:
            if t == "<":
                d += 1
                continue
            if t == ">":
                d -= 1
                continue
            if d:
                continue
            if t == "const":
                const = True if not ptr else const
            elif t == "*":
                ptr += "P"
            elif t == "&":
                ptr += "R"
            elif t == "[":
                ptr = "A" + ptr if False else ptr + "A"
            elif re.match(r"[A-Za-z_]", t) and t not in SKIPW:
                idents.append(t)
        if not idents:
            return None
        # drop a trailing parameter name
        names = [x for x in idents if x != "::"]
        if len(names) > 1 and names[-1] not in SRC_INT and names[-1] not in SRC_FLT and names[-1] != "void":
            # 'unsigned int x' / 'Foo x' / 'Foo::Bar x'
            names = names[:-1]
        b = names[-1]
        if b in SRC_INT or all(x in SRC_INT for x in names):
            base = "i"
        elif b in SRC_FLT:
            base = "f"
        elif b == "void":
            base = "v"
        else:
            base = b
        # const of the pointee: mangled 'PCc' means pointer to const; we record const if 'const' anywhere before '*'
        cst = False
        seen_ptr = False
        for t in p:
            if t in ("*", "&"):
                seen_ptr = True
            if t == "const" and not seen_ptr:
                cst = True
        if not ptr:
            cst = False  # top-level const of a by-value parameter is not mangled
        out.append((ptr.replace("A", "P") if "A" in ptr else ptr, cst, base))
    return out


def shape_match(a, b):
    """mangled shapes a vs source shapes b"""
    if a is None or b is None:
        return False
    if len(a) != len(b):
        return False
    for (pa, ca, ba), (pb, cb, bb) in zip(a, b):
        pa2 = pa.replace("A", "P")
        if pa2 != pb:
            return False
        if ba in ("i", "f", "v") or bb in ("i", "f", "v"):
            if ba != bb:
                return False
        if pa and ca != cb:
            return False
    return True
