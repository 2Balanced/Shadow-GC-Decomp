"""Wave 43 helper (exec'd by the *_W43P.py tables): wrap one function in optimizer pragmas scoped to
it, singly and in pairs, with and without the pragmas the source already scopes to it."""
import itertools
import re

PRAGMAS = ["opt_common_subs off", "opt_loop_invariants off", "opt_lifetimes off",
           "opt_pointer_analysis on", "opt_propagation off", "opt_strength_reduction off",
           "opt_dead_assignments off", "scheduling off", "opt_dead_code off"]


def close_brace(s, i):
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return j
    raise ValueError("unbalanced")


def function_block(src, header):
    """(old text, core text, existing pragmas) of the function whose definition line is header."""
    start = src.index(header)
    end = close_brace(src, src.index("{", start)) + 1
    if src[end:end + 1] == "\n":
        end += 1
    pre = []
    b = start
    while True:
        k = src.rfind("\n", 0, b - 1) + 1
        line = src[k:b]
        m = re.match(r"#pragma (\w+) (\w+)\n$", line)
        if not m or m.group(2) == "reset":
            break
        pre.append(m.group(1) + " " + m.group(2))
        b = k
    post_end = end
    for _ in pre:
        m = re.match(r"#pragma (\w+) reset\n", src[post_end:])
        if not m:
            break
        post_end += m.end()
    return src[b:post_end], src[start:end], pre


def wrap(core, pragmas):
    if not pragmas:
        return core
    return "".join("#pragma %s\n" % p for p in pragmas) + core + "".join(
        "#pragma %s reset\n" % p.split()[0] for p in pragmas)


def sweep(src, header, pairs=True, keep_existing=True):
    old, core, pre = function_block(src, header)
    out = {"base": []}
    sets = [[p] for p in PRAGMAS]
    if pairs:
        sets += [list(c) for c in itertools.combinations(PRAGMAS[:5], 2)]
    seen = set()
    for st in sets:
        for with_pre in ([False, True] if (pre and keep_existing) else [False]):
            prag = list(st)
            if with_pre:
                prag = [p for p in pre if p.split()[0] not in [q.split()[0] for q in st]] + prag
            key = tuple(sorted(prag))
            if key in seen or key == tuple(sorted(pre)):
                continue
            seen.add(key)
            name = "+".join(p.split()[0].replace("opt_", "") + ("" if p.split()[1] == "off" else "_on") for p in prag)
            out[name] = [(old, wrap(core, prag))]
    if pre:
        out["none"] = [(old, core)]
    return out
