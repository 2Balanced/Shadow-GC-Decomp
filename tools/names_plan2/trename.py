"""Type renames: CodeWarrior-mangled names and source text."""
import re

IDCH = re.compile(r'[A-Za-z0-9_]')


def template_span_ok(s, start, n):
    end = start + n
    if end > len(s):
        return False
    i = start
    while i < end and IDCH.match(s[i]):
        i += 1
    if i == start or i >= end or s[i] != '<' or s[end - 1] != '>':
        return False
    depth = 0
    for j in range(i, end):
        c = s[j]
        if c == '<':
            depth += 1
        elif c == '>':
            depth -= 1
            if depth == 0 and j != end - 1:
                return False
        if depth < 0:
            return False
    return depth == 0


def _tokens(name):
    """every length-prefixed name token: (digits start, digits end, n) using the longest valid reading"""
    out = []
    for m in re.finditer(r'\d+', name):
        run = m.group(0)
        if m.start() > 0 and IDCH.match(name[m.start() - 1]) and not name[m.start() - 1].isdigit() and name[m.start() - 1] != 'Q' \
                and not (name[m.start() - 1] in 'PRCVFAMUS' or name[m.start() - 1] == '_' or name[m.start() - 1] == '>'):
            # digits that end an identifier (e.g. Vector3) are not a length, unless after a type code
            pass
        for k in range(len(run)):
            if run[k] == '0':
                continue
            n = int(run[k:])
            body = m.end()
            if body + n > len(name):
                continue
            out.append((m.start() + k, m.end(), n))
            break
    return out


def _reading(name, m):
    """the length a digit run gives: a run after a Q-list marker starts with the list's count"""
    run = m.group(0)
    k = 1 if m.start() > 0 and name[m.start() - 1] == 'Q' and len(run) > 1 else 0
    if run[k] == '0':
        return None
    return m.start() + k, m.end(), int(run[k:])


def rename_type_mangled(name, X, new):
    """rename class X (a plain or a template class name) wherever it is a whole name token; the length
    prefixes of the token and of every template-id around it are recomputed"""
    if X not in name:
        return name
    pos = 0
    while True:
        found = None
        for m in re.compile(r'\d+').finditer(name, pos):
            rd = _reading(name, m)
            if not rd:
                continue
            ds, de, n = rd
            tok = name[de:de + n]
            if len(tok) == n and (tok == X or (tok.startswith(X + '<') and template_span_ok(name, de, n))):
                found = (ds, de, n)
                break
        if not found:
            return name
        ds, de, n = found
        enc = []
        for m2 in re.finditer(r'\d+', name[:ds]):
            rd = _reading(name, m2)
            if not rd:
                continue
            s2, e2, n2 = rd
            if template_span_ok(name, e2, n2) and e2 + n2 >= de + n:
                enc.append((s2, e2, n2))
        newtok = str(n + len(new) - len(X)) + new + name[de + len(X):de + n]
        g = len(newtok) - (de + n - ds)
        out = name[:ds] + newtok + name[de + n:]
        shift = 0
        for s2, e2, n2 in sorted(enc, reverse=True):
            nd = str(n2 + g)
            out = out[:s2] + nd + out[e2:]
            g += len(nd) - (e2 - s2)
            shift += len(nd) - (e2 - s2)
        name = out
        pos = ds + shift + len(newtok)


LEX = re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|^[ \t]*#[ \t]*include[^\n]*|[A-Za-z_][A-Za-z0-9_]*',
                 re.S | re.M)


def rewrite_text(t, newof, hits=None):
    """replace whole-word type names in code and comments; never inside string/char literals, #include lines,
    or a comment word that names a file (X.h, X.cpp). hits (a set), if given, collects the names replaced"""
    out = []
    last = 0
    n = 0
    for m in LEX.finditer(t):
        s = m.group(0)
        c = s[0]
        if c == '"' or c == "'" or s.lstrip().startswith('#'):
            continue
        if c == '/':
            def sub(mm):
                nonlocal n
                w = mm.group(0)
                e = mm.end()
                if w in newof and not re.match(r'\.[A-Za-z]', s[e:e + 2]) and not (mm.start() > 0 and s[mm.start() - 1] in '/.'):
                    n += 1
                    if hits is not None:
                        hits.add(w)
                    return newof[w]
                return w
            r = re.sub(r'[A-Za-z_][A-Za-z0-9_]*', sub, s)
            if r != s:
                out.append(t[last:m.start()])
                out.append(r)
                last = m.end()
            continue
        if s in newof:
            out.append(t[last:m.start()])
            out.append(newof[s])
            last = m.end()
            n += 1
            if hits is not None:
                hits.add(s)
    out.append(t[last:])
    return ''.join(out), n


def _rw(s, i, end, newof):
    """rewrite the mangled type text s[i:end], renaming class tokens by newof and recomputing lengths"""
    out = []
    prev = ''
    while i < end:
        c = s[i]
        if c.isdigit():
            j = i
            while j < end and s[j].isdigit():
                j += 1
            if j >= end or s[j] in ',>' or prev in ('A', '<,') and False:
                out.append(s[i:j])
                i = j
                prev = 'n'
                continue
            if prev == 'A':
                out.append(s[i:j])
                i = j
                prev = 'n'
                continue
            n = int(s[i:j])
            name = s[j:j + n]
            if len(name) != n:
                out.append(s[i:end])
                break
            lt = name.find('<')
            if lt > 0 and name.endswith('>'):
                base = name[:lt]
                args = _rw(s, j + lt + 1, j + n - 1, newof)
                nn = newof.get(base, base) + '<' + args + '>'
            else:
                nn = newof.get(name, name)
            out.append(str(len(nn)) + nn)
            i = j + n
            prev = 'name'
            continue
        if c == 'Q' and i + 1 < end and s[i + 1].isdigit():
            out.append(s[i:i + 2])
            i += 2
            prev = 'Q'
            continue
        out.append(c)
        prev = c
        i += 1
    return ''.join(out)


def _split_member(n):
    start = 2 if n.startswith('__') else 0
    dep = 0
    i = start
    while i < len(n) - 2:
        c = n[i]
        if c == '<':
            dep += 1
        elif c == '>':
            dep -= 1
        elif dep == 0 and n.startswith('__', i) and i > 0:
            nx = n[i + 2] if i + 2 < len(n) else ''
            if nx.isdigit() or nx in 'QF' or (nx == 'C' and n[i + 3:i + 4] == 'F'):
                return n[:i], n[i + 2:]
        i += 1
    return n, None


def _rename_one(n, newof):
    mem, rest = _split_member(n)
    if '<' in mem and mem.endswith('>'):
        lt = mem.index('<')
        mem = mem[:lt + 1] + _rw(mem, lt + 1, len(mem) - 1, newof) + '>'
    if rest is None:
        return mem
    return mem + '__' + _rw(rest, 0, len(rest), newof)


def rename_types(name, newof):
    """rename classes in a symbol name: thunk prefixes (@N@...), local statics (a$b$c) and member templates"""
    m = re.match(r'^(@\d+@(?:\d+@)*)', name)
    pre = ''
    if m:
        pre, name = m.group(1), name[m.end():]
    parts = name.split('$')
    parts = [_rename_one(p, newof) if '__' in p else p for p in parts]
    return pre + '$'.join(parts)
