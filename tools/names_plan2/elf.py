"""Minimal ELF32 big-endian reader: sections, symbols, relocations (for object comparison)."""
import struct


def read_obj(path):
    d = open(path, 'rb').read()
    if d[:4] != b'\x7fELF':
        raise ValueError(path)
    shoff, = struct.unpack_from('>I', d, 0x20)
    shentsize, shnum, shstrndx = struct.unpack_from('>HHH', d, 0x2E)
    secs = []
    for i in range(shnum):
        nm, typ, flags, addr, off, size, link, info, align, entsize = struct.unpack_from('>IIIIIIIIII', d, shoff + i * shentsize)
        secs.append(dict(nm=nm, type=typ, off=off, size=size, link=link, info=info, entsize=entsize))
    shstr = secs[shstrndx]

    def cstr(base, o):
        e = d.index(b'\0', base + o)
        return d[base + o:e].decode('latin1')
    for s in secs:
        s['name'] = cstr(shstr['off'], s['nm'])
    syms = []
    symsec = None
    for i, s in enumerate(secs):
        if s['type'] == 2:
            symsec = i
            strs = secs[s['link']]
            for k in range(s['size'] // 16):
                nm, val, size, info, other, shndx = struct.unpack_from('>IIIBBH', d, s['off'] + k * 16)
                syms.append((cstr(strs['off'], nm), val, size, info, shndx))
    out_secs = {}
    relocs = {}
    for i, s in enumerate(secs):
        if s['type'] in (1, 8) and s['name']:
            out_secs[s['name']] = d[s['off']:s['off'] + s['size']] if s['type'] == 1 else s['size']
        if s['type'] == 4:  # RELA
            tgt = secs[s['info']]['name']
            lst = []
            for k in range(s['size'] // 12):
                off, info, add = struct.unpack_from('>IIi', d, s['off'] + k * 12)
                sym = syms[info >> 8]
                sname = sym[0] if sym[0] else ('<sec %s>' % secs[sym[4]]['name'] if sym[4] < len(secs) else '?')
                lst.append((off, info & 0xFF, sname, add))
            relocs[tgt] = lst
    symdefs = []
    for nm, val, size, info, shndx in syms:
        if not nm:
            continue
        sec = secs[shndx]['name'] if 0 < shndx < len(secs) else ('UND' if shndx == 0 else 'ABS%X' % shndx)
        symdefs.append((nm, sec, val, size, info))
    return dict(secs=out_secs, syms=symdefs, relocs=relocs)
