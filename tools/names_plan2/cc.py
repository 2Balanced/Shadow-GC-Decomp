"""Compile units with the commands build.ninja gives them, into another directory or from another tree."""
import concurrent.futures
import os
import re
import shlex
import subprocess
import zlib

BS = chr(92)


def _rules(text):
    """rule name -> command template (ninja line continuations joined)"""
    out = {}
    for m in re.finditer(r'^rule (\S+)\n((?:  [^\n]*\n)*)', text, re.M):
        body = m.group(2)
        cm = re.search(r'^\s+command = (.*)$', body, re.M)
        if cm:
            out[m.group(1)] = cm.group(1)
    return out


def ninja_units(root='.'):
    raw = open(os.path.join(str(root), 'build.ninja')).read()
    t = re.sub(r'\$\n\s*', '', raw)
    rules = _rules(t)
    out = {}
    for m in re.finditer(r'^build (\S+\.o): (mwcc\w*)\s+(\S+)[^\n]*\n((?:  [^\n]*\n)*)', t, re.M):
        obj, rule, src, body = m.groups()
        v = dict(re.findall(r'^\s+(\w+) = ([^\n]*)', body, re.M))
        out[src.replace(BS, '/')] = dict(obj=obj, rule=rule, ver=v.get('mw_version'), cflags=v.get('cflags', ''),
                                         command=rules.get(rule, ''))
    return out


def cmdline(u, src, out, extra=()):
    """the unit's compile command with its own compiler, flags and wrapper, writing out"""
    cmd = u['command']
    pre = cmd.split('$cflags')[0].replace('$mw_version', u['ver'] or '')
    exe = [x.replace(BS, '/') for x in shlex.split(pre.replace(BS, '/'), posix=True)]
    # Windows will not start a relative executable written with '/', and cmd /c reads '/' as a switch:
    # give every program path back its backslashes as absolute paths, since rounds compile in a copy of the tree (configure.py writes them relative)
    exe = [os.path.abspath(x) if x.lower().endswith('.exe') else x for x in exe]
    fl = shlex.split(u['cflags'].replace(BS, '/'), posix=True)
    return exe + fl + list(extra) + ['-c', src, '-o', out]


def obj_path(outdir, src):
    # short names: the compiler fails on very long output paths
    return os.path.join(outdir, '%s_%08x.o' % (os.path.basename(src).rsplit('.', 1)[0], zlib.crc32(src.encode())))


def compile_many(units, outdir, extra=(), jobs=24, root='.', nu=None):
    nu = nu or ninja_units(root)
    os.makedirs(outdir, exist_ok=True)

    def one(src):
        u = nu[src]
        o = obj_path(outdir, src)
        r = subprocess.run(cmdline(u, src, o, extra), cwd=str(root), capture_output=True, text=True, errors='replace')
        return src, r.returncode, r.stdout + r.stderr
    with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
        return list(ex.map(one, units))
