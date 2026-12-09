#!/usr/bin/env python3
"""Scheduler trace: what GC/2.7's instruction scheduler did with one function, and why.

    python tools/schedtrace.py -u Game/Unit -s symbol [--src FILE] [-b N] [-g REGEX] [--dag] [-v]
                               [--raw] [--skip 0|1|0,1]

Runs the unit's own compiler command (mwcceppc GC/2.7 only) under the Windows debug API, as
tools/alloctrace.py does, and reads the scheduler's dependency graph and ready-list choices for one
function (-s: the name as the compiler sees it: the unmangled C++ name or the C name).  For every
block the scheduler ran on it prints, per pass:
  - the instructions in the order they reached the scheduler: "#n op operands  lat L height H
    alap A preds P" (latency, longest path to the block's end, latest cycle that keeps the block at
    its critical path, unplaced predecessors at the start);
  - the schedule, one line per placement: "cycle C #n ... over #i,#j: RULE" names the other ready
    instructions the placed one beat and the rule that decided it (see 2. below), "unit busy" the
    ready ones the pipeline model refused that cycle, "(slot empty)" an issue slot nothing could
    fill, with what was still waiting ("#k@c": ready at cycle c; -v lists it at every placement);
  - replay_ok (the choices replayed from the dumped data agree with the compiler's) and the order out.
Pre-allocation registers show as "v59:r17" (virtual 59, finally r17); "(deleted later)" marks an
instruction the allocator or a later pass removed.  -b N / -g REGEX select blocks (by index, or by
an instruction's text, e.g. -g "LBZ.*11"), --dag prints every edge with its latency and what it
carries (register, anti/out register, mem/order), --raw prints operands as stored.  --skip 0 (or 1)
is an experiment: that pass returns at once for this function and the code the compiler then wrote
is printed from the object (build/schedtrace_<unit>.o); it is not a source lever.

THE ALGORITHM (Scheduler.c; list scheduling, one basic block at a time):

scheduleinstructions(char after_alloc) 0x507B90 picks the machine model by the -proc byte at
0x5EF096 (4 = gekko: MachineInfo 0x5D5B68; 0x5D3988, the 750 model, is taken for 2 and by default;
corrected in wave 60, see tools/schedsim.py, which re-runs this scheduler with the gekko model and
names the rule behind each placement) and runs scheduleblock(block) 0x507CA0 on every block with more than two
instructions whose block flag 8 ("scheduled") is clear; pass 0 (before register allocation) also
leaves the entry and exit blocks (block flags 1, 2) to pass 1.  Inserting or deleting an instruction
clears the block's flag 8 (insertpcodeafter 0x4DCDB0, insertpcodebefore 0x4DCDF0, deletepcode
0x4DCE30), so a block is scheduled AGAIN after allocation exactly when something between the passes
changed it: the allocator's graph pass deleting a dead instruction (0x57C1A5, e.g. a clrlwi whose
result the store no longer uses) or a copy (0x57C856), loop-latch rewriting, spill code.  Pass 1 starts from pass 0's order and
sees the real registers, so it adds anti and output edges between values that share a register.

1. The DAG.  scheduleblock walks the block backwards and adds each instruction with
   addinstructiontoDAG 0x507FB0; an edge always runs from the earlier to the later instruction
   (addlink 0x5083A0 keeps one edge per pair, at the larger latency):
   - registers (operand kind 0; r2, r13 and an r0 that is neither used nor defined are ignored): per
     register a list of later definitions (0x5E1872) and later uses (0x5E1886).  A definition gets
     an edge to every later use with its own latency, and one to every later definition; a use gets
     one to every later definition.  Anti and output edges carry the latency for class 0 (XER, LR,
     CTR) and 0 for the other classes (gekko MachineInfo+4 = 1).  Register classes: 0 special,
     1 cr, 2 vector, 3 float, 4 general.
   - memory (alias objects at PCode+0x18, compared by 0x511BE0): a load (pcode flag 2) gets an edge
     with its latency to every later store that may alias, a store (flag 4) one to every later load
     and store that may alias.  A load from a const object gets none (Game/CityLaser).
     Side-effect instructions (flag 0x80) are chained in order (latency 0); a barrier (flag 0x100,
     0x1000000, or the model's serialise byte) gets an edge to every later instruction and every
     earlier one an edge to it.  An instruction left without successors gets one to the branch.
   - height (node+0x16) = latency + the largest (edge latency + successor height); critical path
     (0x5E185C) = the largest height; ALAP (node+0x14) = critical path - height.
2. The schedule.  For cycle = 0, 1, ...: up to issue-width picks (2 for gekko), each by
   findbest(list, cycle) 0x507E70, then advance_clock.  findbest walks the unplaced nodes in their
   INPUT order and takes the first READY one (no unplaced predecessor: node+0x18 == 0; ready cycle
   node+0x12 <= cycle) that the model accepts (gekko can_issue 0x57B180: a free entry in the
   six-entry completion ring, and a free unit: IU1 or IU2 for simple integer ops, with no GPR shared
   with the busy IU's first-operand def or with the one an IU completed last cycle; IU1 alone for
   mullw/divw; one load or store per cycle, and no store while stage 2 holds a store; the FPU
   stages; details in tools/schedsim.py).  A later ready node replaces it only
   when strictly better, by the first rule that differs:
     a. "urgent": its ALAP <= cycle while the current one's is not;
     b. "frees N vs M": it has more successors whose last unplaced predecessor it is;
     c. "height": a greater height;
     d. "opcode class": a smaller class byte (opcode info +9: 0 mr/fmr/bl, 1 stores, compares,
        mtctr, 2 integer and float arithmetic, shifts, rotates, extsb, fctiwz, 3 loads, 4 li/lis);
        only while *(int*)0x5EA638 is set, which it was in every pass-0 block traced and in no
        pass-1 block.
   Else the earlier one stays ("tie: source order").  Placing a node decrements each successor's
   predecessor count and raises its ready cycle to cycle + edge latency.

Addresses (GC/2.7 mwcceppc.exe): scheduleinstructions 0x507B90 (exit 0x507C8F), scheduleblock
0x507CA0 (DAG complete at 0x507D54; the findbest call returns at 0x507DB9), findbest 0x507E70
(can_issue returns at 0x507E9F, 0x507EE4), addinstructiontoDAG 0x507FB0, addlink 0x5083A0,
initresources 0x508470, model pointer *(MachineInfo **)0x5E1858.  The function's Object* is at
[esp+0xD8] on entry to scheduleinstructions (the caller's frame, CodeGen.c 0x433E07/0x43405E).
MachineInfo: +0 issue width, +4 (1: anti/output edges of classes 1-4 carry no latency), +8 extra
  latency into a branch (0), +0xC latency(pc), +0x10 init, +0x14 can_issue(pc), +0x18 issue(pc),
  +0x1C advance_clock, +0x20 serialises(pc).  Gekko (0x5D5B68: 0x57B330, 0x57B280, 0x57B180,
  0x57B0F0, 0x57AD60, 0x57AD40) table at 0x5D5B90, 6 bytes per opcode (the 750's at 0x5D39B0 has
  the same layout): unit, latency, unit busy cycles, two stage times, serialise; a pcode with flag 0x20000000
  (and neither 1 nor 8) adds 2 to the latency, lmw/stmw add operand count - 2.
Node (0x1A bytes): +0 next, +4 prev, +8 successor list, +0xC PCode*, +0x10 u16 latency, +0x12 u16
  ready cycle, +0x14 u16 ALAP, +0x16 u16 height, +0x18 u16 unplaced predecessors.
Edge (0xA bytes): +0 next, +4 Node*, +8 u16 latency.
PCode: +0 next, +4 prev, +0x14 flags (1 branch, 2 load, 4 store, 0x80 side effect, 0x100 call),
  +0x18 alias object, +0x20 s16 opcode, +0x22 s16 operand count, +0x24 operands, 12 bytes each and
  2-byte aligned: +0 kind (0 register, 2 immediate, 3 symbol, 4 label), +1 class (register) or
  relocation (symbol: 1 frame offset, 2 sda21, 6 @l, 8 @ha), register: +2 u16 flags (1 use, 2 def),
  +4 s16 number; immediate: +2 s32; symbol: +2 s32 offset, +6 Object*.
PCodeBlock: +0 next, +0x14 first PCode, +0x18 last PCode, +0x28 s16 count, +0x2A flags (1 entry,
  2 exit, 8 scheduled, 0x2000 in a loop); the function's blocks: *(PCodeBlock **)0x5EA748.
Opcode info: 18 bytes per opcode at 0x5C0FA8 (+0 name, +9 class byte of rule d).
See docs/research-notes.md, "The instruction scheduler (wave 49)".
"""
import ctypes
import struct
import sys
import os
import re

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alloctrace as A   # noqa: E402  (debug API declarations, quote, procname conventions)

k32 = A.k32
SINGLE_STEPS = (0x4000001E, 0x80000004)

BP_SCHED, BP_SCHED_EXIT = 0x507B90, 0x507C8F
BP_BLOCK, BP_DAG, BP_FB, BP_FB_RET = 0x507CA0, 0x507D54, 0x507E70, 0x507DB9
BP_CI1, BP_CI2 = 0x507E9F, 0x507EE4
BP_COLOR = 0x508530
INNER = (BP_BLOCK, BP_DAG, BP_FB, BP_FB_RET, BP_CI1, BP_CI2, BP_SCHED_EXIT)
# Globals read by the trace, per compiler.  GC/1.3.2 (wave 50, agent R2): its Scheduler.c is 2.7's
# code 0xD80 lower (2218 of 2464 bytes equal, the rest addresses), the globals found from the
# places 2.7 references them (tools/alloctrace.py ADDRS has the allocator's).
G = {"crit": 0x5E185C, "model": 0x5E1858, "flag638": 0x5EA638}


def use_version(ver):
    global BP_SCHED, BP_SCHED_EXIT, BP_BLOCK, BP_DAG, BP_FB, BP_FB_RET, BP_CI1, BP_CI2, BP_COLOR, INNER
    A.use_version(ver)
    if ver == "1.3.2":
        d = -0xD80
        BP_SCHED, BP_SCHED_EXIT = 0x507B90 + d, 0x507C8F + d
        BP_BLOCK, BP_DAG, BP_FB, BP_FB_RET = 0x507CA0 + d, 0x507D54 + d, 0x507E70 + d, 0x507DB9 + d
        BP_CI1, BP_CI2 = 0x507E9F + d, 0x507EE4 + d
        BP_COLOR = 0x5077B0
        G.update(crit=0x5DF8FC, model=0x5DF8F8, flag638=0x5E86A0)
    INNER = (BP_BLOCK, BP_DAG, BP_FB, BP_FB_RET, BP_CI1, BP_CI2, BP_SCHED_EXIT)
CTX_EDI, CTX_ESI, CTX_EBX, CTX_EDX, CTX_ECX, CTX_EAX, CTX_EBP, CTX_EIP, CTX_EFL, CTX_ESP = \
    156, 160, 164, 168, 172, 176, 180, 184, 192, 196


class Tracer(A.Tracer):
    def __init__(self, want):
        super().__init__(want)
        self.blocks = []          # every scheduled block of the wanted function, both passes
        self.pcodes = {}          # PCode* -> latest decoded operands
        self.blk = None
        self.fb = None
        self.inside = False
        self.functions = []
        self.last = None
        self.fnseq = 0            # how many functions of the wanted name have been seen
        self.skip = ()            # scheduling passes to suppress for the wanted function (--skip)
        self.redirect = None

    def u16(self, a):
        return struct.unpack("<H", self.rd(a, 2))[0]

    def pcode(self, pc):
        h = self.rd(pc, 0x24)
        flags = struct.unpack_from("<I", h, 0x14)[0]
        op, argc = struct.unpack_from("<hh", h, 0x20)
        raw = self.rd(pc + 0x24, 12 * argc) if 0 < argc < 64 else b""
        args = []
        for a in range(len(raw) // 12):
            kind, c, fl = struct.unpack_from("<BBH", raw, 12 * a)
            if kind == 0:                       # register: +2 u16 use/def flags, +4 s16 number
                v, x = struct.unpack_from("<h", raw, 12 * a + 4)[0], None
            else:                               # +2 s32 value / offset, +6 Object* (kind 3)
                fl = 0
                v, x = struct.unpack_from("<iI", raw, 12 * a + 2)
                x = self.symname(x) if kind == 3 else None
            args.append((kind, c, fl, v, x))
        return {"op": self.opname(op), "opn": op, "flags": flags, "args": args}

    def opclass(self, op):
        return self.rd(A.ADDRS[A.VERSION]["ops"] + 18 * op + 9, 1)[0]

    def symname(self, obj):
        if not 0x10000 < obj < 0x7FFFFFFF:
            return None
        p = self.u32(obj + 0xA)
        if not 0x10000 < p < 0x7FFFFFFF:
            return None
        s = self.rd(p + 0xA, 0x80).split(bytes(1), 1)[0]
        try:
            s = s.decode("latin1")
        except Exception:
            return None
        return s if s and all(32 <= ord(ch) < 127 for ch in s) else None

    def node(self, n):
        h = self.rd(n, 0x1A)
        nxt, prv, succ, pc, lat, ready, alap, height, preds = struct.unpack("<IIIIHHHHH", h)
        edges = []
        e = succ
        while e:
            en, tgt, el = struct.unpack("<IIH", self.rd(e, 10))
            edges.append((tgt, el))
            e = en
        return {"next": nxt, "pc": pc, "lat": lat, "ready": ready, "alap": alap, "height": height,
                "preds": preds, "succ": edges}

    def walk(self, head):
        out = []
        n = head
        while n and len(out) < 5000:
            out.append(n)
            n = self.u32(n)
        return out

    # -- breakpoint plumbing: restore, single-step, re-arm --------------------------------------
    def arm(self, a):
        if a not in self.orig:
            self.orig[a] = self.rd(a, 1)
        if a not in self.live:
            self.wr(a, b"\xCC")
            self.live.add(a)

    def disarm(self, a):
        if a in self.live:
            self.wr(a, self.orig[a])
            self.live.discard(a)

    def on_bp(self, addr, ctx):
        reg = lambda off: struct.unpack_from("<I", ctx, off)[0]
        esp = reg(CTX_ESP)
        if addr == BP_SCHED:
            proc = self.u32(esp + 0xD8)
            name = self.procname(proc)
            after = self.rd(esp + 4, 1)[0]
            if after == 0 or self.last != (proc, 0):    # a new function (pass 0 may be off)
                self.functions.append(name)
                if self.want is None or self.want(name):
                    self.fnseq += 1
            self.last = (proc, after)
            self.inside = self.want is None or self.want(name)
            self.passno = after
            self.cur = name
            if self.inside and after in self.skip:      # experiment: return at once, no scheduling
                self.redirect = (self.u32(esp), esp + 4)
                self.inside = False
            for a in INNER:
                (self.arm if self.inside else self.disarm)(a)
        elif not self.inside:
            return
        elif addr == BP_SCHED_EXIT:
            if self.passno:
                live = set()
                b = self.u32(A.ADDRS[A.VERSION]["blocks"])
                while b:
                    pc = self.u32(b + 0x14)
                    while pc and pc not in live:
                        live.add(pc)
                        pc = self.u32(pc)
                    b = self.u32(b)
                for pc in list(self.pcodes):
                    self.pcodes[pc] = self.pcode(pc) if pc in live else None
                self.nreal = [self.u32(A.ADDRS[A.VERSION]["nreal"] + 4 * c) for c in range(5)]
                self.inside = False
                for a in INNER:
                    self.disarm(a)
        elif addr == BP_BLOCK:
            b = self.u32(esp + 4)
            pcs = []
            pc = self.u32(b + 0x14)
            while pc and len(pcs) < 5000:
                pcs.append(pc)
                pc = self.u32(pc)
            pre = {pc: self.pcode(pc) for pc in pcs}
            self.pcodes.update(pre)
            self.blk = {"pass": self.passno, "addr": b, "orig": pcs, "flags": self.u16(b + 0x2A),
                        "picks": [], "index": self.blockindex(b), "pre": pre, "fn": self.fnseq}
            self.blocks.append(self.blk)
        elif addr == BP_DAG:
            head = reg(CTX_EBP)
            nodes = self.walk(head)
            self.blk["nodes"] = {n: self.node(n) for n in nodes}
            self.blk["order"] = nodes
            self.blk["crit"] = self.u16(G["crit"])
            mi = self.u32(G["model"])
            self.blk["width"] = self.u32(mi)
            self.blk["flag638"] = self.u32(G["flag638"])
            for n in nodes:
                op = struct.unpack("<h", self.rd(self.blk["nodes"][n]["pc"] + 0x20, 2))[0]
                self.blk["nodes"][n]["cls"] = self.opclass(op)
        elif addr == BP_FB:
            head, cycle = self.u32(esp + 4), self.u32(esp + 8) & 0xFFFF
            st = {}
            for n in self.walk(head):
                h = self.rd(n + 0x12, 8)
                ready, alap, height, preds = struct.unpack("<HHHH", h)
                st[n] = (ready, preds)
            self.fb = {"cycle": cycle, "list": list(st), "state": st, "issue": {}}
        elif addr in (BP_CI1, BP_CI2):
            n = reg(CTX_ESI if addr == BP_CI1 else CTX_EDI)
            if self.fb is not None:
                self.fb["issue"][n] = reg(CTX_EAX)
        elif addr == BP_FB_RET:
            if self.fb is not None:
                self.fb["pick"] = reg(CTX_EAX)
                self.blk["picks"].append(self.fb)
                self.fb = None

    def blockindex(self, b):
        """Index of the block in the function's block list (0x5EA748), as alloctrace --ir counts."""
        i = 0
        p = self.u32(A.ADDRS[A.VERSION]["blocks"])
        while p and i < 100000:
            if p == b:
                return i
            p = self.u32(p)
            i += 1
        return -1

    def run(self, cmd, cwd):
        si = A.STARTUPINFO()
        si.cb = ctypes.sizeof(si)
        pi = A.PROCESS_INFORMATION()
        cl = ctypes.create_unicode_buffer(" ".join(A.quote(a) for a in cmd))
        if not k32.CreateProcessW(None, cl, None, None, False, A.DEBUG_ONLY_THIS_PROCESS, None, cwd,
                                  ctypes.byref(si), ctypes.byref(pi)):
            raise OSError(ctypes.get_last_error())
        self.hp = pi.hProcess
        threads = {pi.tid: pi.hThread}
        ev = A.DEBUG_EVENT()
        self.orig, self.live = {}, set()
        rearm = {}
        ctx = ctypes.create_string_buffer(716)
        code = None
        while True:
            if not k32.WaitForDebugEvent(ctypes.byref(ev), 120000):
                break
            cont = A.DBG_CONTINUE
            if ev.code == A.CREATE_PROCESS:
                hfile = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
                if hfile:
                    k32.CloseHandle(hfile)
                self.arm(BP_SCHED)
            elif ev.code == A.CREATE_THREAD:
                threads[ev.tid] = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
            elif ev.code == A.LOAD_DLL:
                hfile = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
                if hfile:
                    k32.CloseHandle(hfile)
            elif ev.code == A.EXCEPTION_DEBUG_EVENT:
                u = bytes(ev.u)
                exc = struct.unpack_from("<I", u, 0)[0]
                addr = struct.unpack_from("<Q", u, 16)[0]
                ht = threads.get(ev.tid)
                if exc in (A.WX86_BREAKPOINT, A.BREAKPOINT) and addr in self.live:
                    struct.pack_into("<I", ctx, 0, 0x10007)
                    k32.Wow64GetThreadContext(ht, ctx)
                    self.redirect = None
                    self.on_bp(addr, ctx)
                    if self.redirect:
                        struct.pack_into("<I", ctx, CTX_EIP, self.redirect[0])
                        struct.pack_into("<I", ctx, CTX_ESP, self.redirect[1])
                        struct.pack_into("<I", ctx, 0, 0x10007)
                        k32.Wow64SetThreadContext(ht, ctx)
                        k32.ContinueDebugEvent(ev.pid, ev.tid, cont)
                        continue
                    # put the original byte back, re-execute it single-stepped, re-arm afterwards
                    was_live = addr in self.live
                    if was_live:
                        self.wr(addr, self.orig[addr])
                        rearm[ev.tid] = addr
                    struct.pack_into("<I", ctx, CTX_EIP, addr)
                    if was_live:
                        struct.pack_into("<I", ctx, CTX_EFL, struct.unpack_from("<I", ctx, CTX_EFL)[0] | 0x100)
                    struct.pack_into("<I", ctx, 0, 0x10007)
                    k32.Wow64SetThreadContext(ht, ctx)
                elif exc in SINGLE_STEPS and ev.tid in rearm:
                    a = rearm.pop(ev.tid)
                    if a in self.live:
                        self.wr(a, b"\xCC")
                elif exc in (A.WX86_BREAKPOINT, A.BREAKPOINT):
                    pass
                else:
                    cont = A.DBG_EXCEPTION_NOT_HANDLED
            elif ev.code == A.EXIT_PROCESS:
                code = struct.unpack_from("<I", bytes(ev.u), 0)[0]
                k32.ContinueDebugEvent(ev.pid, ev.tid, cont)
                break
            k32.ContinueDebugEvent(ev.pid, ev.tid, cont)
        k32.CloseHandle(pi.hProcess)
        k32.CloseHandle(pi.hThread)
        return code


# -- presentation -----------------------------------------------------------------------------------
CLS = {4: "r", 3: "f", 2: "v", 1: "cr", 0: "spr"}
RELOC = {1: "(frame)", 2: "@sda21", 4: "", 6: "@l", 8: "@ha"}   # operand kind 3, byte +1


def fmt_args(pc, raw=False, rename=None):
    parts = []
    for kind, c, fl, v, x in pc["args"]:
        if raw:
            parts.append("k%d/c%d/f%x/%d/%s" % (kind, c, fl, v, x))
            continue
        if kind == 0:
            if pc["op"].startswith("B") and len(pc["args"]) > 12 and fl & 2 and not fl & 1:
                continue                        # a call's clobber list
            if pc["op"].startswith("B") and c != 4 and len(pc["args"]) > 12:
                continue
            t = "%s%d" % (CLS.get(c, "c%d_" % c), v)
            if rename and (c, v) in rename:
                t = rename[(c, v)]
            parts.append(t)
        elif kind == 2:
            parts.append("%d" % v)
        elif kind == 3:
            parts.append("%s%s%s" % (x or "sym", "%+d" % v if v else "", RELOC.get(c, "@r%d" % c)))
        elif kind == 4:
            parts.append("label")
    return ", ".join(parts)


def regsets(pc):
    d, u = set(), set()
    for kind, c, fl, v, x in pc["args"]:
        if kind == 0:
            if fl & 2:
                d.add((c, v))
            if fl & 1 or not fl & 2:
                u.add((c, v))
    return d, u


def edge_kind(pa, pb, pre_regs):
    """Why a -> b exists, from the operands as the scheduler saw them (pre_regs: (defs, uses) each)."""
    (da, ua), (db, ub) = pre_regs[pa], pre_regs[pb]
    why = []
    for c, v in sorted(da & ub):
        why.append("%s%d" % (CLS.get(c, "c%d_" % c), v))
    for c, v in sorted(ua & db - da):
        why.append("anti %s%d" % (CLS.get(c, "c%d_" % c), v))
    for c, v in sorted(da & db - ub):
        why.append("out %s%d" % (CLS.get(c, "c%d_" % c), v))
    return ", ".join(why) or "mem/order"


def better(c, b, cycle, N, st, flag638):
    """findbest's comparison: is candidate c strictly better than the current best b?  -> (bool, rule)."""
    bu, cu = N[b]["alap"] <= cycle, N[c]["alap"] <= cycle
    if not bu and cu:
        return True, "urgent (ALAP %d <= cycle)" % N[c]["alap"]
    if bu and not cu:
        return False, "urgent (ALAP %d <= cycle)" % N[b]["alap"]
    rc = sum(1 for t, _ in N[c]["succ"] if st.get(t, (0, 0))[1] == 1)
    rb = sum(1 for t, _ in N[b]["succ"] if st.get(t, (0, 0))[1] == 1)
    if rb != rc:
        return rc > rb, "frees %d vs %d successors" % (max(rb, rc), min(rb, rc))
    if N[b]["height"] != N[c]["height"]:
        return N[c]["height"] > N[b]["height"], "height %d vs %d" % (max(N[b]["height"], N[c]["height"]), min(N[b]["height"], N[c]["height"]))
    if flag638 and N[b]["cls"] != N[c]["cls"]:
        return N[c]["cls"] < N[b]["cls"], "opcode class %d vs %d" % (min(N[b]["cls"], N[c]["cls"]), max(N[b]["cls"], N[c]["cls"]))
    return False, "tie: source order"


def replay_pick(fb, N, flag638):
    cyc, st, iss = fb["cycle"], fb["state"], fb["issue"]
    best = None
    for n in fb["list"]:
        r, p = st[n]
        if p or r > cyc or not iss.get(n, 0):
            continue
        if best is None:
            best = n
        elif better(n, best, cyc, N, st, flag638)[0]:
            best = n
    return best or 0


def main():
    import argparse
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    import pprobe
    ap = argparse.ArgumentParser()
    ap.add_argument("-u", "--unit", required=True)
    ap.add_argument("-s", "--symbol", required=True)
    ap.add_argument("--src", default="")
    ap.add_argument("-b", "--block", type=int, default=-1)
    ap.add_argument("--dag", action="store_true")
    ap.add_argument("--raw", action="store_true")
    ap.add_argument("-g", "--grep", default="", help="only blocks with an instruction matching this regex")
    ap.add_argument("--skip", default="", help="experiment: suppress pass 0, 1 or 0,1 for this function "
                    "and print the code the compiler then writes (from the object, -o kept in build/)")
    ap.add_argument("-v", "--verbose", action="store_true", help="also list the nodes still waiting at each pick")
    a = ap.parse_args()
    cmd = pprobe.unit_cmd(a.unit)
    k = 2 if "sjiswrap" in cmd[0].lower() else 1
    ver = A.compiler_version(cmd[k - 1])
    if ver not in ("2.7", "1.3.2"):
        sys.exit("%s is built with %s; the trace knows GC/2.7's and GC/1.3.2's mwcceppc.exe only" % (a.unit, cmd[k - 1]))
    use_version(ver)
    src = a.src
    for ext in ("" if src else ".cpp", ".c", ".cp"):
        if not src or not os.path.exists(src):
            src = os.path.join(root, "src", a.unit + ext)
    obj = os.path.join(root, "build", "schedtrace_" + os.path.basename(a.unit) + ".o")
    t = Tracer(lambda n: n == a.symbol)
    t.skip = tuple(int(x) for x in a.skip.split(",") if x != "")
    code = t.run(cmd[k - 1:k] + cmd[k:] + ["-i", "src/" + os.path.dirname(a.unit), "-w", "off", "-c", src, "-o", obj], root)
    if t.skip:
        import subprocess
        od = os.path.join(root, "build", "binutils", "powerpc-eabi-objdump.exe")
        syms = subprocess.run([od, "-t", obj], capture_output=True, text=True).stdout.split()
        for sym in [x for x in syms if x == a.symbol or x.startswith(a.symbol + "__")]:
            dis = subprocess.run([od, "-d", "--no-show-raw-insn", "--disassemble=" + sym, obj],
                                 capture_output=True, text=True).stdout
            print("code with pass(es) %s suppressed (%s):" % (a.skip, sym))
            print("\n".join(l for l in dis.splitlines() if re.match(r"\s+[0-9a-f]+:", l)))
            print()
    if not t.blocks:
        if t.skip:
            return
        near = [n for n in t.functions if a.symbol.lower() in n.lower() or n.lower() in a.symbol.lower()]
        sys.exit("no scheduled block of %s (compiler exit %s); functions scheduled: %s"
                 % (a.symbol, code, ", ".join((near or t.functions)[:20])))
    final = t.pcodes
    fn = None
    for blk in t.blocks:
        if t.fnseq > 1 and blk["fn"] != fn:
            fn = blk["fn"]
            print("=== %s, definition %d of %d with this name" % (a.symbol, fn, t.fnseq))
        if a.block >= 0 and blk["index"] != a.block:
            continue
        if a.grep and not any(re.search(a.grep, show(t, blk, pc, final, False), re.I) for pc in blk["orig"]):
            continue
        N = blk.get("nodes", {})
        order = blk.get("order", [])
        num = {n: i for i, n in enumerate(order)}
        print("block %d  pass %d (%s)  %d instructions  critical path %d  issue width %d  block flags 0x%x%s"
              % (blk["index"], blk["pass"], "before allocation" if blk["pass"] == 0 else "after allocation",
                 len(order), blk.get("crit", 0), blk.get("width", 0), blk["flags"],
                 "  [opcode-class tiebreak on]" if blk.get("flag638") else ""))
        regs = {}
        for n in order:
            pc = N[n]["pc"]
            regs[pc] = regsets(blk_pc(t, blk, pc))
        for n in order:
            x = N[n]
            pc = x["pc"]
            text = show(t, blk, pc, final, a.raw)
            succ = " ".join("#%d(%d)" % (num.get(s, -1), l) for s, l in sorted(x["succ"], key=lambda e: num.get(e[0], -1)))
            print("  #%-3d %-34s lat %d height %-3d alap %-3d preds %d%s"
                  % (num[n], text, x["lat"], x["height"], x["alap"], x["preds"], ("  -> " + succ) if (a.dag and succ) else ""))
            if a.dag:
                for s, l in sorted(x["succ"], key=lambda e: num.get(e[0], -1)):
                    print("        -> #%-3d lat %d  %s" % (num.get(s, -1), l, edge_kind(pc, N[s]["pc"], regs)))
        ok = True
        placed = []
        for fb in blk["picks"]:
            pick = fb["pick"]
            rp = replay_pick(fb, N, blk.get("flag638"))
            ok &= rp == pick
            cyc, st = fb["cycle"], fb["state"]
            ready = [n for n in fb["list"] if st[n][1] == 0 and st[n][0] <= cyc]
            notyet = [n for n in fb["list"] if st[n][1] == 0 and st[n][0] > cyc]
            line = ("  cycle %-3d #%-3d %-34s" % (cyc, num[pick], show(t, blk, N[pick]["pc"], final, a.raw))) if pick else                    "  cycle %-3d      %-34s" % (cyc, "(slot empty)")
            groups = {}
            busy, later = [], []
            for n in ready:
                if n == pick:
                    continue
                if not fb["issue"].get(n, 1):
                    busy.append("#%d" % num[n])
                elif pick:
                    why = better(n, pick, cyc, N, st, blk.get("flag638"))[1]
                    groups.setdefault(why, []).append("#%d" % num[n])
            for n in notyet:
                later.append("#%d@%d" % (num[n], st[n][0]))
            notes = ["over %s: %s" % (",".join(v), k) for k, v in groups.items()]
            if busy:
                notes.append("unit busy: " + ",".join(busy))
            if later and (not pick or a.verbose):
                notes.append("waiting: " + ",".join(later))
            if not pick and not notes:
                continue
            if pick:
                placed.append(pick)
            print(line + ("  " + "; ".join(notes) if notes else ""))
        print("  replay_ok=%s  order out: %s" % (ok, " ".join("#%d" % num.get(n, -1) for n in placed)))
        print()


def blk_pc(t, blk, pc):
    return blk.setdefault("pre", {}).get(pc) or t.pcodes.get(pc)


def show(t, blk, pc, final, raw):
    """The instruction as the scheduler saw it; a virtual register is shown with its final register
    ("v54:r30"), an instruction the allocator later deleted (a coalesced copy) is marked."""
    p = blk["pre"].get(pc)
    f = final.get(pc)
    if p is None:
        return "?"
    ren = {}
    nreal = getattr(t, "nreal", None) or [32] * 5
    for i, (kind, c, fl, v, x) in enumerate(p["args"]):
        if kind == 0 and c < 5 and v >= nreal[c]:
            fin = f["args"][i] if f and i < len(f["args"]) else None
            ren[(c, v)] = "v%d:%s%s" % (v, CLS.get(c, "?"), fin[3]) if fin and fin[0] == 0 and fin[3] < nreal[c] else "v%d" % v
    return "%-7s %s%s" % (p["op"], fmt_args(p, raw, ren), "" if f or blk["pass"] else "   (deleted later)")


if __name__ == "__main__":
    main()
