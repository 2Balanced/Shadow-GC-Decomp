"""Discovery: compile a shadow tree where renamed declarations keep a private copy under the old name;
every access error names the class member a remaining use binds to."""
import os, re, shutil, collections, bisect
from . import model as MD
from . import dm as DM

ACCESS = re.compile(r"illegal access from '.*' to protected/\s*private member '(.+)'\s*$")


def line_starts(text):
    st = [0]
    for m in re.finditer("\n", text):
        st.append(m.end())
    return st


def render(m, edits, inserts):
    """edits: {tok_i: new}, inserts: {tok_i: text}; returns (text, shadow position of each edited/pending token)"""
    out = []
    last = 0
    pos = 0
    for i in sorted(set(edits) | set(inserts)):
        t = m.toks[i]
        if i in edits:
            out.append(m.text[last:t.pos])
            out.append(edits[i])
        else:
            out.append(m.text[last:t.e])
        last = t.e
        if i in inserts:
            out.append(inserts[i])
    out.append(m.text[last:])
    return "".join(out)


def copy_decl(m, mem, old):
    toks = m.toks
    if mem.kind == "f":
        if not mem.params:
            return None
        end = mem.params[1]
        if end + 1 < len(toks) and toks[end + 1].s == "const":
            end += 1
    elif mem.kind == "d":
        if not mem.is_static:
            return None
        end = mem.name_i
        while end + 1 < len(toks) and toks[end + 1].s == "[":
            end = MD.match_brace(toks, end + 1, "[", "]")
    else:
        return None
    parts = []
    for k in range(mem.start_i, end + 1):
        t = toks[k]
        if t.s in ("virtual", "inline", "explicit", "friend"):
            continue
        if k == mem.name_i:
            parts.append(old)
        else:
            parts.append(m.text[t.pos:t.e])
    txt = " ".join(parts)
    if "\n" in txt:
        txt = re.sub(r"\s+", " ", txt)
    return txt


class Shadow:
    def __init__(self, eng, res, root_out):
        self.eng, self.res, self.out = eng, res, root_out

    def prepare(self):
        """copy the include trees once"""
        src = self.eng.root
        for d in ("include", "src/PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Include",
                  "src/PowerPC_EABI_Support/MSL/MSL_C++/MSL_Common/Include", "build/GUPE8P/include", "src/Game"):
            s = src / d
            t = os.path.join(self.out, d)
            if os.path.isdir(t):
                shutil.rmtree(t)
            if s.is_dir():
                shutil.copytree(s, t)

    def write(self, with_copies, edits):
        """write every game file with the edits (and private old-name copies) applied"""
        eng, res = self.eng, self.res
        per = collections.defaultdict(dict)
        for (rel, i), (old, new) in edits.items():
            per[rel][i] = new
        ins = collections.defaultdict(dict)
        if with_copies:
            for rel, m in eng.models.items():
                for cd in m.classes:
                    for mem in cd.members:
                        if mem.name_i is None or (rel, mem.name_i) not in res.dnew or mem.access == "private":
                            continue
                        c = copy_decl(m, mem, m.toks[mem.name_i].s)
                        if not c:
                            continue
                        at = mem.body[1] if mem.body else mem.end_i
                        if mem.body and at + 1 < len(m.toks) and m.toks[at + 1].s == ";":
                            at += 1
                        ins[rel][at] = " private: %s; %s:" % (c, mem.access)
        self.texts = {}
        for rel, m in eng.models.items():
            if rel in per or rel in ins:
                t = render(m, per.get(rel, {}), ins.get(rel, {}))
            else:
                t = m.text
            self.texts[rel] = t
            p = os.path.join(self.out, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "wb") as f:
                f.write(t.encode("latin1"))


def parse_errors(output, shadow_root):
    """-> list of dict(file, line, col, text, msg, level)"""
    errs = []
    cur = None
    lines = output.splitlines()
    i = 0
    code = None
    while i < len(lines):
        l = lines[i]
        m = re.match(r"^#\s+(?:File|In):\s+(.*?)\s*$", l)
        if m:
            cur = m.group(1).replace("\\", "/")
            i += 1
            continue
        m = re.match(r"^#\s+(\d+):\s?(.*)$", l)
        if m:
            code = (int(m.group(1)), m.group(2))
            i += 1
            continue
        m = re.match(r"^#\s*(Error|Warning):(\s*)\^", l)
        if m and code:
            col = len(l) - len(l.lstrip("#")) + 0
            caret = l.index("^")
            msg = []
            j = i + 1
            while j < len(lines) and lines[j].startswith("#   ") and not re.match(r"^#\s+\d+:", lines[j]):
                msg.append(lines[j][4:])
                j += 1
            errs.append(dict(file=cur, line=code[0], text=code[1], caret=caret - 11, msg="".join(msg).strip(), level=m.group(1)))
            i = j
            continue
        i += 1
    return errs


def split_member_text(s):
    """'A::B::f(int, const C *)' -> (('A','B'), 'f', 'int, const C *')"""
    k = s.find("(")
    head, params = (s[:k], s[k + 1:s.rfind(")")]) if k >= 0 else (s, None)
    parts = []
    d = 0
    cur = ""
    i = 0
    while i < len(head):
        c = head[i]
        if c == "<":
            d += 1
        elif c == ">":
            d -= 1
        if d == 0 and head.startswith("::", i):
            parts.append(cur)
            cur = ""
            i += 2
            continue
        cur += c
        i += 1
    parts.append(cur)
    q = tuple(re.sub(r"<.*", "", p) for p in parts[:-1] if not p.startswith("@unnamed@"))
    return q, parts[-1], params
