#!/usr/bin/env python3
"""Move named functions' code to the end of a compiled object's .text, in place.

Retail's effect library (Game/EffectObject.cpp, EffectParticle.cpp, EffectRay.cpp, EffectLocus.cpp,
EffectLensFlareRW3.cpp, EffectManagerRW3.cpp) has the out-of-line copies of some functions after
the unit's own code while their exception records stay where the compiler generated them, right
behind the record of the function that first needed them; the index follows the code. The linker
produces exactly that split when such a function's code is in a section of its own (it keeps
extab in input order and lays extabindex out in code order), so the original toolchain evidently
put those copies in sections of their own after the unit's code. GC/2.7 writes every function into
the unit's one .text section right behind its exception record, and dtk's link script would put a
second code section after all of .text, so this step moves the code instead: the named functions
go to the end of .text in the order given, everything else keeps the compiler's order. Symbol
values, .text relocations and the order of extabindex (kept in code order, as MWCC writes it) are
updated; extab and every instruction stay as compiled. See docs/research-notes.md ("Exception
records out of step with the code").

Usage: python tools/tailcode.py OBJECT STAMP FUNCTION...
    FUNCTION  a function symbol of the object's .text
    STAMP     written when done (the build's record that the object has been patched)
The object is only rewritten when the order changes, so a second run leaves it untouched, and it
keeps the modification time the compile gave it: ninja's dependency log records that time, and a
newer one would make every build compile the unit again.
"""

import os
import struct
import sys


def main():
    obj, stamp, funcs = sys.argv[1], sys.argv[2], sys.argv[3:]
    with open(obj, "rb") as f:
        d = bytearray(f.read())
    (shoff,) = struct.unpack_from(">I", d, 0x20)
    shentsize, shnum, shstrndx = struct.unpack_from(">HHH", d, 0x2E)
    secs = [list(struct.unpack_from(">10I", d, shoff + i * shentsize)) for i in range(shnum)]

    def cstr(sec, off):
        base = secs[sec][4] + off
        return d[base:d.index(0, base)].decode("latin1")

    names = [cstr(shstrndx, s[0]) for s in secs]
    text = names.index(".text")
    symtab = next(i for i, s in enumerate(secs) if s[1] == 2)
    strtab = secs[symtab][6]
    nsyms = secs[symtab][5] // 16
    syms = []
    for i in range(nsyms):
        name, value, size, info, other, shndx = struct.unpack_from(
            ">IIIBBH", d, secs[symtab][4] + i * 16)
        syms.append([cstr(strtab, name), value, size, info, shndx])

    # The functions tile .text in MWCC objects; each block runs to the next function's start.
    starts = sorted({s[1] for s in syms if s[4] == text and (s[3] & 0xF) == 2})
    tsize = secs[text][5]
    if not starts or starts[0] != 0:
        raise SystemExit(f"{obj}: .text does not start with a function")
    blocks = [(a, b) for a, b in zip(starts, starts[1:] + [tsize])]
    byname = {}
    for s in syms:
        if s[4] == text and (s[3] & 0xF) == 2:
            byname.setdefault(s[0], s[1])
    for fn in funcs:
        if fn not in byname:
            raise SystemExit(f"{obj}: no function {fn} in .text")
    moved = [byname[fn] for fn in funcs]
    order = [b for b in blocks if b[0] not in moved]
    order += [next(b for b in blocks if b[0] == start) for start in moved]
    if order == blocks:
        with open(stamp, "w") as f:
            f.write("ok\n")
        return
    for a, b in blocks:
        if (b - a) % 4:
            raise SystemExit(f"{obj}: block at {a:#x} is not word-sized")

    # Old offset -> new offset, per block.
    newstart = {}
    pos = 0
    for a, b in order:
        newstart[a] = pos
        pos += b - a

    def remap(off):
        for a, b in blocks:
            if a <= off < b or (off == b == tsize and b == blocks[-1][1]):
                return newstart[a] + (off - a)
        raise SystemExit(f"{obj}: offset {off:#x} outside .text")

    base = secs[text][4]
    old = bytes(d[base:base + tsize])
    out = bytearray()
    for a, b in order:
        out += old[a:b]
    d[base:base + tsize] = out

    # Symbols defined in .text (the section symbol stays at 0).
    for i, s in enumerate(syms):
        if s[4] == text and (s[3] & 0xF) != 3:
            nv = remap(s[1])
            if nv != s[1]:
                struct.pack_into(">I", d, secs[symtab][4] + i * 16 + 4, nv)
                s[1] = nv

    # Relocations: offsets inside .text, and addends that point into .text through its section
    # symbol.
    textsect = {i for i, s in enumerate(syms) if s[4] == text and (s[3] & 0xF) == 3}
    for ri, rs in enumerate(secs):
        if rs[1] != 4:
            continue
        rels = []
        for k in range(rs[5] // 12):
            off, info, addend = struct.unpack_from(">IIi", d, rs[4] + k * 12)
            if rs[7] == text:
                off = remap(off)
            if (info >> 8) in textsect:
                addend = remap(addend)
            rels.append((off, info, addend))
        if rs[7] == text:
            rels.sort(key=lambda r: r[0])
        for k, (off, info, addend) in enumerate(rels):
            struct.pack_into(">IIi", d, rs[4] + k * 12, off, info, addend)

    # extabindex stays in code order: (function, size, extab entry) triples, relocated at 12n and
    # 12n + 8.
    if "extabindex" in names:
        ei = names.index("extabindex")
        rel = next(i for i, s in enumerate(secs) if s[1] == 4 and s[7] == ei)
        count = secs[ei][5] // 12
        rels = {}
        for k in range(secs[rel][5] // 12):
            off, info, addend = struct.unpack_from(">IIi", d, secs[rel][4] + k * 12)
            rels[off] = (info, addend)
        entries = []
        for n in range(count):
            info, addend = rels[n * 12]
            fn = syms[info >> 8]
            key = fn[1] + addend if fn[4] == text else -1
            words = bytes(d[secs[ei][4] + n * 12:secs[ei][4] + n * 12 + 12])
            entries.append((key, n, words, rels.get(n * 12), rels.get(n * 12 + 4),
                            rels.get(n * 12 + 8)))
        entries.sort(key=lambda e: (e[0], e[1]))
        newrels = []
        for m, e in enumerate(entries):
            d[secs[ei][4] + m * 12:secs[ei][4] + m * 12 + 12] = e[2]
            for k, r in ((0, e[3]), (4, e[4]), (8, e[5])):
                if r is not None:
                    newrels.append((m * 12 + k, r[0], r[1]))
        if len(newrels) * 12 != secs[rel][5]:
            raise SystemExit(f"{obj}: unexpected extabindex relocations")
        for k, (off, info, addend) in enumerate(newrels):
            struct.pack_into(">IIi", d, secs[rel][4] + k * 12, off, info, addend)

    st = os.stat(obj)
    with open(obj, "wb") as f:
        f.write(d)
    os.utime(obj, ns=(st.st_atime_ns, st.st_mtime_ns))
    with open(stamp, "w") as f:
        f.write("ok\n")


if __name__ == "__main__":
    main()
